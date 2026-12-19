# Anubhav Cooking Skills

A plugin of ten plain-Markdown agent skills. There is no build step.

## Check

```sh
python3 scripts/check.py                    # names, triggers, links, evals, manifests
python3 -m unittest discover -s scripts     # proves the checks catch breakage
claude plugin validate --strict .           # manifest check, needs Claude Code
```

`claude plugin eval .` runs `evals/` against a real model and costs money. Ask first.

## Where things are

- `skills/<name>/SKILL.md`: one skill each. Must work when copied out alone.
- `commands/megacook.md`: `/megacook` shortcut for the `mega-cook` skill.
- `evals/<skill>--<case>/`: prompt plus graders. `negative--*` cases expect no skill.

## Conventions

- Every skill follows prep, cook, taste, plate, and has a **Plate** section that says what proof to show.
- Skills never grant permission to spend past a limit, publish, deploy or delete.
- Write in plain words. No invented quotes, and no quotes from real people.

## Landmines

- **Trigger phrases have one owner.** Single-quoted phrases in a `description` are parsed by `scripts/check.py`. To mention another skill's job there, name the skill without quoting its phrase.
- **Adding or renaming a skill** also means: its eval, both `negative--*` graders, the README table, and any `**skill-name**` references.
- **Version** lives in both `plugin.json` and `.claude-plugin/plugin.json`.
- **`LICENSE` carries the notices of earlier MIT work.** The licence requires them. Don't remove them in a rebrand.
- **`.swarm/` and `.claude-flow/`** hold private session memory. Keep them ignored.
