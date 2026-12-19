---
name: zerg
description: "Anubhav's 10x swarm: ten coordinated groups, each the size of the task's normal team, with an honest headcount at the end. Use when the user says 'zerg', 'zerg it' or 'zerging' as an instruction or follow-up, in any case or punctuation. Skip questions about the word, quoted examples and game lore. A single team belongs to swarm."
---

# Zerg

**Ten teams, not ten solo cooks.** You coordinate and fill zero worker slots.

## 1. Size one team

1. Use the team size the user gave, or the team already on this task.
2. Otherwise list the jobs one normal team needs. A review needs an investigator and a challenger. A fix needs someone to reproduce, someone to implement and someone to test. The minimum is two.
3. Say the plan and the price before launching: **10 groups × B workers = 10B workers**, plus a rough cost. Zerg is already a request for scale, so wait for approval only if the project or the user requires it, or if a limit is unclear.

Don't shrink the team to make the numbers fit. Saying "zerg" again doesn't multiply it again.

## 2. Give every group a real question

Each group owns a different objective. For a double-charged checkout: double taps, retries, timeouts, webhook replay, refreshes, stale carts, expired sessions, multiple tabs, receipts, and attacks on the proposed fix.

Inside a group, one worker's finding gets tested by another. Relay evidence through yourself if workers can't talk directly. Ten lists and a summary are a to-do list, not a zerg.

- Launch the whole first group at once, then fill spare capacity with the others. Refill slots as workers finish.
- Brief each worker on group, job, evidence to return and limits. One writer per file; everyone else reads or works in a separate worktree.
- Keep the real worker IDs.
- Never exceed a user or host limit. If the task can't feed ten useful groups, don't invent busywork.

## 3. Count honestly

Only distinct workers that returned something useful count. You don't. Neither do failures, duplicates, empty slots or planned workers. A group is complete when its whole team returned **and** its evidence was checked together.

Run [scripts/tally.py](scripts/tally.py), by its path relative to this skill, before quoting numbers:

```sh
python3 scripts/tally.py 3 --checked a1 a2 a3 --pending b1 b2
```

The first number is the size of one team. Use one `--checked` or `--pending` list per group, with actual returned IDs, and leave out groups with no returns. Quote its output as is. It counts IDs; you vouch that they're real. Without Python, apply the same rules by hand. With missing records, call the count unverified.

## 4. Plate

Combine the findings, settle conflicts with a direct check, then try the original user flow yourself. Report the verified result, the tally, and one example of a group changing or confirming the answer.

Below ten full groups, say **10× swarm incomplete** and why, then deliver what's useful. Zerg widens the search. It grants no permission to spend past a limit, publish, deploy or contact anyone, and a read-only task stays read-only.
