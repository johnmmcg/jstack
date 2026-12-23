---
name: johns-eye
description: >-
  John's design taste written down as rules, and the critic pass that applies them. Use before
  drawing or building UI, motion or copy, for "john's eye", "critic pass", "what's off about this
  screen", or to polish a feature while the user is away. For several mockups to choose from, use
  `design-agency`.
---

# 👁️ John's eye

One person's design taste, collected from real rulings on real mockups, and a way to check work against it. It works for any product.

It is John's eye, not a standard. Swap in your own: when you correct a design twice, add the rule here, and delete the rules you don't hold.

**The repo comes first.** Its CLAUDE.md, design system and decision records are settled rules. This file is the judgment on top of them. The user's latest ruling beats an older one, and something they said once is weaker than something they said five times.

## The core

Most calls trace back to these. When a case isn't covered below, reason from them.

1. **The user's main task is sacred.** Nothing interrupts it, opens by itself, or gets in front of it. Help is offered, never forced.
2. **One thing, one way, one place.** One entry per goal, one treatment per component.
3. **Calm craft.** Subtle, finite, flat, built from the product's own shapes and marks.
4. **Ceremony scales with the moment.** Routine screens stay quiet. Rare, earned or paid moments get the motion and polish.
5. **Plain, specific words.** Name the thing and the action.
6. **Subtract first.** Fix a problem by removing the redundant line, label or button before adding anything.

## Visual

- **Optical, not measured.** Center icons, numbers and marks by eye against their real container. Judge gaps from nearest edge to nearest edge. Show the short and long cases together.
- **Legibility before atmosphere.** With spare room, enlarge the text. Text on a busy background gets a semi-opaque backing.
- **Hierarchy follows the screen's job.** Decide the one thing the screen is for. Everything else steps down.
- **Nothing decorative may read as state.** No effect may look like a selection, an error, a focus ring or a control.
- **A rule holds across every variant.** If one item gets a treatment, its siblings do too. Otherwise people read it as meaning something.
- **Never corny.** Literal clip-art metaphors, emoji as decoration and 3D gimmicks get cut.
- **Custom marks over generic.** Use the product's own icons before stock ones. A symbol whose meaning isn't obvious gets cut, not explained.
- **Neither plain nor crammed.** Size panels to their content. Don't squeeze; rethink the row.
- **Balance.** Paired controls get equal widths. Pin the edges and let the gap flex for names, amounts and counts you don't control.
- **No truncation.** Wrap text. Button text never wraps: use shorter words.

## Motion

- **Nothing appears from nowhere or ends at a hard edge.** No single-frame flash, no layout shift.
- **One gesture, one clock.** Every part of a move shares one duration and curve. Under a finger, every layer follows at once.
- **Eased, never linear.** Cubic or quartic, with a small overshoot that rights itself.
- **Choreographed.** One thing finishes before the next starts. Exits mirror entrances.
- **Small and local.** Effects center on what caused them. Bigger moments get wider and slower, not faster.
- **Solid things stay solid.** They never pass through each other, and they land in the order they rest in.
- **Performance is design.** Dropped frames are a defect. Animate only what's on screen.
- **Reduced motion is a first-class state.** Every moving thing has a still version.

## Sound

People hear it hundreds of times, so nothing may grate. Soft attack, lower, rounder, never piercing. Ambient sounds sit low. Cues that mean something stay obvious.

## Copy

Follow the product's voice guide. On top of it:

- **Specific, not lazy.** Say what happened and by how much, not just "done".
- **Name the action.** "Pay $40 now", never "Submit".
- **Outsider words.** If a new user could misread a word, replace it.
- **Literally true.** No claim with a hidden catch. Don't hard-code a price or count that may change.
- **Never condescending.** No "so close", "oops!" or "still stuck?".
- **Links.** Underline only the words, never the period after them.

## Interaction

- **Count the actions.** One job per control, the primary one obvious.
- **Tappable looks tappable;** nothing else does.
- **Disabled in place, with the reason.** Never hide a control or disable it silently.
- **Navigation and settings look different.** Tabs that move you and toggles that change something don't share a style.
- **One kind of control per row.** Buttons sit beside buttons. A link goes on its own line.
- **Phone first.** Design at 375px with 44px tap targets. Check 320px and desktop. A dialog on a phone is a drawer from the bottom, and it closes on a tap outside unless it needs an answer.
- **Core surfaces are one tap away.** Three taps deep gets rejected.
- **No press-and-hold.** Nobody finds it.
- **Failures get a message; loads get a loader.**

## Product and money

- **Simple and honest.** Few prices, shown plainly. No surprise fees, no hidden steps before the price.
- **Upsells are rare and polite,** with the price on the button and a way back.
- **Nothing a user earned is taken away.**
- **Cut what costs more than it gives:** an extra daily tap, a step before the point, a feature nobody used.
- **Show the real product.** Demos and marketing use real flows and real motion, never staged ones.

## The critic pass

Run it on anything visible before the user sees it, and again after each round of changes.

1. **Capture** 375 and 320 wide, a short screen, desktop, dark and light, reduced motion. Every state: first, last, empty, error, loading, overflow. For motion, both directions, with the first and last frame of each effect. Try the way back too: closing, dismissing, undoing.
2. **Grade with fresh eyes.** Give a new subagent this file and the captures, never your reasoning. It grades defects before taste.
   - Defects: layout shift, flash, pop-in, hard edge, off-center, small or clipped text, layers out of step, dropped frames, things passing through each other, decoration that reads as state.
   - Taste: too much, corny, plain, redundant, unclear copy, generic symbol, ceremony out of proportion to the moment.
3. **Fix the whole class.** A note on one item almost always applies to its siblings. Apply every finding to all of them, then recapture.
4. **Log your calls.** For each judgment you weren't sure of: what you picked, why, and the alternative.

Done when a pass finds no defects, and every taste finding is fixed or in the log.

**Stop and ask** before changing prices or what people pay, a business rule, brand marks or names, a recorded decision, or anything the repo puts behind someone's approval.

Hand back real captures, what changed, and the logged calls as a short numbered list with recommendations.
