---
name: gavel
description: >-
  Put every decision only the user can make in one numbered list, with lettered options and a
  recommendation, so they can reply "1 yes, 2 B, 3 skip". Use for "what needs my call", "what do
  you need from me", and to close any review, PR sweep or plan that leaves decisions open. Also
  use when the user answers a numbered list by number.
---

# 👨‍⚖️ Gavel

Put every open decision in front of the user so they can rule on all of it in one short reply.

## Build the docket

1. Gather every open item from the work in context: review findings, PR threads, spec questions, forks in the plan, production steps waiting on them.
2. Settle what you can. An item is a **call** only when the code, the data, the spec or an earlier ruling can't settle it. Settle the rest yourself and act on it.
3. Split what's left:
   - **Needs your call**: a choice between options.
   - **Needs your action**: something only they can do, like approve, merge, run a production command or message a person.

Done when every open item is settled by you, on the docket, or counted as held back.

## Format

```
👨‍⚖️ Gavel:

12\. Offer monthly billing to existing customers? <PR title as link>
- A) Offer now: customers get the choice this month, support handles two billing paths.
- B) Wait for the new checkout: one path to support, a month later.
- C) New customers only: smaller test, two sets of copy.
- Rec: B, the new checkout ships in January.

13\. Approve <PR title as link>?
- A) Approve: it ships in the next deploy.
- B) Skip: the PR stays open.
- C) Hold until the copy is final.
- Rec: A, checks are green and it has two approvals.

2 more calls held back.
```

- Open with `👨‍⚖️ Gavel:` on its own line. One line of status may come before it.
- Show 3 open items by default, most blocking first. Show more when holding one back would stall work or split calls that belong together. Then one line: "N more calls held back." or "No other calls open." Nothing after that line.
- Each item starts with its number written `N\.` with the backslash, so Markdown shows that exact number instead of renumbering the list.
- Under the question, about 3 options, then `- Rec:` naming a letter with a reason in under ten words. Use 2 when a third would be filler.
- Each option says what they get and what it costs, on one line.
- Name things by what they are ("average order value"), never by shorthand like "option x-1".
- An item keeps its number while it's open. A new item takes the next one.
- Each item stands alone: plain words, acronyms spelled out, and its draft, mockup or link right there.
- Anything that touches production or live users opens with **⚠️ LIVE:**, what it touches, and whether it can be undone.
- Nothing open: reply "👨‍⚖️ Nothing needs your call." and stop.

## Rulings

- `yes`, `yup`, `agreed`: take the recommendation.
- A letter: take that option.
- `skip`, `no`, `drop`: don't do it.
- `defer`, `later`, `hold`: leave it open and off the next docket until they raise it.
- Free text: follow it.

Act on every ruled item in the same turn. Live and production items still wait for an explicit go on the command itself. Then show the docket again with the next open items under their original numbers.
