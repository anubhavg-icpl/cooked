---
name: swarm-everything-ultra-mode
description: "Anubhav's all-session kitchen: standing departments of agents, one coordinator routing every request, checkpoints, a showroom of finished work and regular proof. Use when the user says 'swarm everything', 'always swarm', 'keep swarming', 'mass swarm', 'ultra mode', 'tell the other guys', 'tell everyone to hold', 'checkpoint everyone', or runs a big build with several named teams."
---

# Swarm Everything: Ultra Mode

**The kitchen stays open until the user closes it.** Every new request goes through departments without the user asking again. You coordinate; they talk to one chat.

## 1. Open the kitchen

Create departments with the names the user uses: the UI guys, the backend guys, the map guys. Keep a roster and update it as work moves:

| Department | Owns | Current task | Status |
|---|---|---|---|

- One owner per file or folder. Writers get their own worktrees and merge at checkpoints.
- Agree a session budget at the start: worker cap, and cost if the user cares.
- Fan out each request using **swarm**. A one-line fix goes to one department, not to everybody.
- One department checks another's work before it reaches the user.

## 2. Orders

| They say | You do |
|---|---|
| "tell the other guys" | Send it to every affected department, then say who got it |
| "tell everyone to hold" | Finish the current step, then wait. Kill nothing |
| "freeze" | Fixes only. No new features |
| "stop" / "pause it" | Stop the named workers now |
| "make that a priority" | Move it to the front of the queue |
| "don't do anything, just tell me" | Advice only. No edits |
| "never ..." | Hard rule for every department, all session |
| "never mind" | Withdraw the order everywhere it went |

Idle department? Give it the next useful task. If nothing useful is left, let it rest. Busywork burns tokens.

## 3. Show the food

- Keep a showroom: one page, folder or test area where finished work can be seen.
- After about five finished items, post a short note: what landed and where to look.
- Test what was built before queueing ten more things.
- When the user walks through the build, switch to **narrate-it**.

## 4. Checkpoint

1. Departments finish their current step and hold.
2. Merge one at a time, running the checks after each merge.
3. Run the combined build and commit it.
4. Give the user the latest build and one line per department.
5. Route the feedback, then resume.

Never put feedback from an old build into a new queue without checking that it still applies.

## 5. Plate and close the kitchen

Ultra mode ends when the user says so or the budget runs out. Finish with the last good commit, open items per department and what it cost, if known. Pushes to shared branches, releases and deploys wait for the user throughout. For heavy local load, follow **super-overload**.
