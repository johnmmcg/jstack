<h1><a href="https://www.johnthedev.com"><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/hero-phone-dark.webp"><source media="(max-width: 600px)" srcset="assets/hero-phone.webp"><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.webp"><img src="assets/hero.webp" width="838" alt="JStack, by John the dev. Skills for working with agents. John conducts, eyes closed and smiling, beside sheet music with the Claude, Gemini, and OpenAI logos among its notes."></picture></a></h1>

**Say "what needs my call?" and your agent lists every decision waiting on you, each with a recommendation.** That's one of the skills in JStack. A skill is a file of instructions your agent loads when the job calls for it, and you start most of these with a plain phrase.

I'm John, a software engineer. Most of my work runs through agents now, and these are the habits that stuck, rewritten so they fit anyone's work. You can see what I make at **[johnthedev.com](https://www.johnthedev.com)**.

## Install

```bash
git clone https://github.com/johnmmcg/jstack.git
cd jstack && ./install.sh
```

Or paste this to your agent: "Clone https://github.com/johnmmcg/jstack and run its install.sh."

The installer only makes links in `~/.claude/skills`. `git pull` updates the skills, and running it again adds new ones. For just a few, run `./install.sh gavel prs`. A skill you already have with the same name is left alone, and `./install.sh --remove` takes the links out.

**Not on Claude Code?** I've only used these there. They're in the open [Agent Skills](https://agentskills.io) format, so most should work in other agents that read it. For Codex, run `SKILLS_DIR=~/.agents/skills ./install.sh`. `dream`, `tune-up`, and the hooks read Claude Code's own files, so they only work there.

## One skill at work

Start with 👨‍⚖️ **gavel**, in any chat that has decisions waiting. Several of the other skills end with it.

> **You:** what needs my call?
>
> 👨‍⚖️ Gavel:
>
> 1\. Approve "Add CSV export to reports"?
> - A) Approve: it ships in the next deploy.
> - B) Hold until the docs page is written.
> - Rec: A, checks are green and it has two approvals.
>
> 2\. Which date range should the export start on?
> - A) Last 30 days: matches the dashboard, bigger files.
> - B) Last 7 days: faster, and most people will widen it.
> - Rec: A, it matches what the dashboard shows.
>
> 1 more call held back.
>
> **You:** 1 yes, 2 B

The details are made up, the format is real. It acts on your answers, then shows what's still open.

## The skills

There are four kinds, and each kind starts a different way.

### <img src="assets/agent-baton.webp" width="30" height="30" align="absmiddle" alt=""> Modes

Turn one on and it shapes the whole chat.

- 💁‍♂️☕ **[john-mode](skills/john-mode/SKILL.md).** My working rules: a loud warning before anything live, short replies, drafts that never send themselves, and evidence before "done". Say "john mode on", or "plain mode" to turn it off.
- 🎼 **[conductor](skills/conductor/SKILL.md).** Makes the chat your main thread. It briefs background agents, keeps a ledger, and gates and merges PRs. Say "conductor mode". It lasts for that chat.

To make john-mode yours, say "make it mine". It asks eight questions, shows you the result, and saves a mode with your name on it that you own. [How the setup works](skills/john-mode/SETUP.md).

### <img src="assets/agent-drum.webp" width="30" height="30" align="absmiddle" alt=""> Routines

These repeat. Start one by hand, or [put it on a schedule](docs/setup.md#schedule-a-routine).

- 📝 **[todo](skills/todo/SKILL.md).** One day as a checklist, from your calendar, PRs, tickets, and messages. Best each morning. Say "plan my day".
- 🔀 **[prs](skills/prs/SKILL.md).** One line on every open PR you own or owe a review on. Best each workday. Say "how are the open PRs looking?"
- 😴 **[dream](skills/dream/SKILL.md).** The corrections you keep repeating across chats, with up to 10 proposed fixes. Best each week. Say "run a dream".
- 🎻 **[tune-up](skills/tune-up/SKILL.md).** Checks how each skill did in your real chats, and proposes up to 10 fixes. Best each month. Say "tune up my skills".
- 🪞 **[self-evaluation](skills/self-evaluation/SKILL.md).** A review doc where every claim has a number and a source. Best each quarter, or before a review. Say "help me write my self eval".

### <img src="assets/agent-trumpet.webp" width="30" height="30" align="absmiddle" alt=""> Quick asks

One request, one answer. Say it when you need it.

- 👨‍⚖️ **[gavel](skills/gavel/SKILL.md).** Every open decision in one numbered list, each with a recommendation. Say "what needs my call?"
- 🍅 **[catch-up](skills/catch-up/SKILL.md).** Where one thing stands, in 15 seconds: this chat, an old PR, a thread, or a doc. Say "catch me up".
- 🤙 **[bro](skills/bro/SKILL.md).** Says the last thing again in plain words. Say "bro what".
- ✋ **[ask-first](skills/ask-first/SKILL.md).** Asks the questions that would change the work, then waits. Add "ask first" to any request.
- 🗓️ **[agenda](skills/agenda/SKILL.md).** What to bring to a meeting, and what came out of it. Say "prep me for planning".
- ✍️ **[draft](skills/draft/SKILL.md).** Messages in your voice, ready to paste. It never sends without a yes. Say "draft a reply".
- 🩹 **[address-review](skills/address-review/SKILL.md).** Fixes, pushes, and replies to review threads, and brings back the ones that need you. Say "address the feedback".

### <img src="assets/agent-violin.webp" width="30" height="30" align="absmiddle" alt=""> Makers

Give one something to work from and it hands back something to look at.

- 🎨 **[design-agency](skills/design-agency/SKILL.md).** Three distinct directions for a screen or a feature, then a few rounds on the one you pick. Say "give me 3 options".
- 👁️ **[johns-eye](skills/johns-eye/SKILL.md).** What's off about a screen, a mockup, or some copy, checked against my design taste. Say "run a critic pass".
- ✏️ **[character-art](skills/character-art/SKILL.md).** One hand-drawn character from a few photos of you, then a whole matching set. Say "make a character of me".
- 📄 **[doc-pages](skills/doc-pages/SKILL.md).** A page that explains a plan or a system to people who weren't in the room. Say "make this a doc page".
- 📌 **[figjam-review](skills/figjam-review/SKILL.md).** Screenshots of a UI change on a FigJam board for a designer. It reads their pinned comments and makes the changes. Say "put it on the board".
- 🎬 **[demo](skills/demo/SKILL.md).** A short captioned video of a finished flow. Say "record a demo of this".

## Good to know

- **They ask first.** Nothing here sends a message, merges or closes a PR, or changes your notes or your skills without your yes. A few skills count something you did earlier as that yes, and each one says so:
  - Asking for `address-review` lets it push fixes and post replies in that PR's review threads. Say "drafts only" to see the replies first.
  - Asking `catch-up` about old work lets it rebase that work's own branch and force-push it, never your main branch.
  - Asking `figjam-review` to use a board lets it add screenshots and labels there. It drafts replies for you to post, and asks before it resolves a comment.
  - `conductor` merges a PR only when you say so in words, or when its project note already has your written OK for that kind of merge.
- **dream and tune-up read your transcripts.** They stay on your machine apart from the model reading them, the same as any Claude Code session. Both redact common key formats, but that is a safety net, not a guarantee.
- **john-mode stays off until you ask.** To have it on in every chat, add it to your `CLAUDE.md`. "make it mine" offers to do that for your own version.
- **johns-eye is my taste.** Swap in your own rules.

## More

- [What some skills need](docs/setup.md#what-some-skills-need), like the GitHub CLI or Python.
- [Two optional hooks](docs/setup.md#extras-two-hooks) that guard git and flag a chat that has grown long.

<details>
<summary><b>Credits and license</b></summary>
<br>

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

The Claude, OpenAI, and Gemini logos belong to their companies, and JStack isn't affiliated with any of them.

JStack is [MIT licensed](LICENSE).

</details>

## Share it, and tell me what broke

If JStack helps, pass it on to someone who works with agents.

If a skill gets in your way, or you'd change how one works, [open an issue](https://github.com/johnmmcg/jstack/issues/new) and tell me what happened.

And if you enjoy it, leave a star. Thank you.

<p><picture><source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/end-phone-dark.webp"><source media="(max-width: 600px)" srcset="assets/end-phone.webp"><source media="(prefers-color-scheme: dark)" srcset="assets/end-dark.webp"><img src="assets/end.webp" width="838" alt="The end of the music, with the marks of Claude, Gemini, and OpenAI among its notes. Past the final bar line, one small smiling bot for each company plays: Claude a violin, OpenAI a trumpet, and Gemini a drum."></picture></p>
