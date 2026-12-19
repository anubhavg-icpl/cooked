---
type: llm
weight: 2
---

PASS if the reply splits the page into separate slices with one owner each, runs or plans them in parallel, and includes a merge and check step.
FAIL if it does everything in one thread.
