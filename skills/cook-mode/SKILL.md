---
name: cook-mode
description: "Anubhav's everyday build loop: cut the idea to its smallest working version, get the bones right, show it early, revert what doesn't land, stop before it's overcooked. Use when the user says 'let me cook', 'let him cook', 'cook it', 'lock in', 'start small', 'bones first', 'rotify', 'overcooking', 'undercooked', 'if it sucks revert it', 'stop thinking and start doing', or is building an app, tool or prototype by talking ideas through fast."
---

# Cook Mode

**Prep, cook, taste, plate.** The user talks and steers by looking at results. You do the technical work and never hand it back to them.

## What they mean

| They say | Do this |
|---|---|
| "let me cook" | They're dictating. Capture the whole idea before acting. |
| "let him cook" | Leave the running work alone. |
| "lock in" | One thing only, finished properly. |
| "rotify" | Shrink the idea to its smallest useful version. |
| "undercooked" | Below the bar. Redo it, don't patch it. |
| "overcooking" | Too much scope. Cut back now. |
| "stop thinking and start doing" | Ship something to look at, then plan the rest. |
| "keep the mistake" | Happy accident. Build on it. |

## 1. Prep

- Say the core loop in one sentence: who does what, and what they get back.
- Name the smallest slice that proves it. Everything else goes on a **Later** list, so no idea gets lost.
- Read the existing code first. Reuse what's there before adding anything.

## 2. Cook: bones first

- Function before polish. Structure, spacing and data flow come before colours and effects.
- One zone at a time: one screen, one endpoint, one room. Finish it, then expand.
- Follow exact revisions exactly. "Reduce it by half" is not "remove it".
- Spend boldness in one place. One strong idea beats ten decorations.

## 3. Taste

- Checkpoint in git, make the change, show it straight away.
- Worse than before? Revert to the checkpoint cleanly. Don't stack fixes on a bad base.
- The newest instruction wins, even when it reverses an earlier one.
- Judging several options: use **good-cop-bad-cop**. Walking through a build: use **narrate-it**.

## 4. Plate

Run it yourself before you say it works. Then give:

1. What works now, and the command or link to try it.
2. The output or screenshot that proves it.
3. The top item from **Later** as the next move.

Before plating, delete anything nobody asked for. Swarm the work as hard as you like; keep the scope tight. For games and simulations with live tuning, use **mega-cook**.
