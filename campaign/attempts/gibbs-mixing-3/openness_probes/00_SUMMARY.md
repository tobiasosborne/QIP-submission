# Openness probe artefacts — `gibbs-mixing-3`, repairs round

**Run:** 2026-07-31, repairs round (`final_v2`). Every row below has a **saved raw
artefact in this directory**. This directory exists because both final referees
recorded that §0 of `final.md` had *no saved artefact for any of its fourteen probes*
(referee 2 §5.2), which made the whole blocking check unauditable.

| # | probe | artefact | result |
|---|---|---|---|
| 1 | arXiv API record for 2405.20322 | `01_arxiv_api_2405.20322.xml` | v2, updated 2026-01-23 |
| 2 | arXiv abstract page, submission history | `02_arxiv_abs_2405.20322.html` | **exactly two versions: v1 Thu 30 May 2024 17:57:04 UTC (71 KB), v2 Fri 23 Jan 2026 16:20:45 UTC (102 KB). No v3.** |
| 3 | Semantic Scholar paper record | `03_s2_paper.json` | `"citationCount": 50` |
| 4 | Semantic Scholar `/citations`, 50 records with titles + dates | `04_s2_citations.json` | 50 citing papers enumerated; **0** titles match `{discriminant, sharp/tight constant, subnormalis*, block-encod*, Glauber}`; newest publication date 2026-07-15 |
| 5 | arXiv author listings, all four authors, newest-first, 60 records each | `05_arxiv_author_{Gilyen_Andras,Chen_Chi-Fang,Kastoryano_Michael,Doriguello_Joao}.xml` | 2026 output listed in `00_RUNLOG.txt`; nothing concerns the discriminant norm or the constant |
| 6 | arXiv:2604.22996 (Leng–Jiang–Lin) full source, downloaded and read | `../../../literature/gibbs-mixing/2604.22996/` (`main.tex`, `appendix.tex`, `refs.bib`), findings in `06b_2604.22996_findings.txt` | **corrects the false §0 row of `final.md` — see below** |
| 7 | local-corpus grep (440 `.tex` files under `campaign/literature`) | `07_local_corpus_grep.txt` | `ADiscBound`/`DiscNormBound` occur **only** in the source's own `main.tex` (twice — the corpus holds two copies of it); 18 papers in the gibbs-mixing corpus cite 2405.20322, none on the lemma |

## The citation count

`final.md` §0 said **47** and explained the difference from the audition's 50 by
"Semantic Scholar's own de-duplication". Both referees got 50; so do I
(`03_s2_paper.json`). **The 47 is withdrawn**: the correct number today is 50, the
raw list is saved in `04_s2_citations.json`, and the de-duplication explanation is
deleted as unsupported. The *conclusion* is unchanged and is now auditable: none of
the 50 titles concerns the discriminant norm, a sharp constant, or block-encoding
subnormalisation.

## The arXiv:2604.22996 row — three assertions in `final.md` §0 were wrong

`final.md` §0 asserted that Leng–Jiang–Lin *"does not bound the discriminant's
operator norm, does not discuss subnormalisation constants, and does not cite
2405.20322 … it is adjacent, not overlapping — and it raises the value of a sharp
norm bound"*. Checked against the actual source (`06b_2604.22996_findings.txt`):

* **It cites 2405.20322.** `refs.bib` entry `gilyen2024quantum`, cited twice in
  `main.tex` (l. 232 and l. 235), both times placing GCDK's sampler inside the class
  the paper is about.
* **It discusses block-encoding subnormalisation.** `appendix.tex` l. 409, l. 410,
  l. 611 (`"B admits a block-encoding with a constant subnormalization factor"`).
* **It does not bound `‖𝗗‖`** — that one assertion is correct — but the inference
  drawn from it was backwards: because their algorithm never block-encodes `𝗗`, the
  existence of their route *lowers*, not raises, the algorithmic value of a sharp
  bound on `‖𝗗‖` for the state-preparation application.

Their Theorem 1 (`main.tex` l. 412–422, verbatim in
`06b_2604.22996_findings.txt`): given a factorisation with `J` jump operators and a
warm start with `|⟨φ|σ^{1/2}⟩|² = Ω(1)`, prepare an `ε`-approximation of `|σ^{1/2}⟩`
with `O(√(J/Δ)·log(1/ε))` queries. `‖𝗗‖` does not appear.

The classes for which they *work out* the block-encodings of the first-order factors
`B^♯, B^♭` are Davies, CKG and DLL (`appendix.tex` l. 85, l. 409, l. 514). GCDK is
cited in the framing of the open problem, not worked out as a case. See §5.2 of
`final_v2.md` for the correct positioning, including the observation (verified in
`final_v2_checks.py` V3) that GCDK's sampler *is* a DLL-template sampler with
weighting function `q(ν) = ½ sech(ν/4)`.

## Verdict

**CLEAR (the conjecture is open).** Unchanged from `final.md`, but now supported by
saved artefacts rather than by prose. Residual blind spot: unindexed or very recent
work; `WebSearch` was budget-exhausted in both rounds.
