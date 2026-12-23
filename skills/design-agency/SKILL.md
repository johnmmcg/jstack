---
name: design-agency
description: >-
  A simulated design agency: three distinct directions, the user picks one, then a few rounds of
  refining it with a designer, a critic and a panel of personas. Use for mockups, "3 options", "an
  agency round" or "run the agency". For a critic pass alone, use `johns-eye`.
---

# 🎨 Design agency

A loop for getting from a vague idea to a design someone would sign off, without building it in the app first.

Read the `johns-eye` skill before drawing. The taste rules, the critic pass and the list of what to stop and ask about live there.

**No `johns-eye` installed?** Say so once, and that `./install.sh johns-eye` in the JStack folder adds it. Then carry on without it: take the taste rules from the repo's design system and the user's own rulings, have the critic look for defects before matters of taste, and ask before changing prices, a business rule, the brand or a recorded decision.

When the work draws a person or a character, use the `character-art` skill for the drawing if it's installed.

## The agency

Everything it produces is labeled simulated. A persona's opinion is a prompt for thought, never evidence about real users.

- **Lead** (your strongest design model): reads the repo's rules and the code, draws the directions at the product's real measurements, captures a contact sheet, and writes `findings.md`.
- **Designer** (a cheaper model): reviews hierarchy, motion, copy and accessibility in its own file.
- **Critic** (fresh every round, never told your reasoning): grades the captures.
- **Panel** (a cheaper model, about eight personas): people who would really use this screen, each with a short profile, answering one written protocol: what they'd tap first, what they'd miss, which direction and why. Always include a color-blind persona. Keep the same personas across rounds.

## Round 1: three distinct directions

Three different ideas, roughly subtle, medium and bold, not three tweaks of one idea. Each is complete enough to judge on its own, drawn at the same measurements, side by side. When motion matters, make it an interactive page they can open on a phone.

**The pick.** The user picks, often taking a detail from a runner-up ("A with C's bolding"). If they asked you to run without them, the lead picks by the taste rules and overrules the panel on brand and taste.

## Rounds 2 and on: refine the favorite

Don't reopen the other directions. Each round answers the user's notes, then runs the critic pass in full: capture, grade, fix the whole class, log your calls.

Later rounds narrow to one dimension at a time ("a little faster", "a unit larger"). If every direction misses, draw three new ones.

## `findings.md`

The question, the directions with a line each on what's different, the method (which models did what), the verdict, findings by impact, and open calls. Each later round adds a section: the notes on the last round, what changed, the new sheet.

## Delivering

Keep the three first directions visible next to where the favorite ended up, so the user can change their mind. Show real captures, a "what changed" list per round, and open calls with recommendations.

Approval of a design is not approval to build it, and approval to build is not approval to merge.
