# Handoff usefulness pilot

Status: protocol prepared; no external participants recruited or results collected.

Recruit 3–5 consenting repository owners only after explicit authorization to contact them.
Participation is optional, and users may stop at any time. Collect no repository contents,
credentials, hidden telemetry or identifiable activity logs. Save only findings participants
choose to share, anonymized in the feature review.

## Protocol

1. Confirm the alpha safety and clean-install checks pass. Explain current single-run limits.
2. Choose two comparable, bounded tasks in each user's own repository with acceptance an
   independent reviewer can assess. Record complexity and prior familiarity.
3. Run one fresh-session task with the existing workflow and one with Cairn. Alternate order
   across users to reduce learning effects. Keep model/tool configuration comparable.
4. Record setup success and duration; correct selection of ready work; time to first useful
   action (the first verified relevant inspection or change, defined before timing); incorrect
   map guidance; handoff acceptance; and manual time spent maintaining map/issues/decisions.
5. After a week, ask whether the user continued using Cairn voluntarily and which parts they
   would keep. Include abandonment and negative feedback rather than treating them as failures
   to exclude from the sample.
6. Summarize each paired result and limitations. Report medians/ranges with the tiny sample size;
   do not infer population-wide token, cost or productivity savings.

## Local rehearsal

The automated tests cover initialization, task creation, blocked-work handling, durable notes,
context export, completion, browser operations and next-task selection. This verifies the
mechanism, not real user benefit. CN-040 is complete only when actual consented pilot evidence
has been reviewed, not when this protocol exists.

## Decision

Advance the stable-release discussion only if setup is usable, handoffs remain correct, stale
guidance is manageable, and continued use justifies maintenance effort. Rework or drop features
if those costs exceed the value users observe.
