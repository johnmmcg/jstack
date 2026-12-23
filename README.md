# JStack

The Claude Code skills behind my own work, rewritten so they fit anyone's.

I'm [John](https://www.johnthedev.com), a software engineer. A lot of my work now runs through agents, and these are the habits that stuck: decide in batches, brief agents like teammates, look at the picture before building it, and fix the mistake that keeps coming back.

## Skills

| Skill | What it does | Try saying |
|---|---|---|
| 👨‍⚖️ [gavel](skills/gavel/SKILL.md) | Every open decision in one numbered list with a recommendation. Answer "1 yes, 2 B, 3 skip". | "what needs my call?" |
| 🎼 [conductor](skills/conductor/SKILL.md) | One main thread that briefs background agents, keeps a ledger, and gates and merges PRs. | "conductor mode" |
| 🍅 [catch-up](skills/catch-up/SKILL.md) | Where one thing stands, in 15 seconds: this chat, an old PR, a thread or a doc. | "catch me up" |
| 🤙 [bro](skills/bro/SKILL.md) | Says the last thing again in plain words. | "bro what" |
| ✋ [ask-first](skills/ask-first/SKILL.md) | Asks the questions that would change the work, then waits. | "ask first" |
| 📝 [todo](skills/todo/SKILL.md) | One day as a checklist, from your calendar, PRs, tickets and messages. Refreshes as the day goes. | "plan my day" |
| 🗓️ [agenda](skills/agenda/SKILL.md) | What to bring to a meeting, and what came out of it. | "prep me for planning" |
| 🔀 [prs](skills/prs/SKILL.md) | One line on every open PR you own or owe a review on. | "how are my open PRs?" |
| 🩹 [address-review](skills/address-review/SKILL.md) | Fixes, pushes and replies to review threads. Brings back the ones that need you. | "address the feedback" |
| ✍️ [draft](skills/draft/SKILL.md) | Messages in your voice, ready to paste. Never sends without a yes. | "draft a reply" |
| 🎨 [design-agency](skills/design-agency/SKILL.md) | Three distinct directions, you pick one, then a few rounds of refining it. Reads johns-eye. | "give me 3 options" |
| 👁️ [johns-eye](skills/johns-eye/SKILL.md) | My design taste as rules, and a critic pass that checks a screen against them. | "run a critic pass" |
| ✏️ [character-art](skills/character-art/SKILL.md) | Photos of you into one hand-drawn character, then a whole matching set. | "make a character of me" |
| 📄 [doc-pages](skills/doc-pages/SKILL.md) | Pages that explain a plan or a system to people who weren't in the room. | "make this a doc page" |
| 🎬 [demo](skills/demo/SKILL.md) | Records a finished flow as a short captioned video. | "record a demo of this" |
| 😴 [dream](skills/dream/SKILL.md) | Reads your recent chats, finds the corrections you keep repeating, and proposes fixes. | "run a dream" |
| 🪞 [self-evaluation](skills/self-evaluation/SKILL.md) | A review doc where every claim has a number and a source. | "help me write my self eval" |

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

What some of them need:

- `prs` and `address-review`: the [GitHub CLI](https://cli.github.com).
- `dream`: Python 3 and git.
- `demo`: [Playwright](https://playwright.dev), ffmpeg and Python 3.
- `character-art`: nothing to start. Its two optional scripts need a few packages, and drawing with them needs a paid Gemini key.
- `todo`, `agenda` and `self-evaluation`: whatever you have connected, like a calendar, a tracker or chat. `todo` makes a live page if your Claude can publish artifacts with a database, and a Markdown checklist if it can't.

## Extras

Neither of these is installed for you.

- **[Hooks](hooks/README.md).** `git-guard` blocks the git commands that erase commits, push straight to main or throw away uncommitted work. `long-thread-nudge` tells you when a chat has grown long enough to be worth restarting. The page has the settings to paste for each.
- **[House rules](house-rules.md).** A starter for your `CLAUDE.md`: loud warnings before anything live, short replies, drafts that never send themselves, and what "done" means.

## Good to know

- **They ask first.** Nothing here sends a message, merges or closes a PR, or changes your notes without your yes. A few skills count something you did earlier as that yes, and each one says so:
  - Asking for `address-review` lets it push fixes and post replies in that PR's review threads. Say "drafts only" to see the replies first.
  - Asking `catch-up` about old work lets it rebase that work's own branch and push it.
  - `conductor` merges a PR only when you say so in words, or when its project note already has your written OK for that kind of merge.
- **dream reads your transcripts.** It stays on your machine apart from the model reading them, the same as any Claude Code session. It redacts common key formats, but that is a safety net, not a guarantee.
- **Make them yours.** `johns-eye` is my taste. Swap in your own.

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
