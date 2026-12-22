---
name: design-agency
description: >-
  A simulated design agency: three distinct directions, the user picks one, then a few rounds of
  refining it with a designer, a critic and a panel of personas. Use for mockups, "3 options", "an
  agency round", "run the agency", or a critic pass on UI, motion or copy.
---

# 🎨 Design agency

A loop for getting from a vague idea to a design someone would sign off, without building it in the app first.

Read `taste.md` next to this file before drawing. It is one person's eye, written down from real rulings. Replace it with your own: every time you correct a mockup twice, add the rule.

**The repo comes first.** Its CLAUDE.md, design system and decision records are settled rules. `taste.md` is the judgment on top of them. The user's latest ruling beats an older one.

When the work draws a person or a character, use the `character-art` skill for the drawing.

## The agency

Everything it produces is labeled simulated. A persona's opinion is a prompt for thought, never evidence about real users.

- **Lead** (your strongest design model): reads the repo's rules and the code, draws the directions at the product's real measurements, captures a contact sheet, and writes `findings.md`.
- **Designer** (a cheaper model): reviews hierarchy, motion, copy and accessibility in its own file.
- **Critic** (fresh, sees only the captures and `taste.md`, never your reasoning): grades defects before taste.
- **Panel** (a cheaper model, about eight personas): people who would really use this screen, each with a short profile, answering one written protocol: what they'd tap first, what they'd miss, which direction and why. Always include a color-blind persona. Keep the same personas across rounds.

## Round 1: three distinct directions

Three different ideas, roughly subtle, medium and bold, not three tweaks of one idea. Each is complete enough to judge on its own, drawn at the same measurements, side by side. When motion matters, make it an interactive page they can open on a phone.

**The pick.** The user picks, often taking a detail from a runner-up ("A with C's bolding"). If they asked you to run without them, the lead picks using `taste.md` and overrules the panel on brand and taste.

## Rounds 2 and on: refine the favorite

Don't reopen the other directions. In each round:

1. **Capture** 375 and 320 wide, a short screen, desktop, dark and light, reduced motion. Every state: first, last, empty, error, loading, overflow.
2. **Critic pass.**
   - Defects: layout shift, flash, pop-in, hard edge, off-center, small or clipped text, things passing through each other, decoration that reads as state.
   - Taste: too much, corny, plain, redundant, unclear copy, ceremony out of proportion to the moment.
3. **Fix the whole class.** Apply every finding to all siblings, then recapture.
4. **Log your calls.** For each judgment you weren't sure of: what you picked, why, and the alternative.

Later rounds narrow to one dimension at a time ("a little faster", "a unit larger"). If every direction misses, draw three new ones.

## `findings.md`

The question, the directions with a line each on what's different, the method (which models did what), the verdict, findings by impact, and open calls. Each later round adds a section: the notes on the last round, what changed, the new sheet.

## Delivering

Keep the three first directions visible next to where the favorite ended up, so the user can change their mind. Show real captures, a "what changed" list per round, and open calls with recommendations.

Stop and ask before changing prices, a business rule, brand marks, or a recorded decision. Approval of a design is not approval to build it, and approval to build is not approval to merge.
