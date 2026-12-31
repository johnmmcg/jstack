---
name: draft
description: >-
  Write anything the user will send or post under their own name: a chat message or reply,
  standup, email, PR or ticket comment, announcement. Use for "draft", "draft a reply", "what
  should I say", "how do I respond" or "reword this".
---

# ✍️ Draft

Hand over text the user can paste without editing. They send it, you don't.

## 1. Load the voice

Read `voice.md` next to this file if it exists. If it doesn't, ask once for 5 to 10 messages they wrote themselves, note how they open, how long they run, which words they use and never use, and offer to save that as `voice.md`.

## 2. Know the thread

Read the whole thread, PR or email being answered, not only the last message. Look up any fact the draft leans on. When the code, data or docs can settle a question, settle it and state the answer. Leave out any question the user already answered, in this chat, on a call or in the thread.

Done when every claim has a source, and you know who reads it and what the user wants from them.

## 3. Write

- Open with the point: the answer, the news, or the ask.
- Match the thread. Count the words in the user's last message there, or in the one being answered if they haven't written yet, and stay under one and a half times that, even when they ask for "everything" or "the exact details". Say each topic in a sentence and leave the specifics for a call. Below the draft, name in one line what you left out. Keep the thread's greeting and warmth, and use emojis only where it already has them. A chat message is 6 lines at most. Agreeing with someone is one line.
- Ask people as a request: "@Sam could you help design this?".
- A review comment states the issue in one sentence, then asks for the change.
- Match the user's voice, not a polished version of it.

## 4. Show it

Put each draft in a Markdown quote block, with who it goes to on the line above and notes to the user outside the block. Use real Markdown lists inside it (`> - item`), never a typed `•`, which pastes as plain text.

Send or post only when the user says so in that turn, and then exactly the text they approved. "Draft" never means "send".

When they edit a draft, return the whole revised text. If the edit is a rule they'd want every time, offer to add it to `voice.md`.
