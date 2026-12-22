# JStack

The Claude Code skills I use every day, cleaned up so they work for anyone.

I'm [John](https://www.johnthedev.com), a software engineer. A lot of my work now runs through agents, and these are the habits that stuck: decide in batches, brief agents like teammates, look at the picture before building it, and fix the mistake that keeps coming back.

## Skills

| Skill | What it does | Try saying |
|---|---|---|
| 👨‍⚖️ [gavel](skills/gavel/SKILL.md) | Every open decision in one numbered list with a recommendation. Answer "1 yes, 2 B, 3 skip". | "what needs my call?" |
| 🎼 [conductor](skills/conductor/SKILL.md) | One main thread that briefs background agents, keeps a ledger, and gates and merges PRs. | "conductor mode" |
| 😴 [dream](skills/dream/SKILL.md) | Reads your recent chats, finds the corrections you keep repeating, and proposes fixes. | "run a dream" |
| 🔀 [prs](skills/prs/SKILL.md) | One line on every open PR you own or owe a review on. | "how are my open PRs?" |
| 🩹 [address-review](skills/address-review/SKILL.md) | Fixes, pushes and replies to review threads. Brings back the ones that need you. | "address the feedback" |
| ✍️ [draft](skills/draft/SKILL.md) | Messages in your voice, ready to paste. Never sends without a yes. | "draft a reply" |
| 🎨 [design-agency](skills/design-agency/SKILL.md) | Three distinct directions, you pick one, then a few rounds of refining it. | "give me 3 options" |
| ✏️ [character-art](skills/character-art/SKILL.md) | Photos of you into one hand-drawn character, then a whole matching set. | "make a character of me" |
| 📄 [doc-pages](skills/doc-pages/SKILL.md) | Pages that explain a plan or a system to people who weren't in the room. | "make this a doc page" |

Start with **gavel**. It's the smallest one, and several of the others end with it.

## Install

```bash
git clone https://github.com/johnmmcg/jstack.git
cd jstack
./install.sh              # all of them
./install.sh gavel prs    # or just a few
```

This links each skill into `~/.claude/skills`, so `git pull` updates them. A skill you already have with the same name is left alone. `./install.sh --remove` takes the links out.

`prs` and `address-review` need the [GitHub CLI](https://cli.github.com). `dream` needs Python 3 and git. `character-art` has two optional scripts, and drawing with them needs a paid Gemini key.

## Good to know

- **They ask first.** Nothing here sends a message, merges to a protected area or changes your notes without your yes.
- **dream reads your transcripts.** It stays on your machine apart from the model reading them, the same as any Claude Code session. It redacts common key formats, but that is a safety net, not a guarantee.
- **Make them yours.** `design-agency/taste.md` is my taste. Swap in your own.

MIT licensed.
