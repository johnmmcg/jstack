---
name: doc-pages
description: >-
  Build or revise an HTML page that explains a plan, a design or how a system works to a mixed
  audience. Use for a plan page, explainer, roadmap page, design doc page, "make this a doc",
  "for dummies", an animated diagram, or a side by side comparison.
---

# 📄 Doc pages

Most readers have little background in the system. The page should teach the whole idea fast, look calm, and stay correct.

## 1. The shape of the page

- **The hero delivers the whole idea.** Title, a one-line standfirst, then one figure that tells the full story. A reader who stops there should already get it.
- **Short version next.** A few bullets, one idea each. Say what the reader sees, not how the system does it.
- **"Words you'll see".** A short glossary, folded closed, with the term count next to the heading.
- **Then the detail**, one section per idea: where we are (in numbers), the steps and why they come in this order, a timeline drawn to scale, what could change the plan, who is needed by when, references at the bottom.
- **One home per fact.** Before you reword anything, map every fact to one section and cut the repeats. Pages that grow through review rounds say the same thing three times, and rewording doesn't fix that.
- **Settled calls get one line each. Options get a comparison table.** Keep "still open" for answers someone else has to give.

## 2. Writing

- **Explain it to a smart person with no background.** Start from what they know, use an everyday comparison, name each thing in plain words before you use it.
- **Plain words over jargon.** Drift: fall out of sync. Provenance: where it came from. Cutover: moving fully off X. Idempotent: running it twice is safe.
- **Simple logic, simple sentence.** Before: "Behind the storefront, one service already creates every order in the old system. We teach it to create orders in the new one instead, shop by shop." After: "They order where they order today. New orders just land in the new system."
- **Write for someone who wasn't in the room.** No agent working words: evidence ids, phase numbers, file paths.
- **No revision history.** State what is true now. A trap found by being wrong is still worth a section; write it as a trap.
- **Neutral about other teams.** Give facts and fit, never verdicts on their ideas.

## 3. Visual craft

- **Plan the figures before the prose.** Every major idea gets one. A figure that doesn't teach something gets cut.
- **Animations** play once when scrolled into view, then show Replay, step dots and a changing caption. Reduced motion shows the final step.
- **Arrows** are thin smooth curves that leave and enter boxes horizontally, with small heads. The old route pulls back before the new one draws.
- **A calm palette.** Soft neutrals, one or two accents, light and dark.
- **One content width.** Text, tables and figures line up on the same edges.
- **Real screens beat mock-ups.** Screenshot the latest real one instead of drawing it.

## 4. Correctness

- **Diagrams are claims.** Check every box and arrow against the code, the data or the source doc.
- **Verify numbers at the source**, and challenge them. If you aren't sure, leave it out.

## 5. Process

1. Gather and verify the facts in a plain `.md` file. It is the source of truth; the page is the reader's version.
2. Outline the sections and plan the figures.
3. Build the page.
4. Review spacing, contrast, figure legibility and the shared width from screenshots.
5. Run a no-context reader: a subagent that reads the page cold and lists every sentence it had to read twice. Fix those.
6. Keep the source somewhere durable, and update the same URL so the link stays stable.

When you brief another agent to write a page, put sections 1 and 2 in the brief. Agents that start without the writing rules produce prose that takes several rounds to fix.
