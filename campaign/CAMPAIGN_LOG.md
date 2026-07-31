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
  - Hindcast v2 (supersedes v1 "not testable"): SciRate->QIP VALIDATED -
    40% of SciRate-2023 top-25 became QIP 2024 talks (4x enrichment,
    p=7.9e-5, monotone rank gradient, 29% floor under the reverse-causality
    cut). OpenAlex citation counts REFUTED as predictor (head-to-head 40%
    vs 4% @K=25, Fisher p=0.0046). Trend-slope extrapolation FAILED
    leave-one-year-out (mean baseline wins all 3 held-out years) - use
    recent LEVEL, not slope. Momentum weight stays 0.10; ranking unchanged;
    fault tolerance #4 flagged as slope-driven hence least secure of top 4.
    arXiv ids backfilled: 130/164 (QIP 2025), 125/158 (QIP 2026).
- [x] Phase 2: Open-problem mining + tex ground truth (62 verified-open
      problems across 6 areas, 0 quote mismatches, ~100 tex sources in
      campaign/literature/). Shortlist: analysis/problem_shortlist.md — 8
      targets + 3 reserves, each with named constant, imported first tool,
      kill criteria. Top: gibbs-mixing-3 (46 -> 1/2 discriminant constant,
      Schur multipliers), magic-1 (Mehraban-Tahmasbi delta_k, Minkowski II
      on Barnes-Wall), learning-10 (Pauli sparsity vs dimensionality, PFR).
- [x] Phase 3+4: Audition + adversarial review. 8 attacked; 2 DEAD at kill
      tests (learning-10: trivial bound attained via Jordan-Wigner Majoranas,
      stated in the source paper itself; shannon-entropy-1: predicted
      headline refuted by exact classical counterexample); 3 eliminated
      (magic-1 poster-not-talk; gibbs-mixing-7 wrong operator - symmetric
      sector not Davies-invariant; lieb-robinson-4 thin partial).
      3 SURVIVORS: gibbs-mixing-3 (GCDK 1/2 conjecture PROVED sharp+strict,
      Pick-matrix route, Metropolis counterexample 49/128+3*sqrt(1649)/640;
      all claims confirmed by both hostile refuters), magic-3 (pencil lemma
      + classification confirmed; gap (O): (1,1) stratum of the non-vacuum
      chart), qldpc-ft-2 (min_B N_CCZ(F_1024)=34 vs published 70, C_min(10)
      <=16 = 4.375x overhead cut, verified end-to-end; needs lower bound +
      honest reframe). Verdicts: attempts/audition_verdicts.md.
- [x] Phase 5: Consolidation + final selection. All three survivors
      openness-CLEAR and strengthened. PRIMARY: gibbs-mixing-3 ("Half
      Measures" - sharp 1/2 GCDK constant; conf 0.93; referees: "Fix those
      and I would sign it"; 10 enumerated PC risks, 4 blocking, all
      framing/editorial). BACKUP: qldpc-ft-2 (8 CCZ vs published 70 = 8.75x;
      N_CCZ >= s(s-4)/6 lower bounds; separation theorem). Shelved: magic-3.
      Scoop watch: re-run openness sweep weekly to 5 Oct (conjecture
      verbatim in v2 of 2405.20322; all four authors active).
- [x] Phase 6: Paper written and compiled. "Half Measures: the sharp
      constant 1/2 in the discriminant bound for coherent quantum Glauber
      dynamics". 11pp body / 17pp total, 33 verified refs (62-entry bib
      built, 23 content-verified to file:line), 4 data-generated figures.
      New this round: Prop N' (constructive LCU, full bookkeeping) and
      Prop L (no LCU-family route reaches 1/2). Open items for the owner
      in paper/SUBMISSION_NOTES.md (authorship, arXiv timing, ancillary
      files, weekly scoop watch to 5 Oct).
- [x] Phase 7: PC persona review loop. Round 1: +1,+1,0,0,0 -> MINOR, 20/21 changes
      applied. Round 2 (fresh reviewers): +1,+1,+1,+1,0 -> MINOR, revised and
      recompiled. Loop stopped after round 2 by human instruction; no rejects
      from 10 referees. Novelty re-verified 2026-07-31 (arXiv + citation graph:
      no prior proof; web channel failed honestly). README + AGPL + public repo.

## Notes
- 2026-07-31: Environment verified. arXiv OK, pdflatex/latexmk OK, TIB VPN up
  (tun0, 130.75.236.215). SciRate blocks bare curl; use browser UA / WebFetch.
