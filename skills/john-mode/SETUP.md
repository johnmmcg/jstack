# Make it yours

Turn John's rules into the user's own mode: a separate skill, in their words, that they own. It takes one round of questions and about five minutes. Nothing is written until they've seen it and said yes.

If they already have a mode this setup made, change that one: ask what isn't working, then go to [step 3](#3-show-it) with just the edits.

## 1. Look first

Read these, so you don't ask what they already answered:

- `~/.claude/CLAUDE.md`, and the current repo's `CLAUDE.md`.
- The names and descriptions of their installed skills.

Tell them in one or two lines what you found. A rule they already have stays theirs: don't copy it into the mode, and never edit it to match John's.

## 2. Ask

Send all of these in one message, with your guess filled in where you found one. "Defaults" is a complete answer, and so is "1 Sam, 3 B, rest default".

1. **Name.** What should the mode be called? It becomes `<name>-mode`, and they turn it on by saying it.
2. **Replies.** How long?
   - A) Short: the answer, then five lines at most (John's, the default)
   - B) Medium: the answer, then the reasoning
   - C) Full: walk me through it
3. **Voice.** How should drafts in their name sound? The default is relaxed and plain, one emoji at most. Pasting two or three messages they've really sent beats describing it.
4. **Live.** What do they touch that reaches real people or production? The default list is commands, emails, payments, data changes, flags and deploys. They add theirs ("the store's price list", "the newsletter") or cut what doesn't apply.
5. **Leash.** What may happen without asking?
   - A) Edits only (the default)
   - B) Edits and commits on a branch
   - C) Edits, commits, and pushes to a branch that isn't main
6. **Done.** What proves something works? The default is tests, the linter, and a screenshot for anything visible.
7. **Never again.** Which agent habits or words drive them up the wall?
8. **Skills.** Which of their skills do they use most, and what do they say to start them?

Whatever they pick, two rules stay unless they name the rule and ask to drop it: a draft is never sent without their yes, and a live action gets its warning first.

If they don't write code, skip 5 and leave out the Building section.

## 3. Show it

Show the whole skill in chat before writing anything:

- Start from [SKILL.md](SKILL.md), keeping its section order. Rewrite each rule their answers change, cut the ones that don't apply, and add their own.
- Leave out the lines about this setup and about John. The result should read as if they wrote it.
- Use a description that says it's their default working mode, and gives the words that turn it on and off.
- Keep it under about 80 lines. A rule that changes nothing an agent would do is a rule to cut.
- No secrets, client names or private details. People share these files.

Under it, answer one small question from their own work twice, in John's mode and in theirs, so they can hear the difference. Then ask what to change, and repeat until they say yes.

## 4. Save it

1. Write it to `~/.claude/skills/<name>-mode/SKILL.md`. Never into the JStack folder, where `git pull` could collide with it. If that path exists, stop and ask.
2. Offer to keep it on in every chat, as a separate yes. Show the exact lines, then add them to the end of `~/.claude/CLAUDE.md` without touching anything else there:

   ```markdown
   ## <Name> mode (on by default)

   Read and follow `~/.claude/skills/<name>-mode/SKILL.md` at the start of every session, unless I say "plain mode".
   ```

   If the file already turns on john-mode, offer to replace that line, so two modes never run at once.
3. Read both files back to check them.

## 5. Hand over

Tell them, in a few lines:

- Where the file is, and that it's theirs to edit.
- To try it: open a new chat and say "<name> mode on", or just start working if it's always on.
- To change it: say "update my mode" and what's bugging them.
- To turn it off: "plain mode" for one chat. For good, delete the lines from `CLAUDE.md`.

If `dream` is installed, mention that it finds the corrections they keep repeating, which make the best new rules.
