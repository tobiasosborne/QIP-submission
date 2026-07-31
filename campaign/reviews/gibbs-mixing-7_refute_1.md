# Hostile referee report — `gibbs-mixing-7`

**Target.** `campaign/attempts/gibbs-mixing-7/audition.md` (+ scripts `s1`, `s1b`, `s2`, `s3`, `s4`, `s5`).
**Headline audited.** "Slow mixing (`e^{Ω(n)}`) for Davies/CKG Gibbs samplers of the transverse-field
Curie–Weiss model via Schur–Weyl instead of Lieb–Robinson."
**Ground truth.** `campaign/literature/gibbs-mixing/open_problems_verified.json`, entry `gibbs-mixing-7`;
source `campaign/literature/gibbs-mixing/2411.04300/main.tex`.
**Reviewer's working directory (independent code + reruns).**
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/`
(`indep1.py`, `claim5_check.py`, `sharp.py`, `deg_test.py`, `claim2_cex.py`, `trunc_test.py`,
`fullliou2.py`, `s3ext.py`, `parity_deg.py`, `rerun/`).

---

## 0. Executive summary

The audition is unusually honest: it declares **PARTIAL**, states plainly that the headline
`e^{Ω(n)}` is *not* proved, and correctly reports that the dossier's Schur–Weyl attack plan is
addressed to the wrong coordinate. I could not break Claims 1, 3, 4, 5 — they are correct, and
Claim 5 is a genuinely nice, sharp, elementary lemma that I verified numerically against brute-force
`e^{-iHt}` for two different families of `H_0`. All five scripts rerun and reproduce every number in
the report, digit for digit.

What I *can* break is the framing around two of the report's two advertised "surprises":

1. **Claim 1's novelty is inflated.** It is a correct but routine hypothesis-check of GKZ's
   `prop:linear`. GKZ's own Table 1 already lists classical Curie–Weiss as covered, and the very
   paragraph that poses the open problem already says the missing ingredient is *locality of the
   Gibbs sampler*. Calling this "the decisive structural fact, which I recovered" and "the single
   most useful output of the audition" is not supportable. Also, **every theorem number cited from
   GKZ is wrong** ("Proposition 3.19", "Definition 3.8", "Lemmas 3.16, 3.17", "§3.4" do not exist in
   the source; the correct labels are Proposition 4.6, Definition 3.4, Lemmas 4.4/4.5, §4.3).
2. **Claim 7 computes the wrong operator.** §7a asserts that the Davies generator "splits exactly"
   on the symmetric sector `𝒮` and reports `gap(𝓛|_𝒮)`. But `𝒮` is **not invariant** under the
   Davies generator built from `{σ^z_i, σ^x_i}`: those jumps are unitary, so
   `Σ_{a,i} A^{a†}A^a = 2n·I`, whereas the compressed jumps give only
   `n[(M/n)² + (X_tot/n)²] ⪅ n`. I measured the leakage directly: **only 40–44 % of the single-site
   jump weight stays inside `𝒮` on average** (ground state 55–60 %, worst level 23 %). The object in
   `s2_davies_top_sector.py` is a truncation, not a restriction, and its gap is neither an upper nor
   a lower bound on the true Davies gap. Comparing at equal `(n,h,β)` the truncated gap is 30–55 %
   below the honest full-`2^n` value. The `n ≤ 640` "flat gap" evidence therefore does not support
   the sentence it is used to support.

Neither defect overturns the *qualitative* conclusion (exact Davies looks fast, not
exponentially slow) — my own full-Hilbert-space checks agree with it — but the evidence for it is
`n ≤ 10`, three data points, not `n ≤ 640`.

Bottom line on (d): the work does **not** constitute the progress the headline asserts, and the
report says so. What it does deliver is one correct new lemma (Claim 5), a correct sharpening of why
the eigenbasis route dies (Claims 2–4), and a plausible but under-supported negative numerical
observation (Claims 7–8).

---

## 1. Faithfulness of the re-derived problem statement

**Verified.** The §2 quote is verbatim from `2411.04300/main.tex` lines 355–361
(`\paragraph{Lower bounds for dense Ising models}`), matching the `statement_quote` field of the
verified JSON. The collective rewriting

`H = -(M²-n)/(2n) - h X_tot = -(2/n)S_z² + 1/2 - 2h S_x`

is correct (`Σ_{i<j}Z_iZ_j = (M²-n)/2`, `M = 2S_z`, `X_tot = 2S_x`), and the same convention is used
consistently in every script (I re-derived the tridiagonal `H_s` independently and `s3` confirms
`‖H|_𝒮 - H_s‖ = 2.4·10^{-15}`).

**One faithfulness defect, and it is load-bearing for Claim 8.** The report repeatedly writes that
"the open problem as literally posed (`prove t_mix = e^{Ω(n)}` for the Davies **and** CKG samplers)".
The source paragraph never mentions Davies or CKG; it asks whether "mixing time lower bounds can be
established for dense Ising models with a transverse field ... in the quantum setting", and locates
the obstruction in "the locality of the Gibbs sampler". The "(Davies and CKG)" is an interpolation
from the dossier's `plain_statement`. Moreover GKZ state explicitly (main.tex line 151) that the
Davies generator's "implementation ... is challenging due to potential non-locality", and their
whole framework (`prop:mix_time_discrete`, `cor:slow`) quantifies over samplers with bounded
`range_T` or `range_Z`. So "the open problem as literally stated has a negative answer for Davies"
attacks a reading of the problem that the source does not support.

**Openness re-check reproduced.** I re-ran the Semantic Scholar query
`GET /graph/v1/paper/arXiv:2411.04300/citations?fields=title,year,externalIds&limit=100`:
exactly **17** citing papers, and the returned arXiv IDs match the report's list character for
character (2606.28750, 2606.26162, 2605.03011, 2603.13212, 2601.06010, 2510.14160, 2510.08533,
2510.08497, 2510.08446, 2510.07439, 2507.21396, 2505.22816, 2505.21308, 2503.15827, 2412.13248,
2410.04909, 2408.01516). None addresses dense/mean-field transverse-field Ising Gibbs samplers.
The problem is open. (The report's §0 lists "2601.06010" in the citation list but calls it
"arXiv:2601.06010" in one place and mis-numbers it "2601.06010 → Slow mixing ... 3D Z2" — that is
correct; the dossier's own text calls it 2601.16154 elsewhere, an inconsistency in the *dossier*,
not the audition.)

---

## 2. Claim-by-claim

### Claim 1 (THEOREM) — barrier half already closed — **CONFIRMED** (with attribution and citation defects)

**What I checked.**

*Hypothesis (i), degree normalisation.* `prop:linear` (main.tex line 1074) requires
`H_0 = -Σ c_{i_1…i_k} Z_{i_1}…Z_{i_k}` with `|c| ≤ 1/deg(H_0)`. For Curie–Weiss `c_{ij} = 1/n`,
`deg = n-1`, `1/n < 1/(n-1)`. ✓ The report's parenthetical defence — that GKZ's *informal* §1.2
prose says "constant-local jump operators" while the *formal* hypothesis is the displayed
normalisation — is correct: I read `thm:classical`, `lem:hbound`, `lem:lindecoup` and `prop:linear`
and none of them requires bounded degree. `lem:hbound` needs `|c| ≤ c/d` with `c = 1`, satisfied.
`lem:lindecoup` is stated with the normalisations `‖H_0‖ = n`, `‖V‖ = n`, but its proof only ever
uses these as *upper* bounds (`‖e^{βH/2}‖ ≤ e^{(1+|h|)βn/2}`, `‖H_0^{1-b}V^{b}‖ ≤ n`), so
`‖H_0‖ = (n-1)/2 ≤ n` is fine. ✓ The report says exactly this.

*Hypothesis (ii), Hamming separation.* Each flip moves `M` by `±2`, so `A = {M ≥ δn}` and
`C = {M ≤ -δn}` are `≥ δn` apart. ✓ (Nit: `prop:linear` demands `|A-C|_H > dn` strictly; take
`d` marginally below `δ`. Immaterial.)

*Hypothesis (iii), classical barrier.* I re-derived `φ(m) = βm²/2 + H_nat((1+m)/2)`,
`φ'(m) = βm - artanh m` (from `dH_nat/dm = -artanh m`), so `m=0` is a local min for `β>1` and
`φ` increases on `(0,m*)` with `m* = tanh(βm*)`. `max_{|m|≤δ} φ = φ(δ)`. The
`e^{nH_nat}/(n+1) ≤ C(n,k) ≤ e^{nH_nat}` sandwich and the `(n+1)²e^C e^{-na(δ)}` bound are correct.
✓

*Constants.* Independently recomputed in 40-digit `mpmath` (`indep1.py`):
`β=1.5, δ=0.5 → m*=0.858560, a=0.058506, h<1.1109·10^{-2}`;
`β=2, δ=0.5 → m*=0.957504, a=0.207336, h<2.4788·10^{-3}`; binding term `e^{-3β/(2δ)}` in both.
Exactly the report's numbers. `s5_classical_barrier.py` reruns and reproduces. ✓

**Defect 1 — every GKZ label is wrong.** The `.tex` uses `\newtheorem{theorem}{Theorem}[section]`
with `lemma/corollary/proposition/example` sharing that counter, and a *separate*
`\newtheorem{definition}{Definition}[section]`. Counting through the file:

| report says | actual in `2411.04300/main.tex` |
|---|---|
| "Proposition 3.19" (`prop:linear`) | **Proposition 4.6**, line 1074 |
| "§3.4 (`sec:linear`)" | **§4.3**, `\subsection` at line 894 (inside `\section{Systems with slow mixing}`, the 4th `\section`) |
| "Definition 3.8" (`def:local`) | **Definition 3.4**, line 588 |
| "Lemmas 3.16, 3.17" (`lem:hbound`, `lem:lindecoup`) | **Lemmas 4.4 and 4.5**, lines 969 and 1028 |

The *content* invoked is unambiguously the right content (the report quotes the `|c| ≤ 1/deg(H_0)`
hypothesis and the `‖H_0‖=‖V‖=n` normalisations verbatim), so this is a bookkeeping failure, not a
misapplication. But a referee checking "Proposition 3.19" would find `\begin{proposition}` #9 of
Section 3, which is `prop:mix_time_discrete` — a different statement. Fix before any submission.

**Defect 2 — the novelty claim is not supportable.** The report says the dossier "omits the decisive
structural fact, which I recovered by reading §3.4", and calls the resulting reframing "the single
most useful output of the audition". But (a) GKZ's Table 1 (main.tex line ~292) already lists
*Curie–Weiss* `-n^{-1}Σ Z_iZ_j`, `exp(Ω(n))` for `β>1`, "Bitstrings with Hamming weight `Ω(n)`" as
an instance of their classical theorem; (b) the open-problem paragraph itself says "we currently
cannot bound the locality of the Gibbs sampler", i.e. GKZ already identify locality as the sole
residual obstruction. The step from Table 1 to `prop:linear` with `h>0` is a two-line hypothesis
check. It is correct and worth writing down; it is not a discovery.

**Defect 3 — under-stated hypotheses.** Claim 1 asserts the bound "for every discrete-time *(or
continuous-time Lindbladian)* Gibbs sampler". The continuous-time route runs through `cor:slow`,
which additionally requires `‖𝓛‖ = O(poly n)` and the `exp[n^γ] ≤ min{…}` hypothesis. Not stated.
Minor.

**Verdict: CONFIRMED** as a mathematical statement. The proof is correct and the constants are
independently reproduced. The surrounding novelty rhetoric and all four citation labels are wrong.

---

### Claim 2 (THEOREM) — parity obstruction — **CONFIRMED**, with a named proof gap in one sub-clause

**Correct and checked.** `P = Π_i X_i` is Hermitian unitary, `PZ_iP = -Z_i`, `PX_iP = X_i`, so
`[H,P]=0` and `PMP=-M`. Hence for every spectral projector `Π_λ` of `H`, `Tr[Π_λ M] = 0`, and any
`|ψ⟩` spanning a 1-dimensional eigenspace has `⟨ψ|M|ψ⟩=0` with an exactly `M↔-M` symmetric
magnetisation profile. All of this is right and `s3_bruteforce_check.py` verifies it
(`max_λ|Tr[Π_λ M]| ≤ 2.4·10^{-14}` for `n=4,8`; my rerun gives `2.0·10^{-12}` at `n=6`, a harmless
tolerance artefact of the `1e-9` degeneracy grouping, not an error).

**Gap.** The clause "for **every** projector `Π` commuting with `H`, `Tr[Πρ_β M] = 0`" is proved by
the one-line remark "*the same computation with `Π_λ` replaced by `Πρ_β` (which commutes with `P`)*".
**`[Π,H]=0` does not imply `[Π,P]=0`.** `H` here is *massively* degenerate — I measured, at `n=8`,
only 25 distinct eigenvalues among 256 levels with maximum degeneracy 28 — and inside a degenerate
eigenspace one may freely choose `Π` to mix `P=+1` and `P=-1` vectors. Such mixed-parity eigenspaces
really occur: `claim2_cex.py` finds them at `n=4, h=0.5` (`E = 1/2`, 3-dimensional, `P` spectrum
`{-1,+1,+1}`) and `n=8, h=0.25` (`E = -3/4`, 27-dimensional, `P` spectrum with both signs). The
report's proof therefore does not cover its own statement.

**The statement nevertheless survives**, but only by an argument the report does not give: `M = 2S_z`
is block-diagonal in total spin `s`, so cross-sector terms vanish automatically; and *within* a
fixed spin-`s` block, `H_s` is a Jacobi matrix (symmetric tridiagonal with all off-diagonals
`-h√(s(s+1)-m(m+1)) ≠ 0` for `h>0`), hence has **simple** spectrum, so no `H_s` eigenvalue is shared
by an even and an odd eigenvector. Consequently every degenerate eigenspace decomposes into
`M`-orthogonal parity-definite pieces and `Tr[Π M] = 0` after all. I could not produce a
counterexample (in both mixed-parity eigenspaces above, `Tr[Πρ_β M] < 6·10^{-18}`).

**Verdict: CONFIRMED.** The theorem is true; the third clause's proof is incomplete as written and
needs the Jacobi-simplicity remark. Non-load-bearing — everything downstream uses only the spectral
projector version.

**Faithfulness of the "Consequence" paragraph.** Verified: GKZ's Remark 3.1 (main.tex line 761)
states exactly that `Tr[Π_C e^{-βH/2}Π_A e^{-βH/2}] = 0` when `Π_A, Π_B, Π_C` commute with `H`. The
report paraphrases it correctly.

---

### Claim 3 (THEOREM) — single jump, `Θ(1)` amplitude — **CONFIRMED** (with the flagged hypothesis)

Checked line by line, all correct:

* **Lemma 3a.** `P_𝒮 π = π P_𝒮 = P_𝒮` for permutation unitaries; averaging gives
  `P_𝒮 σ^z_i P_𝒮 = P_𝒮 (M/n) P_𝒮`. ✓ `s3` verifies to `3.5·10^{-18}`; my rerun confirms.
* **Lemma 3b (`f`-sum rule).** `⟨E_0|[O,[H,O]]|E_0⟩ = 2Σ_k(E_k-E_0)|⟨E_k|O|E_0⟩|²` is the standard
  TRK identity. I recomputed the commutators independently: `[X,Z] = -2iY` ⇒ `[H,M] = 2ihΣ_iY_i`;
  `[Z,Y] = -2iX` ⇒ `[M,[H,M]] = 4h X_tot`. Sum `= 2h⟨X_tot⟩ ≤ 2hn`. ✓
* **Lemma 3c.** `⟨M²⟩ = n - 2nE_0 - 2nh⟨X_tot⟩`; product trial state with `m² = 1-h²` gives
  `⟨H⟩ = -(1-h²)(n-1)/2 - h²n = -n(1+h²)/2 + (1-h²)/2 ≤ -n(1+h²)/2 + 1/2`. Substituting:
  `⟨M²⟩ ≥ n²(1-2h+h²) = n²(1-h)²`. ✓ (The report's intermediate display drops `-h²/2`; it is an
  upper bound, so the inequality direction is right.)
* **Theorem 3.** `Σ_{k≥1}|⟨E_k|M|E_0⟩|² = ⟨M²⟩` (using `⟨M⟩=0`); `Σ_{k≥2} ≤ 2hn/g₂`; subtract and
  divide by `n²` — the `2h/(n g₂)` is correct arithmetic (`(2hn/g₂)/n²`). ✓ The `σ^x` channel
  vanishes because `X_tot` is parity-even while `|E_0⟩,|E_1⟩` have opposite parity. ✓
  (Attribution nit: "opposite parity (Claim 2)" — Claim 2 does not state alternation of parity;
  that is Sturm oscillation for the Jacobi matrix `H_s`. Trivially fixable.)

**Honestly flagged hypothesis.** `g₂ = E_2-E_0 ≥ n^{-1/2}` is assumed, not proved. This is the right
disclosure and the report repeats it in its own "what a hostile referee would grant" paragraph.
Numerically `g₂ = Θ(1)` (the LMG doublet ladder), so the hypothesis is safe but unproved.

**Verdict: CONFIRMED**, conditional on the stated `g₂` hypothesis, exactly as the report says.

---

### Claim 4 (THEOREM) — resolution dichotomy — **CONFIRMED**

Pure `2×2` algebra; I redid it. With `|E_0⟩=(|L⟩+|R⟩)/√2`, `|E_1⟩=(|L⟩-|R⟩)/√2`:
`|E_1⟩⟨E_0| = ½(|L⟩⟨L|+|L⟩⟨R|-|R⟩⟨L|-|R⟩⟨R|)`, `|E_0⟩⟨E_1| = ½(|L⟩⟨L|-|L⟩⟨R|+|R⟩⟨L|-|R⟩⟨R|)`.
Weighting by `f̂(ω∓Δ)` gives exactly the displayed decomposition. `‖(a/2)(|L⟩⟨R|-|R⟩⟨L|)‖ = |a|/2`. ✓
Mean-value bound `|f̂(ω-Δ)-f̂(ω+Δ)| ≤ 2Δ‖f̂'‖_∞`, and for `f̂(x)=e^{-x²/2σ²}`,
`max_x|f̂'| = e^{-1/2}/σ` (attained at `x=σ`). ✓ The hypothesis `⟨E_0|A|E_0⟩=⟨E_1|A|E_1⟩=0` for
`A = σ^z_i` follows from Lemma 3a + Claim 2. ✓

**Scope caveat (the report's own gloss overshoots).** The paragraph "Why this is the whole story"
concludes that "any sampler with energy resolution `σ ≫ Δ` flips the well with amplitude
`O(m*Δ/σ) = e^{-Ω(n)}`". Claim 4 only computes `Π_D L_ω Π_D` — the *doublet-restricted* block. The
2-dimensional span `{|L⟩,|R⟩}` is not invariant, and inter-well transport through `|E_2⟩, |E_3⟩, …`
(thermally activated over the barrier) is not addressed. This is exactly why the CKG statement can
only be a conjecture, which the report acknowledges in Claim 8. The theorem itself is correct.

**Verdict: CONFIRMED.**

---

### Claim 5 (THEOREM) — Hamming-metric light cone — **CONFIRMED** (the best thing in the report)

Proof checked step by step and it is right: interaction picture (`e^{-iH_0t}` is grade-`∅` so norms
of graded components are unchanged); each `X_i(s)` is grade-`{i}` with unit norm; a product's grade
is the odd-multiplicity set; Dyson simplex volume `t^k/k!`; and the exponential formula
`Σ_k N_k(D)x^k/k! = (sinh x)^{|D|}(cosh x)^{n-|D|}`. Summing with `C(n,j)` gives `e^{nx}` times a
binomial tail with `q = sinh x/(sinh x+cosh x) = (1-e^{-2x})/2`; Chernoff closes it.

**Independent numerical verification** (`claim5_check.py`): I built `e^{-iHt}` by dense `expm`,
extracted every one of the `2^n` flip-set components `(e^{-iHt})_D`, and compared with the bound —
for `n=4,6`, `h ∈ {0.3,0.8}`, `t ∈ {0.5,2,5}`, for both `H_0 =` Curie–Weiss and `H_0 =` a *random
dense* diagonal (`N(0,n²)` entries, seeded). **No violation anywhere**; worst ratio `0.962`.

**`x_*` values reproduced** (`indep1.py`, mpmath bisection): `x_*(0.5)=0.240606`,
`x_*(0.2)=0.080771`. Exactly the report's `0.2406`, `0.0808`.

**Sharpness claim checked** (`sharp.py`). For `H_0=0` the exact threshold solves
`ln(sin x + cos x) = D_KL(δ‖ tan x/(1+tan x))`. I get `0.261799` vs the bound's `0.240606` at
`δ=0.5` (9 % loose), `0.083158` vs `0.080771` at `δ=0.2` (3 %), `0.039018` vs `0.038475` at
`δ=0.1` (1.4 %). So "sharp up to `sin↔sinh`" is quantitatively fair.

**Verdict: CONFIRMED.** This is short, correct, geometry-free, and reusable — the one piece I would
sign off on without reservation.

**Where §5 over-reads it.** §5 says "Claim 5 is *sharp*, so this constraint cannot be relaxed by a
better light-cone bound." Claim 5 is sharp for the *worst* `H_0` (namely `H_0=0`). It is very far
from sharp for the ferromagnetic Curie–Weiss `H_0`: my `claim5_check.py` ratios drop to `0.007`
already at `n=6, h=0.3, t=5`. Under the actual `H_0` the mean-field precession field is `≈ m_z`, so a
constant transverse field tilts the spin by `O(h/m_z)` and does *not* produce macroscopic Hamming
transport at `t = Θ(1/h)`. The correct statement is "no bound uniform over all classical `H_0` can
beat `x_*`", not "the wall is real". The report half-concedes this two paragraphs later ("the
operator norm is the wrong functional"), but the "sharp ⇒ wall" sentence as written is a non
sequitur.

---

### Claim 6 (NUMERICS) — tunnelling splitting and cat structure — **CONFIRMED**

`s1b_parity_sectors.py` reruns and reproduces the reported table exactly:

| `h` | `n` | `Δ` (rerun) | `-lnΔ/n` | `|A10|` | `√(1-h²)` |
|---|---|---|---|---|---|
|0.3|40|9.54883e-16|0.864624|0.95132|0.95394|
|0.3|300|3.55046e-119|0.909135|0.95360|0.95394|
|0.5|300|3.65654e-58|0.440845|0.86486|0.86603|
|0.7|300|3.15349e-23|0.172703|0.71060|0.71414|

**Conditioning audit — the method is sound.** The naive `s1` underflows (the report keeps it as a
documented failure mode, which is good practice). `s1b` avoids this correctly: it splits into exact
reflection-parity blocks and finds each block's lowest eigenvalue by 300-digit Sturm bisection
(~1060 halvings from a width-5 bracket ⇒ ~`10^{-319}` resolution, ample for `Δ ~ 10^{-119}`). I
checked the two potential silent killers:
(a) the two blocks are built from *identical* float64 entries (`c(m) = c(-m-1)` holds exactly, and
the code computes each `c(k)` once), so the float64 rounding is a *symmetric* perturbation of the
underlying Jacobi matrix; the sensitivity of `Δ` to such a perturbation is
`Σ_k ε_k(|ψ^{odd}_k|²-|ψ^{even}_k|²) ≈ 2Σ_k ε_kψ_L(k)ψ_R(k)`, itself of order `10^{-16}·Δ` because
`ψ_Lψ_R` is supported in the barrier. So `Δ` is *relatively* accurate, not just absolutely. ✓
(b) the bracket `[min(w_e[0],w_o[0])-5, min(w_e[1],w_o[1])-10^{-9}]` isolates exactly one eigenvalue
per block since `E_2-E_0 = Θ(1)`. ✓
(c) the even-block first off-diagonal `√2·c(0)` is the correct symmetrised element. ✓

**Analytic cross-check is genuine.** I independently minimised `-m_z²/2 - h m_x` on `m_z²+m_x²=1`,
getting `m_z = √(1-h²)`; `|A10|` converges to it to 3 digits. This is a real second computation.

The report's own "does not establish" caveats (nothing about `s<n/2`, nothing about finite `β`) are
accurate. Note `-lnΔ/n` is still drifting at `n=300` (`0.9017 → 0.9091` from `n=200→300`), so
`c(h)` is quoted with more confidence than the data warrants — but the exponential decay itself is
beyond doubt.

**Verdict: CONFIRMED.**

---

### Claim 7 (NUMERICS) — "exact Davies generator has `Θ(1)` gap" — **GAP**

All numbers reproduce (`s2` and `s3` rerun bit-for-bit: `0.30/2/640 → 4.09524e-01`,
`0.50/2/640 → 5.43403e-01`, `0.50/5/640 → 5.78272e-01`; full-space `0.898225 / 0.784259 / 0.722992`
at `n=6,8,10`; detailed-balance residual `≤ 4·10^{-16}`). The problem is what the numbers are *of*.

**7a is mathematically wrong as stated.** The text says "*the sector-preserving part of the Davies
generator … is the Davies generator on `𝒮` with the two collective jumps*" and then reports
"`gap(𝓛|_𝒮)`". The **jump/gain** term does compress correctly (for `ρ = P_𝒮ρP_𝒮`,
`P_𝒮 A_ν ρ A_ν^† P_𝒮 = (P_𝒮A_νP_𝒮)ρ(P_𝒮A_νP_𝒮)^†`). The **anticommutator/loss** term does not:
`P_𝒮 A_ν^†A_ν P_𝒮 ≠ (P_𝒮A_νP_𝒮)^†(P_𝒮A_νP_𝒮)`. Concretely, `σ^z_i` and `σ^x_i` are unitary, so
the true total escape operator is `Σ_{a,i}A^{a†}A^a = 2n·I`, while the truncated model has
`n[(M/n)²+(X_tot/n)²] ≈ n·(4/n²)(S_z²+S_x²) ⪅ n`. Roughly **half** the escape rate is discarded.
`𝒮` is not an invariant subspace of the Davies generator and `𝓛|_𝒮` does not exist.

**Quantified** (`trunc_test.py`, `h=0.3`, exact `2^n` computation of
`Σ_{a,i}‖P_𝒮 A |E_k⟩‖² / Σ_{a,i}‖A|E_k⟩‖²`):

| `n` | ground state retained | mean over levels | worst level |
|---|---|---|---|
| 6 | 0.6018 | 0.4444 | 0.2608 |
| 8 | 0.5692 | 0.4167 | 0.2442 |
| 10 | 0.5537 | 0.4000 | 0.2297 |

and the resulting gaps differ substantially from the honest full-space computation at identical
parameters:

| `n, h, β` | `s2` truncated-sector gap | honest full-`2^n` gap |
|---|---|---|
| 6, 0.3, 2 | 0.61376 | 0.82331 |
| 8, 0.3, 2 | 0.56635 | 0.72327 |
| 10, 0.3, 2 | 0.53643 | 0.67323 |
| 10, 0.5, 2 | 0.61091 | 0.85857 |
| 10, 0.3, 5 | 0.60527 | 0.96261 |

30–55 % discrepancy. Both are `Θ(1)`, so the *qualitative* claim is not damaged — but the
`n = 20…640` table, which is the only evidence the report offers for "uniformly in `n` up to
`n=640`", is a table for a different generator.

**7c is also not the Davies generator, though it is defensible.** The full-`2^n` "population chain"
presumes populations decouple from coherences, which requires a non-degenerate spectrum. `H` here is
extremely degenerate (at `n=8`: 25 distinct levels, max multiplicity 28 — `S_n` multiplicity spaces).
I stress-tested this two ways:
* *Basis dependence.* Re-ran after random orthogonal rotations inside each degenerate eigenspace
  (`deg_test.py`, 5 seeds, `n=4,6,8`): the gap is invariant to `10^{-6}` (1.118736 / 0.898225 /
  0.784259 every time). So the reported number is at least well-defined.
* *Against the true Liouvillian.* I built the honest full-`2^n` Davies Liouvillian with correct
  degenerate Bohr components `A_ν = Σ_{E_b-E_{b'}=ν} Π_b A Π_{b'}` (`fullliou2.py`) and diagonalised
  it. At `n=4, h=0.37`: `β=2` gives gap `1.118736` and `β=5` gives `1.338664` — the `β=2` value is
  *identical* to the population-chain surrogate. So the surrogate appears to capture the true gap
  here, which is a point in the report's favour that the report itself does not make.

**7c's real weakness is the sample size — but I extended it, and it holds up.** The report offers
three points (`n=6,8,10`: 0.898, 0.784, 0.723), which is not enough to distinguish `Θ(1)` from a slow
decay. I re-implemented the same object by a completely different code path (bit-mask operators, no
`kron`; `s3ext.py`) and pushed it further: `n=4,6,8,10,12 → 1.118736, 0.898225, 0.784259, 0.722992,
0.688454`. Successive differences `-0.2205, -0.1139, -0.0613, -0.0345` shrink by a near-constant
factor `≈0.55`, i.e. a clean geometric/`1/n`-type convergence to `≈0.65`, not exponential decay.
So the report's conclusion is *better* supported than the report itself shows — but with a
`2^n`-limited honest range of `n ≤ 12`, not `n ≤ 640`.

**Parameter stress test (mine, not the report's).** The report only probes `(h,β) = (0.37,2)` in the
full space. I swept the honest full-`2^n` chain at `n=10, h=0.37` over
`β = 1, 2, 4, 8 → 0.8666, 0.7230, 0.9236, 0.9744`. The gap does **not** degrade as `β` grows — if
anything it recovers. That is the right sanity check for a "no free-energy bottleneck in the
eigenbasis" claim and it passes; a genuine `e^{-Ω(n)}` barrier effect would have to show up as
`e^{-cβ}` here. No silent numerical pathology surfaced: detailed balance holds to `4·10^{-16}`, and
the `exp(clip(·,-700,700))` symmetrisation in `s2`/`s3` only truncates entries whose true value
`√(W_{ij}W_{ji}) ~ e^{-βΔE/2}` is already below double-precision underflow — and such truncation can
only *shrink* a reported gap, so it cannot manufacture the `Θ(1)` conclusion.

**Credit where due: the algebra of 7a is internally correct for the truncated model.** `s2` computes
the gap from the population/coherence decomposition `min(gap(pop), min_{k<l}Γ_{kl})` with
`Γ_{kl} = ½(Γ_k+Γ_l) + (nγ(0)/2)Σ_a(A^a_{kk}-A^a_{ll})²`; `s4` at `tol=0` independently assembles and
diagonalises the *full* `(n+1)²`-dimensional Liouvillian of the same truncated model. At
`h=0.5, β=2, n=20` they agree to ten digits (`0.5770380680421432` vs `5.77038e-01`). The dephasing
prefactor is right (`γ(0)=1/2`, code uses `n·0.5/2 = n/4 = nγ(0)/2` ✓), and `Γ_{01} ≈ nγ(0)m*²`
(`239.7` vs `240` at `n=640, h=0.5`) is a correct instantiation of Claim 3's `Θ(n)` rate — note
though that the `(A_{00}-A_{11})²` dephasing term *vanishes* for the ground doublet by parity, so
`Γ_{01} = ½(Γ_0+Γ_1)`; the agreement with `nγ(0)m*²` comes from the escape rates, not from the
dephasing term the formula's name suggests.

**7d is fine as a mechanism demo, with one cherry-pick.** The `tol=0.05` gaps are
`6.03e-2, 5.28e-2, 7.54e-3, 5.80e-3, 9.84e-4, 6.59e-4, 5.00e-4` for `n=16…40`. The report's table
omits the `n=40` entry ("see `s4_out.txt`") and quotes "a factor `91.5` over the same range, i.e.
`≈ e^{-0.226n}`" using `n=16→36`. Including the `n=40` point that its own file contains gives
`120.7` over `Δn=24`, i.e. `e^{-0.199n}`. Also the staircase story ("each newly unresolved doublet
costs about one order of magnitude") fails at `n=36→40`, where `#doublets` stays at 3 but the gap
still drops 25 %. The report does disclaim the asymptotics, so this is a presentation, not an
integrity, issue.

**Verdict: GAP.** Named step: §7a's identification of the truncated collective generator with
`𝓛|_𝒮`, "the Davies generator splits exactly", is false — `𝒮` is not invariant and `≈ 56 %` of the
jump weight leaks out. Consequently the `n ≤ 640` evidence does not support the claim's headline;
only `n ≤ 10` does. The report's own §5 calls this the "Second obstruction (smaller but real)";
"smaller" understates it — the leakage rate is `Θ(n)`, the same order as everything else in the
generator.

---

### Claim 8 (CONJECTURE) — the Davies/CKG dichotomy — **UNVERIFIABLE** (as a conjecture), with a framing error

Parts 2 and 3 are explicitly conjectural and are not verifiable here; I have no counter-evidence and
they are physically plausible. Part 1 ("`t_mix = O(poly n)` for exact Davies") inherits Claim 7's
`n ≤ 10` support; the logical step gap `= Θ(1)` ⇒ `t_mix = O(poly n)` is fine (`t_mix ≲
gap^{-1}·log(1/λ_min(ρ_β)) = O(βn)`).

**The framing sentence "so the open problem as literally stated has a negative answer for Davies" is
not supportable** — see §1 above: the source never names Davies, and GKZ's entire apparatus
quantifies over samplers with bounded range/locality, with the non-locality of the Davies generator
flagged by GKZ themselves.

**The "Note (independent interest)" novelty claim is unverified.** "That the exact Davies generator
can be exponentially faster than every local sampler in a symmetry-broken phase deserves to be
stated explicitly somewhere; it is not, as far as I found." No search is documented for this
specific statement (the §0 openness searches target the *Curie–Weiss slow mixing* question), and the
phenomenon — that Davies generators built from the exact eigenbasis of a symmetry-broken Hamiltonian
see cat eigenstates and therefore no bottleneck — is close to folklore in the self-correcting-memory
and Gibbs-sampling literature. GKZ themselves write (main.tex line 318) that identifying a
bottleneck "precisely in the eigenbasis of `H`" is the natural route and that it fails. I would not
grant this as new without a documented search.

---

## 3. Overall logic — does this constitute the asserted progress?

**No, and the report says so.** Measured against the headline ("prove `e^{Ω(n)}` for the
Davies/CKG samplers of TFCW via Schur–Weyl"):

* The **Schur–Weyl mechanism is abandoned**, correctly: the report shows the order parameter `M` is
  not a Schur–Weyl label and the model is not `SU(2)`-invariant, so the analogy with 2607.21798's
  mean-field *Heisenberg* ferromagnet (a function of `S²` alone, hence a birth–death chain on `s`)
  fails. I checked this against 2607.21798's structure and it is right. This is a *useful negative*
  and the most valuable epistemic output of the audition, more so than Claim 1.
* The **`e^{Ω(n)}` bound is not proved** for any sampler that is not already covered by GKZ.
* Claim 1 does not add a sampler for which the bound applies: no known Gibbs sampler for a dense `H`
  is `ℓ`-local with `ℓ = o(n)`. The report states this plainly ("It is *not* a solution of the open
  problem").
* The residual reformulation ("prove a magnetisation-transport bound replacing Lieb–Robinson") is a
  faithful restatement of what GKZ already wrote in the open-problem paragraph, made quantitative by
  Claim 5. That quantification is real added value; the reformulation itself is not new.
* The one deliverable that would stand alone in a paper is **Claim 5** plus the **Claims 2–4**
  obstruction analysis. Option A in §7 of the report is an honest description of a real (if modest)
  paper — provided §5 of it is rewritten, because the "`Θ(1)` gap on `𝒮`" it proposes to promote to
  a theorem is currently a theorem about the wrong operator.

**Net assessment.** No fabricated results, no unreproducible numbers, no misapplied cited theorem in
substance. Two overstatements (Claim 1's novelty; Claim 7's object), one systematic citation-label
failure, one faithfulness slip in what the open problem literally asks. The self-assessment
"PARTIAL" is, if anything, slightly generous to itself in the two places named above, and slightly
harsh on Claim 5, which is the strongest item.

---

## 4. Reproduction log

| script | status | note |
|---|---|---|
| `s5_classical_barrier.py` | reruns, exact match | independently reproduced in 40-digit mpmath |
| `s1_lmg_spectrum.py` | not rerun (documented failure mode; superseded by `s1b`) | |
| `s1b_parity_sectors.py` | reruns, exact match | conditioning audited, method sound |
| `s2_davies_top_sector.py` | reruns, exact match | **computes a truncation, not `𝓛|_𝒮`** |
| `s3_bruteforce_check.py` | reruns, exact match | `max_λ|Tr[Π_λM]|` at `n=6` is `2.0e-12` in my rerun vs `2.4e-14` quoted (tolerance artefact); extended by me to `n=12` and to `β ∈ {1,4,8}` — conclusion holds |
| `s4_resolution_dichotomy.py` | not rerun in full (machine load); stored JSON self-consistent | `n=40, tol=0.05` entry omitted from the report's table |

Independent code written for this review: `indep1.py` (Claim 1 + Claim 5 constants),
`claim5_check.py` (brute-force `e^{-iHt}` flip-set grading vs the bound),
`sharp.py` (sharpness of the light cone), `deg_test.py` (basis-independence under degeneracy),
`claim2_cex.py` (mixed-parity degenerate eigenspaces), `trunc_test.py` (sector leakage + truncated
vs full gaps), `fullliou2.py` (true `2^n` Davies Liouvillian with degenerate Bohr components),
`s3ext.py` (independent re-implementation and `n`/`β`/`h` stress test of the full-space chain).
