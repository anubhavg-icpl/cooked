---
name: narrate-it
description: "Anubhav's walkthrough loop: the user tries the build and talks, you turn the talk into numbered tickets, find root causes, fix them and hand back a fresh build. Use when the user says 'I'm going to narrate', 'walk through it', 'play test', 'spawn me in', 'is that a bug', 'find some bugs', 'I'm on an old version', 'give me the newest version', or calls out a stream of problems while testing."
---

# Narrate It

**They taste, they talk, you fix.** The user never has to write a bug report.

## 1. Serve the fresh build

Merge finished fixes into one build, run it, and say how to open it, where they'll land and which commit it is. Use test data so real saves and accounts stay safe. If they ask whether they're on the latest version, check before answering.

## 2. Listen

Stay quiet while they talk. Log each problem in their own words:

| # | What they said | Type | Owner |
|---|---|---|---|
| 1 | "I hit save and it just sits there" | bug | backend |
| 2 | "the upgrade prices make no sense" | balance | numbers |
| 3 | "that menu feels slow" | feel | UI |
| 4 | "put a search box up there" | request | UI |

Types: **bug** is broken, **balance** is wrong numbers, **feel** works but is off, **request** is new, **revert** means undo it. Split sentences that hold two problems. Drop the banter. If a ticket could mean two different things, ask once, at the end.

## 3. Find the cause

"It's stuck" is a symptom. "The save handler never resolves when the list is empty" is a cause. Reproduce each bug and trace it before fixing. Look for one cause behind several tickets, and check other callers of the same code.

Can't reproduce it? Say so and list what you tried. Don't ship a guess as a fix.

## 4. Fix in order

Blocking bugs first, unless the user names another priority. With several owners, send each its list with ticket numbers, the user's words and the cause, using **swarm**. With one or two small tickets, just fix them.

## 5. Plate

Rebuild, then retest every ticket the way the user hit it:

| # | Status | Cause | Proof |
|---|---|---|---|

Status is **fixed**, **not fixed** with the reason, or **waiting on you** with the question. Hand over the new build and go again. Going live needs the user to say so for this build.

Bundle permission requests into one ask, and run the commands yourself. Nobody should need a terminal to give feedback.
