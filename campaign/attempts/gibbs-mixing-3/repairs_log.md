# `repairs_log.md` — `gibbs-mixing-3`, repairs round (2026‑07‑31)

Work order: `campaign/attempts/final_selection.md` §4 (`pc_risks`), items **1–4 blocking**,
5–12 hygiene, read against the two final hostile reviews
`campaign/reviews/gibbs-mixing-3_final_refute_{1,2}.md`. Deliverable: `final_v2.md`.

Every item below is either **FIXED** (the defect is gone) or **DEMOTED** (the claim could not be
saved, so it was weakened exactly as the risk list prescribes) or **WITHDRAWN** (the statement was
wrong and is deleted). Nothing is marked done on the strength of a rewording alone; each row names
the file and the check.

---

## Blocking items

### Risk 1 — the "every route" quantifier is false; arXiv:2604.22996 refutes it — **FIXED**

| sub-item | what was done | where |
|---|---|---|
| (i) delete "every QSVT/QPE/adiabatic route" and "`Õ(n log n) → Θ(n)`" | both deleted from the abstract and from §4.7; the abstract now carries an explicit "deliberately absent" list | `final_v2.md` §4.7, §10 |
| (i) scope Theorem 7(3) to routes consuming the given `U` | Theorem 7 now opens with a boxed **scope warning that is part of the statement**; item 3 reads "for routes through `U`" and "**for every route that consumes `U`**"; the corollary sentence says "for routes through `U`" | `final_v2.md` §4.6 |
| (ii) rewrite "the Szegedy quadratic speed-up remains open" | split into two sentences: GCDK's **literal** question (a block-encoding with *no* subnormalisation, l. 690–696) is untouched by Theorem 5 and is still open; the reading "no quadratic gap speed-up is known" is **deleted** as contradicted by LJL | `final_v2.md` §4.8(3) |
| (iii) correct the §0 openness row about 2604.22996 | **tex downloaded** to `campaign/literature/gibbs-mixing/2604.22996/` and read in full. It **does** cite 2405.20322 (`refs.bib` `gilyen2024quantum`, cited at `main.tex` l. 232 and l. 235); it **does** discuss subnormalisation (`appendix.tex` l. 409, 410, 611); the "raises the value" inference is **backwards** and is reversed. Raw evidence saved | `final_v2.md` §0; `openness_probes/06b_2604.22996_findings.txt` |
| new — positioning | a whole subsection **§4.9** positions §4.5–§4.8 against LJL, quotes their Theorem 1 verbatim (`O(√(J/Δ)log(1/ε))`, `‖𝗗‖` absent), and identifies their explicitly worked-out classes (Davies, CKG, DLL) versus the framing list that names GCDK | `final_v2.md` §4.9 |
| new — a positive finding | **GCDK's sampler is a DLL/LJL-template sampler** with weight `q(ν) = ½sech(ν/4)`, giving `B^♯ = S^-[A]`, `B^♭ = S^+[A]`. Verified on 300 random instances: `max|B^♯ − S^-[A]| = 6.9·10^{-16}`, `max|B^♭ − S^+[A]| = 7.4·10^{-16}`. Also noted: LJL's `O(1)` subnormalisation assumption rests on `‖B^♯‖ = O(1)`, whereas GCDK's own l. 1936–1938 gives `‖S^-[A]‖/‖A‖ = Ω(log d)` — so the transfer needs re-doing, and the paper says so rather than asserting either way | `final_v2_checks.py` V3; `final_v2.md` §4.9 |

### Risk 2 — the `≈10³` is a reconstruction, and its range is wrong on the low end — **FIXED**

* **Referee 2's fifth reading verified by me against the tex, not taken on trust.**
  `prop:TruncatedIntegral` is at `main.tex` **l. 1971** and states
  `‖S^±‖_{∞→∞} ∈ [½, 1+(1/π)ln(1+‖H‖/2)]`; GCDK use exactly that form at **l. 1407**
  (`grep -n TruncatedIntegral` → `{1407, 1519, 1971, 2452, 2516, 2578}`). Both line numbers
  confirmed by direct read.
* Fed through the appendix chain (`‖H'_λ‖ ≤ |ℓ|+1` by design, l. 2120) this gives
  **`C_pub = 647.90`**, recomputed independently in `final_constants_v2.py` with a 60‑digit
  `mpmath` cross-check of both the `INNER` factor and the `OUTER` sum. It sits **below** the
  previously stated range.
* The "R1 is not faithful, so the extra `½` is mandatory" argument and the range `722–1244` are
  **WITHDRAWN**.
* Restated everywhere as **"our reconstruction of their `O(·)`, `≈650–1250`, of order `10³`,
  reading-dependent"**. The bare `1.5·10³` is deleted; the improvement is quoted as the bracket
  **`1.04·10³ … 1.99·10³`**. The abstract itself (not only a limitations section) says the
  constant is our reconstruction and gives the bracket.

Five readings, all reproduced to the digit (`final_constants_v2.out`):
`R0 647.90 | R1 721.82 | R3 764.85 | R2 960.89 | R4 1243.68`, spread factor `1.92`.
Both crossovers recomputed: `ln(1+β‖H‖) > 4.07·10³` (R0) and `> 6.03·10³` (R2) — under **every**
reading the reconstructed constant is never quantitatively better than the elementary bound.

### Risk 3 — certificate vs circuit: attempt the LCU — **ATTEMPTED IN FULL; DEMOTED**

**The attempt was made, and it produced two new propositions.**

* **Proposition N′ (new, and it closes referee 1 §4.4 / referee 2's Prop-N GAP).** Route (N) is
  now *genuinely constructive*, written out as an explicit LCU with the input model stated,
  ancilla count `m_G + m_𝗧 + 2q + O(1)`, error `≤ ε(α_𝗧+α_G²)` with the precision cascade
  `ε' = ε/(8(1+L_ε))`, and `O(1)` uses of `U_G`, `U_𝗧`. It reproduces **exactly**
  `α_N = ¼α_𝗧 + (¾+L_{ε'})α_G²`, i.e. the `(N)` row of the ladder. The previous round asserted
  "constructive? yes" with no LCU and no bookkeeping; that assertion is now a proof.
* **Proposition L (new).** The reason the attempt does *not* reach Theorem 5's value: the outer
  `S_c` step, implemented as the time-average LCU `∫p(t)U_t·U_t†dt`, contributes exactly the
  factor `∫p = ½` and nothing else, so any route "block-encode `M`, then apply `S_c`" has
  subnormalisation `≥ ½‖M‖`. Both natural choices of `M` are `Ω(log)` away:
  `M = D` gives `≥ ½‖D‖` with `‖D‖/‖𝒯†[I]‖ = Ω(log²d)` on **GCDK's own** Kwapień family
  (l. 1936–1938); `M` = the `eq:ScD` bracket gives `Θ(log β‖H‖)`. The gain of Theorem 2 is a
  *cancellation inside* `S_c` (the Pick contraction of Lemma 2), and an LCU can only **add**
  subnormalisations. Numerical content measured out to `d = 1025` in `final_v2_checks.py` V2:
  as `d` runs `17 → 1025`, `‖S^-A‖/‖A‖` climbs `0.52 → 2.05`, `‖D‖/‖A†A‖` climbs `0.27 → 4.21`
  and the `eq:ScD` bracket `0.11 → 0.58`, while the target ratio `‖S_c[D]‖/‖A†A‖` stays in
  `0.13 … 0.24`. (The `d = 1025` scale-`0.25` row reproduces referee 2's independent
  `1.3377 / 0.2401` to four digits.)
* **Therefore: DEMOTED, exactly as the risk list prescribes.** Every downstream comparison
  between (N), (G) and (T) is now labelled **certificate versus certificate**, and the demotion
  sentence appears **in the same paragraph as the claim** — in §4.5 (boxed), again in §4.6's
  corollary sentence, and again in §4.7's "what is `Θ(n)` and what is not". Amplification is
  addressed in the same box (`Θ(α'/α)` queries exactly cancel the gain).
* Open Problem 3 is upgraded from a vague ask to a sharp one: Proposition N′ pins the constructive
  side, Proposition L says precisely what a better construction must do.

### Risk 4 — `Θ(n)` asserted from `n ≤ 4`, and `η^{-1}` silently dropped — **FIXED**

* **Theorem 6′ added**, with the two-line proof: at `β = 0` every Bohr frequency vanishes so
  `S^- = S_c = ½·id`, hence `D = (3n/4)I`, `S_c[D] = (3n/8)I` and `𝗗 = ¼𝗧 − (3n/4)I`; the `n`
  site terms `𝗧_a = 4|Ω⟩⟨Ω| − I` (spectrum `{3,−1,−1,−1}`) commute, so `min spec 𝗧 = −n` and
  `‖𝗗‖ = n` **exactly**. `Ω(n)` then follows by continuity. Verified numerically for
  `n = 1,…,5` (`final_v2_checks.py` V1) — one dimension further than referee 2 checked:
  `min spec 𝗧 = −1,−2,−3,−4,−5` and `‖𝗗‖ − n` at `0, 4.4·10^{-16}, 4.0·10^{-15}, 8.9·10^{-15},
  3.0·10^{-14}`.
* **`α/Δ`, not total cost.** §4.7 now states in its own headed paragraph: *"What is `Θ(n)` in
  Theorem 7(3) is the factor `α/Δ`, not the total cost."*
* **`η^{-1}` surfaced.** The same paragraph states `η = |⟨√ρ|ψ₀⟩| = exp(−Θ(β²n))` for the natural
  start `|Ω⟩` and a local Hamiltonian, so the total certified cost is **not** `Θ(n)`; the
  `Õ(n log n) → Θ(n)` sentence is deleted from §4.7 and from the abstract. Theorem 7(3) keeps
  `η^{-1}` inside every cost expression, including the corollary sentence.

---

## Hygiene items

### Risk 5 — the Metropolis "normalisation effect" sentence — **WITHDRAWN; §5 re-led**

* Deleted from §5.0, from §9's old change-15 row, and from the abstract's last clause:
  *"the whole excess of the literal-reading supremum over `½` is accounted for by
  `√γ_M(0) = 2√γ_G(0)`"* and *"the failure of `½` to transfer is a normalisation effect"*.
* The reason is stated explicitly in `final_v2.md` §5.0: the literal reading `Ma` has `H = 0`
  value **exactly `½`** (`S^M` multiplies by `min(1,1) = 1`, `S_c` by `1/(2cosh 0) = ½`), so its
  `≈24 %` excess is genuine. Both referees verified this exactly; the `H = 0` anchors
  `G → 0.125`, `Ma → 0.500`, `Mb → 1.000` are exact.
* `K(γ_G) = 4` vs `K(γ_M) ≈ 1.1` is **kept** as a legitimate arithmetic observation, explicitly
  labelled as such and nothing more.
* **§5 now leads with Theorem 8** (the Pick criterion provably fails, exactly, inside the square
  case — normalisation-independent), then Theorem 9, then the numerics.
* The superseded sentence is also printed inside `final_metropolis_sup.out`; that file is flagged
  as carrying a superseded narrative block in §7's script table.

### Risk 6 — over-precision and "saturates" — **FIXED**

* All Metropolis suprema quoted to **three significant digits with error bars**:
  `Ma`: `0.584 ± 0.000`, `0.62 ± 0.04`, `0.621 ± 0.005`, `0.62 ± 0.02`;
  `Mb`: `1.090`, `1.12 ± 0.02`, `1.11 ± 0.03`, `1.12 ± 0.03`.
  The ten-digit `0.6209131741 ± 3.7·10^{-2}` is gone.
* **"Saturates" is deleted** everywhere (§5.3, §6.1, the abstract), replaced by *"flat over
  `d = 2..5` within the convergence spread"*, with the explicit note that `d = 3,4,5` mutually
  overlap inside their bars and that this is evidence, not a theorem.
* Referee 1's disagreement on the `d = 2` optimiser angle (`0.55857` vs the quoted `0.55811`) is
  recorded in §6.4 rather than quietly kept.

### Risk 7 — imported facts presented as our own — **FIXED**

* `𝗗 ⪯ 0`, `𝗗|√ρ⟩ = 0`, `spec(ℒ) = spec(𝒟)`: Corollary 6 now names **`main.tex` l. 1369** and
  quotes the sentence, and says the three facts *are GCDK's, not ours*.
* The `¼‖𝗧‖` first term of Theorem 5: a headed paragraph **"Attribution, said out loud"** before
  the proof states that this is **GCDK's own step at l. 2180–2182** (quoted), that the multi-Kraus
  reduction is **their dilation at l. 2184**, and that **"only the `½` is new"**. The proof's own
  step headings repeat the attributions.

### Risk 8 — "tight to a factor 1.6–3.7 on physical instances" — **FIXED**

* Replaced by **"on the instances tested"** everywhere.
* Instance set **widened from 24 to 112**: four Hamiltonian families (TFIM, random
  nearest-neighbour Heisenberg, XXZ with field, random 1-local) × `n = 1..4` ×
  `β ∈ {0, 0.2, 0.5, 1, 2, 3, 5}` (`final_v2_checks.py` V5/V6). New windows:
  `‖𝗗‖/(¼‖𝗧‖+‖𝒯†[I]‖) ∈ [0.267, 0.764]` (looseness factor **`1.31 … 3.75`**, replacing the
  previous `1.6–3.7`), `‖𝗗‖/n ∈ [1.000, 2.864]` (replacing `1.0–2.4 n`), and
  `‖S_c[D]‖/‖𝒯†[I]‖ ∈ [0.125, 0.478] ≤ ½`. Referee 2's fresh instances (`1.36`, `‖𝗗‖/n` up to
  `2.76`) fell **outside** both previously advertised windows and fall **inside** both new ones.
  Reproducibility of the sweep is itself checked by `final_v2_determinism.py`.

### Risk 9 — §6.1(c) non-sequitur — **FIXED**

The "since" clause is deleted. §6.1(c) now reads: the block-decomposition argument appears to go
through unchanged; and a boxed note records **why** the deleted inference fails — contraction of
the outer map (`∫p = 1`) composed with `‖S^M[A]‖ = Ω(log d)‖A‖` gives only `Θ(log²)`, which is
exactly the estimate GCDK's lemma exists to beat, and the same is true of `‖S_c‖ ≤ ½` in the
Glauber case (which is the content of Proposition L).

### Risk 10 — §4.2 over-reach — **FIXED**

`main.tex` l. 588–605 and l. 692–695 **removed** from the "carries the constant" bullet: neither
cites `lem:ADiscBound`. The surviving statement is the correct one — exactly **one numbered
statement** (the Corollary at l. 2172) **plus one informal remark** (l. 1091) — and it is now the
only version in the file. The grep evidence
(`{2058, 2066, 2170, 2184}` and `{1091}`) is quoted.

### Risk 11 — provenance hygiene — **FIXED**

| sub-item | fix |
|---|---|
| citation count `47` does not reproduce | **withdrawn**. Today's value is **50** (`openness_probes/03_s2_paper.json`); the raw 50-record list with titles and dates is saved (`04_s2_citations.json`); the "Semantic Scholar de-duplication" explanation is deleted as unsupported. Conclusion unchanged and now auditable: 0 of 50 titles match `{discriminant, sharp/tight constant, subnormalis*, block-encod*, Glauber}` |
| no saved artefact for any of the fourteen §0 probes | **`openness_probes/` created**, 8 artefacts + `00_SUMMARY.md` + `00_RUNLOG.txt`: arXiv API XML, arXiv abstract HTML (submission history showing exactly v1/v2, no v3), S2 paper JSON, S2 citations JSON, four arXiv author-listing XMLs, the LJL findings file, the local-corpus grep over 440 `.tex` files |
| "`kill_test.out` truncated at `d = 3`" | **false** — §1 is complete for `d = 2,3,4,5,6,8`. §3 and §7 re-synced |
| "5 batches × 20 starts" vs "6 × 40" | the script and its `.out` both say **5 × 20**; §7 corrected, and §5.3's stray "(40 batches)" parenthetical removed |
| `H = 0` anchors "`d = 1,3,5,7`" | **false** — `kill_test.out` §0b tests `d = 2, 4, 7`. Corrected in §3 |
| two-level family "`T = 10…1000`" | **false** — §0c runs `T = 1,2,5,10,20,50,100`. Corrected in §3 |
| wrong comment in `final_constants.out` (§IV) | the site term is **not** `2·SWAP − I` with spectrum `{1,1,1,−3}` (that is `Σ_α σ_α⊗σ_α`, without the conjugation, and `conj(σ_y) = −σ_y`); it is `4\|Ω⟩⟨Ω\| − I` with spectrum `{3,−1,−1,−1}`. The number `3n` is unaffected. Corrected in `final_constants_v2.py`/`.out`, flagged in §7, and the correct object is verified numerically in V1 |
| `core.py`'s cross-check returns `nan` above spread 60 | **extended, not merely scoped — and the failure is worse than the risk list knew.** `final_v2_checks.py` V4 replaces the bad path with one that never forms `e^{E/4}`, and compares over energy spreads **`1, 5, 20, 40, 60, 80, 120, 200, 400, 800`**: the two surviving implementations agree to **`8.3·10^{-17}` across the whole range**, i.e. through and past the near-extremal regime, so the paper's sentence is now unrestricted. **New finding:** `nan` is not the only failure mode of `core.py`'s second path. In `kill_test.py`'s parameterisation it returns `nan` above spread 60; run at `T = 40`, `N = 2·10⁴` the *same code path* returns **finite but catastrophically wrong** values — `2.4·10⁹` in place of `0.3078` at spread 200, `1.1·10^{49}` at spread 400. A silent wrong answer is worse than a `nan`, and this is now stated in §7 |

### Risk 12 — scoop watch — **RE-RUN, artefacts saved**

Full sweep re-run 2026‑07‑31 with saved artefacts (§0 of `final_v2.md`): no v3 of 2405.20322
(v1 2024‑05‑30 17:57:04 UTC, v2 2026‑01‑23 16:20:45 UTC); the conjecture sentence verbatim at
l. 2170 in v2; 50 citing papers, none on the constant; four author listings, nothing related;
440-file local corpus grep clean. **Verdict CLEAR.** Re-run weekly to 5 Oct as scheduled.

---

## Additional defects fixed that the risk list did not itemise

| defect | fix | source |
|---|---|---|
| **`final_v2_checks.py` V5/V6 seeded with `hash((kind, n, ...))`** — Python randomises `hash` per process for tuples containing strings, so the random-Hamiltonian instances were **not reproducible across runs** (two runs gave `‖𝗗‖/n` maxima `2.779` and `2.786`) | replaced by the deterministic `seed = 20260731 + 1000·KINDS.index(kind) + 10n + ⌊10β⌋`, and a new script `final_v2_determinism.py` re-runs the sweep under two different `PYTHONHASHSEED` values and asserts the summary statistics are identical. Found by re-running the script and diffing the output — exactly the kind of provenance defect risk item 11 is about, so it is fixed and *proved* fixed rather than papered over | this round |
| the archived `final_v2_checks.out` from the first run described `core.py`'s failure as "returns nan", which its own table contradicted | the summary text now reports the real failure mode (finite-but-wrong as well as `nan`) and the script prints the threshold it measured rather than a hard-coded one | this round |
| `eq:ScD` cited as "l. 1078–1083" | corrected to **l. 1076–1079** (label on 1079) | referee 2 §1 |
| `L_impl` conflated with the certificate `3/8 + L_impl/2` (the sentence "`L_impl`: `β‖H‖=10³ → 3.60`" — `3.60` is the certificate, `L_impl = 6.45`) | separated into two columns in §4.4's second table | referee 1 §3 |
| `thm:SSOStrength` as stated requires `f: ℝ→[0,1]`, and `f̂_G = −½tanh(ν/4) ∉ [0,1]` | Proposition N's proof now notes that the step actually used (`‖S^{[f]}‖^{cb}_{∞→∞} = ‖S^{[f]}‖_{∞→∞}` for Schur multipliers) is unconditional, so the citation survives | referee 2, in the dossier's favour |
| §4.7's naive row quoted only the information-theoretic `L` | the table now carries **both** the information-theoretic row (`19.19n`) and the **only constructive row**, with `L_impl` at `ε = 10^{-6}` (`28.9n`), and labels the latter as such | this round |
| the exact truth `‖𝗗‖ = n` was absent from the ladder table | added as a row, from Theorem 6′ | this round |

---

## Residual concerns carried forward into `final_v2.md` §8

1. Theorem 5 remains a **certificate**; Proposition L shows the natural LCU family cannot
   instantiate it. Open Problem 3.
2. The `≈650–1250` bracket is a **reconstruction** of a constant GCDK never claimed; it spans a
   factor `1.92`.
3. Metropolis suprema for `d ≥ 3` are numerical with `10^{-2}` bars and a multi-modal landscape;
   only Theorem 9 is certified.
4. `‖𝗗‖` asymptotics are exact only at `β = 0` (Theorem 6′); elsewhere the tightness window is
   instance-set-specific and quoted as such.
5. Openness is a negative result reached without `WebSearch`; unindexed work could exist.
6. Nothing here bounds the cost of routes that never block-encode `𝗗` (Leng–Jiang–Lin).
