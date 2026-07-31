# QIP 2027 — Programme Committee review, round 1

**Reviewer role:** quantum information theory topic chair (quantum Shannon theory / algorithmic
quantum information / SDP methods)
**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent
quantum Glauber dynamics* (`campaign/paper/main.tex`, 17 pp.)
**Recommendation:** **SCORE 0** (borderline; accept if the required changes land, but I would not
fight for it) — **CONFIDENCE 4**

---

## 1. Summary of the claims, in my own words

Gilyén–Chen–Doriguello–Kastoryano (GCDK, arXiv:2405.20322) build coherently reweighted Gibbs
samplers by quantising the Glauber and Metropolis acceptance rules. The query cost of the
coherent route to `|√ρ⟩` is governed not by the Lindbladian gap but by the norm of the
*discriminant* **D** — the vectorised (minus) parent Hamiltonian of `|√ρ⟩` — because ‖**D**‖ is
exactly the smallest subnormalisation any exact block-encoding of **D** can have. GCDK bound
‖**D**‖ through one appendix lemma, `lem:ADiscBound`, proved only up to an unspecified `O(·)`,
and conjecture in one sentence (v2, source line 2170) that the lemma is true with constant ½.

This submission proves that conjecture and does five further things.

1. **Theorem 3** (main): for every Hermitian `H ∈ C^{d×d}` and every `A`,
   `‖S_c[(S⁻[A])† S⁻[A]]‖ ≤ ½‖A†A‖`, strictly for `A ≠ 0`. The proof is one page: in the
   coordinates `x_i = e^{E_i/2}` the two Schur multipliers become `x_j/(x_i+x_j)` and
   `½Γ_ij` with `Γ_ij = 2√(x_i x_j)/(x_i+x_j)`; `Γ` is a Cauchy Gram matrix with unit diagonal
   (Lemma 1); the *Pick identity* `[(1−m_i m_j)Γ_ij] = Δ(J + λC)Δ` (Lemma 2) makes
   `diag(m)Γdiag(m) ⪯ Γ`; and Schur's product theorem converts the unit diagonal into ½.
2. **Theorem 4**: ½ is optimal for every `d ≥ 2`, never attained; `κ(1) = 1/8`.
   **Theorem 5**: a rectangular / two-Hamiltonian version.
3. **Theorem 6**: GCDK's discriminant corollary with the constant made explicit,
   `‖D‖ ≤ ¼‖T‖ + ‖T†[I]‖`. The authors state loudly and correctly that *only the ½ is new*:
   both proof steps are GCDK's own (their lines 2180–2182 and 2184).
4. A careful "certificate versus circuit" discussion: Prop. N (elementary
   `Θ(log β‖H‖)` baseline, constructive, Prop. N′ writes out the LCU), Prop. L (the natural
   time-average-LCU family provably cannot realise the ½, because an LCU can only add
   subnormalisations), a reconstruction of the constant hidden in GCDK's `O(·)` (claimed
   `≈ 650–1250` across five readings), and the observation that under every reading the
   constant-free published bound only beats the elementary one at absurd `β‖H‖`.
5. **Theorems 8, 9**: the constant is Glauber-specific. For Metropolis weights the Pick matrix
   is indefinite already at `d = 2`, and an exact `2×2` witness gives
   `‖S_c[D]‖ = 49/128 + 3√1649/640 = 0.57316… > ½`.

Three open problems close the paper: the sharp Metropolis constant; a Nevanlinna–Pick-flavoured
characterisation of which detailed-balance weights admit ½; and a construction meeting the
certificate.

---

## 2. Evaluation

### 2.1 Correctness — what I personally checked, and how

I checked essentially everything load-bearing. I downloaded the GCDK source
(`export.arxiv.org/e-print/2405.20322`, the v2 tarball dated 23 Jan 2026 that the footnote
refers to) and re-derived every number with numpy/mpmath.

**Verified correct — the core mathematics.**

* Setup dictionary (eq. 1–4). `S⁻` multiplier `½(1−tanh(ν/4)) = 1/(1+e^{ν/2}) = x_j/(x_i+x_j)`;
  `S_c = ρ^{−1/4}S⁻ρ^{1/4}` has multiplier `1/(2cosh(ν/4)) = √(x_i x_j)/(x_i+x_j)`;
  `∫ dt/cosh(2πt) = ½` and `∫ e^{iνt}/cosh(2πt) dt = ½ sech(ν/4)`. All confirmed symbolically.
* Lemma 2 (Pick identity). `1 − m_i m_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))`, and
  `P_ij = d_i d_j (1 + λ/(x_i+x_j))` with `d_i = √(2λx_i)/(x_i+λ)`. Identity holds by hand; I
  also re-ran it numerically. `J + λC ⪰ 0` is immediate from Lemma 1. **Correct, and pretty.**
* Theorem 3. The rearrangement `⟨v,Gv⟩ = ½ Σ_k ⟨c^{(k)}, Γ c^{(k)}⟩`, the identification of
  `m^{(k)}` with the Pick multiplier at `λ = x_k`, the Schur step
  `(A†A)∘Γ ⪯ ‖A‖²(I∘Γ) = ‖A‖²I`, all check out line by line. The strictness argument (collapse
  to distinct nodes, then `P̂ ≻ 0` and `ê^{(k₀)} ≠ 0`) is correct and complete. **Correct at the
  stated generality** — every Hermitian `H`, every `A`, no genericity assumption, degeneracies
  genuinely handled. 20 000 random instances up to `d = 6` gave max ratio 0.4753; targeted
  L-BFGS-B at `d = 2` returned 0.499999995945 — always below.
* Theorem 4. Extremal family `H = diag(0,T)`, `A = |1⟩⟨2|`: ratio `½X²/(1+X)² → ½`.
  Deficits at 80 digits: `6.67e−3, 1.389e−11, 1.929e−22, 3.72e−44` at `T = 10,50,100,200` —
  exactly the paper's Fig. 2 numbers. `κ(1) = ½·(½)² = 1/8`. **Correct.**
* Theorem 6. GCDK's dilation `G = Σ_a |a⟩⟨a₀| ⊗ A^a` gives
  `G†G = |a₀⟩⟨a₀| ⊗ T†[I]` and `(S⁻_Ĥ[G])†S⁻_Ĥ[G] = |a₀⟩⟨a₀| ⊗ D`; Theorem 3 then gives
  `‖S_c[D]‖ ≤ ½‖T†[I]‖`; triangle inequality finishes. **Correct.** The attribution paragraph
  ("Only the ½ is new") is accurate against lines 2180–2184 of the source.
* Eq. (14) (`eq:ScD`), extended to several Kraus operators: verified numerically to
  `1e−15` relative on 200 random multi-Kraus instances, `d ≤ 6`, `n_K ≤ 4`. The step
  `S⁻[A]† = S⁺[A†]` is exact. Prop. N's arithmetic (`¼ + L/2 + ⅛ = 3/8 + L/2`) is right.
* Lattice model. `T_a = σx⊗σx − σy⊗σy + σz⊗σz` has spectrum `{3,−1,−1,−1}` (checked);
  `‖T‖ = 3n`, `min spec = −n`, so Theorem 6 certifies `3.75n`. Theorem 10 (`‖D‖ = n` at `β = 0`)
  is correct, and I reproduced it by exact diagonalisation on the doubled space for `n = 1,2,3`
  and `β ∈ {0,0.2,0.5,1,2,3,5}`: `‖D‖/n ∈ [1.000, 2.294]`, `‖D‖/(¼‖T‖+‖T†[I]‖) ∈ [0.267, 0.612]`,
  `‖S_c[D]‖/‖T†[I]‖ ∈ [0.125, 0.376]`, top eigenvalue of **D** zero to `1e−15`. Consistent with
  the paper's stated windows.
* Theorem 9 (Metropolis witness). Reproduced in exact arithmetic:
  `D = [[17/32, −3/8],[−3/8, 1]]`, `S_c[D] = [[17/64, −3/20],[−3/20, ½]]`, `tr = 49/64`,
  `det = 353/3200`, top eigenvalue `49/128 + 3√1649/640 = 0.5731619422273152…`. **Correct.**
  Theorem 8's two `2×2` counterexamples (`det Q = −9/25`, `−4/25`) are correct.
* Numerical claims I could re-run all landed: `d = 2` Metropolis (Ma) supremum 0.58422 (paper
  0.584), `K(γ_M) = 1.09012` at `d = 2` (paper 1.090), `K(γ_G) = 4` exactly.
* Every quoted GCDK line number I checked is accurate: the conjecture sentence at 2170 is
  verbatim; 2180–2182 and 2184 are quoted correctly; the "might be as large as `log(‖H‖)‖A‖`"
  remark is at 1091; `prop:TruncatedIntegral` is at 1971; the `Ω(log d)` Kwapień witness is at
  1936–1938; the Szegedy question is at 690–696. The claim that exactly one numbered GCDK
  statement carries the constant is true (grep on `lem:ADiscBound` returns 2066, 2068, 2170, 2184).
* The five `C_pub` readings reproduce to the digit: 647.90 / 721.82 / 764.85 / 960.89 / 1243.68,
  from `INNER = (1+e^{1/4}/(1−e^{−1/4}))² = 46.306` and
  `OUTER = Σ_{ℓ∈Z} e^{−|ℓ|/4} e^{1/4} B(|ℓ|)`. Prop. N's ladder (0.985, 1.975, 3.074, 4.173,
  5.273) and the implementable variants (3.601, 4.701, 7.999) reproduce exactly.
* Bibliography spot-check: the 2026 references I doubted (Leng–Jiang–Lin 2604.22996,
  Fang–Lu–Tong–Zhao 2604.07214) exist with the stated authors and titles. I downloaded LJL and
  confirmed the `O(√(J/Δ) log(1/ε))` cost (their line 416), the `B^♯/B^♭` definitions (their line
  359), and that they assume black-box block-encodings of `B^♯, B^♭` (their line 411), so the
  submission's caveat about the subnormalisation assumption is fair.

**So: the headline theorem is right, sharp, and proved at the generality claimed.** I have no
doubt about Theorems 3, 4, 5, 6, 8, 9, 10. That is the good news, and it is substantial news.

**Found to be wrong or unfair — all downstream of the theorem.**

* **Open Problem 1 contains a false claim.** The paper writes that "`c < ∞` uniformly in `n` is
  itself open", where
  `c² = sup_{λ>0, x} ‖Γ^{−1/2} diag(m) Γ diag(m) Γ^{−1/2}‖`, `m_i = min(1, x_i/λ)`.
  It is not open: `c = ∞`. Taking `λ = 1` and `n` log-spaced nodes on `[e^{−2}, e^{2}]`, in
  300-digit arithmetic (Cholesky of `Γ`, symmetric pencil), I get
  `c² = 1.926, 30.68, 1.014e4, 9.626e6, 2.976e13, 2.060e20` at `n = 4, 8, 12, 16, 24, 32`,
  while the Glauber control computed by the identical code stays at `1.000000` throughout (so
  this is not conditioning noise). The reason is structural and is visible in the paper's own
  Appendix A: in the cogenerator coordinate `w = (x−λ)/(x+λ)` the Glauber multiplier is
  `ψ_G(w) = (1+w)/2`, entire; the Metropolis multiplier is `ψ_M(w) = min(1, (1+w)/(1−w))`, which
  has a corner exactly at `w = 0`, i.e. at `λ = x_i` — the same place Theorem 8 puts its
  counterexample. A function with a corner has no bounded analytic extension, so the
  interpolation constant must blow up as nodes accumulate there. Consequently the sentence
  "Our framework reduces the upper-bound side to a clean finite-dimensional extremal problem" is
  advertising a vacuous route.
* **Open Problem 2 is very likely already answered by the theory the paper itself cites.**
  Appendix A observes `I − T_λ = ½(I + V)` with `V` the Sz.-Nagy–Foiaş cogenerator of left
  translation on `L²(0,∞)`, i.e. (up to unitary equivalence) the backward shift, whose
  eigenvectors `u_x` are the Szegő kernels. Then a weight `f̃` admits ½ by the paper's argument
  **iff** `ψ(w) := f̃((1−w)/(1+w))` is the restriction to `(−1,1)` of a function in the *closed
  unit ball of `H^∞(D)`*. I tested this on 4000 random node sets each:
  `ψ = (1+w)/2` (Glauber), `w`, `w²`, `((1+w)/2)²`, the Blaschke factor `(w−0.3)/(1−0.3w)`, and
  `0.5(1+w)/2 + 0.5w³` all give `λ_min(P) ≥ −2e−15`; `ψ = 1.02(1+w)/2` fails badly
  (`λ_min = −0.24`); `ψ_M` fails (`−0.85`). The discriminating test is
  `ψ(w) = 1 − w²`: `|ψ| ≤ 1` on `(−1,1)` but `‖ψ‖_{H^∞(D)} = 2`, and the Pick matrix fails
  (`λ_min = −0.563`), whereas `(1−w²)/2` passes. That is exactly the `H^∞`-ball criterion, not a
  real-interval sup criterion. Calling this "apparently untouched" is not sustainable when the
  paper's own remark after Theorem 5 names the cogenerator.
* **The reconstruction of GCDK's constant is not the tightest faithful transcription, and the
  gap runs in the authors' favour.** Two one-line improvements available inside GCDK's own proof:
  (i) their affine-block sum bounds `‖S_c[D_{[k,j]}]‖` by `e^{−|ℓ|/4} e^{1/4} B(|ℓ|)‖D_{[k,j]}‖`
  (their line 2111), but the unconditional `‖S_c‖_{∞→∞} ≤ ½` — which *they* use at lines 2166
  and 2180 — dominates this for `|ℓ| ≤ 5`; taking the minimum term by term shrinks OUTER by
  1.46–2.07×; (ii) their INNER factor uses their rounded shorthand `5.81` where their own chain
  sums exactly to `(1+e^{1/4})/(2(1−e^{−1/4})) = 5.163`, giving `INNER = 37.98` not `46.31`.
  Together the bracket becomes `C_pub ≈ 364–492` (spread factor **1.35**, not 1.92), the lattice
  ladder becomes `≈ 2.2e3 n – 3.0e3 n`, the certified-gap gain becomes `≈ 5.8e2 – 7.9e2` (i.e.
  "of order `10²`–`10³`", not "of order `10³`"), and the crossovers move to
  `ln(1+β‖H‖) ≈ 2.3e3 – 3.1e3`. The qualitative headline ("the published constant-free bound
  never beats the elementary one in any physical regime") survives intact — that is the honest
  and durable part of the story — but the *numbers* in the abstract do not.
* **Internal inconsistency in the bracket endpoints** (details in §3, items 2 and 3): the abstract
  and §5 mix an R0–R4 bracket for the constant with an R0–R2 bracket for the thresholds and the
  ladder, while the Fig. 3 caption says the band edges are the extreme readings. I recomputed:
  R0/R1/R3/R2/R4 give crossovers `4065 / 4530 / 4800 / 6032 / 7809` and ladder gains
  `1037 / 1155 / 1224 / 1538 / 1990`. So "`1.04–1.99e3`" is R0–R4 and "`3.89e3 n` to `5.77e3 n`"
  is R0–R2; both appear within four lines of each other.
* **Inconsistent choice of `L`.** §4.2 uses "the information-theoretic `L = 1 + ln(1+β‖H‖)/π`"
  (GCDK's `cor:concreteBounds`), while reading R0 is built on GCDK's strictly better
  `prop:TruncatedIntegral` bound `‖S^±‖_{∞→∞} ≤ 1 + (1/π)ln(1+‖H‖/2)`, i.e.
  `‖S‖_{∞→∞} ≤ ½ + (1/π)ln(1+‖H‖/2)`. With the better bound `3/8 + L/2` at `β‖H‖ = 10⁶` is
  2.714, not 3.074; the lattice row becomes `17.03 n`, not `19.19 n`; and "`5.12×`" becomes
  `4.54×`. Using the loose bound for the baseline you are beating and the tight bound for the
  competitor you are shrinking is exactly the asymmetry a referee is paid to notice.

### 2.2 Significance

Mixed, and the paper is admirably honest about which half is which.

*In favour.* A named conjecture from a well-known paper is settled, with the sharp constant, at
full generality, in one page, by an argument that imports a positivity criterion from
interpolation theory into quantum algorithms. Sharpness plus non-attainment plus the Metropolis
dichotomy (Theorems 8 and 9) make this a complete story rather than a bound. `‖**D**‖` really is
the right quantity for anything that consumes a block-encoding of the discriminant, including
GCDK's own stated plan and their Szegedy question, so the constant is not an idle one.

*Against.* By the authors' own Prop. L, the gain is a cancellation inside `S_c` that no
time-average LCU can realise, and amplification cannot recover it; so no circuit gets faster.
The scope warning attached to Theorem 7 concedes that the walk-free route of Leng–Jiang–Lin does
not contain `‖**D**‖` at all — and its `O(√(J/Δ))` is a *quadratic* improvement in the parameter
that matters, against which a constant-factor improvement in `α` is small change. Strip the
certificate framing and what remains is: a correct one-page proof of a conjectured constant, a
sharp example, and a negative result for Metropolis. That is a good paper. Whether it is a QIP
talk is the question.

I want to be explicit that the paper does *not* oversell: the certificate/circuit boundary is
restated in the same paragraph as every downstream claim, `η^{−1}` is never dropped, the "what
this does not give" paragraph is unusually candid, and the attribution to GCDK is generous and
accurate. This is the most scrupulous framing I have seen on a "we improved a constant" paper.
The defects listed above are therefore doubly annoying: they are in exactly the parts the authors
worked hardest to make bulletproof.

### 2.3 Novelty

The `Δ(J + λC)Δ` factorisation is, as far as I can tell, new in this context, and the
observation that it *is* the Pick criterion — and that Glauber and Metropolis part company
exactly there — is the genuinely interesting idea. The `L²(0,∞)` route in Appendix A is classical
but well-used. The downstream Theorem 6 is honestly labelled as GCDK's proof with one constant
replaced. Theorem 10 (`‖**D**‖ = n` at `β = 0`) is easy but useful as a reality check on the
`3.75n`.

### 2.4 Clarity

High. The prose is disciplined and the paper is easy to referee, which is rare. The four figures
are well designed and the captions state what is measured versus what is proved. Two complaints:
(i) the citation-by-source-line-number convention makes half the attributions unverifiable
without downloading a tarball — I did download it, and everything checked, but no PC member
should have to; (ii) the verification appendix is long and, as the paper itself says, not
load-bearing — it reads as anxiety rather than evidence, and its numbers occasionally disagree
with the body (1207/2000 versus 1151/2000 for the same-sounding Metropolis sweep).

### 2.5 Fit and timing for QIP 2027

Fit: yes. Quantum Gibbs sampling is a central QIP topic, GCDK is a paper the audience knows, and
"the conjectured constant is ½, it is optimal, and here is why Metropolis is different" is a
clean 25-minute story with a real proof on the slides.

Timing: this is the awkward part. The result lands after the field has partly moved past the
quantity it optimises — Leng–Jiang–Lin (April 2026) get `√Δ` without ever block-encoding **D**,
and the submission concedes its results say nothing about that route. A talk that spends its last
five minutes explaining that the improvement is a certificate, not a circuit, and that the fastest
known route does not use the certified object, is a talk that a PC has to want to programme for
the mathematics.

---

## 3. REQUIRED changes

Each of these is actionable without new mathematics, except items 6 and 7 where I believe the
paper's mathematical *claims about openness* are wrong and say precisely where.

1. **Abstract, self-contradictory noun phrase.** Line: *"the published constant, \emph{our
   reconstruction} of an $\mathcal O(\cdot)$ they never claimed, is $\approx650$--$1250$"*. A
   constant that was never claimed is not "the published constant". Rewrite as, e.g., "following
   GCDK's appendix proof step by step yields a constant of order 10²–10³, reading-dependent; GCDK
   themselves state only `O(·)`."

2. **Abstract, mismatched brackets.** Line: *"never beats the elementary $\Theta(\log\beta\|H\|)$
   bound below $\beta\|H\|\approx e^{4070}$--$e^{6032}$"*. `e^{6032}` is reading R2; the constant
   bracket quoted in the same sentence (`≈650–1250`) runs R0–R4, and R4 gives `e^{7809}`. Either
   quote R0–R4 for both (`e^{4065}`–`e^{7809}`) or state a single conservative threshold
   (the minimum over readings, `e^{4065}`). Also fix `e^{4070}`: the value is 4065.4, and the
   companion number is given to four significant figures.

3. **§5, band endpoints contradict the gain factor and the figure.** Lines: *"the reconstructed
   published certificate $3.89\cdot10^{3}n$ (reading R0) to $5.77\cdot10^{3}n$ (R2)"* followed
   four lines later by *"improves over the reconstructed published bound by a factor
   $1.04$--$1.99\cdot10^{3}$"*, while the Fig. 3 caption says the shaded band's *"edges are the
   extreme readings of \cref{eq:readings}"*. R2 is not an extreme reading; R4 is. Make the band,
   the ladder rows, the gain factor, and the caption use the same two endpoints. Same issue for
   *"Route (N) exceeds route (G) only when $\ln(1+\beta\|H\|)>4.07\cdot10^{3}$ (reading R0) or
   $>6.03\cdot10^{3}$ (R2)"* — the R4 value is `7.81e3`.

4. **§4.2, the reconstruction must be labelled as an upper bound on GCDK's proof, and the
   tightened value given.** Line: *"We privilege no reading and quote the bracket
   $C_{\mathrm{pub}}\approx650$--$1250$: of order $10^{3}$, reading-dependent, spread factor
   $1.92$, never a single number."* Two improvements available *inside GCDK's own proof* reduce
   this substantially: (i) replace `e^{−|ℓ|/4}e^{1/4}B(|ℓ|)` by
   `min(½, e^{−|ℓ|/4}e^{1/4}B(|ℓ|))`, using the unconditional `‖S_c‖_{∞→∞} ≤ ½` that GCDK
   themselves invoke at source lines 2166 and 2180 (OUTER drops by 1.46–2.07×); (ii) use GCDK's
   exact geometric sum `(1+e^{1/4})/(2(1−e^{−1/4})) = 5.163` rather than their rounded `5.81`,
   giving `INNER = 37.98`. Result: `C_pub ≈ 364–492`, spread factor 1.35. Report this. It changes
   "of order `10³`" (abstract, §4.2, §5) and the ladder gain (`≈ 5.8e2–7.9e2`) and the crossovers
   (`≈ e^{2278}`–`e^{3087}`). The qualitative conclusion is unaffected and should be stated as the
   headline, exactly as the paper already prefers to do.

5. **§4.2, use GCDK's best available bound for `L` too.** Line: *"With the information-theoretic
   $L=1+\ln(1+\beta\|H\|)/\pi$ the certificate $3/8+L/2$ runs $0.985,\,1.975,\,3.074,\,4.173,\,
   5.273$"*. GCDK's `prop:TruncatedIntegral` — which the paper invokes for reading R0 — gives
   `‖S‖_{∞→∞} ≤ ½ + (1/π)ln(1+‖H‖/2)`, strictly better. With it the row is
   `0.690, 1.614, 2.714, 3.813, 4.912`, the lattice certificate is `17.03 n` not `19.19 n`, and
   the "`5.12×`" in §5 becomes `4.54×`. Either use the better bound throughout or justify in one
   sentence why the weaker one is the right comparator.

6. **Open Problem 1: the claim that `c < ∞` is open is false; `c = ∞`.** Line: *"but honestly:
   $\tfrac12c^2$ is what this route gives, not the sharp constant, and $c<\infty$ uniformly in
   $n$ is itself open."* Evidence: with `λ = 1` and `n` log-spaced nodes on `[e^{−2}, e^{2}]`,
   300-digit arithmetic, `c² = 1.93, 30.7, 1.01e4, 9.63e6, 2.98e13, 2.06e20` at
   `n = 4, 8, 12, 16, 24, 32`; the Glauber control from the same code is `1.000000` at every `n`.
   The mechanism is the corner of `ψ_M(w) = min(1,(1+w)/(1−w))` at `w = 0` (i.e. `λ = x_i`), the
   same degeneracy Theorem 8 exploits. Delete the claim of openness, state `c = ∞` with a proof
   or a clearly labelled numerical demonstration, and withdraw *"Our framework reduces the
   upper-bound side to a clean finite-dimensional extremal problem"* — as it stands the route
   yields no finite bound at all. (Also: `n` is undefined in that sentence; the paper uses `d`
   for dimension throughout.)

7. **Open Problem 2: "apparently untouched" is not sustainable.** Line: *"Characterising the
   admissible weights is a self-contained Nevanlinna--Pick-flavoured question
   \citep{aglerMcCarthy2002PickInterpolation}, apparently untouched"*. In the cogenerator
   coordinate `w = (x−λ)/(x+λ)` the paper's own Appendix A identifies the relevant operator as a
   function of the backward shift, whose eigenvectors are the Szegő kernels; the criterion is then
   that `ψ(w) := f̃((1−w)/(1+w))` lie in the closed unit ball of `H^∞(D)`. I verified this
   numerically on seven test symbols (see §2.1); the sharp test is `ψ = 1−w²`, which satisfies
   `|ψ| ≤ 1` on `(−1,1)` yet fails the Pick condition because `‖ψ‖_{H^∞(D)} = 2`. Either state
   this criterion (with the Sz.-Nagy–Foiaş reference the paper already carries) and reformulate the
   open problem as the *quantitative/`c < ∞`* question, or explain why the `H^∞` route does not
   settle it. As posed, it is the strongest-sounding of the three open problems and it should not
   be the one a referee can dispose of with the paper's own appendix.

8. **Replace source-line citations by numbered results.** Examples: *"(l.\,2170)"*,
   *"\GCDK's step at l.\,2180--2182"*, *"their dilation at l.\,2184"*, *"(l.\,1369)"*,
   *"(l.\,1936--1938)"*, *"(l.\,588--605)"*, *"(l.\,690--696)"*, *"the corollary at l.\,2172"*.
   Internal `\texttt{}` labels (`cor:concreteBounds`, `prop:TruncatedIntegral`, `thm:SImp`,
   `eq:ScD`) have the same problem — they are invisible in the published PDF. Cite by the numbers
   a reader of arXiv:2405.20322v2 actually sees, keeping the line numbers in a footnote if you
   must. I did the download and everything checked out, but the attribution claims are central to
   this paper and must be checkable from the PDF.

9. **§1, unsupported "pays".** Line: *"Every route to $\lvert\sqrt\rho\rangle$ that consumes such
   a block-encoding pays a query cost linear in that subnormalisation
   \citep{lin2020NearOptimalGroundState,gilyen2019QSVT}"*. Those references give upper bounds; the
   paper's own Theorem 7 proves only `α ≥ ‖D‖ − ε_BE` (a statement about the block-encoding, not
   about queries), and the `Θ(α′/α)` amplification cost is a cost of one particular method. Soften
   to "the known routes ... have query cost linear in that subnormalisation, and amplification does
   not reduce it", or state the lower bound you actually mean and cite it.

10. **Abstract, "exactly at `d = 2`".** Line: *"for Metropolis weights the Pick criterion fails
    exactly at $d=2$"*. This reads as "and only at `d = 2`". Theorem 8 says *already* at `d = 2`.
    Replace "exactly" by "already".

---

## 4. Optional suggestions

1. Abstract: *"their discriminant $\bD$ --- the parent Hamiltonian of $\lvert\sqrt\rho\rangle$"*
   drops the "up to sign" that the introduction correctly includes; since `D ⪯ 0`, the parent
   Hamiltonian is `−D`. One word.

2. Reconcile the two Metropolis-Pick failure counts: §6 says *"$1207$ of $2000$ random node
   sets"*, the Fig. 1 caption says *"In this figure's own sweep of $2000$ random three-node sets
   the Metropolis Pick matrix fails ... $1151$ times"*. If these are different experiments, say so
   in six words; if they are the same, fix one.

3. §4.4: `J` is never defined. In Leng–Jiang–Lin `J` is the Kossakowski rank / number of jumps,
   which is `Θ(n)` for the lattice model — so their route is `O(√(n/Δ))` against your certified
   `Θ(n/Δ)`. Saying this explicitly would strengthen, not weaken, the paper: it makes clear that
   your constant is optimal *for the object you bound*, and that the object itself is avoidable.

4. Consider promoting the `H^∞`-ball criterion (required change 7) from an open problem to a
   short subsection. "Which acceptance rules carry a constant-factor-optimal discriminant bound?
   Answer: those whose symbol is an `H^∞` contraction in the cogenerator variable — Glauber is,
   Metropolis is not, and the failure is exactly a corner" is a *better* result than the sharp
   constant itself, and it would change my assessment of significance materially.

5. Prop. L is stated for "any construction of the form 'block-encode `M`, then apply the
   time-average LCU'". Consider saying in one sentence what is *not* covered (e.g. QSVT-based
   implementations of `S_c` that are not linear combinations of conjugations), so the reader can
   see the boundary of the no-go rather than inferring it.

6. The verification appendix could lose half its length without losing credibility. The parts
   that earn their space are Table 1 (the Kwapień witness, which is the numerical content of
   Prop. L) and the exact-arithmetic confirmations of Theorems 8 and 9.

7. Open Problem 3 is the well-posed one and I would lead the open-problems section with it.

8. QIP submissions are normally an extended abstract plus a full version; this is a single 17-page
   document. Check the CFP.

---

## 5. Verdict

Would I fight for this talk? **No — but I would vote to accept it if the required changes are
made, and I would not oppose it.**

The mathematics I can verify is correct, sharp, and genuinely nice: the observation that GCDK's
appendix lemma is secretly a Pick positivity question, that the Cauchy kernel gives the Gram
matrix with unit diagonal, and that Schur's theorem then hands you ½ and nothing better, is the
kind of import that makes a good ten-minute segment of a talk. Sharpness, non-attainment, the
rectangular form, and the Metropolis dichotomy make it a finished piece of work rather than a
remark. The authors' honesty about what the constant does *not* buy is exemplary and I want to
say so on the record.

What holds me at borderline is that everything beyond the one-page theorem is weaker than
advertised, and in a paper whose selling point is scrupulousness that matters more than usual.
The `≈650–1250` reconstruction — which is the number in the abstract, the number in the figure,
and the source of the "factor of order `10³`" headline — leaves a factor 2–3 on the table by
declining two tightenings that GCDK use in the very same proof, and the paper simultaneously uses
the *loosest* available bound for the baseline it is beating. Two of the three open problems do
not survive contact with the paper's own Appendix A: one is false (`c = ∞`, demonstrably) and one
is essentially the classical `H^∞` functional-calculus criterion for the shift. Those are exactly
the parts an information-theory audience would ask about after the talk, and an author who has
been this careful should not be caught by them.

None of this touches Theorems 3–6 and 8–10. If the authors fix the bracket arithmetic, make the
reconstruction faithful in both directions, rewrite the open problems around what is actually
open, and cite GCDK by numbered result rather than by line number, this becomes a clean and
defensible QIP paper — and if they take optional suggestion 4 and turn the `H^∞` criterion into a
theorem, I would move to a clear accept.

**SCORE: 0 (borderline).  CONFIDENCE: 4.**
