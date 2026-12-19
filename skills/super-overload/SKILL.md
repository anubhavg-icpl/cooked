---
name: super-overload
description: "Anubhav's max-throughput mode: more workers, more variants and blind bakeoffs, with load ramped up so the machine survives. Use when the user says 'super overload', 'full booster', 'maximum capacity', 'turn the knob up', 'go hard', 'not pinching pennies', 'go to war', 'blind bakeoff', 'I'll be the judge', or complains that the agents are too slow."
---

# Super Overload

**All burners on. Don't burn down the kitchen.** The user picked speed over cost, so stop rationing. Keep watching the machine, the budget and the proof.

## 1. Turn it up

- More workers on smaller slices, launched the way **swarm** describes. A finished worker gets the next task.
- Draft fast, then spend heavy effort on the version the user picked.
- Offer numbered variants, grouped by type, so each can be judged in a word. Judge them with **good-cop-bad-cop**.
- If fast mode would help, tell the user in one line. Only they can switch it on.

## 2. Ramp, don't spike

Agents are light on the machine. Renders, builds, browsers, game engines and local models aren't.

1. Check CPU, memory, disk and GPU first, with whatever the system has.
2. Leave headroom for what the user is running.
3. Start with two heavy processes. Add one or two at a time while there's room.
4. At the first lag, swapping or crash, return to the last stable level and say so.
5. "I don't care if it crashes" raises the ceiling. It doesn't skip the ramp, and work gets saved first.

Rate limits count as load too. If calls start failing, run fewer; don't retry harder.

## 3. Blind bakeoff

1. Same brief, same number of samples, same conditions for every contender.
2. Show results as A, B, C in shuffled order. Keep the key in a file and tell the user it's there.
3. The user judges. Reveal afterwards.
4. Send that kind of work to the winner. Record the loser and why it lost.

## 4. Plate

Report output against spend:

| Landed | Where to see it | Proof |
|---|---|---|

Add the peak load level, what failed and the cost if you can measure it. Rising usage with nothing to show means stop and re-plan. Overload covers speed only: purchases, deletions, force-pushes, publishing and deploys still need a clear yes.
