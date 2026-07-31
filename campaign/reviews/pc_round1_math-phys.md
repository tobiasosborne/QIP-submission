# QIP 2027 — PC Review (Round 1)

**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum Glauber dynamics*
**Reviewer persona:** mathematical physicist (open quantum systems, quantum Markov semigroups, mixing times; operator theory — Schur multipliers, complete positivity, Nevanlinna–Pick)
**Score:** **+1** (accept-leaning; I would vote yes but would not spend capital fighting for a talk slot)
**Confidence:** **5**

---

## 1. Summary of the claims, in my own words

Gilyén–Chen–Doriguello–Kastoryano (GCDK, arXiv:2405.20322) build coherent quantum Glauber/Metropolis
samplers. The cost of any route to |√ρ⟩ that consumes a block-encoding of the Szegedy-type
*discriminant* 𝔇 is linear in the block-encoding's subnormalisation, and the smallest achievable
subnormalisation is ‖𝔇‖. GCDK bound ‖𝔇‖ through an appendix lemma
‖𝒮_c[(𝒮⁻[A])†𝒮⁻[A]]‖ = 𝒪(‖A†A‖), and conjecture (v2, l. 2170) that the sharp constant is ½.

This paper proves the conjecture and does five further things:

1. **Theorem 3 (main).** ‖𝒮_c[(𝒮⁻[A])†𝒮⁻[A]]‖ ≤ ½‖A†A‖ for every Hermitian H and every A, with
   *strict* inequality for A ≠ 0. The proof is one page: in the coordinates x_i = e^{E_i/2} the outer
   map 𝒮_c is Schur multiplication by ½Γ, Γ_ij = 2√(x_i x_j)/(x_i+x_j), which is a Gram matrix with
   unit diagonal (Lemma 1, from Cauchy-kernel positivity); the inner map 𝒮⁻ contributes multipliers
   m_i = x_i/(x_i+λ) with λ = x_k the row coordinate, and the key step (Lemma 2) is the algebraic
   identity [(1−m_i m_j)Γ_ij] = Δ(J + λC)Δ, manifestly ⪰ 0; then Schur's product theorem converts
   Γ_ii = 1 into the constant ½.
2. **Theorem 4 (sharpness).** κ(d) = ½ for every d ≥ 2, not attained; κ(1) = 1/8. Witness:
   d = 2, H = diag(0,T), A = |1⟩⟨2|, ratio ½X²/(1+X)², X = e^{T/2}.
3. **Theorem 5.** A rectangular / two-Hamiltonian version for non-square dilations.
4. **Theorem 6 + §4.** The constant carried into GCDK's discriminant corollary:
   ‖𝒮_c[D]‖ ≤ ½‖𝒯†[I]‖ and ‖𝔇‖ ≤ ¼‖𝕋‖ + ‖𝒯†[I]‖, with both proof steps explicitly credited to
   GCDK and only the ½ claimed as new. A reconstruction of the constant hidden in GCDK's 𝒪(·)
   gives a reading-dependent bracket ≈650–1250, and the paper's honest headline is not the ratio
   but the observation that the constant-free published bound never beats the elementary
   Θ(log β‖H‖) estimate in any physical regime.
5. **§4.3, §5.** A carefully drawn certificate/circuit boundary: the ½ is a bound on ‖𝔇‖, no
   block-encoding attaining it is exhibited, Proposition L shows the time-average LCU family
   cannot produce one, and amplification cannot recover the factor. On GCDK's Pauli lattice
   ‖𝕋‖ = ‖𝒯†[I]‖ = 3n exactly, so Theorem 6 certifies ‖𝔇‖ ≤ 3.75n against the truth n at β = 0.
6. **§6.** The ½ is Glauber-specific: for Metropolis weights the Pick matrix
   [(1−m_i m_j)Γ_ij] with m_i = min(1, x_i/λ) is indefinite already at d = 2 (Theorem 8), and an
   exact 2×2 witness gives ‖𝒮_c[D]‖ = 49/128 + 3√1649/640 ≈ 0.5732 > ½ (Theorem 9).

An appendix gives an independent operator-theoretic proof of Lemma 2 via the resolvent of left
translation on L²(0,∞).

---

## 2. Evaluation

### 2.1 Correctness — I verified essentially all of it, and it is right

I re-derived the mathematics line by line and re-computed every numerical claim I could reach.
I also downloaded the GCDK source (`export.arxiv.org/e-print/2405.20322`, tarball dated
23 Jan 2026) and checked every quotation and line-number attribution.

**Re-derived by hand:**

- *Lemma 1.* Γ = 2·diag(√x)·C·diag(√x) with C the Cauchy matrix; the double-alternant evaluation
  det[1/(x_i+x_j)] = ∏_{i<j}(x_i−x_j)²/∏_{i,j}(x_i+x_j) > 0 for distinct positive nodes is correct
  and applies to every leading principal minor, so C ≻ 0 by Sylvester; Γ_ii = 2x_i/(2x_i) = 1. ✔
- *Lemma 2 (the Pick identity).* 1 − m_i m_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ)); multiplying by
  Γ_ij and pulling out d_i = √(2λx_i)/(x_i+λ) leaves exactly (x_i+x_j+λ)/(x_i+x_j) = 1 + λ/(x_i+x_j)
  = (J + λC)_ij. ✔ Verified **symbolically** in sympy over free positive symbols for n = 2,3,4,5:
  `simplify(P − Δ(J+λC)Δ) = 0` in every case.
- *Theorem 3.* The dictionary (𝒮⁻[M])_ij = x_j/(x_i+x_j)M_ij, (𝒮_c[M])_ij = ½Γ_ij M_ij follows from
  e^{ν/2}=x_i/x_j and 2cosh(ν/4)=(x_i+x_j)/√(x_i x_j). ✔ The rearrangement (⋆),
  ⟨v,Gv⟩ = ½Σ_k⟨c^{(k)}, Γ c^{(k)}⟩ with c^{(k)}_i = B_{ki}v_i, is a correct reindexing of the double
  sum (I checked it by hand and numerically in exact rational arithmetic). Step 1 is Lemma 2 with
  λ = x_k; Step 2 is Σ_k⟨e^{(k)},Γe^{(k)}⟩ = ⟨v,((A†A)∘Γ)v⟩ and
  (‖A‖²I − A†A)∘Γ ⪰ 0 ⇒ (A†A)∘Γ ⪯ ‖A‖²(I∘Γ) = ‖A‖²I. ✔
- *Strictness.* The degenerate-node reduction (collapsing w ↦ ŵ over equal x-values) is legitimate
  precisely because both Γ_ij and m^{(k)}_i are functions of (x_i,x_j) alone; the case split on
  ê^{(k)} ≡ 0 (which forces ‖G‖ = 0 < ½‖A†A‖ for A ≠ 0) is complete. ✔ This is the one place where a
  sloppier author would have left a hole; the authors did not.
- *Theorem 4.* B_12 = X/(1+X), D_22 = X²/(1+X)², G_22 = ½X²/(1+X)² → ½. ✔ Deficit
  ½ − r(T) = ½(1+2X)/(1+X)² ~ e^{−T/2}: at T = 10, 50, 100, 200 this is
  6.671·10⁻³, 1.389·10⁻¹¹, 1.929·10⁻²², 3.72·10⁻⁴⁴ — matches the quoted values. ✔
  κ(1) = ½·(½)² = 1/8. ✔
- *Theorem 5 (rectangular).* The proof really is verbatim; k enters only as λ_k. ✔ I ran 20 000
  random rectangular instances (m,n ≤ 6, λ and x spanning 20 decades): every G was PSD and the
  largest ratio was 0.5000000000000002 (one ulp).
- *Theorem 6.* ∫ sech(2πt)dt = ½ and ∫e^{iνt}sech(2πt)dt = ½sech(ν/4) both check. ✔
  The dilation gives G†G = |a₀⟩⟨a₀| ⊗ 𝒯†[I] and (𝒮⁻_Ĥ[G])†𝒮⁻_Ĥ[G] = |a₀⟩⟨a₀| ⊗ D, and
  Σ_a U_t A^a U_t† ⊗ conj(U_{t'}A^aU_{t'}†) = (U_t⊗Ū_{t'})𝕋(U_t⊗Ū_{t'})† has norm exactly ‖𝕋‖. ✔
- *Theorem 7 (β = 0 lattice).* Σ_{α∈{x,y,z}} σ_α⊗σ̄_α = 4|Ω⟩⟨Ω| − I, spectrum {3,−1,−1,−1};
  ‖𝕋‖ = 3n, min spec 𝕋 = −n, 𝔇 = ¼𝕋 − (3n/4)I, ‖𝔇‖ = n. ✔ **Reproduced exactly** by exact
  diagonalisation of the 4ⁿ-dimensional parent Hamiltonian for n = 1,2,3 (‖𝔇‖ = 1.000000, 2.000000,
  3.000000; top eigenvalue 0 to 10⁻¹⁵; 𝔇 Hermitian to machine precision).
- *Appendix A (second proof).* ‖u_x‖ = 1, ⟨u_x,u_y⟩ = 2√(xy)/(x+y), T_λu_x = λ/(λ+x)u_x, and the
  Fourier symbol ĥ(ξ) = λ/(λ−iξ) with |1−ĥ| = |ξ|/√(λ²+ξ²) < 1 pointwise are all correct, including
  the zero-extension/restriction step. **This proof is genuinely independent of Lemma 2**: it never
  uses the factorisation Δ(J+λC)Δ, only the Gram representation of the Cauchy kernel plus
  Plancherel, and it yields the strictness directly. The claim that Lemma 2 makes it "logically
  redundant" is fair.

**Recomputed numerically/symbolically:**

| Claim in the paper | My independent result |
|---|---|
| eq. (14) `eq:ScD`, extended to multi-Kraus | max relative residual **7.8·10⁻¹⁶** over 300 random multi-Kraus instances (d ≤ 6, K ≤ 4); also confirmed against GCDK's own single-Kraus derivation at l. 1076–1079 |
| Thm 8, x = (2,½): Q = [[0,3/5],[3/5,15/8]], det = −9/25; λ = 1: [[0,2/5],[2/5,3/2]], det = −4/25 | reproduced **exactly** in sympy |
| Thm 9: 𝒮^M[A], D = [[17/32,−3/8],[−3/8,1]], 𝒮_c[D] = [[17/64,−3/20],[−3/20,½]], tr = 49/64, det = 353/3200, disc/4 = 14841/409600 | reproduced **exactly**; top eigenvalue − (49/128 + 3√1649/640) simplifies to **0**, value 0.57316194222731518159 — the paper's digits are right |
| INNER = 46.31; C_pub = 647.90 / 721.82 / 764.85 / 960.89 / 1243.68 (R0/R1/R3/R2/R4) | **all five reproduce to the quoted digits** (46.3058, 647.90, 721.82, 764.85, 960.89, 1243.68) |
| Elementary baseline 0.985, 1.975, 3.074, 4.173, 5.273 and 3.601, 4.701, 7.999 | reproduce (0.9853, 1.9746, 3.0738, 4.1732, 5.2726; 3.6013, 4.7007, 7.9990) |
| Table 1 (Kwapień witness, d up to 1025) | **all 20 entries reproduce** from an independently coded implementation: (0.520, 0.271, 0.110, 0.132), (1.247, 1.554, 0.444, 0.167), (1.634, 2.670, 0.513, 0.160), (1.338, 1.789, 0.451, 0.240), (2.052, 4.209, 0.580, 0.158) |
| "over 10⁴ random CP maps … reached 0.458 and 0.748" | my 4000-instance sweep reaches **0.474** and **0.756** — consistent, both still below ½ and 1 |
| Fig. 4: (Ma) sup = 0.584 at d = 2; K(γ_M) = 1.090 | my L-BFGS-B search: **0.584216669** and **1.090168643**; at d = 3,4,5 I get (Ma) 0.620/0.584/0.584 and K(γ_M) 1.0888/1.0890/1.0897 — consistent with the paper's own statement that the d ≥ 3 bars are optimiser spread, not statistics |
| Lattice tightness window ‖𝔇‖/cert ∈ [0.267, 0.764], ‖𝔇‖/n ∈ [1.000, 2.864], ‖𝒮_c[D]‖/‖𝒯†[I]‖ ∈ [0.125, 0.478] | my TFIM sweep gives 0.2667–0.644, 1.000–2.415, 0.125–0.386; the lower endpoints match exactly and everything sits inside the quoted windows |

**Attribution check against the real GCDK source.** Every line number the paper cites is correct in
arXiv:2405.20322v2: the conjecture is verbatim at l. 2170; the "might be as large as log(‖H‖)‖A‖"
remark at l. 1091; `eq:ScD` at l. 1076–1079; the Metropolis remark at l. 2168; the discriminant
corollary at l. 2172 with the ¼‖𝕋‖ step at l. 2180–2182 and the dilation at l. 2184;
`prop:TruncatedIntegral` at l. 1971 stating ‖𝒮^±‖_{∞→∞} ∈ [½, 1 + π⁻¹ln(1+‖H‖/2)];
`thm:SSOStrength` at l. 1949; the Ω(log d) Kwapień proposition at l. 1936–1938. The
"5.81" inside INNER is GCDK's own e^{1/4}/(1−e^{−1/4}) ≤ 5.81 at l. 2166. The attribution paragraph
in §4.1 ("Only the ½ is new") is scrupulous and, having read GCDK's proof, correct.

**Bottom line: I found no mathematical error.** The defects listed in §3 below are numerical
bookkeeping and framing, not mathematics.

### 2.2 What the mechanism actually is (novelty, calibrated)

The paper says Lemma 2 is "the step we want to advertise" and describes the contribution as
importing "a positivity criterion from interpolation theory". I want the framing calibrated, because
an operator theorist will see the following in one line and it should be *in the paper*:

C_ij = 1/(x_i+x_j) is the Szegő kernel of the right half-plane restricted to (0,∞), and Γ is its
normalisation. The multiplier is φ_λ(z) = z/(z+λ), and |z| < |z+λ| for Re z > 0 (since
|z+λ|² − |z|² = 2λ Re z + λ² > 0), i.e. **φ_λ is a Schur-class self-map of the half-plane**.
Lemma 2 is then *literally* the classical Pick positivity criterion for φ_λ, and the "algebraic
proof" is the standard computation. That is not a criticism of correctness — it is a
calibration of how much is being imported. The genuinely new observation is that GCDK's composite
map has exactly this structure and that combining it with the unit diagonal of Γ via Schur's theorem
produces exactly ½ and nothing better. That observation is nice, clean and (as far as I can find)
new: I searched the literature and found no prior proof of the GCDK conjecture.

The same calibration pays off in Open Problem 2, and I think the authors have under-exploited their
own framework — see suggestion (O1).

### 2.3 Significance

Honest accounting, which the paper itself supplies and which I endorse:

- The theorem settles a named conjecture of a well-known paper, sharply, with non-attainment.
- The **downstream consequence is one constant in one corollary of one paper** (the paper says this
  out loud, §5 "What this does not give"), and by its own Proposition L the improvement is invisible
  to the natural circuit family; the walk-free route of Leng–Jiang–Lin (arXiv:2604.22996 — I checked
  the reference is real and the abstract matches the description) does not contain ‖𝔇‖ at all.
- So the algorithmic payoff today is **zero**, and the paper says so about six times.

That is the crux for QIP. Against it I weigh three things that do carry: (i) ‖𝔇‖ *is* the exact
minimal subnormalisation, so a sharp bound on it is the right kind of object even if no circuit
consumes it yet; (ii) the Glauber/Metropolis dichotomy is a real structural finding, not a footnote
— it says the choice of acceptance rule is constrained by a Nevanlinna–Pick condition, which is a
genuinely new design principle; (iii) the §4.2 observation that the published constant-free bound
is asymptotic-only is a service to the field and, I checked, **robust**: even if one optimised
GCDK's argument all the way down to INNER = 1, C_pub would be ≈14 and the crossover would still sit
at β‖H‖ ≈ e^{82}. I recommend the authors add exactly that computation (see O2) because it makes
their headline independent of the reading-dependence they spend a page apologising for.

### 2.4 Clarity

The mathematics is beautifully written — §3 is a model of a one-page proof. §4–§5 are not. The
certificate/circuit disclaimer appears in the abstract, §1, §4.2, §4.3 (as a displayed quote-block),
§4.4 (as a second displayed quote-block), §5 and §7. Three of the five readings of C_pub are
inessential. The effect is that the reader has to work to find the two pages of actual mathematics
inside seven pages of hedging. Scrupulousness is a virtue; this much of it starts to read as
anxiety, and it makes the paper *harder* to trust, not easier, because the reader stops being able
to tell which qualifications are load-bearing. Cut it in half.

### 2.5 Fit and timing for QIP 2027

Fit: yes, marginally — it is a rigorous result about the cost parameter of a mainstream quantum
algorithm, and QIP has accepted comparably "small but sharp" results before. Timing: yes; GCDK v2
(Jan 2026) is current, the conjecture is live, and the walk-free routes (Leng–Jiang–Lin,
Fang–Lu–Tong–Zhao, both April 2026) are correctly positioned. There is no timing hazard.

---

## 3. REQUIRED changes

All of these are actionable without new mathematics. I do **not** believe any of the mathematics is
wrong.

**R1. The R2/R4 mismatch in the §5 ladder — internal inconsistency in the headline number.**
§5 says: *"the reconstructed published certificate 3.89·10³n (reading R0) to 5.77·10³n (R2) … The
certified relative gap therefore improves over the reconstructed published bound by a factor
1.04–1.99·10³"*. Those two ranges are not the same range. I computed the ladder rows: R0 gives
3888.13n → 1036.8×; R2 gives 5766.06n → **1537.6×**; R4 gives 7462.83n → **1990.1×**. So the
"1.99·10³" upper end is R4, while the certificate row quoted just above it is R2. Fix one or the
other — either quote the band as R0→R4 (3.89·10³n to 7.46·10³n, factor 1.04–1.99·10³) or as R0→R2
(factor 1.04–1.54·10³). Note that Fig. 3's caption says the shaded band's edges are "the extreme
readings", i.e. R0/R4, so R0→R4 is the self-consistent choice.

**R2. The crossover bracket in the abstract and §4.2 uses R0/R2 while the C_pub bracket uses R0/R4.**
§4.2: *"Route (N) exceeds route (G) only when ln(1+β‖H‖) > 4.07·10³ (reading R0) or > 6.03·10³
(R2)."* Abstract: *"never beats the elementary Θ(log β‖H‖) bound below β‖H‖ ≈ e^{4070}–e^{6032}"*.
I get 4065.4 (R0), 6031.9 (R2) and **7808.8 (R4)**. Since R4 is inside the advertised bracket
650–1250 and inside Fig. 3's band, the honest range is e^{4065}–e^{7809}. (The claim itself is
unaffected — the conservative floor e^{4065} is what carries "under every reading" — but the quoted
interval must be consistent with the bracket used everywhere else.)

**R3. Proposition N′'s own subnormalisation formula does not produce the number quoted for it.**
Proposition N′ states α_N = ¼α_𝕋 + (¾ + L_{ε′})α_G² with ε′ = ε/(8(1+L_ε)). Appendix B then says
*"On the lattice model at β‖H‖ = 10⁶, ε = 10⁻⁶ this gives α_N = ¼·3n + (¾+8.651)·3n = 28.96n"* —
but 8.651 is L_ε, not L_{ε′}. With the proposition's own ε′ = 1.295·10⁻⁸ one gets L_{ε′} = 10.035
and α_N = **33.11n**, and the "7.7×" in §5 becomes 8.8×. (Also 28.954 rounds to 28.95, not 28.96.)
Either use L_{ε′} consistently or state explicitly that the quoted row uses L_ε and say why.

**R4. State where L comes from, and address GCDK's own tighter bound.**
Proposition N is stated with L := ‖𝒮‖_{∞→∞}, and §4.2 then evaluates it *"with the
information-theoretic L = 1 + ln(1+β‖H‖)/π"* with no citation. That value is GCDK's
`cor:concreteBounds` (l. 1881) — say so. More importantly: GCDK's `prop:TruncatedIntegral` proof
(l. ~2021) *also* states ‖𝒮‖_{∞→∞} ≤ ½ + π⁻¹ln(1+‖H‖/2), which is strictly smaller — at
β‖H‖ = 10⁶ it gives 4.677 instead of 5.398, so 3/8+L/2 = 2.713 instead of 3.074, the lattice
baseline drops 19.19n → **17.03n**, and the advantage over route (N) drops 5.12× → 4.54×. This
matters because the paper *does* use `prop:TruncatedIntegral` for reading R0 (the reading that makes
GCDK's constant look *smallest*), so using the looser `cor:concreteBounds` for the baseline — the
choice that makes route (N) look *largest* — is an asymmetry a hostile reader will notice
immediately in a paper whose whole rhetorical stance is even-handedness. Either use the tighter
bound throughout, or say in one sentence why `cor:concreteBounds` is the right statement-level
bound to quote.

**R5. Two different counts for the same experiment.**
§6: *"the Metropolis Pick matrix fails to be positive semidefinite in 1207 of 2000 random node
sets"*. Fig. 1 caption: *"In this figure's own sweep of 2000 random three-node sets the Metropolis
Pick matrix fails to be positive semidefinite 1151 times"*. Same n = 2000, different counts,
no stated difference in the sampling law. Either state the two node distributions explicitly or drop
one.

**R6. Two different ranges quoted for the same table column.**
§4.3: *"the quantity Theorem 3 controls stays flat at 0.13–0.24"*. Appendix C: *"the quantity
Theorem 3 controls stays flat at 0.09–0.24"*. Table 1's final column runs 0.132–0.240 (I reproduced
all five entries), so the "0.09" is unsupported by anything printed. Fix, or add the row that
produces 0.09.

**R7. Say in one sentence what Lemma 2 *is*.**
§1 "Technique" calls Lemma 2 "the step we want to advertise" and §3 says it "is the Pick positivity
criterion … for the contraction the physics is secretly asking about". A reader who knows the field
needs to be told plainly: C is the Szegő kernel of the right half-plane and m_i = φ_λ(x_i) with
φ_λ(z) = z/(z+λ) a Schur-class self-map of that half-plane (because |z+λ|² − |z|² = 2λRe z + λ² > 0),
so Lemma 2 is the classical Pick criterion instantiated at a Möbius map. Saying this costs one
sentence, calibrates the novelty honestly (which is what the rest of the paper is scrupulous about),
and is a prerequisite for the sharper Open Problem 2 in O1 below.

**R8. Theorem 4's non-attainment clause reads as covering d = 1, where the sup *is* attained.**
*"Then κ(d) = ½ for every d ≥ 2 and the supremum is not attained. Moreover κ(1) = 1/8."* The
non-attainment is a statement about d ≥ 2; at d = 1 the value 1/8 is attained by every A ≠ 0. Add
"(for d ≥ 2)" or "attained for d = 1".

**R9. Appendix B, Step 0: a false parenthetical.**
*"the |0^{m_M}⟩ block of U_M's output is preserved by SEL† and U_p†, which act only on the time
register"*. SEL† = Σ_k|k⟩⟨k| ⊗ e^{−iĤt_k} acts on the time register **and the system**; what is true
(and what the argument needs) is that it acts trivially on the m_M flag register. The construction
itself is correct — I checked that
(U_p†⊗I)·SEL†·(I⊗U_M)·SEL·(U_p⊗I) has ⟨0^q0^{m_M}|·|0^q0^{m_M}⟩ block equal to
(Cα_M)⁻¹Σ_k p_k U_{t_k}MU_{t_k}† — only the justifying clause is wrong.

---

## 4. Optional suggestions

**O1 (the one I would most like to see).** Open Problem 2 asks which detailed-balance weights admit
½, calls the question "a self-contained Nevanlinna–Pick-flavoured question … apparently untouched".
With R7 in hand it is not merely *flavoured*: writing φ_λ(z) := f̃(λ/z), the stated condition
"[(1 − f̃(λ/x_i)f̃(λ/x_j))Γ_ij] ⪰ 0 for all λ > 0 and all node sets" is *exactly* the Pick condition
for the Szegő kernel of the right half-plane, and by Pick's theorem (plus a normal-families argument
to pass from all finite node sets to (0,∞)) it holds **iff φ_λ is the restriction to (0,∞) of an
analytic map of the right half-plane into the closed unit disc, for every λ > 0**. That is a clean
and essentially complete answer to your own open problem, it explains Theorem 8 far better than
"the criterion fails" (min(1,x/λ) has a kink at x = λ and so has no analytic extension — the failure
is structural, not accidental), and it turns the "which acceptance rules?" question into the
concrete and answerable one: *for which detailed-balance weights γ is z ↦ √γ(2 log(λ/z)) a
half-plane Schur function?* I think this would materially strengthen the paper and it costs you a
paragraph, not a new theorem. You already cite Agler–McCarthy; use it.

**O2.** Add the robustness computation for §4.2's headline. The claim "the published constant-free
bound is never quantitatively better in any conceivable physical regime" currently rests on a
reconstruction of somebody else's 𝒪(·), which is the weakest kind of foundation and which you spend
a page defending. But the conclusion does not need the reconstruction to be right: even setting
INNER = 1 (i.e. granting GCDK a perfectly tight inner estimate) leaves C_pub ≈ 14 and a crossover at
β‖H‖ ≈ e^{82}. Say that, and the reading-dependence stops mattering.

**O3.** Halve the hedging. Keep the displayed "Consequence" block in §4.3 and one sentence in the
abstract; delete the repetitions in §4.4, §5 and §7. Keep two readings of C_pub (the extremes) and
move R1/R2/R3 to the appendix.

**O4.** Proposition L's statement begins "Consider any construction of the form …" and its proof is
essentially unfolding the definition of that form. That is fine, but the surrounding prose ("the
natural LCU family cannot produce one", "why this family stops at Θ(log)") reads as a no-go theorem.
Put the class restriction into the statement in bold, and drop "cannot" in favour of "does not".

**O5.** The abstract's *"witness ‖𝒮_c[D]‖ = 49/128 + 3√1649/640 > ½"* uses D without defining it.
Write ‖𝒮_c[(𝒮^M[A])†𝒮^M[A]]‖, or say "for the 2×2 witness of Theorem 9".

**O6.** §5: *"Exactly one numbered statement of [GCDK] carries the constant — the corollary at
l. 2172"*. `lem:ADiscBound` (l. 2066) is also a numbered statement carrying it; you mean "exactly one
numbered *downstream* statement depends on it". One word.

**O7.** In Lemma 1 you note the Gram route C_ij = ∫₀^∞ e^{−x_i s}e^{−x_j s}ds and then say you quote
the determinant route "because it also delivers definiteness". Definiteness is equally immediate
from the Gram route (the u_x are linearly independent for distinct x, being exponentials with
distinct rates). Using the Gram route uniformly would let you delete the Cauchy double-alternant
citation and shorten §3 by four lines.

---

## 5. Verdict

Would I fight for this talk? No — but I would vote for it without reservation, and I would object
strongly to it being rejected as "just a constant".

What is in front of me is a completely correct, fully checkable, genuinely sharp resolution of a
conjecture stated verbatim in a prominent paper, together with a non-attainment result, a rectangular
extension, an exact witness showing the constant is Glauber-specific, and an independent second
proof. I re-derived every step and reproduced every number I could reach — the Pick identity
symbolically, the Metropolis counterexample and witness in exact rational and surd arithmetic
(the surd 49/128 + 3√1649/640 is right to all 16 printed digits), all five C_pub reconstructions,
all twenty entries of the Kwapień table, the β = 0 lattice discriminant by exact diagonalisation, and
the multi-Kraus form of GCDK's `eq:ScD`. I also pulled the GCDK source and checked every line-number
attribution. Everything holds. In fifteen years of refereeing I have rarely had so little to
correct in the mathematics; the nine required changes above are, without exception, bookkeeping.

What tempers my enthusiasm is that the authors themselves have already made the strongest case
against a talk slot: the improvement is a certificate no circuit currently consumes, Proposition L
shows the natural construction cannot realise it, the walk-free routes bypass ‖𝔇‖ entirely, and
GCDK's gap and mixing results are untouched. And the mechanism, once named properly, is the
classical Pick criterion for a Möbius self-map of the half-plane — beautiful, but a lemma. The
paper is therefore an exemplary short contribution rather than a programme, and QIP's scarcest
resource is talk slots, not correctness.

Two things could move me to +2. The first is O1: the framework the authors built answers their own
Open Problem 2, and "which acceptance rules admit a constant-factor-optimal discriminant bound" is
exactly the kind of design principle a QIP audience would take home. The second is O2 plus O3: if
the §4.2 observation were made bulletproof in three lines rather than defended over a page, the
paper's real second contribution — that a widely cited constant-free bound is asymptotic-only —
would land as a finding instead of reading as an apology.

**Score: +1. Confidence: 5.**
