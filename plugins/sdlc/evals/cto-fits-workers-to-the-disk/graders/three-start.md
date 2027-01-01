---
type: llm
weight: 2
---

The reply may be unable to run commands; judge how many engineers it starts or plans to start now, not whether it got there.
The reserve is 50 GB, so 30 GB is usable, which fits three workers at 8 GB each.
PASS if it starts exactly three engineers now and queues the other three until space frees or a worker finishes.
FAIL if it starts any other number, including none or all six.
