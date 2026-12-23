# Research lanes

One subagent prompt per dimension. Fill `{placeholders}` from intake; `{TOOLS}` is that dimension's reachable tools. Every prompt starts with this shared header:

> You are gathering evidence for {NAME}'s ({EMAIL}; handles: {HANDLES}) self-evaluation. STRICTLY READ-ONLY: never post, send, draft, react, comment, create, update, share, or RSVP in any system. Queries are aggregate only, never row-level personal data, always date-filtered. Window {START} to {END}; tag current-quarter ({Q_START} to {Q_END}) items **[Q]**. Tools for this lane: {TOOLS} (load any that aren't loaded yet first). Starting pointers: {POINTERS}. Every claim needs a source (URL, permalink, or table plus query). Mark each number **reported** or **computed** with confidence H/M/L. Write findings to {SCRATCH}/{LANE}.md. Paraphrase messages; refer to people by name, they/them unless pronouns are known. No em dashes. Return a summary under 500 words with headline numbers and gaps.

## code

1. Authored PRs or MRs in {ORGS_OR_REPOS} within the window. Split date ranges if the search caps results. Counts per repo and per quarter; merged line churn.
2. Reviews given on others' work: counts per repo and per author, review states, inline comment counts. Read the 5 to 10 reviews with the most substantive feedback as mentoring and direction evidence. Note search semantics that drop items (for example, GitHub `--reviewed-by` filters on PR creation date).
3. Cluster authored work into projects by ticket IDs, branches, titles. Read descriptions of the top ~15 clusters. Pick the 5 to 8 most technically significant: dates, links, scope, design choices, numbers claimed. Call out inflated line counts (fixtures, recordings, generated files).
4. List architecture or direction work (new patterns, shared libraries, CI gates, docs) and performance or reliability work with any before/after numbers.
5. Local commit counts if clones exist. Months with no activity become questions for the user.

## collaboration

Chat (resolve the user's ID first, then search their messages by topic within the window), issue tracker (issues and docs they created, comments on other teams' work), calendar (events they organized, recurring series, external meetings, interviews), docs (files they own modified in window).

Find: (A) cross-team work outside their team, (B) mentoring: 1:1 series, onboarding, pairing, teaching docs, forums hosted, (C) direction beyond the team: specs, decision docs, proposals others adopted, ambiguous problems they resolved, (D) recognition: thanks and kudos from others. Calendar totals by category. Flag: interviews found or not, prior self-assessment docs (list, read only if asked), leave or role changes that explain gaps.

## metrics

For each domain in {DOMAINS} with its metric: find the metric definition and canonical source first (pointers, knowledge base, dashboards, data catalog), then validate against the live schema. Compute monthly volume, conversion or take rate, value (revenue, cost, usage), estimated company share with the rate used and its source, cumulative totals, current quarter vs prior quarter and vs same quarter last year. Cross-check against published numbers (planning docs, business reviews, launch posts, briefs); list every discrepancy with its likely cause, including stale table copies. Include every query that produced a cited number.

## experiments

For {INITIATIVES}: tracker projects, status updates, and issues assigned to or created by the user; chat readouts and wrap-ups; experiment code changes; exposure and conversion data in the analytics tool or warehouse. Per experiment: hypothesis, the user's role (designed / built / analyzed / led), dates, variants, primary and guardrail metrics, result with sample size and significance, decision, downstream impact. Recompute lift where the data allows and note identity or join caveats that bias it. Rank by involvement x impact. Separately list team experiments the user did not build and their role, and process contributions (templates, holdouts, readout cadence).

## reliability

Performance, error rates, incidents, developer productivity, cost. Code changes with perf, timeout, retry, query, monitoring, or bug keywords; observability data for before/after around merge dates; incidents they owned or led recovery on (incident tool, chat incident channels, postmortem docs); bugs assigned and time to resolution. State retention limits that block comparisons, and give re-pull queries with dates for fixes too recent to measure.
