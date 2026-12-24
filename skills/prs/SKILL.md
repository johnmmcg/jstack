---
name: prs
description: >-
  Quick sweep of the user's open PRs and the PRs waiting on their review, one line each with what
  may need their call. Use for "any PRs ready to merge", "check up on my open PRs", "any PRs need
  my review", or "how are the open PRs looking". Also a good scheduled run each workday.
---

# 🔀 PRs

A fast read on every open PR the user owns or owes a review on, answered in chat. Read only: this skill never merges, comments or pushes.

## Gather

Run these in parallel. Add `--owner <org>` to keep the search to one organization:

- **Their PRs:** `gh search prs --author @me --state open --json number,title,url,repository,isDraft,updatedAt`, then `gh pr view <url> --json reviewDecision,mergeStateStatus,reviewRequests,statusCheckRollup,latestReviews,headRefName` for each.
- **Unresolved threads:** for each of their PRs, count unresolved review threads and note whether they come from a bot or a person.
- **Reviews they owe:** `gh search prs --review-requested @me --state open`. Keep requests made to them personally. Requests to a team are not waiting on them.

**Ready to merge** means approved, `CLEAN`, no unresolved threads, and green checks newer than the latest main commit touching the same paths (`git log origin/main -1 -- <paths>`). Green checks on an older run mean "needs rebase", not ready.

Done when every PR from both searches has a line or was dropped on purpose.

## Report

Every line is a linked PR title, its state, then `Call:` with what they might need to decide, or "nothing needed". At most about 15 words after the title.

```
🔀 Yours
1. <title as link>: approved, checks current. Call: merge now?
2. <title as link>: 2 bot threads open. Call: nothing needed, "address review" clears them.
3. <title as link>: 40 commits behind, checks from last week. Call: nothing needed, rebase.

Reviews for you
4. <title as link> (a teammate, 3 days): 400 lines, payments. Call: review today or hand off?
```

Order each section oldest first. Stacked PRs sit together in merge order. Leave out an empty section. If any line holds a real decision, close with a `gavel` docket for those items.

In a scheduled run, open with "🔀 PRs · <how often>". When nothing needs them, that is the whole report: "nothing needs you today", plus the count.
