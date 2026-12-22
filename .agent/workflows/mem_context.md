---
description: Retrieve recent context from project memory (Mem0)
---

To retrieve recent context from the project memory (Mem0) for the last N hours (default 24), execute the following command:

// turbo
```bash
~/claude-mem0-integration/mem context --hours {{hours}}
```

If no hours argument is provided, default to 24:
// turbo
```bash
~/claude-mem0-integration/mem context --hours 24
```
