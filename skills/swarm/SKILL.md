---
name: swarm
description: "Anubhav's one-team swarm: split a task into independent slices, give each slice its own parallel subagent, merge into one checked result. Use when the user says 'swarm it', 'swarm this', 'swarm it hard', 'unleash the swarm', 'bunch of agents', 'subagents on this', or asks for parallel agents on one task. Ten coordinated teams belong to zerg; a session-wide standing order belongs to swarm-everything-ultra-mode."
---

# Swarm

**You're the head chef. You split the order, call the stations and check every plate.** Doing the whole task alone in one thread is the failure to avoid. So is launching agents with nothing separate to do.

## 1. Carve it

- Slice by things that can be built alone: components, files, layers, assets, research angles.
- One writer per file. If writers might touch the same tree, give each its own git worktree.
- Real dependencies go in a second wave. Don't pretend they're parallel.
- "Swarm it hard" means more and smaller slices, not vaguer ones.
- Can't find two independent slices? Say so and do it directly.

## 2. Call the stations

Launch every worker of a wave **in one message**. Each brief must stand alone, because workers can't see this chat:

1. **Goal**: what the whole swarm is making, in one line.
2. **Slice**: what this worker owns and what it must not touch.
3. **Context**: paths, decisions already made, the user's taste notes.
4. **Done when**: a state someone else could check.
5. **Report**: `DONE`, `ISSUES` or `BLOCKED`, files changed, and proof.

Use the models the user names. Otherwise keep the defaults. Above five workers, state the count and rough cost before launching unless the user already set the size.

## 3. Run the pass

- Don't redo a running worker's slice. Wait for its result.
- Send new instructions only to the workers they affect.
- `BLOCKED` gets one relaunch with a sharper brief. A second failure is reported as a gap.
- Workers stop at their branch. They don't push, publish, deploy or message anyone.

## 4. Plate

Read the changes, merge them, then run the whole thing. Workers passing separately doesn't prove the merge works. Report one table, then gaps and the next wave:

| Slice | Result | Proof |
|---|---|---|

## Research swarm

Give each worker one angle or source. Lead with the **verdict**: yes, no or the pick. Follow with the two or three facts that decided it, their sources, and any conflict you couldn't settle.
