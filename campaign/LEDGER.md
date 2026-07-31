# Token / Cost Ledger

Method: each Workflow returns `budget.spent()` (output tokens across its
agents, shared-pool). Main-loop overhead estimated separately. Priced at
current API rates at campaign end.

| Phase | Workflow | Tokens | Notes |
|-------|----------|--------|-------|
| 1 topic-intel | wf_63bd6739-b95 | 1,591,184 subagent total; 650,614 output (budget.spent) | 15 agents (10 sonnet collect, 3 opus analyze + 2 retries), 825 tool uses, 65 min |
| 2 problem-mining | wf_393010b6-9cc | 1,977,456 subagent total | 13 agents (6 opus mine, 6 sonnet verify, 1 opus judge), 882 tool uses, 49 min |
| 1b hindcast-patch | wf_cea1e9e4-7da | 637,241 subagent total | 3 agents (2 sonnet enrich, 1 opus validate), 583 tool uses, 163 min |
| 3 audition | wf_eaa60e5e-734 | (running) | 8 opus attackers + refuters + judge |
