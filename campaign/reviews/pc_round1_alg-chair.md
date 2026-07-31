# QIP 2027 — Programme Committee Review (Round 1)

**Submission:** *Half Measures: the sharp constant 1/2 in the discriminant bound for coherent quantum Glauber dynamics*
**Reviewer role:** Topic chair, quantum algorithms (block-encodings, QSVT, quantum walks, Gibbs samplers as algorithms)
**Score:** +1 (weak accept) **Confidence:** 4/5

---

## 1. Summary of the claims, in my own words

Gilyén, Chen, Doriguello and Kastoryano (GCDK, arXiv:2405.20322) build a coherent Glauber Gibbs
sampler by reweighting jump operators with the Schur multiplier
`S^-[A] = Σ_ν (1+e^{ν/2})^{-1} A_ν`. The subnormalisation of any block-encoding of their
continuous-time discriminant `D` is `‖D‖`, and the only bound they prove on the relevant piece
is an appendix lemma
`‖S_c[(S^-[A])† S^-[A]]‖ = O(‖A†A‖)` with an unspecified constant. In a one-line remark they
conjecture the sharp form of that lemma with constant 1/2.

This paper proves the conjecture and does five further things.

1. **Theorem 1.** `‖S_c[(S^-[A])† S^-[A]]‖ ≤ ½‖A†A‖` for all Hermitian `H` and all `A`, strictly
   for `A ≠ 0`. The proof is one page: the multiplier of the outer map `S_c` is `½Γ` with
   `Γ_ij = 2√(x_i x_j)/(x_i+x_j)` a Gram matrix of unit diagonal (`x_i = e^{E_i/2}`); the
   inner multipliers `m_i = x_i/(x_i+λ)` satisfy the Pick-type inequality
   `diag(m) Γ diag(m) ⪯ Γ`, proved by the exact factorisation
   `[(1-m_i m_j)Γ_ij] = Δ(J + λC)Δ`; Schur's product theorem then converts the unit diagonal
   into the constant ½.
2. **Theorem 2.** ½ is optimal for every `d ≥ 2`, is never attained, and `κ(1) = 1/8`.
   Theorem 3 is the rectangular/two-Hamiltonian version needed for non-square dilations.
3. **Theorem 4 (`thm:disc`).** Plugging Theorem 1 into GCDK's own two-step argument gives
   `‖D‖ ≤ ¼‖T‖ + ‖T†[I]‖` with the ½ inside optimal. The authors then *reconstruct* the
   constant hidden in GCDK's `O(·)` — five defensible readings, `C_pub ≈ 650–1250` — and observe
   that under every reading the constant-free published bound is *never* numerically better than
   the elementary `Θ(log β‖H‖)` estimate it was designed to beat, in any physical regime.
4. **Scope.** The paper insists, repeatedly and correctly, that this is a *certificate*, not a
   circuit: no block-encoding at that subnormalisation is exhibited; Proposition L argues the
   natural time-average-LCU family cannot produce one; Theorem 5 states the query-cost
   consequence only for routes that consume a given block-encoding of `D`; §5.4 concedes that
   the walk-free route of Leng–Jiang–Lin does not contain `‖D‖` at all.
5. **Glauber-specificity.** The Pick criterion *fails* for Metropolis weights already at `d = 2`,
   and an exact `2×2` witness gives `‖S_c[D]‖ = 49/128 + 3√1649/640 ≈ 0.5732 > ½`, so GCDK's
   parenthetical "a similar argument shows the same result for the Metropolis variant" does not
   transfer verbatim (their `O(·)` lemma is untouched; the conjectured *constant* is not).

---

## 2. Evaluation

### 2.1 Correctness — what I personally checked, and how

I downloaded the LaTeX source of arXiv:2405.20322 (v2, 23 Jan 2026) and of the two most
load-bearing citations, and re-derived every quantitative claim I could. Scripts in
`numpy/scipy/sympy/mpmath`.

**The core mathematics is correct.** Specifically:

- **Dictionary (eq. 4).** `S_c = ρ^{-1/4}S^-ρ^{1/4}`, `(S^-[M])_ij = x_j M_ij/(x_i+x_j)`,
  `(S_c[M])_ij = √(x_i x_j) M_ij/(x_i+x_j)`, `∫ dt/cosh(2πt) = ½`,
  `∫ e^{iνt}/cosh(2πt) dt = ½ sech(ν/4)` — all verified.
- **Lemma 2 (Pick identity, eq. 8).** Verified **symbolically to exact zero** for free positive
  symbols at `n = 4`: `simplify(P − Δ(J+λC)Δ) = 0`.
- **Theorem 1.** I re-derived the rearrangement (eq. 11) and both steps by hand; the algebra is
  right, including the degeneracy-collapsed strictness argument (`⟨w,Γw⟩ = ⟨ŵ,Γ̂ŵ⟩` because the
  multipliers are functions of `(E_i,E_j)` only). Numerically: 40 000 random instances
  (`d ≤ 6`, energy scales over four decades) give a maximum ratio 0.4907; L-BFGS-B at `d = 2`
  returns 0.499999997 — always strictly below.
- **Theorem 2.** The extremal family has closed form `r(T) = ½e^T/(1+e^{T/2})²`. At 60 digits the
  deficits at `T = 10, 50, 100, 200` are `6.67e-3, 1.389e-11, 1.929e-22, 3.72e-44` — matching
  the paper's figures exactly.
- **Theorem 4 and its attribution.** GCDK's `¼‖T‖` step (l. 2180–2182) and their dilation
  (l. 2184) are quoted accurately; I checked `G†G = |a₀⟩⟨a₀| ⊗ T†[I]` and
  `(S^-_Ĥ[G])†S^-_Ĥ[G] = |a₀⟩⟨a₀| ⊗ D`, and the `(∫p)² = ¼` argument for the first term.
- **eq. (17) `eq:ScD`.** This is GCDK's l. 1076–1079 and it relies on a *non-obvious* sub-identity,
  `S_c[S^+[A†]S^+[A] + S^-[A†]S^-[A]] = S_c[A†]S_c[A]`. I verified that sub-identity numerically
  (residual `4·10^-16`) **and** the paper's multi-Kraus extension (residual `1.8·10^-15`). The
  arithmetic `3/8 + L/2` follows correctly.
- **Proposition N numbers.** `0.985, 1.975, 3.074, 4.173, 5.273` at `β‖H‖ = 10^0…10^12` with
  `L = 1+ln(1+β‖H‖)/π`, and `3.601, 4.701, 7.999` with `L_impl` — all reproduced. I confirmed
  against GCDK that `L` is exactly their `cor:concreteBounds` and `L_impl` exactly their
  `thm:SImp` subnormalisation `ln(1+2‖H‖/(πε))/π`.
- **`C_pub` reconstruction (eq. 19).** `INNER = 46.3058`; all five readings reproduce to two
  decimals: `647.90, 721.82, 764.85, 960.89, 1243.68`; spread factor 1.9196; `2C_pub ∈
  [1.296e3, 2.487e3]`; crossovers `2π(C−0.875) = 4065.4` (R0) and `6031.9` (R2). The
  readings are a fair and honest enumeration of GCDK's `(ln(|ℓ|+2)+c)` shorthand.
- **Theorem 6 (`thm:beta0`).** Exact: `D = ¼T − (3n/4)I` and `‖D‖ = n`, confirmed by explicit
  construction on the doubled space for `n = 1,2,3` (residual 0.0); `‖T‖ = 3n`,
  `min spec T = −n` confirmed.
- **Theorems 7 and 8 (Metropolis).** The congruent matrices
  `Q = [[0,3/5],[3/5,15/8]]` (det `−9/25`) and `[[0,2/5],[2/5,3/2]]` (det `−4/25`) are exactly as
  printed. The `2×2` witness reproduces digit-for-digit in exact sympy arithmetic:
  `S^M[A]`, `D = [[17/32,−3/8],[−3/8,1]]`, `S_c[D] = [[17/64,−3/20],[−3/20,½]]`,
  top eigenvalue `49/128 + 3√1649/640 = 0.57316194222731518…`.
- **Table 1 (Kwapień witness).** All five rows reproduce to every printed digit at
  `d = 17, 65, 257, 1025`, including the near-overflow `scale = 4.0` rows.
- **Figure 4 data.** `Ma` supremum at `d = 2` is `0.584217`, `K(γ_M) = 1.090170` — both
  reproduced independently.
- **GCDK attributions.** Every line-number citation I spot-checked is accurate: the conjecture
  verbatim at l. 2170, the corollary at l. 2172, the Metropolis remark at l. 2168, the
  `log(‖H‖)‖A‖` remark at l. 1091, `spec(L) = spec(D)` at l. 1369, the gap `≥ ½` for `β < β*`
  independent of `|Λ|`, the algorithmic plan at l. 588–605, and the Szegedy
  no-subnormalisation question at l. 690–696.

**I found no mathematical error.** I did find three places where the *interfacing* to the
algorithmic cost model is wrong or overstated, and one systematic numerical inconsistency; these
are Required Changes 1–4 below. None of them touches Theorems 1–3.

### 2.2 Significance

This is where I am much less enthusiastic than the paper is.

The mathematics is sharp and complete: an explicitly stated conjecture in a well-read paper is
closed, with matching lower bound and a clean dichotomy against Metropolis weights. That is real.

But the *algorithmic* payoff is thin, and — to the paper's credit — the paper says so more
clearly than most authors would. Stacking up what actually changes:

- Nothing improves at circuit level. §5.3 and Proposition L are explicit about this.
- GCDK's spectral-gap and mixing-time theorems are untouched (§6, "What this does not give").
- The improvement is in a *certificate* for `α/Δ` on routes that consume a block-encoding of `D`,
  from `Θ(n log n)` to `Θ(n)` on GCDK's lattice model — a `log n`.
- The advertised `10³` is against the authors' own reconstruction of a constant GCDK never
  claimed, and §5.2 then proves that that bound is *never* the best available in any physical
  regime. So the headline number is a comparison against a bound no one would use. The honest
  numbers are `5.12×` and `7.7×`.
- Most importantly for this committee: Leng–Jiang–Lin (arXiv:2604.22996) prepare `|√ρ⟩` in
  `O(√(J/Δ) log(1/ε))` queries without ever block-encoding `D`. On GCDK's own lattice model
  `J = 3n` and `Δ ≥ ½`, so that route is `Θ(√n)` (times the log-subnormalisation overhead §5.4
  itself identifies) against `Θ(n)` here — *quadratically better in `n` even after this paper's
  improvement*, and under a **stronger** warm-start hypothesis than the one this paper carries
  (`|⟨φ|σ^{1/2}⟩|² = Ω(1)` versus `η^{-1} = exp(Θ(β²n))`). §5.4 states that "our results say
  nothing about" that route and stops. For a QIP audience that is the decisive question and it
  needs a number, not a disclaimer (Required Change 5).

So: the value of this paper to the algorithms community is (i) the constant is now known to be
optimal, which retires a question, and (ii) the Pick-positivity criterion is a genuinely
transferable tool — the second open problem ("which detailed-balance weights admit ½?") is the
part I would most want to hear about, because it is a design criterion for acceptance rules that
can be checked before any circuit is written.

### 2.3 Novelty

The reduction is novel; the analysis is classical. `diag(m)Γdiag(m) ⪯ Γ` for
`m_i = x_i/(x_i+λ)` on the Cauchy/Hardy kernel is, as the paper's own Appendix A concedes, the
statement that `I − T_λ = ½(I+V)` is a contraction with `V` the Sz.-Nagy–Foiaş cogenerator —
textbook. The contribution is recognising that GCDK's composite map is exactly that object, plus
the Schur step. That is a good observation and I do not want to undersell it, but the paper's
framing (abstract: "a Pick-matrix identity `Δ(J+λC)Δ`") reads as though the inequality is new.
It should say plainly that Lemma 2 is an algebraic proof of a classical fact and that the novelty
is the identification (Required Change 6).

The sharpness (Theorem 2), the rectangular form, and the Metropolis dichotomy are new and are
the parts I would put on a slide.

### 2.4 Clarity

Genuinely good. The certificate/circuit boundary is drawn in the same paragraph as every claim
that depends on it — that discipline is unusual and I want to commend it explicitly. The
verification record (Appendix C) is the most checkable I have seen in a QIP submission this
cycle; everything I tried to reproduce, reproduced.

Two clarity costs. First, the disclaiming is so heavy that a reader has to work to find what the
paper *does* claim; the (N)/(G)/(T) ladder in particular is spread over three pages of prose and
belongs in a table. Second, the paper never states the trivial comparison
`‖S_c[D]‖ ≤ ½‖D‖` (immediate from Schur plus `Γ_ii = 1`), which is exactly what makes the
theorem non-trivial: the content is that the outer `S_c` *cancels* the `Ω(log d)` blow-up of
`S^-` rather than merely damping it. Adding that one line would let a reader see the point in
five seconds instead of five minutes.

### 2.5 Fit and timing for QIP 2027

Fit: yes. This sits squarely in the 2025–26 Gibbs-sampling wave and speaks directly to the
GCDK/CKG/Davies line. Timing: fine — GCDK v2 is January 2026, the conjecture is still in the
current version, and it is better resolved now than left hanging.

But the timing also *hurts* the paper: the walk-free routes (Leng–Jiang–Lin; Fang–Lu–Tong–Zhao)
appeared in April 2026 and largely obviate the quantity being optimised. A QIP talk on
"we made a subnormalisation optimal for a route that has since been quadratically beaten" needs
to be framed around the Pick criterion and the weight-classification question, not around the
`10³`.

**Format note.** This is a single 17-page A4 document. If QIP 2027 keeps the usual
extended-abstract (≤ 3 pages) plus full-version format, this needs restructuring. Also, the
submitted `.tex` header comments reference internal working paths
(`campaign/attempts/gibbs-mixing-3/final_v2.md`), which is a de-anonymisation risk if the
committee is treating submissions as blind.

---

## 3. REQUIRED changes

**R1. Fix the systematic R2-versus-R4 confusion in the reading bracket.** The paper is
inconsistent about which reading is the upper edge of `C_pub`, and the inconsistency reaches the
abstract and the headline number.

- Abstract, l. 142–144: *"is `≈650`–`1250` and never beats the elementary `Θ(log β‖H‖)` bound
  below `β‖H‖ ≈ e^{4070}`–`e^{6032}`."* The bracket `650–1250` is R0–R4, but `e^{6032}` is the
  R2 crossover. I compute the crossovers `2π(C_pub − 7/8)` as `4065.4` (R0), `6031.9` (R2),
  `7808.8` (R4). If the bracket is R0–R4 the sentence must read `e^{4065}`–`e^{7809}`. As
  written the two halves of the same sentence use different reading sets. (`e^{4070}` is also
  simply the wrong rounding of `4065.4`.)
- §6, l. 799–801: *"the reconstructed published certificate `3.89·10³n` (reading R0) to
  `5.77·10³n` (R2), i.e. `Δ/‖D‖ ≥ 1/(7.78·10³n)` down to `1/(1.15·10⁴n)`"* — then l. 805–806:
  *"improves over the reconstructed published bound by a factor `1.04`–`1.99·10³`."* These
  contradict: `1.99·10³ = 7462.8n/3.75n` requires R4, not R2. Your own figure data
  (`figures/data/fig3_readings.csv`) has `pub_hi` = R4 = `7462.83` and labels R2 as
  `pub_adopt` — and the Figure 3 caption says the band edges are "the extreme readings", i.e.
  R0 and R4, with R2 "the thin line inside it". So the §6 text contradicts both the figure and
  the sentence two lines below it. Pick one convention (I recommend R0–R4 everywhere, since that
  is what the figure and `2C_pub ∈ [1.30·10³, 2.49·10³]` already use) and propagate it.
- §5.2, l. 631–632: *"only when `ln(1+β‖H‖) > 4.07·10³` (reading R0) or `> 6.03·10³` (R2)"* —
  for an "under *every* reading" claim the binding endpoint is R0; quoting R2 as the other
  endpoint is arbitrary. Quote R0 and R4.
- Also: `figures/data/fig3_readings.csv` gives `coeff_of_n = 3888.13` for R0 while
  `6 × 647.897 = 3887.38` (0.02% mismatch, likely a different truncation of the `ℓ`-sum). Make
  the figure data and eq. (19) agree.

**R2. Correct the Lin–Tong cost quotation in Theorem 5(3).** The paper writes
*"QSVT eigenstate filtering [30, 20] prepares a state `ε`-close to `|√ρ⟩` using
`O((α/Δ) η^{-1} log(1/ε))` uses of `U, U†`"*. Lin–Tong (arXiv:2002.12508, Thm 6) give
`O((α/(ηΔ)) log(1/(ηε)))` queries to `U_H` **and** `O(1/η)` queries to `U_I`. The `η` inside
the logarithm is dropped here, and it is not benign: your own §6 establishes
`η = exp(−Θ(β²n))` for the natural start, so `log(1/(ηε)) = Θ(β²n) + log(1/ε)`. This is
especially jarring because the paper states two lines earlier (l. 729–730) that "its `η^{-1}` is
part of the statement and is never dropped". Restore the `η` inside the log and add the `O(1/η)`
queries to the state-preparation oracle.

**R3. Do not assert a query *lower* bound you have not cited.** Introduction, l. 171–174:
*"Every route to `|√ρ⟩` that consumes such a block-encoding pays a query cost linear in that
subnormalisation [30, 20], and amplification cannot buy the factor back [35]."* Neither citation
proves this. Lin–Tong's lower bounds (their Thm 8) are stated for `α = Θ(1)` and give `Ω(1/Δ)`
and `Ω(1/η)` separately; Gilyén–Su–Low–Wiebe give upper bounds; Low–Chuang give an *upper* bound
`O(α'/α)` for uniform spectral amplification, with the matching lower bound a folklore
no-fast-forwarding argument, not a theorem in that paper. This is exactly the certificate/circuit
slippage the rest of the paper polices, running the other way. Either (a) soften to "all known
routes pay linear in `α`, and no amplification route is known that beats `Θ(α'/α)`", or (b) prove
the `Ω(α/Δ)` statement (the rescaling `H → H/α` reduction to Lin–Tong Thm 8(2) is the obvious
route and is one paragraph). The same wording recurs in the quote box at l. 694–696.

**R4. Proposition L is not a proposition.** *"Consider any construction of the form
'block-encode `M` at subnormalisation `α_M ≥ ‖M‖`, then apply the time-average LCU to obtain
`S_c[M]`'."* That is not a mathematically defined class of circuits, so the statement cannot be a
theorem, yet the abstract-level prose ("Prop. L shows the natural LCU family cannot produce one",
l. 693–694) reads as a no-go. Either define the class precisely — the cleanest is: circuits
obtained from the Step-0 template of Appendix B with an arbitrary `(α_M, m, 0)`-block-encoding of
`M` as the inner oracle and any non-negative quadrature `{p_k}` with `Σ p_k → ∫p` — or demote it
to a Remark and adjust every sentence that leans on it. No new mathematics is needed either way.

**R5. Quantify the Leng–Jiang–Lin comparison instead of only disclaiming it.** §5.4 says
*"our results say `nothing` about the cost of the walk-free route"*. For this committee that is
the load-bearing scoping question. Add the head-to-head on your own lattice model: with `J = 3n`
channels and `Δ ≥ ½`, their Theorem gives `O(√(J/Δ) log(1/ε)) = O(√n)` queries against
`α/Δ = Θ(n)` here, i.e. their route is quadratically ahead in `n` *after* your improvement — and
say what the `Ω(log)` subnormalisation of `B^♯ = S^-[A]` that you correctly identify does to that
`√n`. Also, when quoting their `O(√(J/Δ) log(1/ε))` you must quote their hypothesis
`|⟨φ|σ^{1/2}⟩|² = Ω(1)` alongside it — by your own standard on `η^{-1}` (l. 729–730), an
overlap assumption is part of the statement. (I verified the identification
`q(ν) = ½sech(ν/4) ⇒ B^♯ = S^-[A], B^♭ = S^+[A]` analytically; that part is right.)

**R6. Say plainly that Lemma 2 proves a classical inequality.** The abstract sells
*"a Pick-matrix identity `Δ(J+λC)Δ`"* as technique. Appendix A already concedes that eq. (9) is
`‖I − T_λ‖ ≤ 1` for the translation resolvent, i.e. the Sz.-Nagy–Foiaş cogenerator being a
contraction. State in §1 (Technique) that the *inequality* is classical and that the contribution
is the identification of GCDK's composite map with it, plus the elementary factorisation. This
costs you nothing — the sharpness, the rectangular form and the Metropolis dichotomy are the new
mathematics — and it will pre-empt an obvious objection from the operator-theory side of the room.

**R7. Reconcile the two ranges quoted for the same quantity, and the two Kwapień maxima.**
Appendix C, l. 1242–1243: *"`‖S^-[A]‖/‖A‖` climbs to `2.13` while the quantity Thm. 1 controls
stays flat at `0.09`–`0.24`"*, versus §5.3, l. 685: *"stays flat at `0.13`–`0.24`"*, versus
Table 1, whose entries are `0.132`–`0.240` and whose largest `‖S^-[A]‖/‖A‖` is `2.052`
(I reproduce every printed digit of the table, so the table is right). Say which sweep each range
comes from, or make them agree.

**R8. Lead the abstract with the number the body defends.** The abstract says *"the certified
relative gap improves by a factor of order `10³`"*, while §5.2 ("The observation that reframes
the contribution") argues that the `10³` is measured against a bound that is *never* the best
available in any physical regime, and §6 gives the meaningful figures `5.12×` / `7.7×` against
route (N) and `Θ(n log n) → Θ(n)` asymptotically. Leading with a number your own §5.2 disowns
will read as overselling to any PC member who reads only the abstract. Put the `Θ(n log n) → Θ(n)`
and the `5.12×`/`7.7×` in the abstract and demote the `10³` to a parenthetical about the
reconstructed constant.

---

## 4. Optional suggestions

**O1.** Add the one-line trivial comparison `‖S_c[D]‖ ≤ ½‖D‖` (Schur product theorem plus
`Γ_ii = 1`) immediately before Theorem 1, and note that `‖D‖ = ‖S^-[G]‖²` is `Ω(log² d)‖T†[I]‖`
on GCDK's own witness. This makes the content of Theorem 1 — that the outer map *cancels*, not
merely damps, the `∞→∞` blow-up — visible at a glance.

**O2.** Replace the (N)/(G)/(T) prose ladder in §5.2 with a four-column table:
value of the coefficient of `‖T†[I]‖`; `β‖H‖`-dependence; constructive (Y/N); value on the
lattice model at `n`. Right now the reader assembles this by hand across three pages.

**O3.** `K(γ_M)` at `d = 2` looks closed-form. Your Figure 4 data gives `1.0901699436`; I get
`(5√5 − 9)/2 = 1.09016994374947…`, agreeing to all ten digits you report. If that is provable at
`d = 2` it would strengthen the Metropolis open problem considerably (a second exact point
besides Theorem 8), and it is the kind of thing that makes a good slide. I could not identify the
literal-reading (Ma) value `0.5842167346` as an algebraic number of degree ≤ 3 by PSLQ, so that
one may genuinely be transcendental-looking; worth a sentence either way.

**O4.** Open Problem 2 ("which detailed-balance weights admit ½?") is the most valuable thing in
the paper for an algorithms audience, because it is a *pre-circuit design criterion* for
acceptance rules. Promote it: state the condition
`[(1 − f̃(λ/x_i) f̃(λ/x_j)) Γ_ij] ⪰ 0` as a positivity-of-a-Pick-kernel condition, note that it is
a completely-positive-multiplier question about the Hardy-space kernel, and say what a
Loewner/Schur-class characterisation would look like. If you can show it is equivalent to
`ν ↦ √γ(ν)` lying in some operator-monotone or Schur class, that is a QIP talk on its own.

**O5.** Proposition N′ gives block-encoding error `≤ ε(α_T + α_G²)`, which on the lattice model is
`ε·6n` — so downstream use with gap `Δ ≥ ½` needs `ε ≪ 1/(12n)`. Wire this to Theorem 5's
`ε_BE` explicitly and state the resulting `log n` in `L_{ε'}`; at present the two propositions
use incompatible error conventions and the reader has to do the bookkeeping.

**O6.** State somewhere whether `‖D‖ = Θ(n)` for the lattice model is expected to persist to
low temperature. Theorem 6 gives it at `β = 0` and "by continuity … below an `n`-independent
threshold", but the threshold is not quantified and the 112-instance study only reaches `n = 4`.
A sentence on what is and is not known would help.

**O7.** Strip the internal working paths from the `.tex` header comments before submission.

---

## 5. Verdict

Would I fight for this talk? **No — but I would vote to accept it if there is room, and I would
argue hard against rejecting it.**

What is on offer is a correct, sharp, and unusually well-verified resolution of a conjecture that
a prominent 2024–26 paper states in one sentence and leaves open. I checked essentially every
computation in it — symbolically where possible, in exact rational arithmetic where the paper
claims exact arithmetic, and against the arXiv sources of GCDK, Lin–Tong and Leng–Jiang–Lin —
and I could not break it. The Pick-positivity import is the right kind of import: a classical
criterion from interpolation theory settles a constant in quantum algorithms *and* explains
exactly why Glauber and Metropolis part company, which no amount of numerics would have told us.
The Metropolis dichotomy with an exact surd witness is a satisfying piece of work.

What is not on offer is an algorithm. By the authors' own careful accounting, no circuit gets
faster, no gap bound improves, no mixing time improves, and the quantity being optimised does not
appear in the walk-free routes that now dominate this problem. The `10³` in the abstract is
against the authors' own reconstruction of a constant the original authors never claimed, and
against a bound that §5.2 then proves is never the best available. That is honest — remarkably
so — but honesty about a small contribution does not make it a large one.

The four fixable defects I found (R1–R4) are all at the interface between the theorem and the
cost model: an internally contradictory headline factor, a dropped `η` in the Lin–Tong query
count, an asserted-but-uncited query lower bound, and a "proposition" quantifying over an
undefined class of circuits. That an algorithms chair finds four of these in a paper whose
central virtue is scoping discipline is worth saying out loud; they should all be fixed before
this is presented.

On balance: strong on rigour and on the technique import, weak on algorithmic consequence, and
arriving one release cycle after the routes that make its object less central. That is a +1.

**Score: +1. Confidence: 4/5.** (Not 5 only because I am not an expert on the
Nevanlinna–Pick literature and cannot rule out that the identification in Lemma 2 is already
recorded somewhere in interpolation theory; the sharpness and Metropolis results are clearly new.)
