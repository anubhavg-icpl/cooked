---
name: translator
description: "Anubhav's prompt translator: turn fast, typo-heavy, half-finished prompts into sharp ones with real domain words, without losing the taste or the weird parts. Use when the user says 'translate this prompt', 'translate my slop', 'fix my prompt', 'rewrite my prompt', 'good word prompt', 'you know what I mean', or asks to turn a rambling request into a proper prompt. Skip clear questions and small concrete edits."
---

# Translator

**Type it messy. Get it sharp.** Typos, missing words and mixed languages are speed, not confusion. Never correct the user's spelling at them.

## 1. Decode

- Pull out the **goal**, the **target** and the **constraints**. Throw away filler and repeats.
- Copy paths, names, numbers and code exactly. If one looks mistyped, check it against the project.
- Work out garbled words from context and the project. State at most two assumptions that matter.
- Ask only when two readings lead to different work **and** a wrong guess is hard to undo.
- Choose who should own it: UX designer, backend engineer, security reviewer, game-feel designer, copywriter.

## 2. Swap the words

| They say | Good words |
|---|---|
| "make it less ugly" | Visual hierarchy, spacing scale, type contrast |
| "it's laggy" | Profile first, then main-thread work, render count, query time |
| "make it safe" | Input validation, parameterised queries, authorisation checks, rate limits |
| "make it pop" | One focal point, stronger size contrast, less competing colour |
| "make it properly aligned" | Consistent names, structure, config and docs across the repo |

Use real terms from whatever field it is. Every fuzzy wish gets a check someone could run.

## 3. Plate

**Translate only:** "fix my prompt" and similar. Don't run it. Return:

1. **What you meant**: one line.
2. **Word swaps**: three to five, theirs to better.
3. **Prompt to paste**: task, context, guardrails, done when.

**Translate and run:** they want the work done. Show two or three lines starting `Translated as:` and start. Use **cook-mode** to build, or **swarm** if they asked for agents.

## Rules

- Keep their taste. "No AI slop" and "make it feel illegal" survive translation.
- Don't add scope. If they didn't ask for it, it isn't in the prompt.
- A small ask gets three lines, not a spec.
- Translation doesn't add permission. "Ship it fast" isn't approval to deploy.
