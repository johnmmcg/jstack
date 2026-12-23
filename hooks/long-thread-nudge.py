#!/usr/bin/env python3
"""Claude Code UserPromptSubmit hook: say so when a thread gets long.

Every turn reads the whole thread again, so a long one makes even a one-line question slow and
expensive. Past 200k tokens this shows you one short note, then another at each further 100k. It
never blocks a prompt, and Claude doesn't see the note. README.md in this folder turns it on.

Set LONG_THREAD_FIRST and LONG_THREAD_STEP (in tokens) to change when it speaks.
"""
import json
import os
import re
import sys
import tempfile

try:
    first = int(os.environ.get("LONG_THREAD_FIRST", 200_000))
    step = max(1, int(os.environ.get("LONG_THREAD_STEP", 100_000)))
    data = json.load(sys.stdin)
    session = re.sub(r"[^\w-]", "", str(data.get("session_id", ""))) or "unknown"
    with open(data["transcript_path"], "rb") as f:
        # The latest usage is near the end. Don't read a huge transcript to find it.
        f.seek(0, 2)
        f.seek(max(0, f.tell() - 2_000_000))
        lines = f.read().decode("utf-8", "ignore").splitlines()
except Exception:
    sys.exit(0)  # a nudge is never worth breaking a prompt over

tokens = 0
for line in reversed(lines):
    try:
        entry = json.loads(line)
    except ValueError:
        continue
    if not isinstance(entry, dict) or entry.get("type") != "assistant" or entry.get("isSidechain"):
        continue
    usage = (entry.get("message") or {}).get("usage")
    if usage:
        tokens = sum(usage.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        break

if tokens < first:
    sys.exit(0)

band = (tokens - first) // step
state = os.path.join(tempfile.gettempdir(), f"claude-long-thread-{session}")
try:
    with open(state) as f:
        last = int(f.read())
except (OSError, ValueError):
    last = -1
if band <= last:
    sys.exit(0)
try:
    with open(state, "w") as f:
        f.write(str(band))
except OSError:
    pass

print(json.dumps({"systemMessage": f"This thread is at {tokens // 1000}k tokens. If you're switching tasks, a new thread is cheaper."}))
