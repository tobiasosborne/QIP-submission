# Token / Cost Ledger

Method: each Workflow returns `budget.spent()` (output tokens across its
agents, shared-pool). Main-loop overhead estimated separately. Priced at
current API rates at campaign end.

| Phase | Workflow | Tokens | Notes |
|-------|----------|--------|-------|
| 1 topic-intel | wf_63bd6739-b95 | 1,591,184 subagent total; 650,614 output (budget.spent) | 15 agents (10 sonnet collect, 3 opus analyze + 2 retries), 825 tool uses, 65 min |
| 2 problem-mining | wf_393010b6-9cc | 1,977,456 subagent total | 13 agents (6 opus mine, 6 sonnet verify, 1 opus judge), 882 tool uses, 49 min |
| 1b hindcast-patch | wf_cea1e9e4-7da | 637,241 subagent total | 3 agents (2 sonnet enrich, 1 opus validate), 583 tool uses, 163 min |
| 3 audition | wf_eaa60e5e-734 | 4,901,756 subagent total; 4,236,094 output | 21 agents (8 attack, 12 refute, 1 judge), 1,762 tool uses, 158 min |
| 5 consolidation | wf_aae8c28c-87f | 3,313,773 subagent total; 5,932,533 output (cumulative) | 10 agents (3 xhigh close, 6 re-refute, 1 xhigh select), 1,408 tool uses, 207 min |
| 6 paper | wf_3ed64025-54f | 1,406,250 subagent total; 6,516,838 output (cumulative) | 4 agents (repairs xhigh, litreview, figures, writer xhigh), 498 tool uses, 154 min (incl. network-hiccup survival) |
| 7 pc-review | wf_2ed094fc-112 | ~3.0M subagent (est.) | 14 agents: 10 PC personas (2 rounds) + 2 meta + 2 revise; stopped after round 2 by human instruction |
| novelty re-check | 3 sonnet agents | 165,741 | arXiv channel + citation-graph channel: NO PRIOR PROOF FOUND; web channel failed honestly (search budget exhausted) |

## Totals

- **~85 subagents** across 7 workflow phases + 3 standalone agents
- **≈17M metered subagent tokens**, ~7,500 tool calls
- **14.0 h wall clock**: first agent 2026-07-30 22:44 CEST → final reviewed PDF 2026-07-31 12:36 CEST
- **Estimated API cost at list prices: $700–900** (range $500–1,500; output ≈$400,
  cache-dominated input ≈$300–400, orchestrator ≈$50–100). See README economics section.
