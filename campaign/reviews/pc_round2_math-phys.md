# QIP 2027 — Programme Committee review (round 2)

**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent
quantum Glauber dynamics*
**Reviewer persona:** mathematical physicist (open quantum systems, quantum Markov semigroups,
mixing times; operator theory — Schur multipliers, complete positivity, Nevanlinna–Pick)
**Round:** 2 (revision of a paper I reviewed in round 1; response letter
`response_round1.md` consulted only to check that the revisions are real)
**Score:** **+1** (weak accept) **Confidence:** **4**

---

## 1. Summary of the claims, in my own words

Gilyén, Chen, Doriguello and Kastoryano (GCDK, arXiv:2405.20322v2) build coherent quantum
Glauber/Metropolis Gibbs samplers. The query cost of every route to |√ρ⟩ that goes through a
block-encoding of their discriminant matrix 𝔇 is governed by ‖𝔇‖, and their bound on ‖𝔇‖
runs through an appendix lemma (their Lemma 6) about the composite Schur-multiplier map
A ↦ 𝒮_c[(𝒮⁻[A])†𝒮⁻[A]], proved there only up to an unspecified constant. Immediately after
that lemma they conjecture the sharp form with constant ½.

This paper:

1. **Proves the conjecture** (Thm 1): ‖𝒮_c[(𝒮⁻[A])†𝒮⁻[A]]‖ ≤ ½‖A†A‖ for every Hermitian H
   and every A, strictly for A ≠ 0. The proof is a page. In the coordinates x_i = e^{E_i/2}
   the outer multiplier is ½Γ_ij with Γ_ij = 2√(x_ix_j)/(x_i+x_j) — a Gram matrix with unit
   diagonal built on the Cauchy/Szegő kernel C_ij = 1/(x_i+x_j) (Lem 1) — and the inner
   multiplier at row k is m_i = x_i/(x_i+x_k). The identity
   [(1−m_im_j)Γ_ij] = Δ(J+λC)Δ (Lem 2) makes the Pick positivity criterion for the Möbius
   Schur-class self-map φ_λ(z)=z/(z+λ) an algebraic triviality; Schur's product theorem then
   turns Γ_ii = 1 into the constant ½.
2. **Shows ½ is optimal and not attained** for every d ≥ 2 (Thm 2), with κ(1)=1/8 attained;
   plus a rectangular/two-Hamiltonian version (Thm 3) needed for the Kraus dilation.
3. **Carries the constant downstream** (Thm 5): ‖𝔇‖ ≤ ¼‖𝕋‖ + ‖𝒯†[I]‖, with the ½ inside
   optimal. Both proof steps are explicitly attributed to GCDK; only the ½ is new.
4. **Draws a certificate/circuit boundary** it then refuses to cross: Prop 8 shows that the
   explicitly defined "time-average family" ℱ of LCU circuits cannot realise the gain, because
   an LCU for 𝒮_c contributes only the factor ∫p = ½ and adds the subnormalisation of the
   inner oracle, which is itself Ω(log d) on GCDK's own witness. Amplification is stated not to
   be known to rescue it. Every comparison in the paper is certificate-against-certificate.
5. **Quantifies the gain on GCDK's own Pauli lattice model**: 3.75 n against 17.03 n
   (elementary route (N) at β‖H‖=10⁶), 33.11 n (the only *constructive* row), and
   (3.19–6.12)·10³ n for the authors' own reconstruction of the constant hidden in GCDK's
   𝒪(·). The truth at β = 0 is exactly n (Thm 10).
6. **Shows ½ is Glauber-specific**: for Metropolis weights the Pick matrix fails already at
   d = 2 (Thm 11), and an exact 2×2 witness gives 49/128 + 3√1649/640 = 0.57316… > ½
   (Thm 12). Prop 13 characterises exactly the weights the method covers: those whose
   cogenerator-coordinate symbol ψ(w) = f̃((1−w)/(1+w)) lies in the closed unit ball of
   H^∞(𝔻).

Appendix A gives a second route to the Pick inequality via ‖I − T_λ‖ ≤ 1 on L²(0,∞);
Appendix B the LCU of the elementary baseline; Appendix C the C_pub reconstruction;
Appendix D the verification record.

---

## 2. Evaluation

### 2.1 Correctness — what I personally checked, and how

I re-derived the core proof line by line and then re-ran everything I could in exact or
high-precision arithmetic. Scripts in
`/tmp/claude-1000/.../scratchpad/mp_r2/{c1,c2,c3,c4,c5,c6}.py`.

**The dictionary (§2).** Verified symbolically: f_G(E_i−E_j) = x_j/(x_i+x_j) and
1/(2 cosh((E_i−E_j)/4)) = √(x_ix_j)/(x_i+x_j); ∫ℝ dt/cosh(2πt) = ½ (sympy, exact).

**Lemma 1 (Gram).** The Cauchy double-alternant argument is standard and correctly quoted;
Γ = 2 diag(√x) C diag(√x), Γ_ii = 1. No issue. The alternative
C_ij = ∫₀^∞ e^{−x_is}e^{−x_js} ds is the cleaner statement and is also given.

**Lemma 2 (Pick identity).** Verified **symbolically for free positive symbols**
x₁,…,x_n, λ at n = 2,3,4,5: `simplify(P − Δ(J+λC)Δ) = 0` in every case. The hand derivation
1 − m_im_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ)) and P_ij = d_id_j(1 + λ/(x_i+x_j)) is exactly right,
and positivity follows from J ⪰ 0, C ⪰ 0 and congruence. The half-plane framing is correct:
|z+λ|² − |z|² = 2λ Re z + λ² > 0, and Γ is the normalised Szegő kernel — I checked the Cayley
transform identity Γ_ij = √((1−w_i²)(1−w_j²))/(1−w_iw_j) by hand.

**Theorem 1.** The rearrangement ⟨v,Gv⟩ = ½Σ_k⟨c^(k), Γ c^(k)⟩ with c^(k) = diag(m^(k))e^(k),
m^(k) being the Lemma-2 multiplier at λ = x_k, is correct; so is
Σ_k⟨e^(k),Γe^(k)⟩ = ⟨v, ((A†A)∘Γ)v⟩ and the Schur step (A†A)∘Γ ⪯ ‖A‖²(I∘Γ) = ‖A‖²I. The
strictness argument (collapse to distinct nodes, then P̂ ≻ 0 at one k₀) is correct, including
the degenerate branch where all ê^(k) = 0.

*Falsification attempt.* 2·10⁵ random square instances (d ≤ 6; 35 % with deliberately
degenerate/clustered spectra; 30 % rank-deficient A; energy scales over six decades),
overflow-free multipliers: largest ratio **0.49933907826**. 10⁵ rectangular instances with
λ, x over 80 decades in log-coordinates: largest **0.5000000000000002** (one ulp), min
eigenvalue of G ≥ −1.5·10⁻¹⁶. L-BFGS-B maximisation with 60 restarts at d = 2,…,6: best values
0.4999999999593722 … 0.4999999988886296, always **below** ½. Theorem 1 and Theorem 3 survive.

**Theorem 2 (sharpness).** The d = 2 family gives r(T) = e^T/(2(1+e^{T/2})²) in closed form,
r(0) = 1/8, r → ½, strictly increasing; deficits at T = 10, 50, 100, 200 reproduce the paper's
6.67·10⁻³, 1.39·10⁻¹¹, 1.93·10⁻²², 3.72·10⁻⁴⁴ exactly (sympy, 6 s.f.). κ(1) = 1/8 is right
(both multipliers equal ½ at ν = 0). Padding argument is correct.

**Theorem 5 (discriminant).** The ¼‖𝕋‖ step and the Kraus dilation are indeed GCDK's own — I
pulled the v2 source and read the proof of their Corollary 4 (l. 2180–2184); the transcription
is faithful, including G†G = |a₀⟩⟨a₀|⊗𝒯†[I] and (𝒮⁻_Ĥ[G])†𝒮⁻_Ĥ[G] = |a₀⟩⟨a₀|⊗D. I confirmed
𝒮⁻_Ĥ = I_𝒜 ⊗ 𝒮⁻ because the Bohr multipliers depend on the index pair only through (E_i,E_j).
Over 3000 random multi-Kraus instances the ratios ‖𝒮_c[D]‖/‖𝒯†[I]‖ and
‖𝔇‖/(¼‖𝕋‖+‖𝒯†[I]‖) topped out at 0.4815 and 0.7618 (paper: 0.458, 0.748) — consistent, both
below the bound.

**Prop 6 + Appendix B.** I re-derived 3/8 + L/2 from eq. (10): the operator Cauchy–Schwarz
gives ‖Σ_a 𝒮[A^{a†}]A^a‖ ≤ L‖𝒯†[I]‖ via the dilation, and ‖Σ_a 𝒮_c[A^{a†}]𝒮_c[A^a]‖ ≤
¼‖𝒯†[I]‖, so ½·½(1+2L) + ½·¼ = 3/8 + L/2. Correct. The caveat about GCDK's Theorem 19 being
stated for f: ℝ → [0,1] while the Glauber symbol is not [0,1]-valued, and the observation that
the step actually used (Schur-multiplier ∞→∞ norm = cb norm, Grothendieck/Haagerup) is
unconditional, is exactly right and well handled.

**All route-(N) and route-(G) arithmetic.** Reproduced independently, digit for digit:
3/8+L/2 = 0.6895, 1.6144, 2.7135, 3.8129, 4.9123 at β‖H‖ = 10⁰…10¹²; L_ε = 8.6515,
ε′ = 1.295·10⁻⁸, L_{ε′} = 10.0350, α_N = 33.105 n; 17.0309 n; ratios 4.542 and 8.828.

**The C_pub reconstruction (App. C).** This is the item I was most suspicious of in round 1,
and it now checks out. I read GCDK's Lemma-6 proof in the v2 source. Their
eq. (TildeADiffDecomp) really is **two** geometric sums, and the per-block bound they derive one
line earlier really does carry the factor ½ ("…this further implies
‖(𝒮⁻[A])_{[k+ℓ,k]}‖ ≤ e^{(1−ℓ)/4}·½‖A‖"), which their printed shorthand then drops. Summing
both sums with the ½ gives (1+e^{1/4})/(2(1−e^{−1/4})) = 5.162824…, hence
INNER = (1+5.163)² = 37.9804 — exactly the paper's number, and the correct correction of the
round-1 value 46.31 (= (1+5.805)², i.e. GCDK's own shorthand). Summing
Σ_ℓ e^{−|ℓ|/4}e^{1/4}B(|ℓ|) over ℓ ∈ ℤ with the five B's reproduces
**531.4 / 592.0 / 627.3 / 788.1 / 1020.1** to the printed precision. The INNER = 1 robustness
figure C_pub ≈ 14 also reproduces (13.9917).

**Theorem 10 (β = 0) and the lattice model.** Σ_α σ_α ⊗ σ̄_α = 4|Ω⟩⟨Ω| − I with spectrum
{3,−1,−1,−1} (verified); ‖𝕋‖ = 3n, min spec 𝕋 = −n; and exact diagonalisation of 𝔇 on the
doubled space for n = 1,…,4 gives 𝔇 = ¼𝕋 − (3n/4)I to machine zero and ‖𝔇‖ = n exactly.
The retreat from the round-1 "n-independent β-threshold" is genuinely justified: GCDK's
telescoping bound (their restated Theorem for
‖𝒟^{a,α}_{β,r+1} − 𝒟^{a,α}_{β,r}‖) does carry unspecified constants c₁, c₂, so summing the
tail over 3n terms is not available. Honest.

**Theorem 11 and Theorem 12 (Metropolis).** Both exact witnesses reproduce **digit for digit**
in exact rational arithmetic: Q = [[0,3/5],[3/5,15/8]], det = −9/25 (λ=2) and
[[0,2/5],[2/5,3/2]], det = −4/25 (λ=1); and 𝒮^M[A], D = [[17/32,−3/8],[−3/8,1]],
𝒮_c[D] = [[17/64,−3/20],[−3/20,1/2]], tr = 49/64, det = 353/3200, and
‖𝒮_c[D]‖ = 49/128 + 3√1649/640 = 0.5731619422273151816 > ½. The paper's printed
0.5731619422273152 is correct to all shown digits.

**The c² = ∞ demonstration (Open Problem 1).** Reproduced independently in 300-digit
arithmetic: c² = 1.926, 30.68, 1.014·10⁴, 9.626·10⁶, 2.976·10¹³, 2.06·10²⁰ at
d = 4,8,12,16,24,32, Glauber control 0.9619 … 0.9993 — i.e. the paper's numbers to three
figures, and the Glauber control is correctly reported as < 1 rather than "= 1".

**Metropolis Pick failure rates.** My own sweeps: 14235/20000 with λ ∈ {x_i} (paper: 14209),
11357/20000 with free λ (paper: 11792), 1041/2000 for the three-node/six-decade law (paper:
1151), Glauber 0/20000. Same order, same law, no misreporting.

**Prop 13 (H^∞-ball criterion).** The scaling argument and the Cayley transform are correct;
ψ_G(w) = (1+w)/2, ψ_M(w) = min(1,(1+w)/(1−w)) with the corner at w = 0 (⇔ λ = x_i) are
correct. The discriminating example ψ(w) = 1 − w², |ψ| ≤ 1 on (−1,1) but ‖ψ‖_{H^∞} = 2, really
does have indefinite Pick matrices (I get λ_min down to −0.473 on random 4-node sets; the paper
reports −0.39, same phenomenon), while (1−w²)/2 passes. One gap in the write-up — see required
change 5.

**Appendix A, the second proof: is it genuinely independent?** Yes, for what it claims.
(T_λ u_x)(s) = (λ/(λ+x))u_x(s) and ⟨u_x,u_y⟩ = 2√(xy)/(x+y) check numerically to 12 digits;
the Fourier symbol ĥ(ξ) = λ/(λ−iξ), 1−ĥ = −iξ/(λ−iξ), |1−ĥ| = |ξ|/√(λ²+ξ²) < 1 is right, the
extension-by-zero/restriction step is legitimate, and strictness follows from the pointwise
strict bound. This route to eq. (5) does **not** use the algebraic identity (4) at any point;
it shares only the Gram representation of Γ, which is setup, not substance. The Sz.-Nagy–Foiaş
remark is also right: with A = d/ds and V = (A+I)(A−I)⁻¹ one has T_λ = ½(I−V),
I − T_λ = ½(I+V). So: a genuine second proof — but of Lemma 2, not of Theorem 1 (required
change 4).

**GCDK attribution.** I counted theorem environments in the v2 source. lem:ADiscBound is
**Lemma 6**, the discriminant corollary is **Corollary 4**, cor:concreteBounds is **Corollary
3**, the Kwapień–Pełczyński witness is **Proposition 4**, prop:TruncatedIntegral is
**Proposition 5**, thm:SImp is **Theorem 5**, thm:SSOStrength is **Theorem 19**. Every mapping
in the paper is correct. The conjecture quotation is verbatim and at l. 2170 as claimed; the
¼‖𝕋‖ step and the dilation are at l. 2180–2184 as claimed. §4.2.1, §6.2.1, §1.4, §1.8 all
point where the paper says they do, and the quoted phrase "the generator of the local
depolarizing channel with spectral gap γ₀ = 1" is verbatim. This is a real and complete fix of
the round-1 citation problem. One line number is wrong (required change 3).

**Table 2 (Kwapień sweep).** All six rows reproduce independently:
0.520/0.271/0.110/0.132, 1.247/1.554/0.444/0.167, 1.634/2.670/0.513/0.160,
1.338/1.789/0.451/0.240, 2.052/4.209/0.580/0.158, 2.132/4.547/0.593/0.088 (the paper prints
2.133 in the last row; I get 2.132 — rounding, not an error). ‖A‖ = 3.131 at d = 1025.

**Metropolis suprema (Fig. 3).** (Ma) sup = 0.5842 at d = 2 and 0.6213 at d = 3;
K(γ_M) = 1.0902, 1.0913 — matching the paper's 0.584, 0.62 and 1.090, 1.12 within the stated
spreads. K(γ_G) = 4 exactly is immediate from κ(d) = ½ and γ_G(0)^{3/2} = 1/8.

**Two errors found.** See required changes 1 and 2. Both are statements *around* the
mathematics, not in it; neither touches Theorems 1–3, 5, 10, 11, 12 or Prop 13.

### 2.2 Significance

This is where I remain unenthusiastic, and the paper's own honesty is the reason.

The theorem settles a conjecture stated in print by a well-known group, and settles it
optimally. That is worth something. But the paper then proves, in Prop 8, that the natural
circuit family cannot realise the improvement; concedes that uniform singular-value
amplification costs exactly what the improvement saves; and concedes (§5.5) that the walk-free
route of Leng–Jiang–Lin is quadratically better in n and does not contain ‖𝔇‖ at all. What is
left is: *one constant in one appendix corollary of one paper is now known to be optimal, and
the certified value of α/Δ on one model improves from Θ(n log n) to Θ(n)* — for routes that
consume a block-encoding nobody currently knows how to build at that subnormalisation.

I want to be fair: the scoping is a virtue, not a defect, and the paper is far more useful to
the community than a version that overclaimed would be. But a QIP PC has to ask what the
25 minutes buy the audience, and the honest answer here is "a very pretty half-page proof, a
sharp constant, and a structural dichotomy" — not an algorithm.

The part I would actually most want to hear is Prop 13 and §7: the statement that the method
covers **exactly** the acceptance weights that are Schur-class in the cogenerator coordinate,
with Metropolis failing because min(1,x/λ) has a corner. That is the kind of statement a
sampler designer can use before writing a circuit, and it is genuinely new packaging of
classical interpolation theory into this setting. It is currently §7.1 and one open problem;
in a talk it should be a headline.

### 2.3 Novelty

The three ingredients (Cauchy kernel positivity, Pick's criterion at a Möbius map, Schur's
product theorem) are all classical, and the paper says so at exactly the right altitude — the
round-1 calibration request has been fully honoured ("*Lemma 2 is the Pick positivity criterion
instantiated at a Möbius map*", "*That inequality is classical*"). The novel content is (i)
the identification of GCDK's composite map with the normalised Szegő kernel and its Möbius
multiplier, (ii) the Schur step that converts the unit diagonal into ½, (iii) sharpness and
non-attainment, (iv) the Metropolis obstruction and the H^∞-ball characterisation, (v) the
certificate ladder and the F-family no-go. (i)–(iv) are genuinely new as far as I can
establish; I found no competing or prior proof of the GCDK conjecture in the literature, and
nothing in the samplers line that anticipates the Pick framing.

The novelty is real but *thin per page*: the mathematical core is one page, and the remaining
eleven are careful accounting of what it does and does not imply.

### 2.4 Clarity

Much improved over round 1. The plain-English opening paragraph on what a discriminant is and
why its norm costs queries is the right first paragraph. The (N)/(G)/(T) ladder is now Table 1,
which reads far better than the prose it replaced. The certificate/circuit disclaimer is now a
single box rather than eight repetitions. The abstract is a sentence-level improvement
throughout.

Remaining clarity problems, in decreasing order of annoyance:

* Appendix C — five defensible readings of somebody else's 𝒪(·), a labelled remark reporting a
  *sixth* value the authors decline to adopt, plus a robustness computation — is a page and a
  half of forensic accounting whose own conclusion is "the reading does not matter". It is
  scrupulous and it is also self-defeating. The one sentence that carries the argument is the
  INNER = 1 robustness computation; that could stand alone and the five readings could shrink
  to a footnote.
* The paper still hedges more than a QIP audience will want. "*only that ½ is new*",
  "*we do not build*", "*on the instances tested*", "*evidence, not a proof*", "*a certificate,
  not a circuit*" — each is correct; collectively they make the reader work to find the
  positive claim.
* §5.2's headline sentence ("*That is the honest headline, and it is sharper than
  '≈10³ → 1'*") is meta-commentary about the paper's own earlier framing and should go.

Typography and figures are clean; 20 pages, no over/underfull boxes, no unresolved references.

### 2.5 Fit and timing for QIP 2027

Fit is good: coherent Gibbs samplers, discriminants, and subnormalisation are squarely in
scope, and the GCDK line is active. Timing is fine — the conjecture is unresolved in the
current arXiv version (v2, Jan 2026) and I found no competing resolution. The risk is the
opposite one: by the time of the conference, the walk-free routes may have made ‖𝔇‖ a quantity
nobody optimises, which the paper itself half-concedes.

---

## 3. REQUIRED changes

**R1. The "never worse than the elementary estimate" claim is false as stated, and the
counterexample is the paper's own model.**
Abstract: "*a bound simultaneously independent of β‖H‖ and never worse than the elementary
Θ(log β‖H‖) estimate it was designed to beat*". §5.2: "*Theorem 5 is a bound on ‖𝔇‖ that is
both β‖H‖-independent **and** — unlike route (G) under any reading — never worse than
route (N)*". Table 1 defines route (N)'s coefficient as 3/8 + L/2 with **L := ‖𝒮‖_{∞→∞}**, the
*actual* norm. But 𝒮 has symbol ½tanh(ν/4), so L → 0 as the spectral spread → 0; for d = 2 and
H = diag(0,T) the Schur-multiplier norm is *exactly* ½tanh(T/4), so L < ¼ and
3/8 + L/2 < ½ whenever T < 4 artanh(½) = 2.1972. Concretely, on GCDK's Pauli lattice at
β = 0 one has 𝒮 = 0, so route (N) certifies
‖𝔇‖ ≤ ¼·3n + 2·(3/8)·3n = **3n**, strictly better than Theorem 5's **3.75 n** (the truth is
n, Thm 10). The claim only holds if L is replaced throughout by GCDK's *published bound*
½ + π⁻¹ln(1+β‖H‖/2) ≥ ½. Either (a) state the claim as "never worse than route (N) as
certified by GCDK's own bound on ‖𝒮‖_{∞→∞}", or (b) add the hypothesis ‖𝒮‖_{∞→∞} ≥ ¼
(sufficient: spectral spread ≥ 2.20). One clause in the abstract and one in §5.2; no new
mathematics.

**R2. 𝔇 ⪯ 0 does not hold for the general CP map of eq. (11).**
§5.1: "*be the continuous-time discriminant of […] — equivalently, since 𝔇 ⪯ 0, the negative
of the frustration-free parent Hamiltonian of |√ρ⟩*", stated for an arbitrary
𝒯[·] = Σ_a A^a[·](A^a)†. This is false without self-adjointness of 𝒯. Over 2000 random
instances with general Kraus operators the top eigenvalue of 𝔇 reached **+1.65**; restricting
to Hermitian Kraus operators (𝒯 self-adjoint, GCDK's actual setting) the top eigenvalue was
**+5.7·10⁻¹⁵**, i.e. 𝔇 ⪯ 0 to machine precision. Add the hypothesis where 𝔇 is defined (and
inherit it in Corollary 7, which currently reads as if the localisation applies to the same
generality as Theorem 5). Note Theorem 5 itself is *unaffected* — it never uses 𝔇 ⪯ 0.

**R3. Fix the line number in footnote 6.**
"*its proof obtains the ‖𝒮‖ bound one line earlier (l. 2021 of the v2 source)*". In
arXiv:2405.20322v2 the sentence "*set ε = π/2 in (…) and b = π/(4‖H‖) in (…), so that
‖𝒮‖_{∞→∞} ≤ ½ + π⁻¹ln(1+‖H‖/2)*" is at **l. 2017**; l. 2021 is a bare `\begin{align*}` inside
the following discussion. All the other line numbers you give (2170, 2180–2182, 2184) are
exactly right, which is why this one stands out — if you advertise line numbers for
reproducibility they have to be right.

**R4. Do not call Appendix A "the second proof" of the theorem.**
§1 roadmap: "*app:l2, app:lcu, app:cpub, app:verif hold the second proof, the LCU …*". Appendix
A is a second proof of **Lemma 2** only; Steps 1–2 of Theorem 1 (the sum over k and the Schur
product step) are common to both routes and are proved once. The appendix's own title is
accurate; §1 and the Remark after Theorem 3 ("*a second proof*") are not. Change to "a second
proof of the Pick inequality (Lemma 2)". One word each.

**R5. Prop 13's continuity step skips the boundary case.**
"*The two-node case of (14) is the Schur–Pick inequality, which forces ψ continuous, whence
ψ_∞ = ψ on (−1,1).*" The two-node Pick condition gives the pseudohyperbolic contraction
|ψ(w₁)−ψ(w₂)|/|1−ψ(w₁)ψ(w₂)| ≤ |w₁−w₂|/|1−w₁w₂|, which yields continuity only where |ψ| < 1.
If |ψ(w₀)| = 1 for some w₀ the diagonal Pick entry (1−ψ(w₀)²)/(1−w₀²) vanishes, forcing the
off-diagonal entries to vanish and hence ψ ≡ ψ(w₀) constant. Add that sentence; the statement
is unaffected, but as written the proof has a hole a referee will find.

**R6. State the hypothesis under which the Metropolis dichotomy is a statement about GCDK.**
§7 opens with GCDK's remark that "*a similar argument shows the same result for the Metropolis
variant*" and then correctly says nothing they wrote is contradicted. Good. But Theorem 12 is
stated only in reading (Ma) while the "scale-free comparison" paragraph immediately after mixes
(Ma) and (Mb) numbers (K(γ_M) ≈ 1.1 is (Mb); the 0.62 is (Ma)). Label each number with its
reading in that paragraph and in the Fig. 3 caption. Purely editorial, but the paragraph is
currently the easiest place in the paper to misread.

---

## 4. Optional suggestions

**O1.** Promote Prop 13 (the H^∞-ball characterisation) out of §7.1 and into the introduction's
"Results" paragraph as a co-headline with Theorem 1. It is the most transferable statement in
the paper: it tells a sampler designer, before any circuit exists, which acceptance rules can
possibly carry a constant-factor-optimal discriminant bound by this route. Right now it reads
as an afterthought to the Metropolis counterexample.

**O2.** Compress Appendix C to (i) INNER = 37.98 with GCDK's own two geometric sums, (ii) one
reading, (iii) the INNER = 1 robustness sentence, and put the five-reading table in a footnote.
The current version spends more space defending the reconstruction than the reconstruction
earns. (I checked it and it is faithful — which is precisely why it needs less defending.)

**O3.** §5.2, "*above β‖H‖ ≈ e^{3336} (smallest reading)*". The condition
ln(1+β‖H‖/2) > 2π(C_pub − 5/8) = 3334.72 gives β‖H‖ ≈ 2e^{3334.72} = e^{3335.4}; e^{3336}
rounds the wrong way. (The e^{6406} and e^{85} endpoints are right.) Nobody will check this,
but you invite checking.

**O4.** Table 2, last row: I measure ‖𝒮⁻[A]‖/‖A‖ = 2.132 where you print 2.133. Give one more
digit or round down.

**O5.** Since κ(1) = 1/8 and κ(d) = ½ for d ≥ 2, the function κ is discontinuous at d = 1 in a
way worth one sentence: the whole gain comes from *off-diagonal* Bohr frequencies, which is
also why the Metropolis corner at ν = 0 (λ = x_i) is exactly where things break. That single
observation ties Theorem 2, Theorem 11 and Prop 13 together and is currently spread over three
sections.

**O6.** Consider stating the strictness of Theorem 5 (‖𝒮_c[D]‖ < ½‖𝒯†[I]‖ for 𝒯 ≠ 0), which
Theorem 1 gives you for free and which you currently drop.

**O7.** For the talk: Fig. 2 (the sharpness figure) is the least informative of the four and
Fig. 1(b) (the Pick-matrix panel, currently in the verification appendix) is the most. Swap
them.

---

## 5. Verdict

Would I fight for this talk? No — but I would not fight against it either, and I would be
annoyed if it were rejected for the wrong reason.

The mathematics is correct. I re-derived every step of the core proof, verified the Pick
identity symbolically in free variables, threw 3·10⁵ adversarial instances plus dimension-wise
optimisation at Theorem 1 and Theorem 3 without moving the supremum off ½, reproduced both
Metropolis witnesses in exact rational arithmetic, reproduced the c² blow-up in 300-digit
arithmetic, and independently rebuilt the C_pub reconstruction from GCDK's own source and got
their numbers to the printed precision. The round-2 revisions are real, not cosmetic: the
INNER correction is a genuine reading of GCDK's proof (their printed 5.81 both drops a factor ½
they had just derived *and* drops one of two geometric sums); the GCDK numbering is now
correct in every instance I checked against the v2 source; the β > 0 retreat in Theorem 10 is
correctly justified by GCDK's unspecified c₁, c₂; and Prop 13 is a real addition. I found two
errors, both in framing rather than in theorems, and both fixable in a sentence.

What holds me at +1 rather than +2 is significance, and specifically the fact that the paper
itself establishes the ceiling: Prop 8 says the natural circuit family cannot realise the gain,
amplification cancels it, and §5.5 concedes that the currently best route to |√ρ⟩ does not
contain ‖𝔇‖ at all. A sharp constant with an explicitly demonstrated absence of algorithmic
consequence is a fine paper and a difficult talk. I would place it in the "accept if there is
room" band: it is the most careful submission of its size I have refereed this round, it will
not embarrass the programme, and the Pick/Schur-class dichotomy is a genuinely instructive
half-hour. But if the session is full I would give the slot to something that moves a cost
exponent.

**Score: +1** (weak accept). **Confidence: 4** (I verified the mathematics directly and read
the cited source; my uncertainty is about programme-level significance, not correctness).
