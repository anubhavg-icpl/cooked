# Anubhav Cooking Skills

**Type it messy. Cook it properly. Show the plate.**

Ten skills by Anubhav Gain for coding agents. Talk the way you talk; the agent works out what you mean, builds it, and has to prove it works.

Every skill runs the same kitchen:

1. **Prep**: find the real goal and the smallest version of it.
2. **Cook**: build the bones first, with a checkpoint to go back to.
3. **Taste**: run it, judge it, revert what doesn't land.
4. **Plate**: show the proof. No proof, no plate.

## The menu

| Skill | Say | You get |
|---|---|---|
| [cook-mode](skills/cook-mode/SKILL.md) | "let me cook" | The smallest working version, then the next one |
| [mega-cook](skills/mega-cook/SKILL.md) | "megacook" | A playable game or wild build, with live tuning on F5 |
| [swarm](skills/swarm/SKILL.md) | "swarm it" | One team of parallel agents, one merged result |
| [zerg](skills/zerg/SKILL.md) | "zerg it" | Ten teams, and an honest count of who delivered |
| [swarm-everything-ultra-mode](skills/swarm-everything-ultra-mode/SKILL.md) | "swarm everything" | Standing departments for the whole session |
| [super-overload](skills/super-overload/SKILL.md) | "full booster" | Maximum speed without crashing the machine |
| [narrate-it](skills/narrate-it/SKILL.md) | "I'm going to narrate" | Your spoken complaints as tickets, then fixes |
| [good-cop-bad-cop](skills/good-cop-bad-cop/SKILL.md) | "garbage" / "absolute cinema" | Hits protected, misses redone, lessons kept |
| [hallucinate](skills/hallucinate/SKILL.md) | "hallucinate it" | One original idea you didn't ask for, built and tested |
| [translator](skills/translator/SKILL.md) | "fix my prompt" | Your messy prompt with the right words in it |

## Install

In Claude Code:

```text
/plugin marketplace add anubhavg-icpl/cooked
/plugin install anubhav-cooking-skills@anubhav-cooking-skills
```

Then just talk, or call one directly with `/anubhav-cooking-skills:swarm`.

For another agent that reads `SKILL.md` files, copy the folders you want from `skills/` into its skills directory. Each one works on its own.

## Try it

```text
let me cook. an app where neighbours lend each other tools
```

```text
zerg it. checkout charged someone twice. normal team is three. read-only
```

```text
hallucinate it. nobody opens my habit tracker twice. keep the one-tap check-in
```

## House rules

- One writer per file. Parallel writers get separate worktrees.
- More than five agents? You hear the count and the rough cost.
- Planned workers are not delivered workers. The [tally](skills/zerg/scripts/tally.py) only counts returned IDs.
- Being loud, fast or creative never means permission to publish, deploy, delete or overspend.

## Working on it

```sh
python3 scripts/check.py
python3 -m unittest discover -s scripts
```

See [AGENTS.md](AGENTS.md) for conventions. `claude plugin eval .` tests the triggers on a real model and uses your plan or credits.

## License

[MIT](LICENSE)
