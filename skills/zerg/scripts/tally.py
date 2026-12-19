#!/usr/bin/env python3
"""Count returned zerg workers per group, so the headcount can't be bluffed.

Input is the host's real worker IDs. The script only counts them; it can't tell
whether an ID is genuine or its work useful. Stdlib only, because it runs on
whatever machine the skill is installed on. Exit 2 means an invalid tally.
"""

import argparse

GROUPS = 10


def tally(size, checked, pending):
    """One inner list per group. Pending means returned but not cross-checked."""
    if size < 2:
        raise ValueError("A team needs at least two workers.")
    if len(checked) + len(pending) > GROUPS:
        raise ValueError("Expected at most ten groups.")
    seen = set()
    for group in checked + pending:
        if len(group) > size:
            raise ValueError("A group has more workers than its team size.")
        for worker in group:
            # A repeated ID means one worker is being counted twice.
            if not worker.strip() or worker in seen:
                raise ValueError("Each worker needs a unique, nonempty ID.")
            seen.add(worker)
    complete = sum(len(group) == size for group in checked)
    status = "complete" if complete == GROUPS else "incomplete"
    return (f"{complete}/{GROUPS} groups · {len(seen)}/{GROUPS * size} workers "
            f"delivered · 10× swarm {status}")


def main():
    parser = argparse.ArgumentParser(description="Count returned zerg workers per group.")
    parser.add_argument("size", type=int, help="workers in one normal team")
    parser.add_argument("--checked", nargs="+", action="append", default=[], metavar="ID",
                        help="one group whose evidence was checked together")
    parser.add_argument("--pending", nargs="+", action="append", default=[], metavar="ID",
                        help="one group still waiting for its joint check")
    args = parser.parse_args()
    try:
        print(tally(args.size, args.checked, args.pending))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
