# Setting up JStack

The longer notes behind [the README](../README.md).

## Schedule a routine

Schedule routines on your own computer. A cloud task starts from a fresh copy of a repo, so it can't see your chats, your notes, or these skills.

1. In the Claude desktop app, open the Code tab, then **Scheduled**, then **New task**.
2. Under **Advanced settings**, turn on **Only on this computer** and pick the folder you work in.
3. Write the prompt and pick the time. The phrase after "Say" in the README is enough: "Plan my day", weekdays at 8.

It runs while the app is open and the computer is awake. For something shorter, like keeping today's list fresh, leave a chat open and say `/loop 2h refresh my checklist`. The [Claude Code docs](https://code.claude.com/docs/en/scheduled-tasks) cover both.

A scheduled run has nobody to answer it, so each routine does what it can without you, then waits.

- 📝 **[todo](../skills/todo/SKILL.md).** Each morning, then a refresh or two. Left for you: ticking things off.
- 🔀 **[prs](../skills/prs/SKILL.md).** Each workday. Left for you: merging and reviewing.
- 😴 **[dream](../skills/dream/SKILL.md).** Each week. Left for you: a yes or no on each fix.
- 🎻 **[tune-up](../skills/tune-up/SKILL.md).** Each month. Left for you: a yes or no on each fix.
- 🪞 **[self-evaluation](../skills/self-evaluation/SKILL.md).** Each quarter, or before a review. Left for you: a few questions at the start, and the framing.

## What some skills need

- `prs`, `address-review`, `catch-up`, and `conductor`: the [GitHub CLI](https://cli.github.com).
- `dream` and `tune-up`: Python 3 and git.
- `figjam-review`: a scriptable browser like Playwright, and [Figma's remote MCP server](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/). Adding to a shared board takes a Full Figma seat. Without one, you drag the pictures in yourself.
- `demo`: [Playwright](https://playwright.dev), ffmpeg, and Python 3.
- `character-art`: nothing to start. Its two optional scripts need Node and Python packages, and drawing with them needs a Gemini API key, usually a paid one.
- `todo`, `agenda`, and `self-evaluation`: whatever you have connected, like a calendar, a tracker, or chat. `todo` makes a live page if your Claude can publish artifacts with a database, and a Markdown checklist if it can't.
- `design-agency`: install `johns-eye` along with it. It works without it, but the taste rules live there.

## Extras: two hooks

Not installed for you. `git-guard` blocks the git commands that erase commits, push straight to main, or throw away uncommitted work. It needs `jq`. `long-thread-nudge` tells you when a chat has grown long enough to be worth restarting. [The hooks page](../hooks/README.md) has the settings to paste for each.
