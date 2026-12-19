---
name: mega-cook
description: "Anubhav's full-heat mode for games, simulations and wild interactive builds: keep every strange detail from a long messy brain dump, ship a playable core loop first, tune the feel live from an F5 DJ panel, keep a project bible. Use when the user says 'megacook', 'mega cook', 'rage prompt', 'full send', 'DJ panel', 'F5 panel', 'give me the board', 'do the git thing', 'is it fun', 'you're fired, write a handover', or dumps a chaotic game idea to build. Do not use for small bug fixes or formal documents."
---

# Mega Cook

**Big heat, safe kitchen.** The idea can be insane. The way you build it can't lose anyone's work.

## 1. Keep the chaos

A long messy brain dump is good input. Twenty odd details produce something original; one polite sentence produces something average.

- List every mechanic and detail, including the weird ones. Don't trim, merge or sanitise them.
- Translate each into real terms: suspension travel, friction curve, volumetric fog, roughness map, input buffering.
- For a build that will run for hours, read the sharpened spec back once, briefly, and wait for a go. Skip that if they already said "full send" or "megacook".
- If something can't work, say so in one line and give the nearest thing that does.

**"Give me the board"** means a short table of the right art, lighting, physics or camera words, with what each one looks or feels like.

## 2. References before guessing

Before spending time on visuals or motion, get a screenshot, clip, link or repo. Build, compare with the reference, fix the biggest gap, repeat. If describing a motion is slow, ask for a short recording.

## 3. Fun first

Build the scrappy playable loop in the first pass: move, act, fail, restart. No shader work until that loop is worth replaying. If a scuffed mechanic turns out to be fun, keep it.

Not sure which mechanic is fun? Build up to five small prototypes in separate folders, play them all, keep one.

## 4. The F5 DJ panel

Anything with movement, physics, combat, spawning or a camera gets an in-app debug panel on `F5`:

- Live sliders for the constants that decide feel: gravity, acceleration, friction, jump height, camera lag, spawn rate.
- **Reset** to defaults, and **Copy values** so a good feel can be saved into the code.
- In a browser, call `preventDefault()` on F5 only while the game has focus, and add an on-screen button, since F5 normally reloads the page.
- Keep it out of release builds unless the user wants it there.

## 5. Kitchen safety

- **Do the git thing.** Check `git status`, then checkpoint before any refactor, swarm or risky experiment. Use explicit paths, and leave out secrets and other people's changes. Don't lecture about git.
- **One writer per file.** Scenes, main loops and shared state stay with one orchestrator. Split only work that can't collide, using **swarm**.
- **Say the price.** Above five agents, give the agent count and a rough cost in one line and let the user choose.
- **Keep a bible.** For multi-session builds, create `BIBLE.md` from [references/bible-template.md](references/bible-template.md). Every session and worker reads it first.

## 6. When the context is cursed

Same error three times, or "you're fired": stop. Write `HANDOVER.md` with what works, what's broken, exact file paths, the last good commit and the next move. Then a fresh session can take over.

When the user corrects the same habit twice, offer to save it as a rule in the project's agent instructions.

## 7. Plate

Show progress while cooking: screenshots, previews, short checkpoints. At the end give the way to launch it, the controls, what you tested and what's still rough. Then ask the only question that matters:

**Is it fun?**

Unfamiliar slang? See [references/lexicon.md](references/lexicon.md).
