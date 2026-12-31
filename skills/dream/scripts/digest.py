#!/usr/bin/env python3
"""Turn recent Claude Code transcripts into small bundles a dream reader can finish.

Read-only on transcripts. Writes to --out (created private, 0700):
  bundle-NN.md   what the user typed, with the end of the reply it answered, by session
  errors.md      tool failures seen in 3 or more transcripts, subagents included
  stores.md      every memory file: size, last modified, days since
  summary.json   counts and rough token sizes

Usage: digest.py --out DIR [--days 7] [--project TEXT] [--skip-session ID] [--bundle-tokens 40000]
"""
import argparse
import collections
import glob
import json
import os
import re
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.expanduser("~/.claude/projects")
MAX_MSG = 1500  # a longer message is usually a paste; the head carries the ask
MAX_REPLY = 1000  # the end of the reply the user was answering
MIN_TRANSCRIPTS = 3

# Text the app adds around, or sends instead of, what the user typed.
WRAPPED = re.compile(r"<(system-reminder|task-notification|local-command-\w+|command-args|pasted_content|t3_context|bash-\w+)\b[^>]*>.*?</\1[^>]*>", re.S)
NOT_TYPED = re.compile(r"^\s*(\[T3 Code: |Delegated task (node:|\")|This session is being continued|<artifact-|<command-|\[Request interrupted|Base directory for this skill)")
SECRET = re.compile(
    r"(sk|pk|rk|whsec|re|ghp|gho|github_pat|xox[abprs]|AKIA|eyJ)[-_A-Za-z0-9]{16,}[-_.A-Za-z0-9]*"
    r"|(?i:(password|passwd|secret|token|api[_ -]?key)\s*[:=]\s*)\S{6,}"
)


def clean(text):
    text = WRAPPED.sub("", text)
    text = re.sub(r"</?command-(name|message)>", " ", text)
    text = SECRET.sub("[redacted]", text)
    return re.sub(r"\n{2,}", "\n", text).strip()


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")


def shape(error):
    """One key per kind of failure: paths, ids and numbers don't matter."""
    error = re.sub(r"\s+", " ", error.strip())
    error = re.sub(r"/[^\s'\"]+", "<path>", error)
    error = re.sub(r"\b[0-9a-f]{7,}\b", "<id>", error)
    error = re.sub(r"^(Exit code \d+ )", "", error)
    return SECRET.sub("[redacted]", re.sub(r"\d+", "N", error))[:140]


def read(path):
    said, errors, title, reply, seen = [], collections.Counter(), "", "", set()
    subagent = "/subagents/" in path
    with open(path, errors="replace") as f:
        for line in f:
            is_error = '"is_error":true' in line or "command not found" in line
            if subagent and not is_error:
                continue
            if not is_error and '"type":"user"' not in line and '"type":"assistant"' not in line and '"custom-title"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            kind = d.get("type")
            if kind == "custom-title":
                title = d.get("customTitle") or title
                continue
            if kind not in ("user", "assistant"):
                continue
            content = (d.get("message") or {}).get("content")
            if kind == "assistant":
                reply = text_of(content).strip() or reply
                continue
            if isinstance(content, list):
                for b in content:
                    if not isinstance(b, dict) or b.get("type") != "tool_result":
                        continue
                    t = b.get("content")
                    t = text_of(t) if not isinstance(t, str) else t
                    missing = re.search(r"^\(eval\):\d+: command not found: \S+", t, re.M)
                    if missing:
                        errors[shape(missing.group(0))] += 1
                    elif b.get("is_error"):
                        errors[shape(t)] += 1
            if subagent or d.get("isMeta") or d.get("isSidechain") or d.get("isCompactSummary"):
                continue
            if (d.get("origin") or {}).get("kind", "human") != "human":
                continue
            raw = text_of(content)
            msg = clean(raw)
            if not msg or NOT_TYPED.match(raw) or NOT_TYPED.match(msg):
                continue
            when = (d.get("timestamp") or "")[:16]
            if (when, msg) in seen:  # a resumed session repeats its history
                continue
            seen.add((when, msg))
            said.append((when, msg[:MAX_MSG] + (" [cut]" if len(msg) > MAX_MSG else ""), clean(reply)[-MAX_REPLY:]))
    return path, title, said, errors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--days", type=float, default=7)
    ap.add_argument("--project", default="", help="only project folders containing this text")
    ap.add_argument("--skip-session", default="", help="this session's id")
    ap.add_argument("--bundle-tokens", type=int, default=40000)
    a = ap.parse_args()

    since = time.time() - a.days * 86400
    since_iso = time.strftime("%Y-%m-%dT%H:%M", time.gmtime(since))
    files = [
        p for p in glob.glob(f"{ROOT}/**/*.jsonl", recursive=True)
        if os.path.getmtime(p) >= since and a.project in p and not (a.skip_session and a.skip_session in p)
    ]
    os.makedirs(a.out, mode=0o700, exist_ok=True)

    sessions, errors, where, heard = [], collections.Counter(), collections.defaultdict(set), set()
    with ProcessPoolExecutor(4) as pool:
        for path, title, said, errs in pool.map(read, files, chunksize=8):
            for k, n in errs.items():
                errors[k] += n
                where[k].add(path)
            # A thread resumed under a new id copies its history: keep each message once.
            said = [s for s in said if s[0] >= since_iso and (s[0], s[1]) not in heard]
            heard.update((s[0], s[1]) for s in said)
            if said:
                sessions.append((said[0][0], path, title, said))
    sessions.sort()

    blocks = []
    for _, path, title, said in sessions:
        lines = [f"## {title or 'untitled'}", f"session: {os.path.basename(path)[:-6]}", f"project: {os.path.basename(os.path.dirname(path))}", ""]
        for when, msg, reply in said:
            if reply:
                lines.append(f"  (Claude had said: ...{reply})")
            lines += [f"[{when}] USER: {msg}", ""]
        blocks.append("\n".join(lines))

    bundles, size = [[]], 0
    for b in blocks:
        if bundles[-1] and size + len(b) > a.bundle_tokens * 4:
            bundles.append([])
            size = 0
        bundles[-1].append(b)
        size += len(b)
    for i, b in enumerate(bundles, 1):
        with open(f"{a.out}/bundle-{i:02d}.md", "w") as f:
            f.write("\n".join(b))

    common = sorted((k for k in errors if len(where[k]) >= MIN_TRANSCRIPTS), key=lambda k: -len(where[k]))[:40]
    with open(f"{a.out}/errors.md", "w") as f:
        f.write("transcripts | times | failure | one transcript to open\n")
        for k in common:
            f.write(f"{len(where[k])} | {errors[k]} | {k} | {sorted(where[k])[0]}\n")

    stores = 0
    with open(f"{a.out}/stores.md", "w") as f:
        for store in sorted(glob.glob(f"{ROOT}/*/memory")):
            notes = sorted(glob.glob(f"{store}/*.md"), key=os.path.getmtime)
            if not notes:
                continue
            f.write(f"\n## {store}\n")
            for p in notes:
                stores += 1
                age = (time.time() - os.path.getmtime(p)) / 86400
                f.write(f"{age:4.0f}d  {os.path.getsize(p):6d}B  {os.path.basename(p)}\n")

    summary = {
        "days": a.days, "transcripts": len(files), "sessions_with_user": len(sessions),
        "messages": sum(len(s[3]) for s in sessions), "bundles": len(bundles) if blocks else 0,
        "bundle_tokens": sum(map(len, blocks)) // 4, "repeated_failures": len(common), "memory_files": stores,
    }
    with open(f"{a.out}/summary.json", "w") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
