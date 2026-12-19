#!/usr/bin/env python3
"""The repo's one check: python3 scripts/check.py [root]. Exit 1 on any problem.

Free, offline, stdlib only (no YAML package), so frontmatter must stay simple
`key: value` lines. Guards what breaks silently when skills change:
  - names match folders, and manifests agree on name and version
  - each quoted trigger phrase has ONE owner, so two skills never compete for it
  - **skill-name** references and relative links resolve
  - every skill has a trigger eval, and negative evals watch every skill
"""

import json
import re
import sys
from pathlib import Path

PLUGIN = "anubhav-cooking-skills"
MAX_DESCRIPTION = 1024  # Agent Skills spec limit
MANIFESTS = ("plugin.json", ".claude-plugin/plugin.json")
# Opening quote follows a space, closing quote precedes punctuation, so the
# apostrophes in 'you're fired' or "Anubhav's" don't end or start a phrase.
PHRASE = re.compile(r"(?<= )'(.+?)'(?=[ ,.;:]|$)")


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return {}, text
    pairs = (line.split(":", 1) for line in match[1].splitlines() if ":" in line)
    return {key.strip(): value.strip().strip('"') for key, value in pairs}, match[2]


def check_skills(root, names):
    problems, owners = [], {}
    for name in names:
        path = root / "skills" / name / "SKILL.md"
        if not path.is_file():
            problems.append(f"{name}: missing SKILL.md")
            continue
        meta, body = frontmatter(path.read_text(encoding="utf-8"))
        description = meta.get("description", "")
        if meta.get("name") != name:
            problems.append(f"{name}: frontmatter name is {meta.get('name')!r}")
        if not 0 < len(description) <= MAX_DESCRIPTION:
            problems.append(f"{name}: description is {len(description)} chars")
        if "Use when" not in description:
            problems.append(f"{name}: description has no 'Use when'")
        if not re.search(r"^## .*Plate", body, re.M):
            problems.append(f"{name}: no Plate section saying what proof to show")
        for phrase in PHRASE.findall(description):
            owner = owners.setdefault(phrase.lower(), name)
            if owner != name:
                problems.append(f"{name}: trigger '{phrase}' already belongs to {owner}")
        for ref in re.findall(r"\*\*([a-z]+(?:-[a-z]+)+)\*\*", body):
            if ref not in names:
                problems.append(f"{name}: refers to unknown skill {ref}")
    return problems


def check_links(root):
    problems = []
    docs = [*root.glob("*.md"), *root.glob("skills/**/*.md")]
    for doc in docs:
        for link in re.findall(r"\]\(([^)#]+)", doc.read_text(encoding="utf-8")):
            if not link.startswith("http") and not (doc.parent / link).exists():
                problems.append(f"{doc.relative_to(root)}: broken link {link}")
    return problems


def check_evals(root, names):
    problems = []
    for name in names:
        graders = [g.read_text(encoding="utf-8")
                   for g in root.glob(f"evals/{name}--*/graders/skill-fired.md")]
        if not graders or any(f'?{name}"' not in text for text in graders):
            problems.append(f"{name}: no eval that checks this skill fired")
    negatives = list(root.glob("evals/negative--*/graders/*.md"))
    if not negatives:
        problems.append("evals: no negative cases")
    for grader in negatives:
        watched = re.search(r"\?\(([^()]+)\)\"'", grader.read_text(encoding="utf-8"))
        if not watched or set(watched[1].split("|")) != set(names):
            problems.append(f"{grader.relative_to(root)}: must list every skill")
    for case in root.glob("evals/*--*"):
        if not (case / "prompt.md").is_file():
            problems.append(f"{case.relative_to(root)}: missing prompt.md")
    return problems


def check_manifests(root):
    problems = []
    data = [json.loads((root / rel).read_text(encoding="utf-8")) for rel in MANIFESTS]
    market = json.loads((root / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    if {item["name"] for item in [*data, market, *market["plugins"]]} != {PLUGIN}:
        problems.append(f"manifests: every name must be {PLUGIN}")
    if len({item["version"] for item in data}) != 1:
        problems.append("manifests: versions differ")
    return problems


def check(root):
    names = sorted(path.name for path in (root / "skills").iterdir() if path.is_dir())
    return (check_skills(root, names) + check_links(root)
            + check_evals(root, names) + check_manifests(root))


if __name__ == "__main__":
    found = check(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
    print("\n".join(found) or "Cooked. All checks passed.")
    sys.exit(bool(found))
