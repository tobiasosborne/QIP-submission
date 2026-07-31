# QIP 2027 — PC review, round 2

**Reviewer:** information-theory topic chair (quantum Shannon theory / algorithmic quantum
information / SDP methods)
**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent
quantum Glauber dynamics* (`campaign/paper/main.tex`, 20 pp., body 12 pp.)
**Round:** 2 (revision of a round-1 minor-revision decision; response letter
`response_round1.md` consulted only to check that the revisions are real)

**Score: +1  ·  Confidence: 4**

---

## 1. Summary of the claims, in my own words

Gilyén–Chen–Doriguello–Kastoryano (GCDK, arXiv:2405.20322) build coherent Glauber/Metropolis
Gibbs samplers by reweighting jump operators with the Schur multiplier
`S⁻ = ½ I − S`, `S` having symbol ½ tanh(ν/4). The norm of the associated discriminant matrix
`𝔇` is exactly the minimum subnormalisation of any block-encoding of `𝔇`, hence multiplies the
query count of every route to `|√ρ⟩` that consumes such a block-encoding. GCDK bound `‖𝔇‖`
through an appendix lemma (their Lemma 6) proved only up to an unspecified constant, and
conjecture in the sentence after it that the sharp constant is ½.

This paper:

1. **Proves the conjecture** (Thm 1): `‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖` for every Hermitian `H`
   and every `A`, strictly for `A ≠ 0`. The proof is one page: in the coordinates
   `xᵢ = e^{Eᵢ/2}` the outer multiplier is ½Γ with `Γ` the normalised Cauchy (= Szegő) kernel,
   which has **unit diagonal**; the inner multiplier is `mᵢ = xᵢ/(xᵢ+λ)`, and the Pick matrix
   `[(1−mᵢmⱼ)Γᵢⱼ]` factorises exactly as `Δ(J+λC)Δ ⪰ 0` (Lemma 2); Schur's product theorem
   then converts the unit diagonal into ½.
2. **Sharpness** (Thm 2): κ(d) = ½ for every `d ≥ 2`, never attained; κ(1) = 1/8, attained. Plus
   a rectangular/two-Hamiltonian version (Thm 3) and a second `L²(0,∞)` proof via the
   Sz.-Nagy–Foiaş cogenerator (App. A).
3. **Downstream** (Thm 4): `‖𝔇‖ ≤ ¼‖𝕋‖ + ‖𝒯†[I]‖`, with the ½ inside optimal — both steps of
   the proof being GCDK's own, as the paper says out loud. Sections 5.2–5.4 then draw a
   certificate/circuit boundary: the ½ is a *bound*, not a circuit; the natural LCU family `F`
   provably stops at Θ(log β‖H‖) (Prop 8); the query statement is scoped to routes through a
   given block-encoding; and the walk-free route of Leng–Jiang–Lin, whose cost does not contain
   `‖𝔇‖`, is positioned honestly.
4. **Glauber-specificity** (Thms 11, 12): for Metropolis weights the Pick criterion fails already
   at `d = 2`, and an exact 2×2 witness gives 49/128 + 3√1649/640 = 0.5732 > ½. Prop 13
   characterises exactly which acceptance weights the method covers: those whose symbol, in the
   Cayley/cogenerator coordinate, lies in the closed unit ball of `H^∞(𝔻)`.

---

## 2. Evaluation

### 2.1 Correctness — what I personally checked, and how

I re-derived or recomputed essentially every load-bearing statement. I downloaded the GCDK
source (`export.arxiv.org/e-print/2405.20322`, tarball dated 26 Jan 2026 = v2) and checked the
paper's quotations, numbering and line numbers against it directly.

**Proved correct by hand:**

* Lemma 2 (Pick identity): `1−mᵢmⱼ = λ(xᵢ+xⱼ+λ)/((xᵢ+λ)(xⱼ+λ))`, hence
  `Pᵢⱼ = dᵢdⱼ(1 + λ/(xᵢ+xⱼ))` with `dᵢ = √(2λxᵢ)/(xᵢ+λ)`. Exact.
* Theorem 1: the rearrangement (5) is a correct double-sum interchange with
  `c^{(k)}ᵢ = B_{ki}vᵢ = m^{(k)}ᵢ e^{(k)}ᵢ` and `m^{(k)}` the Lemma-2 multiplier at `λ = x_k`;
  Step 2 is `(A†A)∘Γ ⪯ ‖A‖²(I∘Γ) = ‖A‖²I` by Schur, using `Γᵢᵢ = 1`. The strictness argument
  (collapse to distinct nodes, `Γ̂ − diag(m̂)Γ̂diag(m̂) ≻ 0`) is correct, including the
  degenerate-spectrum case. I found no gap.
* Theorem 2: the extremal family gives `½X²/(1+X)²` with `X = e^{T/2}`; `κ(1) = ½·(½)² = 1/8`.
  At 60 digits the deficits are 6.67·10⁻³, 1.39·10⁻¹¹, 1.93·10⁻²², 3.72·10⁻⁴⁴ at
  T = 10, 50, 100, 200 — **exactly the printed values**.
* Theorem 4: the dilation identities `G†G = |a₀⟩⟨a₀|⊗𝒯†[I]` and
  `(S⁻_Ĥ[G])†S⁻_Ĥ[G] = |a₀⟩⟨a₀|⊗D` are correct; the ¼‖𝕋‖ step is GCDK's, verbatim.
* Theorem 12 (Metropolis witness): recomputed in exact arithmetic —
  `S^M[A] = 2^{-1/2}[[1,−1],[¼,1]]`, `D = [[17/32,−3/8],[−3/8,1]]`,
  `S_c[D] = [[17/64,−3/20],[−3/20,½]]`, tr = 49/64, det = 353/3200, discriminant/4 =
  14841/409600 = 9·1649/640², top eigenvalue 0.5731619422273152. **Every digit checks.**
* Theorem 11: for `x = (2,½)`, `λ = 2` and `λ = 1` the congruent matrices `Q` and the
  determinants −9/25 and −4/25 are exactly right.
* Prop 13: I checked the Cayley computation independently —
  `Γᵢⱼ = √((1−wᵢ²)(1−wⱼ²))/(1−wᵢwⱼ)` under `x = (1+w)/(1−w)`, so after the stated congruence the
  condition is literally the Pick matrix of ψ. The scaling reduction and the normal-families
  passage (with two-node Schur–Pick supplying continuity) are correct. Classical, and the paper
  says so.
* Prop 6 (App. B): the term-by-term chain `¼(1+2L) + ⅛ = 3/8 + L/2` is correct, and the
  parenthetical noting that GCDK's Theorem 19 is stated for `f: ℝ→[0,1]` while the step actually
  used (Grothendieck/Bennett cb-norm equality for Schur multipliers) is unconditional is exactly
  the right kind of care — the Glauber symbol of `S` is `[−½,½]`-valued.

**Recomputed numerically (my own code, no code shared with the authors):**

* Table 2 (GCDK's Ω(log d) Kwapień–Pełczyński witness), all six rows, to the last printed digit:
  e.g. d = 1025, scale 16 → `‖S⁻[A]‖/‖A‖ = 2.132`, `‖D‖ = 4.547`, bracket 0.593,
  target 0.088; and `‖A‖ = 3.131` at d = 1025. The qualitative point (everything a circuit in `F`
  pays for grows; the quantity Thm 1 controls stays in 0.09–0.24) is real.
* App. C, all five readings: with INNER = (1 + (1+e^{1/4})/(2(1−e^{−1/4})))² = 37.980 and
  `OUTER = Σ_ℓ e^{−|ℓ|/4}e^{1/4}B(|ℓ|)`, I reproduce
  **531.41 / 592.04 / 627.34 / 788.13 / 1020.08** — the printed 531.4 / 592.0 / 627.3 / 788.1 /
  1020.1. The "tighter transcription" remark reproduces as 363–492 (printed ≈364–492).
* Route (N) and (N′): L = 4.677, 3/8+L/2 = 2.713 at β‖H‖ = 10⁶; the ladder 0.690, 1.614, 2.713,
  3.813, 4.912; L_ε = 8.651, ε′ = 1.30·10⁻⁸, L_{ε′} = 10.035, α_N = 33.11 n; the lattice numbers
  17.03 n, 3.75 n, and the ratios 4.54× and 8.83×. All correct.
* Open Problem 1: at λ = 1 with d nodes log-spaced on [e⁻²,e²] and 150-digit arithmetic I get
  `c² = 1.926, 30.68, 1.014·10⁴, 9.626·10⁶` at d = 4, 8, 12, 16 — the printed values — while the
  Glauber control is 0.9619, 0.9905, 0.9956, 0.9974, i.e. strictly below 1 as Lemma 2 requires.
  (My first attempt at this used a power iteration on the non-normal `Γ⁻¹M` and reported 1.061
  for Glauber; that is an artefact of the method, not of the paper. The symmetric
  Cholesky-reduced computation is the right one.)
* Fig. 3: independent L-BFGS search gives (Ma) suprema 0.5842, 0.6188, 0.6234 at d = 2,3,4 and
  `K(γ_M) ≈ 1.090` at d = 2 — consistent with the printed 0.584 / ≈0.62 and 1.090; the Glauber
  maxima come out at 0.49999998, i.e. ≤ ½ as Thm 1 requires.
* Downstream sweep: over 500 random *self-adjoint* CP maps (d ≤ 7, ≤ 6 Kraus) I confirm
  `𝔇 ⪯ 0`, `𝔇|√ρ⟩ = 0`, and ratios below the certified values.

**Checked against the GCDK source, statement by statement:**

* The conjecture is quoted verbatim and is at **l. 2170** of the v2 source, exactly as
  footnoted. ✔
* The ¼‖𝕋‖ step is at **l. 2180–2182** and the dilation at **l. 2184**, exactly as footnoted. ✔
* `lem:ADiscBound` = **Lemma 6**, `cor:concreteBounds` = **Corollary 3**, `thm:SImp` =
  **Theorem 5**, `thm:SSOStrength` = **Theorem 19**, `prop:TruncatedIntegral` =
  **Proposition 5**, the Kwapień witness = **Proposition 4**. I counted the theorem environments
  (including the four `restatable` ones) and every mapping is right. ✔
* "Exactly one numbered statement of [GCDK] depends on their Lemma 6 — their Corollary 4": I
  grepped every reference to `lem:ADiscBound`; there are exactly two, the conjecture and the
  proof of Corollary 4. ✔ Their gap theorems go through Michalakis–Zwolak stability and never
  touch the lemma. ✔
* The discrete-time normalisation `s = 1 + π⁻¹ln(1+β‖H‖/2)` is verbatim GCDK's, at l. 1400. ✔
* GCDK's β = 0 identification `𝒟₀[X] = Σ_a(½tr_a[X] − X)`, "the generator of the local
  depolarizing channel with spectral gap γ₀ = 1", is quoted correctly, and Thm 10's
  `𝔇 = ¼𝕋 − (3n/4)I` is exactly the vectorisation of it. ✔
* Their gap bound is indeed `≥ ½` for β < β* with β* independent of |Λ|. ✔
* Lin–Tong: the cost `O((α/(ηΔ))log(1/(ηε)))` queries to `U_H` plus `O(1/η)` to `U_I` is
  **verbatim** their Section-4 statement (their γ = this paper's η). The round-1 fix is real. ✔
* Leng–Jiang–Lin (arXiv:2604.22996): their theorem gives `O(√(J/Δ) log(1/ε))` under
  `|⟨φ|σ^{1/2}⟩|² = Ω(1)` and `‖B^♯_j‖,‖B^♭_j‖ = O(1)` (subnormalisations `O(√J)`), with
  `B^♯ = Σ_ν q(ν)e^{−βν/4}A_ν`. The submission's §5.5 description, including the caveat that the
  `O(1)` assumption does not transfer to the Glauber weight, is accurate. ✔

**Two things I found that are *not* right (both fixable without new mathematics):**

* **(A) The "never worse than the elementary estimate" claim fails at small β‖H‖ on the paper's
  own definition of route (N).** Prop 6 and Table 1 define route (N) with `L := ‖𝒮‖_{∞→∞}`, the
  *true* superoperator norm. At β = 0 that norm is exactly **0** (the symbol ½tanh(ν/4)
  vanishes), so Prop 6 gives `‖S_c[D]‖ ≤ (3/8)‖𝒯†[I]‖ < ½‖𝒯†[I]‖`; indeed the truth there is
  ⅛‖𝒯†[I]‖. More generally `‖𝒮‖_{∞→∞} ≲ ‖H‖/4` for small ‖H‖ (the symbol is `ν/8 + O(ν³)` and
  the multiplier by `ν` is `ad_H`, of `∞→∞` norm ≤ 2‖H‖), so `3/8 + L/2 < ½` throughout
  β‖H‖ = O(1). All the *printed* route-(N) numbers substitute GCDK's published upper bound
  `L ≤ ½ + π⁻¹ln(1+β‖H‖/2) ≥ ½`, for which `3/8+L/2 ≥ 5/8 > ½` always — so the numbers are safe
  and the comparison is defensible; the **statement** is not. This is required change 1.
* **(B) `𝔇 ⪯ 0` and `𝔇|√ρ⟩ = 0` do not hold at the generality at which §5.1 asserts them.**
  §5.1 introduces `𝒯` as an arbitrary CP map and then says "since `𝔇 ⪯ 0`, the negative of the
  frustration-free parent Hamiltonian of `|√ρ⟩`"; Cor 5 repeats it. With non-Hermitian Kraus
  operators I get, on a random d = 4, 2-Kraus instance, `λ_max(𝔇) = +0.34` and
  `‖𝔇|√ρ⟩‖ = 2.95` against `‖𝔇‖ = 10.2`. With Hermitian jumps — GCDK's actual setting — both
  facts hold to 10⁻¹⁴ over 500 instances. Theorem 4's norm bound is unaffected (it is true for
  every CP map, as is GCDK's Corollary 4). Required change 2.

Everything else I could check, checked out. I want to record explicitly that the *quantitative
claims about prior work are now scrupulously fair*: the constant is labelled "our
reconstruction" at every occurrence, no reading is privileged, the bracket has moved out of the
abstract, INNER is computed from GCDK's exact geometric sum (5.163) rather than their printed
rounding (5.81) — i.e. in GCDK's favour — the tighter transcription is reported but explicitly
not adopted, and the robustness computation (INNER = 1 ⇒ C_pub ≈ 14, crossover at
β‖H‖ ≈ e⁸⁵) makes the conclusion independent of the reconstruction. This is the right way to
do this, and it is a large improvement on round 1.

### 2.2 Significance

Moderate, and honestly presented — which is itself unusual and valuable. The conjecture is from
a well-known 2024 paper in the most active corner of quantum thermal-state preparation, and it
is now closed, sharply, in both directions. Against that:

* the improvement is to a *certificate*, and the paper proves (Prop 8) that the natural LCU
  family cannot realise it, so nothing anyone runs today gets faster;
* the downstream effect is Θ(n log n) → Θ(n) in the factor α/Δ, with a warm-start factor
  `η⁻¹ = exp(Θ(β²n))` untouched and dominant;
* the walk-free route of Leng–Jiang–Lin is quadratically better in n and never block-encodes
  `𝔇`, as §5.5 says.

So the honest headline is: *a named conjecture is resolved with the optimal constant, and the
optimal constant does not currently buy an algorithm.* The Glauber/Metropolis dichotomy and the
`H^∞`-ball characterisation are, to me, the more durable contribution: they tell a sampler
designer, before any circuit is written, which acceptance rules can carry a
constant-factor-optimal discriminant bound.

### 2.3 Novelty

The mechanism is classical and the paper says so at the right altitude (Pick's criterion at a
Möbius map; Schur's product theorem; Szegő kernel of the half-plane). What is new is (i) the
identification of GCDK's composite map with that object, (ii) the observation that the outer map
*cancels* rather than damps the Ω(log d) blow-up of the inner one, (iii) optimality and
non-attainment, and (iv) Prop 13. Item (ii) is the real insight and it is stated crisply
(the one-line comparison before Thm 1 is the best paragraph in the paper). Nothing here is deep,
but the packaging is exactly right and the import direction — an interpolation-theory positivity
criterion settling a constant in quantum algorithms — is one I would like the QIP audience to
see.

### 2.4 Clarity

High. The certificate/circuit boundary is drawn once, in a box, and respected everywhere; the
attribution paragraphs ("Attribution, said out loud", "what is *not* claimed") are models of the
genre; the open problems are well-posed (OP1 now correctly reports `c² = ∞` as a labelled
numerical demonstration rather than advertising a reduction; OP2 asks a sharp question that
Prop 13 does *not* answer; OP3 is the quantitative form of GCDK's Szegedy question). Two
complaints: the paper is at times *too* forensic (four separate Metropolis Pick-failure counts
in §7), and the verification appendix reads like an audit trail rather than a paper. Also, at
20 pages in a single document it does not obviously match the QIP extended-abstract +
full-version format.

### 2.5 Fit and timing for QIP 2027

Fit: good — quantum Gibbs sampling is squarely in scope, and the object (subnormalisation of a
discriminant) is an algorithmic-cost quantity, not a pure matrix-analysis curiosity. Timing:
good — GCDK v2 is ten months old and the conjecture is live; if this is not presented at QIP
2027 it will be folded into someone's arXiv update and lose its moment. The risk is that the
programme committee reads "constant factor on a bound nobody achieves" and passes; the paper's
own honesty makes that risk higher, and I would defend it on the grounds that honesty is not a
defect.

---

## 3. REQUIRED changes

**1. Repair the "never worse than the elementary estimate" claim, or scope it.**
Abstract: *"a bound simultaneously independent of `β‖H‖` and never worse than the elementary
`Θ(log β‖H‖)` estimate it was designed to beat"*; §1: *"it is never larger than the elementary
`Θ(log β‖H‖)` estimate that GCDK's lemma exists to beat"*; §5.2: *"never worse than route (N)"*.
Route (N) is defined in Prop 6 and Table 1 with `L := ‖𝒮‖_{∞→∞}`, the **exact** norm, and at
β = 0 that norm is 0, so Prop 6 certifies 3/8 < ½ (the truth there being ⅛); the same holds
throughout β‖H‖ = O(1), since `‖𝒮‖_{∞→∞} ≲ ‖H‖/4` for small ‖H‖. Fix by defining the comparator
once, explicitly, as the *certifiable* value `L_pub := ½ + π⁻¹ln(1+β‖H‖/2)` (GCDK's Prop 5), for
which `3/8 + L_pub/2 ≥ 5/8 > ½` unconditionally — a one-line proof of the claim you want —
and by adding one sentence recording that with the exact `‖𝒮‖_{∞→∞}` the elementary route is the
better certificate at β‖H‖ = O(1), which is consistent with Thm 2 because the supremum ½ is
approached only as β‖H‖ → ∞. Table 1's row (N) must then read `3/8 + L_pub/2` with `L_pub`
defined, not `L := ‖𝒮‖_{∞→∞}`.

**2. State the hypothesis under which `𝔇 ⪯ 0` and `𝔇|√ρ⟩ = 0`.**
§5.1: *"Let `𝒯[·] = Σ_a A^a[·](A^a)†` be completely positive"* … *"— equivalently, since
`𝔇 ⪯ 0`, the negative of the frustration-free parent Hamiltonian of `|√ρ⟩`"*, and Cor 5:
*"The facts `𝔇 ⪯ 0`, `𝔇|√ρ⟩ = 0` and `spec(ℒ) = spec(𝒟)` are GCDK's, not ours"*. These require
`𝒯` to be self-adjoint (GCDK's Hermitian jumps); they are false for a general CP map. Random
d = 4, 2-Kraus, non-Hermitian instance: `λ_max(𝔇) = +0.34`, `‖𝔇|√ρ⟩‖ = 2.95` with
`‖𝔇‖ = 10.2`. Add the hypothesis where the parent-Hamiltonian reading and Cor 5 are stated
(Theorem 4 itself needs no change — the norm bound holds for every CP map, which is also the
generality of GCDK's Corollary 4).

**3. Fix the "constructive" column of Table 1.**
Row **(N)** reads coefficient `3/8 + L/2`, "constructive: **yes** (Prop 7)", lattice value
**17.03 n**. Prop 7 does not deliver 17.03 n: it delivers `3/8 + L_{ε′}/2`, i.e. **33.11 n**, as
§6 and App. B both say ("the only constructive row"), and as the abstract says ("8.8× over the
only constructive one"). As printed, Table 1 contradicts the abstract and §6. Split the row into
(N) non-constructive/17.03 n and (N′) constructive/33.11 n, or move the "yes" to a separate row.

**4. Three attribution details, since the paper explicitly invites line-level checking.**
(a) Footnote to §5.2: *"the `‖𝒮‖` bound one line earlier (l. 2021 of the v2 source)"* — the step
`‖𝒮‖_{∞→∞} ≤ ½ + π⁻¹ln(1+‖H‖/2)` is at **l. 2017**, not 2021 (l. 2021 is inside the
"Another smooth approximation" paragraph). The other three line numbers (2170, 2180–2182, 2184)
are correct.
(b) §7 opening: *"GCDK remark, in the sentence closing the proof of their Lemma 6, that …"* — the
Metropolis remark sits **after** `\end{proof}`, not inside it; say "in the sentence immediately
following the proof".
(c) §5.2: *"when they close that subsection with 'this suggests that the operator norm might be
as large as log(‖H‖)‖A‖'"* — that sentence is in the closing paragraph of their §4.2.1 but is
not its closing sentence (which is the "However, in [the appendix] we show that in fact …"
claim). Say "in the closing paragraph of".

**5. Regenerate or delete the stale figure PDFs shipped in `figures/`.**
`fig3_certified_window.pdf` (and the other three standalone PDFs) date from before the round-2
recomputation and carry the **round-1** numbers: "(3.9–7.5)·10³ n", "naive LCU: 19.2 n",
"1.0–2.0·10³", "1/(38.4 n)", "1/((7.8–14.9)·10³ n)". `main.pdf` is correct (the `_body.tex`
files were regenerated), so this is a packaging defect only — but a submission bundle that
contains a figure contradicting the paper's own headline numbers is exactly what this paper
cannot afford.

---

## 4. Optional suggestions

1. Abstract: *"`z ↦ z/(z+λ)` a Schur-class self-map of it"* — "it" is the right half-plane, and
   "Schur-class" means "into the unit disc"; §3 gets this right ("maps the right half-plane into
   the unit disc"), the abstract compresses two statements into one that reads as a slip. Also
   *"Schur's product theorem turns the unit diagonal into ½ and nothing better"* — Schur gives
   the ≤; "nothing better" is Theorem 2's 2×2 family. One extra clause would fix both.
2. Put the closed form of the extremal family, `r(T) = ½e^T/(1+e^{T/2})²`, in the statement or
   proof of Thm 2 rather than only in the Fig. 4 caption; it makes sharpness and non-attainment
   visible in one line.
3. §7 reports four Metropolis Pick-failure counts (1207/2000, 11792/20000, 14209/20000,
   1151/2000, with three different sampling laws). Keep one and move the rest to App. D; the
   theorem is exact and the sampling statistics add nothing to it.
4. Open Problem 1: your own `K(γ_M)` at d = 2 is 1.0902; `(5√5−9)/2 = 1.0901699…`. My independent
   search agrees to five digits. A 2×2 exact optimisation would convert one numerical bar into a
   theorem and give the open problem a hard anchor. (I see you declined this in round 1 for
   dossier reasons; it is a page of algebra and it is worth it.)
5. Table 1 would be more informative with a `β‖H‖ → 0` column: that is where the three routes
   genuinely cross, and displaying it would pre-empt the objection in required change 1 rather
   than merely repairing it.
6. §5.5: *"even a polylogarithmic inflation leaves them quadratically ahead"* — say how much
   inflation the √n can absorb before the comparison flips; you have the numbers.
7. Format: consider the extended-abstract + full-version split the QIP CFP asks for. The body is
   already the right length for the former if §§5.2–5.3 and the verification record move.

---

## 5. Verdict

Would I fight for this talk? I would **argue** for it, and I would not be embarrassed if it were
rejected. What is on offer is a complete, sharp, correct resolution of a named conjecture from a
paper the Gibbs-sampling community reads, obtained by importing a positivity criterion from
interpolation theory in the useful direction, plus a clean dichotomy and a genuine
characterisation of the weights the method covers. The mathematics is a page and the authors
say so; the payoff is a certified constant that no circuit currently attains and the authors say
that too, repeatedly and in a box. I checked the arithmetic against GCDK's source line by line
because the paper stakes its case on that arithmetic, and it survived — with two exceptions, one
of which (the "never worse" claim, item 1) is a real mis-statement in the abstract and one of
which (`𝔇 ⪯ 0` at general CP generality, item 2) is a missing hypothesis. Both are repairable
without new mathematics, and the round-1 revisions were unquestionably real: I reproduced the
recomputed `C_pub` bracket, the new `L`, the Lin–Tong η restoration, the family `F` definition,
the β = 0 retreat and the new Prop 13.

If the PC has room for a well-made, self-aware, medium-significance result, this is one. If the
session is tight, it is the first thing I would cut — not because anything is wrong with it, but
because it does not change what anyone will do next.

**Score: +1** (weak accept — I would speak in its favour)
**Confidence: 4** (I verified the main theorem by hand and reproduced essentially every printed
number; I did not independently re-derive the Leng–Jiang–Lin cost from their appendix, only
their theorem statement and hypotheses.)
