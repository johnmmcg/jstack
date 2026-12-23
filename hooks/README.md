# Hooks

Two small scripts Claude Code can run for you. Both are off. `install.sh` doesn't touch them, and nothing here edits your settings.

A hook runs on your machine by itself, so read the script first. Then copy it, so a later `git pull` can't change what runs:

```bash
mkdir -p ~/.claude/hooks
cp hooks/git-guard.sh hooks/long-thread-nudge.py ~/.claude/hooks/
chmod +x ~/.claude/hooks/git-guard.sh ~/.claude/hooks/long-thread-nudge.py
```

Then add the snippet for the one you want to `~/.claude/settings.json`. If you already have a `hooks` section, add the entry to it instead of replacing it. New sessions pick it up.

## git-guard

Stops Claude from running the git commands that lose work: force pushes, any push to `main` or `master`, `reset --hard`, `clean -f`, `branch -D`, `checkout .` and `restore .`. Pushing a branch works as usual. `--force-with-lease` works when it names one remote and one branch, like `git push --force-with-lease origin my-branch`.

Needs `jq`. Change the `PROTECTED` line in the script if your main branch has another name.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "~/.claude/hooks/git-guard.sh" }]
      }
    ]
  }
}
```

It reads the text of the command, so it has two limits. It blocks a commit message that quotes a blocked command. And it can't see inside a script or an alias, so keep branch protection on for anything that matters.

Try it:

```bash
echo '{"tool_input":{"command":"git push origin main"}}' | ~/.claude/hooks/git-guard.sh; echo "exit $?"
```

That should print a BLOCKED line and `exit 2`.

It grew out of [git-guardrails-claude-code](https://github.com/mattpocock/skills/tree/main/skills/misc/git-guardrails-claude-code) by Matt Pocock (MIT), which blocks every push.

## long-thread-nudge

Shows you one line when a thread passes 200k tokens, and again at each further 100k. Every turn reads the whole thread again, so a new thread is cheaper when you switch tasks. It never blocks a prompt, and Claude doesn't see the note.

Needs Python 3.

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [{ "type": "command", "command": "~/.claude/hooks/long-thread-nudge.py" }]
      }
    ]
  }
}
```

If your model's limit is 200k, the thread gets summarized before the first note. Start it sooner by putting the number in the command: `LONG_THREAD_FIRST=120000 ~/.claude/hooks/long-thread-nudge.py`.

## Turning one off

Take its entry out of `settings.json`.
