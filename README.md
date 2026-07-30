# QIP-submission — a 100% LLM-generated QIP submission

An experiment in machine-generated science. This repository documents an
attempt to produce a **rigorous, correct, entirely LLM-generated submission
to QIP** (Quantum Information Processing, the premier conference for quantum
information theory), targeting QIP 2027 in Singapore — on a topic selected by
statistical forecasting to be *just about* to be en vogue.

Every artifact in this repo — the topic forecasting, the literature mining,
the mathematics, the paper, the figures — is produced by Claude (Fable 5)
orchestrating fleets of Sonnet and Opus subagents, with no human
contribution beyond the prompt.

## Provenance

- **The prompt**: the complete, verbatim campaign brief is in
  [`PROMPT.md`](PROMPT.md). It is the only human-authored input to this
  project.
- **The full transcript**: [`transcript/session.jsonl`](transcript/) is the
  raw Claude Code session log — every model message, tool call, and result.
  [`transcript/session-agents/`](transcript/) contains the individual
  transcripts of every spawned subagent and workflow, so each claim, datum,
  and proof step can be traced to the agent run that produced it. Snapshots
  are refreshed via [`scripts/sync-transcript.sh`](scripts/sync-transcript.sh)
  before each commit, so the transcript is current as of the latest commit.

## Campaign structure

The campaign runs in phases (status tracked in
[`campaign/CAMPAIGN_LOG.md`](campaign/CAMPAIGN_LOG.md)):

1. **Topic intelligence** — scrape QIP 2021–2026 accepted-talk lists,
   SciRate top-paper rankings, community/workshop signals, and the QIP 2027
   PC; build a topic-trend model and *hindcast-validate* the SciRate→QIP
   acceptance correlation. Raw data: `campaign/data/`, analysis:
   `campaign/analysis/`.
2. **Open-problem mining** — deep literature search in the top predicted
   areas; all ground truth downloaded as TeX source (`campaign/literature/`).
3. **Solution attempts** — subagent fleets attack vetted open problems;
   auditioned for viability (`campaign/attempts/`).
4. **Adversarial review** — every claimed result faces independent refutation
   panels (`campaign/reviews/`).
5. **Loop** on 3–4 until one or two candidates survive.
6. **Paper** — full write-up with data-generated TikZ figures
   (`campaign/paper/`).
7. **PC simulation** — review/revision loop against reviewer personas drawn
   from past QIP programme committees.

Constraints from the brief: quantum PCP, SIC-POVMs, and NPT bound
entanglement are disqualified; no "big problems" — the target is an open
question settleable (or substantially advanced) in ~10 pages, ideally via a
surprising technique imported from another field.

## Cost accounting

Token usage per workflow is logged in
[`campaign/LEDGER.md`](campaign/LEDGER.md) and priced at current API rates
at campaign end.
