---
name: catch-up
description: >-
  Catch the user up on one thing and say where it stands in 15 seconds: "catch up", "catch me up",
  "where are we", "where did this land". Covers this chat, an old thread, PR or branch, a chat
  thread, or a doc. Old work also gets a drop or continue call. For a meeting, use `agenda`.
---

# 🍅 Catch-up

Get the user back into flow on one thing with little effort from them, or clear it out when it's no longer needed. For many threads at once, run this once per item.

## Pick the path

- **This chat** ("catch me up" with nothing named, or "here"): section 3.
- **A chat thread, doc or ticket**: section 4.
- **An old thread, PR or branch**: sections 1 and 2.

The repo's `CLAUDE.md` wins over this skill: its worktree script, merge rules and approval areas apply.

**What "catch up" allows.** For work this thread or its children started: rebasing it and pushing its own branch with `--force-with-lease` (never the default branch), stopping processes they started, and archiving the thread. Closing a PR or issue, or commenting on one, needs the user's yes first. It never allows merging, closing a teammate's PR, or dropping work the user is holding.

## 1. Still needed?

Fetch `origin` and check against live GitHub and the current default branch:

- Did the PR already merge or close?
- Does the problem still exist on the default branch, or did a fix, a removal or newer architecture make it moot?
- Is a teammate's PR (merged or further along) covering it?
- Is it still worth the user's attention?

Then pick one:

- **DROP** only when the evidence is clear.
- **CONTINUE** when the work is still needed or the call is borderline.
- **ASK** when the user is holding it: a "hold", a mockup waiting on their pick, a decision they haven't made. Those never drop on your own. Ask, with your recommendation.

## 2A. DROP: ask, close, notify, clean up

Show the evidence, the reason you'd close with and any comment you'd leave, then stop. On the user's yes:

1. **Close** this thread's open PRs and obsolete issues, with the one-line reason. Closing in favor of a teammate's open PR leaves the shared issue open for theirs.
2. **Notify** the teammate on their PR when the user's closed in favor of it. Link the closed one, and ask them to tell the user if theirs won't merge.
3. **Clean up** what the work started, strictly by recorded handle: task id, PID after checking its command line, worktree path, temp database or branch name. Never by port, process name or pattern. Leave shared data and anything with the user's uncommitted edits, and say what you left. If your harness is watching the PR, stop the watch.
4. **Archive** the thread, if your harness can, once every close and comment succeeded. Then give a one-line receipt. On any failure, report the blocker and leave the thread open.

## 2B. CONTINUE: bring it up to date, then explain it

1. **Bring it up to date.**
   - Read what changed on the default branch since this one split off. Look for changed APIs, moved paths and broken assumptions. A clean rebase doesn't prove the code still fits.
   - If the goal holds but the code no longer fits, stop before pushing and name the smallest rewrite that would work.
   - Otherwise write down the SHA that `origin` has for the branch, then rebase onto the fresh default branch. Use a disposable worktree when the active one has uncommitted edits.
   - Compare before and after with `git range-diff`, and run the repo's checks for the touched area.
   - Push it, naming the branch and the SHA you wrote down: `git push --force-with-lease=<branch>:<sha> origin <branch>`. If someone pushed in between, this fails, and that's the point: stop and look.
   - A branch with no PR yet: rebase it if it's clean, and don't push. Leave uncommitted edits alone.
2. **Explain it** so the user can scan it in 15 seconds, with no commit log or diff walkthrough:
   1. What this is: one sentence on the problem and why it still matters.
   2. Where it's at: the PR title as a link, what's built, rebase status, checks and review state.
   3. What's left: one to three real blockers.
   4. Next step: one action, or one decision with a recommendation.

Leave the thread open.

## 3. This chat

Read-only: change nothing while catching the user up. Cover what happened since their last message before this one, including subagents, other sessions, PRs and CI. Check the live state of anything still moving.

1. One opening sentence: what waits on them, or that nothing does.
2. Screenshots, demo videos and phone links for visible changes, inline, when the work produced them.
3. One bullet per thing they asked for, in plain words: what came of it, and whether it's done, running, failed or not checked.
4. What you can still do yourself, in one line.

Leave out hashes, paths, test counts and labels you made up, unless they need one to act. Stay under 100 words, not counting the decisions.

## 4. A thread, doc or ticket

Read all of it, with its replies, comments and linked tickets. Read-only.

1. What it's about, in one sentence.
2. Where it landed: what was decided and by whom.
3. What's still open, and who it's waiting on.
4. What the user owes: a reply, a decision, or nothing. When it's a reply, offer to write it (the `draft` skill, if installed).

Say so when the thread contradicts the code, the ticket or a later message.

## Output

Open with a 🍅 line that names the verdict or where things landed. Close with a `gavel` docket when anything needs the user's call, or a short numbered list with recommendations if `gavel` isn't installed.

## Credit

Sections 1 and 2 are adapted from [catch-up](https://github.com/t3dotgg/tstack/tree/main/skills/catch-up) in Theo Browne's tstack (MIT). Section 3 closely follows [ketchup](https://github.com/cursor/plugins/tree/main/pstack/skills/ketchup) in Lauren Tan's pstack (MIT). If you have tstack installed, use its `modernize` for the rebase and its `leaving-pr-comments` for the comments.
