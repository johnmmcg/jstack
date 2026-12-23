---
name: demo
description: >-
  Record a finished flow as a short captioned video, or lay it out as screenshots, to show people
  who weren't in the work. Use for "demo", "demo video", "record the flow", "walkthrough" or "show
  the team". It shows work that is done; it doesn't test it.
---

# 🎬 Demo

The audience wasn't in the work. They should get what changed from watching once.

Video needs [Playwright](https://playwright.dev) somewhere on the machine, plus ffmpeg. Check for both first. If one is missing, say what to install, and offer screenshots instead.

## 1. Pick the format

- **Video**: movement, timing, or a flow across pages. The default for "demo".
- **Screenshots**: one or two screens, a before and after, or a PR comment.

Write the storyline first: one line per beat, each a thing the viewer learns, about 5 beats. Show it to the user in the same message you start the setup in, and keep going.

## 2. Set up the data

Run the app locally, unless the user asks for another environment. Never record against production.

Every screen has to look real: a plausible made-up name, filled-in amounts, the right product name. Any stub that feeds a visible screen returns a full body. Never use a real customer's details.

Done when you've walked the whole flow once, taken a screenshot of each beat, and looked at each one for empty states, $0 amounts, placeholder text and errors.

## 3. Record

Write a short script for this flow in its own folder, outside the repo, on top of `scripts/recorder.js` (next to this file). It handles the cursor, captions, taps, scrolling and timing. Its header shows a full example and how to run it.

- Record at phone width (390 by 844), desktop width, or both when the layouts differ.
- One caption per beat, up to about 8 words, saying what the viewer should notice.
- Hold a new screen 2 to 3 seconds and move steadily.
- Wrap every page load, sign-in and spinner in `cut()`, so the edit removes it.
- Do a practice take first and fix errors before the real one.
- Payments use the provider's test cards, in a test environment only.
- Read any password from the environment or a password manager inside the script, never print it, and keep it inside a `cut('sign in', ...)`.
- A step only the user can do runs with `HEADED=1` inside `cut('manual', ...)`, which waits for them.

If the flow sends real email or messages, use only the user's own test addresses, and tell them before you run it.

## 4. Edit

```bash
python3 -I <this skill>/scripts/edit.py <take> <out.mp4>
```

`<take>` is the path you gave the recorder, without an extension. The script removes the cuts, crops to the page, doubles the size, and fails if the frame has grey padding.

The raw `<take>.webm` still holds everything you cut, sign-in included. Delete it once the user is happy with the video, and never share it.

## 5. Watch it before the user does

Pull frames and open each one:

```bash
ffmpeg -v error -i <out.mp4> -vf fps=1/3 <dir>/f%02d.png
```

Check that the page fills the frame edge to edge, the caption is readable and covers nothing important, no loading screen survived, and no real person's details show. Every beat needs at least one frame; pull extra ones for the short beats. Over about 60 seconds, trim. Record again for anything wrong.

Done when every frame you opened passes.

## 6. Hand it over

Give the user the file with one line on what it shows and where it was recorded. Posting it is their call. The message to go with it can come from `draft`.
