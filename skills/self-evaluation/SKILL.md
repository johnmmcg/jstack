---
name: self-evaluation
description: >-
  Build an evidence-backed self-evaluation or performance review doc: top
  projects led, cross-team collaboration and mentoring, technical direction,
  business and product metrics, experiment results, reliability wins. Every
  claim gets metric, context, source. Use for "self eval", "self assessment",
  "perf review", "brag doc", "what did I ship this quarter/year", or
  end-of-quarter impact tracking.
---

# 🪞 Self-evaluation

Build one evidence doc for the person running it. Every row is **metric | context | source**, tagged **reported** (someone stated it) or **computed** (derived in this run), with confidence H / M / L. The bar: a reviewer can click every source and land on the claim.

Everything is read-only. The only writes are the user's own local file and, if asked, a private doc in their own storage.

## 1. Intake

First, list the tools this session can actually reach (connected MCP servers, CLIs like `gh` or `glab` with `auth status`). Then open with one message that shows what you found and asks the user to confirm or fill in each item. Offer the default in brackets.

- **Who**: name, work email, handles in each tool (code host login, chat user).
- **Window**: [last 12 months ending today], plus the current quarter as its own section.
- **Dimensions** to cover. Offer the standard set and let them drop or add:
  - *code*: projects led, scope, design choices, reviews given
  - *collaboration*: cross-team work, mentoring, recognition, direction beyond their team
  - *metrics*: business or product numbers for the domains they own
  - *experiments*: A/B tests and funnel work
  - *reliability*: performance, incidents, error rates, developer productivity
- **Domains**: the products, features, programs, or initiatives they led, and the metric each is judged by (revenue, adoption, conversion, cost, latency). They own the attribution call; default framing is domain totals with their role described.
- **Tools per dimension**: which systems hold the evidence (code host and org or repos; chat; issue tracker; calendar; docs; data warehouse; product analytics; observability; incident tracker). Mark each as reachable, needs auth, or unavailable.
- **Pointers**: known metric definitions, canonical tables or dashboards, prior reviews, brag docs, business reviews or planning docs. These save the most time.
- **Scope limits**: which chat messages are in bounds [their own messages, including DMs they were in], anything off limits.
- **Output**: [local markdown file], optionally a private doc (Google Doc, Notion, Confluence).

In a scheduled run, send this message with your defaults filled in, then stop and wait. Everything after it depends on their answers.

Done when every item has an answer or an accepted default, and each chosen dimension has at least one reachable tool (or the user accepts the gap).

## 2. Fan out

Run one parallel background subagent per chosen dimension, using the prompts in [`LANES.md`](LANES.md) with placeholders filled from intake. Each writes its own markdown file to a private temp folder, the prompts' `{SCRATCH}`.

Relay each lane's headline to the user as it lands, with its caveats. Lanes surface questions (a gap in activity, a missing record, a number that contradicts a prior doc); pass them on as they appear.

Done when every lane file exists and every lane has reported its gaps.

## 3. Synthesize

Read every lane file in full. Build the doc from [`TEMPLATE.md`](TEMPLATE.md), keeping only sections for chosen dimensions. Rules for each row:

- **Attribution is honest.** Shared work names the co-owner and the user's actual part. Domain totals say they are totals.
- **Framing risks get their own line**: plan misses, declining lines, experiments shipped on secondary metrics, discrepancies with numbers the user previously published. The user decides the framing; the doc makes sure they see these first.
- **Small samples are flagged** with a re-pull date.
- **Gaps** lists what was not searched and what the user should add by hand (hiring, kudos docs, prior self-assessments).

Done when every number in the doc traces to a lane file row with a source, and the current-quarter snapshot is filled.

## 4. Deliver

1. Write the markdown file to the working directory and send it. Copy lane files beside it under `sources/`; they hold the queries and full item lists.
2. For a doc tool, upload in the format it converts cleanly and read it back once. For Google Docs that is HTML (`<table>` with `<th>` headers, `<b>` and `<a>` inline, `contentMimeType: text/html`); markdown uploads leave table-cell formatting as literal asterisks and brackets. Confirm sharing shows only the owner.
3. Offer to move local files somewhere permanent when the working directory is temporary.

Done when the user has the file (and doc link if asked), and the closing message lists framing risks and gaps in a few lines.
