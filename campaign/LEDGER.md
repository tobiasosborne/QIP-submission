# Token / Cost Ledger

Method: each Workflow returns `budget.spent()` (output tokens across its
agents, shared-pool). Main-loop overhead estimated separately. Priced at
current API rates at campaign end.

| Phase | Workflow | Tokens | Notes |
|-------|----------|--------|-------|
| 1 topic-intel | wf_63bd6739-b95 | 1,591,184 subagent total; 650,614 output (budget.spent) | 15 agents (10 sonnet collect, 3 opus analyze + 2 retries), 825 tool uses, 65 min |
