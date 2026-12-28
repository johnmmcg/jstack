# JStack

The Claude Code skills behind my own work, rewritten so they fit anyone's.

I'm [John](https://www.johnthedev.com), a software engineer. A lot of my work now runs through agents, and these are the habits that stuck: decide in batches, brief agents like teammates, look at the picture before building it, and fix the mistake that keeps coming back.

## Skills

They come in four kinds, and each kind starts a different way.

### Modes

Turn one on and it shapes the whole chat.

| Mode | What changes | On | Off |
|---|---|---|---|
| 💁‍♂️☕ [john-mode](skills/john-mode/SKILL.md) | My working rules: a loud warning before anything live, short replies, drafts that never send themselves, evidence before "done". | "john mode on" | "plain mode" |
| 🎼 [conductor](skills/conductor/SKILL.md) | The chat becomes your main thread. It briefs background agents, keeps a ledger, and gates and merges PRs. | "conductor mode" | Start a new chat |

**Make john-mode yours.** Say **"make it mine"**. It asks eight questions, shows you the result, and saves a mode with your name on it that you own. [How the setup works](skills/john-mode/SETUP.md).

### Routines

These earn their keep by repeating. [Put them on a schedule](#schedule-a-routine), or start one by hand.

| Routine | What you get | How often | What it leaves for you | By hand |
|---|---|---|---|---|
| 📝 [todo](skills/todo/SKILL.md) | One day as a checklist, from your calendar, PRs, tickets and messages. | Each morning, then a refresh or two | Ticking things off | "plan my day" |
| 🔀 [prs](skills/prs/SKILL.md) | One line on every open PR you own or owe a review on. | Each workday | Merging and reviewing | "how are my open PRs?" |
| 😴 [dream](skills/dream/SKILL.md) | The corrections you keep repeating across chats, with up to 10 proposed fixes. | Each week | A yes or no on each fix | "run a dream" |
| 🪞 [self-evaluation](skills/self-evaluation/SKILL.md) | A review doc where every claim has a number and a source. | Each quarter, or before a review | A few questions at the start, and the framing | "help me write my self eval" |

### Quick asks

One request, one answer. Say it when you need it.

| Skill | What it does | Try saying |
|---|---|---|
| 👨‍⚖️ [gavel](skills/gavel/SKILL.md) | Every open decision in one numbered list with a recommendation. Answer "1 yes, 2 B, 3 skip". | "what needs my call?" |
| 🍅 [catch-up](skills/catch-up/SKILL.md) | Where one thing stands, in 15 seconds: this chat, an old PR, a thread or a doc. | "catch me up" |
| 🤙 [bro](skills/bro/SKILL.md) | Says the last thing again in plain words. | "bro what" |
| ✋ [ask-first](skills/ask-first/SKILL.md) | Asks the questions that would change the work, then waits. | Add "ask first" to any request |
| 🗓️ [agenda](skills/agenda/SKILL.md) | What to bring to a meeting, and what came out of it. | "prep me for planning" |
| ✍️ [draft](skills/draft/SKILL.md) | Messages in your voice, ready to paste. Never sends without a yes. | "draft a reply" |
| 🩹 [address-review](skills/address-review/SKILL.md) | Fixes, pushes and replies to review threads. Brings back the ones that need you. | "address the feedback" |

### Makers

Give one something to work from and it hands back something to look at.

| Skill | Give it | You get | Try saying |
|---|---|---|---|
| 🎨 [design-agency](skills/design-agency/SKILL.md) | A screen or a feature to design | Three distinct directions. You pick one, then it refines that one for a few rounds. | "give me 3 options" |
| 👁️ [johns-eye](skills/johns-eye/SKILL.md) | A screen, a mockup or some copy | What's off about it, checked against my design taste written as rules. | "run a critic pass" |
| ✏️ [character-art](skills/character-art/SKILL.md) | A few photos of you | One hand-drawn character, then a whole matching set. | "make a character of me" |
| 📄 [doc-pages](skills/doc-pages/SKILL.md) | A plan or a system | A page that explains it to people who weren't in the room. | "make this a doc page" |
| 📌 [figjam-review](skills/figjam-review/SKILL.md) | A UI change, and a designer | Screenshots from local and staging on a FigJam board. It reads the designer's comments where they're pinned and makes the changes. | "put it on the board" |
| 🎬 [demo](skills/demo/SKILL.md) | A finished flow | A short captioned video of it. | "record a demo of this" |

Start with **gavel**. Several of the others end with it.

## Install

```bash
git clone https://github.com/johnmmcg/jstack.git
cd jstack
./install.sh              # all of them
./install.sh gavel prs    # or just a few
```

This links each skill into `~/.claude/skills`, so `git pull` updates them. A skill you already have with the same name is left alone. `./install.sh --remove` takes the links out.

Install `johns-eye` along with `design-agency`. It works without it, but the taste rules live there.

### Schedule a routine

Schedule them on your own computer. A cloud task starts from a fresh copy of a repo, so it can't see your chats, your notes or these skills.

1. In the Claude desktop app, open the Code tab, then **Scheduled**, then **New task**.
2. Under **Advanced settings**, turn on **Only on this computer** and pick the folder you work in.
3. Write the prompt and pick the time. The words in the By hand column are enough: "Plan my day", weekdays at 8.

It runs while the app is open and the computer is awake. For something shorter, like keeping today's list fresh, leave a chat open and say `/loop 2h refresh my checklist`. The [Claude Code docs](https://code.claude.com/docs/en/scheduled-tasks) cover both.

A scheduled run has nobody to answer it, so each routine does the reading, writes up what it found and waits.

### What some of them need

- `prs` and `address-review`: the [GitHub CLI](https://cli.github.com).
- `dream`: Python 3 and git.
- `demo`: [Playwright](https://playwright.dev), ffmpeg and Python 3.
- `figjam-review`: a scriptable browser like Playwright, and [Figma's remote MCP server](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/). Adding to a shared board takes a Full Figma seat. Without one, you drag the pictures in yourself.
- `character-art`: nothing to start. Its two optional scripts need a few packages, and drawing with them needs a paid Gemini key.
- `todo`, `agenda` and `self-evaluation`: whatever you have connected, like a calendar, a tracker or chat. `todo` makes a live page if your Claude can publish artifacts with a database, and a Markdown checklist if it can't.

## Extras

Not installed for you.

- **[Hooks](hooks/README.md).** `git-guard` blocks the git commands that erase commits, push straight to main or throw away uncommitted work. `long-thread-nudge` tells you when a chat has grown long enough to be worth restarting. The page has the settings to paste for each.

## Good to know

- **They ask first.** Nothing here sends a message, merges or closes a PR, or changes your notes without your yes. A few skills count something you did earlier as that yes, and each one says so:
  - Asking for `address-review` lets it push fixes and post replies in that PR's review threads. Say "drafts only" to see the replies first.
  - Asking `catch-up` about old work lets it rebase that work's own branch and push it.
  - Asking `figjam-review` to use a board lets it add screenshots and labels there. It drafts replies for you to post, and asks before it resolves a comment.
  - `conductor` merges a PR only when you say so in words, or when its project note already has your written OK for that kind of merge.
- **dream reads your transcripts.** It stays on your machine apart from the model reading them, the same as any Claude Code session. It redacts common key formats, but that is a safety net, not a guarantee.
- **Nothing turns itself on.** Installing john-mode only makes it available. It runs in every chat only if you add it to your `CLAUDE.md`, which the setup offers to do.
- **Make them yours.** `john-mode` is how I work, and "make it mine" turns it into how you work. `johns-eye` is my taste. Swap in your own rules there.

## Credits

The name follows [tstack](https://github.com/t3dotgg/tstack) and [pstack](https://github.com/cursor/plugins/tree/main/pstack), and some of what's here started in other people's packs:

- **catch-up**: the old-work half is adapted from `catch-up` in Theo Browne's tstack. The "this chat" half closely follows `ketchup` in Lauren Tan's pstack.
- **bro**: forked from `bro` in Lauren Tan's pstack.
- **git-guard**: grew out of `git-guardrails-claude-code` in [Matt Pocock's skills](https://github.com/mattpocock/skills).
- **dream**: the idea came from Lamis Mukta's talk [Learning while you sleep: Beyond memory to dreaming](https://www.youtube.com/watch?v=tTcxVv8HHNw). The skill is my own.

All three packs are MIT licensed. Their notices are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

I use these too, and they go well with JStack:

- [tstack](https://github.com/t3dotgg/tstack), or [my fork of it](https://github.com/johnmmcg/tstack).
- pstack, most of all [unslop](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop), which takes the AI tells out of writing.
- Matt Pocock's [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling), the long version of ask-first, and [handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff), for moving work to a new chat.

MIT licensed.
