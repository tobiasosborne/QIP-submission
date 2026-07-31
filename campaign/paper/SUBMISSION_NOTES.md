# SUBMISSION NOTES — QIP 2027 primary submission

**Paper:** `campaign/paper/main.tex` → `main.pdf`
**Source of mathematical truth:** `campaign/attempts/gibbs-mixing-3/final_v2.md` (v2, repairs round).
Where anything here or in the paper disagrees with `final_v2.md`, `final_v2.md` wins.
**Build:** `cd campaign/paper && latexmk -pdf main.tex` — compiles clean (zero errors, zero
overfull/underfull boxes, zero undefined citations or references, zero unresolved `\cref`).

---

## 1. Title, and the pun spelled out

**Chosen: candidate 1 of `final_selection.md` §3.4.**

> **Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum Glauber
> dynamics**

The joke is doubled, and both halves are load-bearing:

1. **Literally a half.** The paper's entire content is the number `½`: we prove
   `‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖`, and we prove that `½` is optimal for every `d ≥ 2` and never
   attained. The title states the result.
2. **Idiomatically, "no half measures".** A *half measure* is a partial, hedged, unsatisfying
   answer. This paper refuses one in the direction that matters — the constant is not improved by
   an unspecified factor, it is *closed*: `κ(d) = ½` exactly, nobody can ever do better — while
   being scrupulously honest about the direction where a half measure is all we have (the
   downstream gain is a **certificate**, not a circuit; §5.3, §5.4, §6 all say so in the same
   paragraph as the claim).

A third resonance, for the talk: the *discriminant* is the object whose norm is halved-and-a-bit,
and `S_c` is literally a "half" of the Glauber filter (`S^± = ½I ± S`).

**Not chosen.** "Taking Your Pick" (candidate 2) is the better arXiv-listing title if the campaign
owner wants the technique in the title — Pick matrices, and you get two proofs to pick from — and
it is the recommended fallback if a referee complains the current title is not descriptive enough.
"Discriminating Taste" (candidate 3) reads as a put-down of Metropolis dynamics, which is exactly
the over-claim §7 is written to avoid; dropped.

Per the brief, the title contains **no** "722" and no "10³".

---

## 2. Page count and physical layout

| item | value |
|---|---|
| **Body, title page through end of §8 (Open problems)** | **11 pages** (budget 10 ± 1) ✔ |
| References (33 entries, `plainnat`) | pp. 12–13 |
| Appendix A (second proof, `L²(0,∞)` route) | p. 14 |
| Appendix B (Proposition N's proof + the explicit LCU behind Proposition N′) | pp. 14–16 |
| Appendix C (verification record; Figures 3–4; Table 1) | pp. 16–17 |
| **Total** | **17 pages** |
| Abstract | **12 typeset lines** (cap: 12) ✔ |
| Introduction | one page of text (bottom of p. 1 + p. 2) ✔ |
| Figures | 4 (2 in the body, 2 in Appendix C) |
| Tables | 1 (Appendix C) |

**Class/packages as specified:** `article`, 11pt, a4paper; `amsmath/amsthm/amssymb`, `microtype`,
`hyperref` with all links in the house petrol blue `RGB 31,78,100`, `cleveref`, `natbib` +
`plainnat`, `pgfplots` with the four figure bodies `\input` from `figures/*_body.tex`.

**Figure placement — a decision the owner may want to revisit.** The page budget does not fit four
figures in an 11-page body. In the body, where they carry argument weight, are:

* **Fig. 1 (§6)** — the certified window on GCDK's own Pauli-lattice model: the money figure, and
  it sits in the section a referee attacks hardest;
* **Fig. 2 (§7)** — Glauber vs Metropolis, and the only place the three-significant-digit
  Metropolis suprema and their error bars now live (the corresponding table was folded into the
  caption to save a page).

Moved to Appendix C (corroboration, referenced from §3 and §7):

* **Fig. 3** — the two detailed-balance filters and the `λ_min` of the Pick matrix (the conceptual
  picture of the whole paper);
* **Fig. 4** — the exact two-level extremal family and the 60-digit deficit.

*If the venue's format allows a 12-page body, promote Fig. 3 into §3, immediately after the proof:
it is the picture that makes the one-page proof legible from the back of the room.* The figures'
in-plot annotations now use `\ref`, so they follow the paper's theorem numbering automatically —
do **not** replace them with hardcoded numbers.

**Numbering.** Theorem 1 (the conjecture), Theorem 2 (optimal, not attained; `κ(1)=1/8`),
Theorem 3 (rectangular), Theorem 4 (`‖𝗗‖ ≤ ¼‖𝗧‖+‖𝒯†[I]‖`), Corollary 5 (spectral localisation,
GCDK's facts), Theorem 6 (query cost, scoped), Theorem 7 (`‖𝗗‖ = n` at `β = 0`), Theorem 8 (Pick
criterion fails for Metropolis), Theorem 9 (exact 2×2 witness); Lemmas 1–2; Propositions N, N′, L;
Lemma 1′ (appendix). The dossier's "Theorem 6′" was renumbered to Theorem 7 to avoid reading as a
variant of Theorem 6.

---

## 3. Referee-risk checklist — every item of `final_selection.md` §4, and where it is answered

Items 1–4 were blocking; 5–12 were hygiene the referees said would cost the paper trust.

| # | risk | where it is addressed in the paper |
|---|---|---|
| 1 | **"every route" quantifier is false** (Leng–Jiang–Lin prepare `\|√ρ⟩` without ever block-encoding `𝗗`) | Theorem 6 is titled *"cost, for routes through a given block-encoding"*; item (3) says "routes that consume the given block-encoding `U`"; an italic **scope warning box immediately under the theorem** names LJL; §5.5 is a dedicated positioning subsection ending in the mandated honest sentence ("our results say *nothing* about the cost of the walk-free route"); the abstract says "for routes consuming a block-encoding of `𝗗`". The phrase "every QSVT/QPE/adiabatic route" appears nowhere. The Szegedy sentence is split as required: GCDK's *literal* subnormalisation-free question remains open (§5.5 last sentence), which is **not** the claim that no quadratic gap speed-up is known. |
| 2 | **`≈10³` is a constant GCDK never claimed; its low end was wrong** | §5.2 paragraph *"The published constant, made explicit"*: "GCDK write `O(·)`; **they never claimed a constant**. Everything here is **our reconstruction**…"; five readings in Eq. (13) with `C_pub = 647.90 … 1243.68`, R0 built on GCDK's own `prop:TruncatedIntegral` (l. 1971, used by them at l. 1407); the quoted value is always the **bracket** `≈650–1250`, spread factor 1.92, "never a single number". The abstract carries "our reconstruction of an `O(·)` they never claimed, is ≈650–1250". No bare `1.5·10³` anywhere (`grep` clean). |
| 3 | **Certificate vs circuit** | §5.3 in full: Proposition N′ (the LCU written out, with ancilla and error bookkeeping, Appendix B), Proposition L (the time-average LCU is subnormalisation-neutral, so the family stops at `Θ(log)`; `Ω(log² d)` on GCDK's own Kwapień witness), and the boxed **"Consequence, stated here and repeated with every downstream claim"** including the amplification argument (`Θ(α′/α)` queries exactly cancel the gain). Repeated at Theorem 6(2) ("not constructive"), in §6 ("Every row is a certificate; only one is constructive"; "a comparison of two certificates … *not* a statement that any circuit got faster"), in the Fig. 1 caption, and in the abstract ("certificate against certificate … which we do not build"). |
| 4 | **`Θ(n)` from `n ≤ 4`; `η⁻¹` silently dropped** | Theorem 7 proves `𝗗 = ¼𝗧 − (3n/4)I` and `‖𝗗‖ = n` **exactly** at `β = 0` in four lines, giving `Ω(n)` as a theorem; §6 *"What is `Θ(n)`, and what is not"* states that what is `Θ(n)` is the **factor `α/Δ`**, not the total cost, and that `η = exp(−Θ(β²n))` for the natural start `\|Ω⟩`. The sentence `Õ(n log n) → Θ(n)` does not appear in the abstract. |
| 5 | **Metropolis "normalisation effect" sentence was wrong** | §7 leads with the *method* failing (Theorem 8, exact, inside the square case), then Theorem 9. The scale-free paragraph keeps `K(γ_G) = 4` vs `K(γ_M) ≈ 1.1` as "a correct arithmetic observation and no more", and states explicitly that it does **not** explain the excess: (Ma) has `H=0` value exactly `½` and supremum `≈0.62`, so the ≈24 % excess is genuine. The deleted sentence is absent. |
| 6 | **Over-precision; "saturates"** | Three significant digits with error bars everywhere (Fig. 2 caption: `0.584±0.000` (spread `1.3·10⁻⁷`), `0.62±0.04`, `0.621±0.005`, `0.62±0.02`; `K(γ_M) = 1.090±0.000, 1.12±0.02, 1.11±0.03, 1.12±0.03`), with the bars defined as the spread of five independent batch maxima — "optimiser convergence, not statistics". "Flat within the convergence spread … evidence and not a proof". The word "saturat*" appears nowhere (`grep` clean). |
| 7 | **Imported facts presented as ours** | Corollary 5 opens *"The facts `𝗗 ⪯ 0`, `𝗗\|√ρ⟩ = 0` and `spec(ℒ) = spec(𝒟)` are GCDK's, not ours [11, l. 1369]"*. Theorem 4 is followed by **"Attribution, said out loud"**: the `¼‖𝗧‖` term is GCDK's step at l. 2180–2182 (quoted), the dilation is theirs at l. 2184, *"only the ½ is new"*. Proposition N is built on their `eq:ScD`; Proposition L on their `Ω(log d)` witness; §6 on their gap bound. |
| 8 | **"tight on physical instances"** | §6: *"These windows are **on the instances tested**, not on 'physical instances'"*, over the widened 112-instance study (4 Hamiltonian families × 7 values of `β` × `n ≤ 4`), windows `[0.267, 0.764]`, `‖𝗗‖/n ∈ [1.000, 2.864]` — which contain the hostile referee's fresh instances. |
| 9 | **§6.1(c) non-sequitur** | Deleted. Open Problem 1 now says only that GCDK's *block decomposition* appears to go through for the multiplier `e^{−\|ν\|/4}`; no contraction-of-the-outer-map inference. Proposition L states the general reason such an inference fails. |
| 10 | **§4.2 over-reach on what carries the constant** | §6, last paragraph: *"Exactly one numbered statement of [11] carries the constant — the corollary at l. 2172 — plus one informal remark (l. 1091)."* l. 588–605 and l. 692–695 are cited only as GCDK's algorithmic plan and Szegedy question, never as constant-carrying. |
| 11 | **Provenance hygiene** | Appendix C is the verification record: exact/symbolic checks (Pick identity for `n = 2,3,4,5`; 3 400 exact-rational samples over `10^{±24}`; `500/500` definite), the two independent hostile reimplementations (3 600 and 1 500 samples), the falsification programme (`>4·10⁵` instances, largest excess one ulp), GCDK's own `Ω(log d)` witness to `d = 1025` (Table 1), and the two-implementation cross-check quoted with its now-unrestricted scope (`8.3·10⁻¹⁷` for energy spreads `1…800`, i.e. through the near-extremal regime). Bibliography provenance is `provenance_table.md` (every entry verified against arXiv/Crossref on 2026-07-31). |
| 12 | **Scoop watch** | External risk, not a text item — see §4 below. |

Two further points a QIP referee is likely to raise, pre-empted in the text:

* *"Is the improvement real if the published constant is only implicit?"* — answered head-on in
  §5.2 *"The observation that reframes the contribution"*: under **every** reading, route (N)
  beats route (G) only above `ln(1+β‖H‖) > 4.07·10³` (R0) or `> 6.03·10³` (R2), so the published
  constant-free bound is never quantitatively better than the elementary bound it replaces in any
  conceivable physical regime. The defensible headline is therefore *first bound that is
  simultaneously `β‖H‖`-independent and quantitatively useful*, not `≈10³ → 1`.
* *"Does the `½` transfer to Metropolis, as GCDK's remark suggests?"* — §7: nothing GCDK wrote is
  contradicted (their lemma asserts `O(·)`, their conjecture is about `S⁻`); the correct statement
  is *"the conjectured constant does not transfer verbatim"*, the load-bearing reason being that
  the **method** provably fails (Theorem 8), with the exact witness `49/128 + 3√1649/640 > ½`
  (Theorem 9) as the only certified point above `½`.

---

## 4. What the campaign owner must decide before submission

1. **Author list and order.** `\author{[anonymized for review]}` is a placeholder — the paper
   deliberately does not name anyone. Decide the list, the order, affiliations, funding
   acknowledgements, and whether the QIP submission is anonymous (QIP normally is *not*; if it is
   not, replace the line before upload). Also decide the acknowledgement of the two hostile
   referee passes, whose independent reimplementations are cited throughout Appendix C.
2. **arXiv category:** primary **quant-ph**. Recommended cross-lists: `math.OA` (the Pick/Schur
   machinery and the `L²(0,∞)` cogenerator remark) and optionally `math-ph`. Post to arXiv
   *before* the QIP deadline only if the scoop watch (item 4) is clean that week; the conjecture is
   verbatim in the current v2 of arXiv:2405.20322 and four active authors could close it.
3. **Supplementary material.** The arXiv version should carry the exact-arithmetic verification
   suite (`final_exact_checks.py` X1–X6, `final_v2_checks.py` V1–V6, `final_metropolis*.py`,
   `final_constants_v2.py`) plus the `openness_probes/` dumps. Decide whether to include them as
   an ancillary tarball; Appendix C references them generically ("a fixed-seed script archived with
   this submission"), so no text change is needed either way.
4. **Weekly scoop watch — the only live external risk.** Re-run to 5 Oct and once more in the
   submission week: (a) the arXiv listing for a v3 of 2405.20322; (b) the four authors' listings
   (Gilyén, Chen, Doriguello, Kastoryano); (c) the Semantic Scholar citation set (50 as of
   2026-07-31); (d) an alphaXiv/recency sweep for "discriminant", "sharp/tight constant",
   "subnormalisation". Log to `campaign/attempts/gibbs-mixing-3/openness_log.md`. **If it fires:**
   promote `qldpc-ft-2` per `final_selection.md` §2 and keep Open Problems 1–2 (the sharp
   Metropolis constant; the Nevanlinna–Pick characterisation of admissible weights) as the pivot
   inside Gibbs mixing.
5. **Talk vs listing title.** If the PC prefers descriptive titles, swap to candidate 2 ("Taking
   Your Pick: Pick matrices, Cauchy kernels, and the optimal discriminant bound for quantum Gibbs
   samplers"). The body needs no other change.
6. **Two forward references to appendix figures** (§3 and §7 point at Fig. 3 in Appendix C). If
   the venue allows 12 body pages, promoting Fig. 3 removes them — see §2 above.
7. **Line-number citations.** All attributions to GCDK are to line numbers in the LaTeX source of
   arXiv:2405.20322**v2** (23 Jan 2026), flagged in footnote 1 on p. 1. If a v3 appears, every one
   of those line numbers must be re-checked (they are listed in `provenance_table.md` §A).
