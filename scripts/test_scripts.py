"""Break a copy of this repo, or the tally input, and expect it to be caught."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check import check

ROOT = Path(__file__).resolve().parents[1]
TALLY = ROOT / "skills/zerg/scripts/tally.py"


class CheckCatches(unittest.TestCase):
    def problems_after(self, file, old, new):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(
                ".git", ".claude", ".claude-flow", ".swarm", "results"))
            text = (copy / file).read_text(encoding="utf-8")
            self.assertIn(old, text)
            (copy / file).write_text(text.replace(old, new), encoding="utf-8")
            return "\n".join(check(copy))

    def test_each_silent_breakage(self):
        zerg = "skills/zerg/SKILL.md"
        cases = [
            (zerg, "name: zerg", "name: zergs", "frontmatter name"),
            (zerg, "'zerging'", "'swarm it'", "already belongs to swarm"),
            (zerg, "Plate", "Finish", "no Plate section"),
            ("skills/swarm/SKILL.md", "# Swarm", "**old-skill**", "unknown skill old-skill"),
            (zerg, "(scripts/tally.py)", "(scripts/gone.py)", "broken link"),
            ("evals/zerg--double-charge/graders/skill-fired.md", "?zerg", "?swarm", "this skill fired"),
            ("evals/negative--small-fix/graders/no-skill-fired.md", "|zerg", "", "must list every skill"),
            ("plugin.json", "0.1.0", "9.9.9", "versions differ"),
        ]
        for file, old, new, expected in cases:
            with self.subTest(expected=expected):
                self.assertIn(expected, self.problems_after(file, old, new))


class TallyRefusesBluffs(unittest.TestCase):
    def run_tally(self, *args):
        return subprocess.run([sys.executable, str(TALLY), *args], capture_output=True,
                              text=True, encoding="utf-8")

    def test_ten_solo_workers_are_zero_groups(self):
        args = [arg for i in range(10) for arg in ("--checked", f"w{i}")]
        self.assertIn("0/10 groups · 10/20 workers", self.run_tally("2", *args).stdout)

    def test_full_headcount_needs_every_group_checked(self):
        args = [arg for i in range(10) for arg in ("--checked", f"a{i}", f"b{i}")]
        self.assertIn("10/10 groups · 20/20 workers delivered · 10× swarm complete",
                      self.run_tally("2", *args).stdout)
        args[0] = "--pending"
        self.assertIn("9/10 groups · 20/20 workers delivered · 10× swarm incomplete",
                      self.run_tally("2", *args).stdout)

    def test_invalid_tallies_are_rejected(self):
        eleven = [arg for i in range(11) for arg in ("--pending", f"w{i}")]
        for args in (["1"], ["2", "--checked", "a", "a"], ["2", "--checked", "a", "b", "c"],
                     ["2", *eleven]):
            with self.subTest(args=args):
                self.assertEqual(self.run_tally(*args).returncode, 2)


if __name__ == "__main__":
    unittest.main()
