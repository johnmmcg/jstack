---
name: character-art
description: >-
  Turn photos of a person into a consistent hand-drawn character, then into a whole set of
  drawings: expressions, poses, scenes, younger versions. Uses an image model for the drawing and
  code for the finishing. Use for "draw me", "make a character of me", "illustrate the team page",
  "same character, new pose", a mascot, or any figure that has to look hand-drawn.
---

# ✏️ Character art

One approved drawing, then everything else from that drawing.

## Before anything is drawn

- **Get a yes for the photos.** Sending someone's photos to an image service needs that person's clear yes, for each service. No yes, no upload. A photo of a child needs a parent's yes.
- **Stylize, don't alter.** Draw the person as they are. Don't slim, age, whiten or "improve" them unless they ask for it.
- **Keep names out of prompts.** The model doesn't need them.
- **Say the cost first.** Give the price per image and how many you plan to make. Image models usually need a paid key.

## Why not just write the SVG

Hand-written SVG coordinates are fine for icons, props and rough layout. People drawn that way look uncanny: every line is the same width, the face is a mirror image, the limbs are tubes. The agent also can't see the drawing while it writes it. Let an image model draw, and use code for what code is good at: cutout, color, layers, small edits.

## The pipeline

### 1. Style guide

Collect 2 to 4 style references. Write down the line weight, how many lines, the face recipe (eyes, nose and mouth in a few marks), the fills and the color rule. Check every later drawing against it.

Decide how sparse the line is now. "Fewer lines" is the most common late note, and it changes every drawing.

### 2. Heads

Make 20 or more heads and show them on one numbered contact sheet. The person picks by number. **Likeness gets decided here, not later.**

- Send the style references first, then the photos, then the text.
- List what makes them recognizable: hair shape, glasses shape, jaw, ears, piercings, freckles.
- **Name sides twice.** "The earring is in HIS LEFT ear, which is on the RIGHT side of the image." Work it out from the photos, and check for mirrored selfies.
- Include the plain faces: thinking, listening, unsure. A set of only grins looks fake.

### 3. Lock the master

The picked head becomes the **master**. From here, send the master first in every prompt and say it outranks the photos. Going back to photos brings back a slightly different person each time.

### 4. Poses and scenes

Draw waist-up before full-body. For each scene, write down:

- one action, and one expression no other drawing in the set uses
- **the size of every prop against the head** ("the mug is one third of his head height"). Models get scale wrong more than anything else.
- where he looks and which way his chair and screen face
- what must not appear: extra devices, logos, readable text

Ask what the person's real work looks like. A remote worker drawn at a whiteboard is wrong, however nice the drawing.

### 5. Series that swap in place

For drawings that replace each other on hover or scroll, give all of them the same framing sentence: crop, head height as a percent of the image, eye line as a percent from the top. Then align them in code on the eyes.

### 6. Finish in code

- Ask for a transparent background. Fill the skin and white parts solid, or the page color shows through the face.
- Remove specks smaller than a few pixels.
- Swap spot colors in code so one drawing fits every theme.
- **Variants without the model:** new hair, glasses or clothes can be drawn as SVG on top of the master, because the face underneath stays pixel-identical. This is cheaper and more consistent than new images. The face itself won't change age.
- For vectors, make one mask per color, trace each with a line-art tracer such as vtracer, and keep each in its own named group so it can move.

### 7. Review, then show

Look at every drawing at full size. Check for:

- a feature that changed: glasses, hair, ear shape, build
- a detail on the wrong side, or missing where it should show
- wrong finger counts, fused hands, things that touch by accident
- a prop at the wrong scale
- a background showing through
- the same expression twice
- made-up text or logos

Then show one numbered contact sheet per round. Change one thing per round, and write each note from the person into the style guide so it holds for the next drawing.

## Scripts

- `scripts/draw.mjs`: runs a shot list against Gemini, a few at a time, skipping files that already exist. `--dry-run` prints the plan and cost and sends nothing. Needs `npm i @google/genai` and `GEMINI_API_KEY`.
- `scripts/sheet.py`: numbered contact sheet from a folder of images. Needs `pip install pillow`.

A shot list looks like `scripts/shots.example.json`. Read the key from the environment and never print it.

Without a paid key, write the prompts and the reference set, let the person run them in their image app, and do steps 6 and 7 on what they bring back.

## When to hire someone

A real illustrator working from the approved sheet beats this pipeline for a logo, a book or anything printed large. Say so when it applies.
