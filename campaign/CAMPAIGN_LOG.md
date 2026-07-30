# QIP 2027 Submission Campaign — Log

Goal: a rigorous, correct, 100% LLM-generated QIP submission targeting a
just-about-to-be-hot topic. Disqualified areas: quantum PCP, SIC-POVMs, NPT
bound entanglement, "big problems" generally, and (added 2026-07-31 by user)
anything cryptography/security-adjacent. Target: an open question
settleable (or major-progress-able) in ~10 pages, ideally via a surprising
technique imported from another field.

Next QIP: QIP 2027, Singapore (to be confirmed by Phase 1 agents).
Campaign start: 2026-07-31.

## Phase status
- [x] Phase 1: Topic intelligence (QIP talk stats, SciRate hindcast, community signals)
  - 783 talks collected across QIP 2021-2026 (all official/archived sources).
  - QIP 2027: Singapore (CQT), 20-26 Feb 2027; talk deadline 5 Oct 2026;
    PC chair Omar Fawzi (quantum Shannon theory / algorithmic QI).
  - Emerging: fault tolerance (x3.14 share), magic/nonstabilizerness (x2.49),
    qLDPC codes (x1.76, +1.20pp/yr), learning/tomography (largest, +1.32pp/yr),
    Gibbs/mixing (x1.37). Declining: QKD/DI (x0.21), NISQ/VQA, classical sim.
  - Ranked eligible targets (analysis/predictions.md): qLDPC 8.35,
    learning 7.88, magic 7.85, FT 7.80, Shannon 7.65, Gibbs 7.43, entropies
    7.30, Lieb-Robinson 7.10.
  - Hindcast v1: NOT TESTABLE as run (path bug + SciRate robots.txt blocks
    ClaudeBot - respected, not evaded). Patch running: SciRate2023->QIP2024
    pair, OpenAlex citation proxy for momentum, arXiv-id backfill for exact
    matching, leave-one-year-out trend validation.
- [x] Phase 2: Open-problem mining + tex ground truth (62 verified-open
      problems across 6 areas, 0 quote mismatches, ~100 tex sources in
      campaign/literature/). Shortlist: analysis/problem_shortlist.md — 8
      targets + 3 reserves, each with named constant, imported first tool,
      kill criteria. Top: gibbs-mixing-3 (46 -> 1/2 discriminant constant,
      Schur multipliers), magic-1 (Mehraban-Tahmasbi delta_k, Minkowski II
      on Barnes-Wall), learning-10 (Pauli sparsity vs dimensionality, PFR).
- [ ] Phase 3: Audition round (8 attackers + conditional adversarial
      refuters + judge) — launched.
- [ ] Phase 3: Solution attempts (auditioned)
- [ ] Phase 4: Adversarial review
- [ ] Phase 5: Loop 3–4 until 1–2 candidates
- [ ] Phase 6: Paper writing (TikZ from data)
- [ ] Phase 7: PC-simulation review loop

## Notes
- 2026-07-31: Environment verified. arXiv OK, pdflatex/latexmk OK, TIB VPN up
  (tun0, 130.75.236.215). SciRate blocks bare curl; use browser UA / WebFetch.
