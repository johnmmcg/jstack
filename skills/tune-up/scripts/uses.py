#!/usr/bin/env python3
"""Find every time a skill was used in recent Claude Code transcripts, and what the user said next.

Read-only on transcripts and skills. Writes to --out (created private, 0700):
  summary.md       one row per skill: uses, who started it, last use, size, cost of its description
  skills/<name>.md each use: what the user typed, how the reply ended, what the user typed next
  missed.md        messages that contain a skill's own trigger phrase, where it never loaded
  summary.json     the same counts, for a script

Usage: uses.py --out DIR [--days 30] [--skills ~/.claude/skills] [--skip-session ID] [--always-on a,b]
"""
import argparse
import collections
import datetime
import glob
import json
import os
import re
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.expanduser("~/.claude/projects")
MAX_TYPED = 700
MAX_REPLY = 500
AFTER = 2  # how many of the user's next messages to keep with a use

WRAPPED = re.compile(r"<(system-reminder|task-notification|local-command-\w+|command-args|pasted_content|t3_context|bash-\w+|artifact-view-context)\b[^>]*>.*?</\1[^>]*>", re.S)
# Sent by an app, a schedule or another agent. T3 Code marks its own with a first line.
NOT_TYPED = re.compile(r"^\s*(\[T3 Code: |Delegated task (node:|\")|This session is being continued|<artifact-|<scheduled-task|<ci-monitor|\[Request interrupted|\[Artifact comment|Base directory for this skill)")
SECRET = re.compile(
    r"(sk|pk|rk|whsec|re|ghp|gho|github_pat|xox[abprs]|AKIA|eyJ)[-_A-Za-z0-9]{16,}[-_.A-Za-z0-9]*"
    r"|(?i:(password|passwd|secret|token|api[_ -]?key)\s*[:=]\s*)\S{6,}"
)
COMMAND = re.compile(r"<command-name>/([\w:-]+)</command-name>")
SKILL_FILE = re.compile(r"skills/([\w-]+|\{[\w,-]+\})/SKILL\.md")


def clean(text, limit, tail=False):
    text = SECRET.sub("[redacted]", WRAPPED.sub("", text))
    text = re.sub(r"</?command-(name|message)>", " ", text)
    text = re.sub(r"\n{2,}", "\n", text).strip()
    if len(text) <= limit:
        return text
    return "..." + text[-limit:] if tail else text[:limit] + " [cut]"


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")


def loads(block):
    """Skills a tool call loaded: [(name, how)]."""
    name, given = block.get("name"), block.get("input") or {}
    if name == "Skill":
        return [(str(given.get("skill", "")).split(":")[-1], "Skill tool")]
    if name == "Read":
        where = str(given.get("file_path", ""))
    elif name == "Bash" and re.search(r"\b(cat|head|sed -n|less|bat)\b", str(given.get("command", ""))):
        where = str(given.get("command", ""))
    else:
        return []
    found = []
    for hit in SKILL_FILE.findall(where):
        found += hit.strip("{}").split(",")
    found = list(dict.fromkeys(found))
    # One call that opens four or more skills is looking them over, not using them.
    return [(n, "read the file") for n in found] if len(found) < 4 else []


def read(job):
    path, since_iso = job
    turns, edited, title = [], set(), ""
    turn = {"when": "", "typed": "", "by": "agent", "loads": [], "reply": ""}
    turns.append(turn)
    child = "/subagents/" in path
    with open(path, errors="replace") as f:
        for line in f:
            if '"type":"user"' not in line and '"type":"assistant"' not in line and '"custom-title"' not in line:
                continue
            if '"tool_result"' in line and '"type":"user"' in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            kind = d.get("type")
            if kind == "custom-title":
                title = d.get("customTitle") or title
                continue
            content = (d.get("message") or {}).get("content")
            if kind == "assistant":
                turn["reply"] = text_of(content).strip() or turn["reply"]
                for b in content if isinstance(content, list) else []:
                    if not isinstance(b, dict) or b.get("type") != "tool_use":
                        continue
                    turn["loads"] += loads(b)
                    if b.get("name") in ("Edit", "Write"):
                        hit = re.search(r"skills/([\w-]+)/", str((b.get("input") or {}).get("file_path", "")))
                        if hit:
                            edited.add(hit.group(1))
                continue
            if kind != "user" or d.get("isMeta") or d.get("isCompactSummary"):
                continue
            raw = text_of(content)
            command = COMMAND.search(raw)
            typed = clean(raw, MAX_TYPED)
            if not typed:
                continue
            human = (
                not child and not d.get("isSidechain")
                and (d.get("origin") or {}).get("kind", "human") == "human"
                and not NOT_TYPED.match(raw) and not NOT_TYPED.match(typed)
            )
            turn = {"when": (d.get("timestamp") or "")[:16], "typed": typed, "by": "user" if human else "agent", "loads": [], "reply": ""}
            if command:
                turn["loads"].append((command.group(1).split(":")[-1], "slash command"))
            turns.append(turn)
    for t in turns:
        # Reading a skill in a chat that also edits it is work on the skill, not a use of it.
        # So is a turn that opens more than six of them.
        many = len({n for n, how in t["loads"] if how == "read the file"}) > 6
        t["loads"] = [
            (n, how) for n, how in {n: (n, how) for n, how in reversed(t["loads"])}.values()
            if how != "read the file" or (n not in edited and not many)
        ]
        t["reply"] = clean(t["reply"], MAX_REPLY, tail=True)
    return path, title, [t for t in turns if not t["when"] or t["when"] >= since_iso], child


def history(folder):
    """[(date, subject)] of each commit to a skill, oldest first. Empty when it isn't in git."""
    real = os.path.realpath(folder)
    out = subprocess.run(["git", "-C", real, "log", "--format=%aI%x09%s", "--", "."], capture_output=True, text=True).stdout
    rows = [r.split("\t", 1) for r in out.splitlines() if "\t" in r]
    # Transcripts are in UTC.
    return [(time.strftime("%Y-%m-%dT%H:%M", time.gmtime(datetime.datetime.fromisoformat(d).timestamp())), s) for d, s in reversed(rows)]


def installed(folder):
    skills = {}
    for p in sorted(glob.glob(f"{folder}/*/SKILL.md")):
        text = open(p, errors="replace").read()
        front = text.split("---")[1] if text.startswith("---") else ""
        found = re.search(r"^description:\s*(?:>-?|\|-?)?\s*(.*?)(?=^\w[\w-]*:|\Z)", front, re.S | re.M)
        about = re.sub(r"\s+", " ", found.group(1)).strip() if found else ""
        phrases = {re.sub(r"[.,?!]+$", "", q.lower()) for q in re.findall(r"[\"“'](.+?)[\"”'](?=[\s,.;:)]|$)", about)}
        skills[os.path.basename(os.path.dirname(p))] = {
            "description": about, "lines": text.count("\n"), "phrases": sorted(q for q in phrases if 2 < len(q) < 60),
            "manual": "disable-model-invocation: true" in front, "history": history(os.path.dirname(p)),
        }
    return skills


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--days", type=float, default=30)
    ap.add_argument("--skills", default="~/.claude/skills")
    ap.add_argument("--skip-session", default="")
    ap.add_argument("--always-on", default="", help="skills that load in every chat, counted but not listed use by use")
    ap.add_argument("--only", default="", help="write the uses and misses of this one skill")
    a = ap.parse_args()

    skills = installed(os.path.expanduser(a.skills))
    always = set(filter(None, a.always_on.split(",")))
    since = time.time() - a.days * 86400
    since_iso = time.strftime("%Y-%m-%dT%H:%M", time.gmtime(since))
    files = [
        p for p in glob.glob(f"{ROOT}/**/*.jsonl", recursive=True)
        if os.path.getmtime(p) >= since and not (a.skip_session and a.skip_session in p)
    ]
    os.makedirs(f"{a.out}/skills", mode=0o700, exist_ok=True)
    os.chmod(a.out, 0o700)

    uses, missed, heard, by_agent = collections.defaultdict(list), [], set(), collections.Counter()
    typed_total = 0
    with ProcessPoolExecutor(4) as pool:
        for path, title, turns, child in pool.map(read, [(p, since_iso) for p in files], chunksize=8):
            session = os.path.basename(path)[:-6]
            loaded = set()
            for i, t in enumerate(turns):
                names = {n for n, _ in t["loads"]}
                if t["by"] == "agent":
                    for n in names:
                        by_agent[n] += 1
                    loaded |= names
                    continue
                key = (t["when"], t["typed"])
                if key in heard:  # a resumed chat repeats its history
                    loaded |= names
                    continue
                heard.add(key)
                typed_total += 1
                after = [n["typed"] for n in turns[i + 1:] if n["by"] == "user"][:AFTER]
                for n, how in t["loads"]:
                    uses[n].append({"when": t["when"], "session": session, "title": title, "how": how, "typed": t["typed"], "reply": t["reply"], "after": after})
                loaded |= names
                low = " " + re.sub(r"[^\w' ]+", " ", t["typed"].lower()) + " "
                for n, s in skills.items():
                    if n in loaded or n in always or (s["history"] and t["when"] < s["history"][0][0]):
                        continue  # already loaded, or not written yet
                    hit = next((q for q in s["phrases"] if f" {re.sub(r'[^a-z0-9 ]+', ' ', q).strip()} " in low), None)
                    if hit:
                        missed.append((n, hit, t["when"], session, title, t["typed"], after[0] if after else ""))

    if a.only:
        uses = collections.defaultdict(list, {a.only: uses.get(a.only, [])})
        missed = [m for m in missed if m[0] == a.only]
        skills = {n: s for n, s in skills.items() if n == a.only}

    # /compact and the app's other own commands look like skills. Keep the ones that are.
    for n in [n for n, u in uses.items() if n not in skills and all(x["how"] == "slash command" for x in u)]:
        del uses[n]

    rows = []
    for n in sorted(set(skills) | set(uses), key=lambda n: (-len(uses.get(n, [])), n)):
        u, s = uses.get(n, []), skills.get(n)
        rows.append({
            "skill": n, "installed": bool(s), "uses": len(u), "chats": len({x["session"] for x in u}), "by_agents": by_agent[n],
            "missed": sum(m[0] == n for m in missed), "last": max((x["when"][:10] for x in u), default=""),
            "changed": s["history"][-1][0][:10] if s and s["history"] else "",
            "lines": s["lines"] if s else 0, "description_chars": len(s["description"]) if s else 0,
            "manual": s["manual"] if s else False,
        })
        if u and n not in always:
            with open(f"{a.out}/skills/{n}.md", "w") as f:
                f.write(f"# {n}: {len(u)} uses\n")
                changes = skills[n]["history"] if n in skills else []
                if changes:
                    f.write("Changes to the skill, so you can tell which text a use ran on:\n" + "".join(f"- {d} {c}\n" for d, c in changes))
                for x in sorted(u, key=lambda x: x["when"]):
                    f.write(f"\n## {x['when']} · {x['title'] or 'untitled'}\nsession: {x['session']} · loaded by: {x['how']}\nUSER: {x['typed']}\n")
                    f.write(f"\n(The turn ended: {x['reply']})\n")
                    for m in x["after"]:
                        f.write(f"\nUSER NEXT: {m}\n")
    with open(f"{a.out}/summary.md", "w") as f:
        f.write(f"{a.days:g} days, {len(files)} transcripts, {typed_total} messages the user typed. Times are UTC.\n\n")
        f.write("skill | uses | chats | by agents | missed | last used | last changed | lines | description chars | notes\n--|--|--|--|--|--|--|--|--|--\n")
        for r in rows:
            note = "always on" if r["skill"] in always else "from a project or a plugin" if not r["installed"] else "by hand only" if r["manual"] else ""
            f.write(f"{r['skill']} | {r['uses']} | {r['chats']} | {r['by_agents']} | {r['missed']} | {r['last']} | {r['changed']} | {r['lines']} | {r['description_chars']} | {note}\n")
    with open(f"{a.out}/missed.md", "w") as f:
        f.write("A trigger phrase showed up and the skill never loaded in that chat. Some are ordinary words, so read each one.\n")
        for n, hit, when, session, title, typed, nxt in sorted(missed):
            f.write(f"\n## {n}: \"{hit}\" · {when} · {title or 'untitled'}\nsession: {session}\nUSER: {typed}\nUSER NEXT: {nxt[:300]}\n")
    with open(f"{a.out}/summary.json", "w") as f:
        json.dump({"days": a.days, "transcripts": len(files), "typed": typed_total, "skills": rows}, f, indent=1)
    print(f"{typed_total} typed messages, {sum(len(u) for u in uses.values())} uses of {len(uses)} skills, {len(missed)} possible misses. See {a.out}/summary.md")


if __name__ == "__main__":
    main()
