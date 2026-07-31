# QIP 2027 — Programme Committee Review (Round 1)

**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum Glauber dynamics*
**Reviewer persona:** Hamiltonian complexity (local Hamiltonians, spectral gaps, QMA landscape)
**Score:** 0 (borderline)  **Confidence:** 4/5

---

## 1. Summary of the claims, in my own words

Gilyén, Chen, Doriguello and Kastoryano (GCDK, arXiv:2405.20322) build coherent Glauber/Metropolis
Gibbs samplers. The query cost of every route to the purified Gibbs state |√ρ⟩ that goes through a
block-encoding of the *discriminant* 𝖣 — which is, up to sign, the frustration-free parent
Hamiltonian of |√ρ⟩ — is linear in the subnormalisation of that block-encoding, and the smallest
achievable subnormalisation is ‖𝖣‖. GCDK bound ‖𝖣‖ through one appendix lemma,
‖𝒮_c[(𝒮⁻[A])†𝒮⁻[A]]‖ = 𝒪(‖A†A‖), and explicitly conjecture that the constant is ½.

This paper:

1. **Proves the conjecture** (Thm 1): ‖𝒮_c[(𝒮⁻[A])†𝒮⁻[A]]‖ ≤ ½‖A†A‖ for every Hermitian *H* and
   every *A*, strictly for *A* ≠ 0. The proof is one page: in the coordinates x_i = e^{E_i/2}, 𝒮_c
   is the Schur multiplier ½Γ with Γ_ij = 2√(x_i x_j)/(x_i+x_j) a PSD matrix with unit diagonal
   (Cauchy kernel, Lemma 1); 𝒮⁻ acts row-wise as diag(m^{(k)}) with m_i = x_i/(x_i+λ), and the
   "Pick identity" P = [(1−m_i m_j)Γ_ij] = Δ(J+λC)Δ ⪰ 0 (Lemma 2) contracts each row; the Schur
   product theorem then converts Γ_ii = 1 into the constant ½.
2. **Shows ½ is optimal and never attained** for every *d* ≥ 2 (κ(1) = 1/8), with a rectangular /
   two-Hamiltonian generalisation (Thms 2, 3).
3. **Carries the constant into GCDK's discriminant corollary** (Thm 4):
   ‖𝖣‖ ≤ ¼‖𝖳‖ + ‖𝒯†[I]‖, with the authors stating loudly that both proof steps are GCDK's and
   *only* the ½ is new.
4. **Reconstructs the constant hidden in GCDK's 𝒪(·)** — 647.90–1243.68 across five defensible
   readings of their appendix — and then makes the honest observation that reframes the paper: the
   constant-free published bound never beats the elementary Θ(log β‖H‖) route (N) below
   β‖H‖ ≈ e^{4000}, so Thm 4 is the first ‖𝖣‖ bound that is simultaneously β‖H‖-independent and
   quantitatively useful.
5. **Draws a certificate/circuit boundary** (Prop. N′, Prop. L): route (N) is a genuine LCU; the ½
   is a cancellation *inside* 𝒮_c that no time-average LCU can realise, and amplification cannot
   buy it back. Every downstream comparison is labelled certificate-vs-certificate.
6. **Works GCDK's Pauli lattice model concretely**: ‖𝖳‖ = ‖𝒯†[I]‖ = 3n, Thm 4 certifies ‖𝖣‖ ≤
   3.75n, and at β = 0 the truth is exactly *n* (Thm 5), so the certified α/Δ improves from
   Θ(n log n) to Θ(n) — with an explicit paragraph saying that this is a certificate comparison and
   that the warm-start overlap η^{−1} = exp(Θ(β²n)) is a separate, unimproved factor.
7. **Shows ½ is Glauber-specific**: the Pick criterion provably fails for Metropolis weights already
   at *d* = 2 (Thm 6), with an exact witness ‖𝒮_c[D]‖ = 49/128 + 3√1649/640 = 0.5731… > ½ (Thm 7).

---

## 2. Evaluation

### 2.1 Correctness — what I personally checked

I re-derived essentially every load-bearing statement. Scripts in my scratchpad; results:

| Claim | How checked | Result |
|---|---|---|
| Thm 1 | 20 000 random (H, A), d ≤ 6, energy scales 10^{−2}–10^3, overflow-free multipliers | max ratio 0.49416 — never exceeded ½ |
| Thm 2 (sharpness) | d = 2, H = diag(0,T), A = \|1⟩⟨2\| | ratio 0.493329546 at T = 10, deficit 6.670·10^{−3}; 1.389·10^{−11} at T = 50 — **matches the paper's quoted 6.67·10^{−3}, 1.39·10^{−11} exactly** |
| κ(1) = 1/8 | direct | 0.125 ✓ |
| Lemma 2 (Pick identity) | sympy, free positive symbols, n = 2,3,4 | `simplify(P − Δ(J+λC)Δ) = 0` in every case |
| Thm 7 (Metropolis witness) | exact rational + surd arithmetic | 𝒮^M[A], D, 𝒮_c[D] and ‖𝒮_c[D]‖ = 49/128 + 3√1649/640 = 0.57316194222731518159 reproduced **digit for digit** |
| Thm 6 (Pick failure) | exact rationals | Q = [[0,3/5],[3/5,15/8]], det = −9/25; and [[0,2/5],[2/5,3/2]], det = −4/25 ✓ |
| Thm 4 | 3000 random CP maps, d ≤ 6, ≤ 6 Kraus | max ‖𝒮_c[D]‖/‖𝒯†[I]‖ = 0.390, max ‖𝖣‖/cert = 0.641 ✓ |
| Lattice model | exact construction of 𝖣 on 4^n, n ≤ 4 | ‖𝖳‖ = 3n, min spec 𝖳 = −n, 𝖣 = ¼𝖳 − (3n/4)I to 0 (exactly), ‖𝖣‖ = n at β = 0 ✓; ‖𝖣‖/n rises to 2.34 and ‖𝖣‖/cert to 0.62 on TFIM at β = 5, consistent with the reported windows |
| Route (N) numbers | direct | 0.985, 1.975, 3.074, 4.173, 5.273 ✓; L_impl = 8.6515 ✓; α_N = 19.193n and 28.954n ✓ |
| C_pub, five readings | reimplemented INNER × OUTER from GCDK's own source | 647.90 / 721.82 / 764.85 / 960.89 / 1243.68 — **all five reproduce to the stated 2 decimals**, spread 1.9196 ✓ |
| Table 2 (Kwapień) | rebuilt H = integer ladder, A = 1/(i−j), d up to 1025 | rows d = 17, 65, 257, 1025 reproduce to all printed digits, including the 1.3377/0.2401 cross-check the paper itself quotes |
| Attribution quotes | downloaded arXiv:2405.20322v2 source | l. 2170 (the conjecture), 2168 (Metropolis remark), 2180–2182, 2184, 2172, 1091, 1937, 1971, 1881 all say exactly what the paper says they say |
| Leng–Jiang–Lin positioning | downloaded arXiv:2604.22996 source | real paper (Leng, Jiang, Lin, 24 Apr 2026); cost O(√(J/Δ) log 1/ε) ✓; B^♯ = Σ q(ν)e^{−βν/4}A_ν with q = ½sech(ν/4) gives exactly f_G(ν) = 1/(1+e^{ν/2}) = 𝒮⁻, and B^♭ = 𝒮⁺ — I verified this analytically, no numerics needed |
| η = exp(−Θ(β²n)) | closed form for H = Σσ^z: η = cosh(β/2)^n/cosh(β)^{n/2}, ln η ≈ −nβ²/8 | ✓ |

I also checked the proofs line by line. Thm 1's rearrangement (eq. 8), Step 1, Step 2 and the
strictness argument (the collapse to distinct nodes, then Lemma 2 with λ = x_{k₀} on the distinct
node set) are all correct as written; Thm 4's dilation step is correct
((𝒮⁻_Ĥ[G])†𝒮⁻_Ĥ[G] = |a₀⟩⟨a₀|⊗D and G†G = |a₀⟩⟨a₀|⊗𝒯†[I] both check out), and the first-term
bound is genuinely GCDK's. Prop. N's arithmetic (¼(1+2L) + 1/8 = 3/8 + L/2) is right. **I found no
mathematical error in any theorem.** The verification appendix is, unusually, an accurate
description of what the numbers do.

Two things are *not* proved and are asserted:

- **Thm 5's extension off β = 0.** "…and, by continuity of the spectrum in β, for all β below an
  n-independent threshold." Continuity in β at fixed *n* does not give a threshold uniform in *n*;
  a priori the β-window on which ‖𝖣_β‖ ≥ cn could shrink with *n*. This is the one place where the
  Θ(n) scoping — the thing I care most about in this paper — is loose. It is easy to fix (see
  Required Change 2).
- η = exp(−Θ(β²n)) for a local Hamiltonian is asserted; I verified it for a product Hamiltonian and
  believe it, but it is used only in the conservative direction, so this is a suggestion, not a
  defect.

### 2.2 The one real numerical defect

The paper's own headline number is internally inconsistent about which reading bounds the top of
the reconstructed band. In §5:

> "the reconstructed published certificate $3.89\cdot10^{3}n$ (reading R0) to $5.77\cdot10^{3}n$
> (R2), i.e. $\Delta/\|\mathsf D\|\ge 1/(7.78\cdot10^{3}n)$ down to $1/(1.15\cdot10^{4}n)$"

and, two lines later in the same paragraph:

> "improves over the reconstructed published bound by a factor $1.04$--$1.99\cdot10^{3}$"

Those cannot both hold. I computed α = 0.75n + 6·C_pub·n: R0 → 3888.13n (gain 1036.8), R2 →
5766.06n (gain 1537.6), R4 → 7462.83n (gain 1990.1). The factor 1.99·10³ is R4; the band as
written stops at R2. Figure 3's own legend says "(3.9–7.5)·10³ n" and "1/((7.8–14.9)·10³ n)" —
i.e. R0–R4 — so the *figure* is right and the body text contradicts it. The same R2/R4 slip is in
the abstract: "$\approx650$--$1250$ … never beats the elementary $\Theta(\log\beta\|H\|)$ bound
below $\beta\|H\|\approx e^{4070}$--$e^{6032}$" — for C_pub = 1243.68 the crossover is at
ln(1+β‖H‖) = 7809, i.e. e^{7809}, not e^{6032} (I get 4065 / 6032 / 7809 for R0 / R2 / R4). For a
paper whose distinguishing virtue is that it tells you exactly which reading each number came from,
this is the one place the discipline slips, and it slips on the headline.

### 2.3 Significance

Here is where I go back and forth, and it is the reason for my score.

**In favour.** Resolving an explicitly stated conjecture from a well-known paper, *sharply*, with a
one-page proof and a matching negative result for the sibling acceptance rule, is a clean, complete
piece of work. The Metropolis dichotomy (Thms 6–7 plus Open Problem 2) is the part I would actually
want to hear about: "which detailed-balance weights γ admit the constant ½" is a genuine
Nevanlinna–Pick question with a concrete answer criterion, and it is the kind of thing that would
change what a sampler designer picks *before* writing a circuit. The paper's discipline about what
it does and does not buy is exemplary and, frankly, better than most QIP submissions I see.

**Against.** From the Hamiltonian-complexity seat, the content is thin. The parent-Hamiltonian
framing is decoration: nothing is proved about gaps, frustration-freeness, TQO, or complexity. The
one Θ(n) statement (Thm 5) is, at β = 0, an immediate consequence of a line GCDK already wrote:
their l. 1472 identifies 𝒟₀[X] = Σ_a(½tr_a[X] − X) as the generator of local depolarizing with gap
1, and its spectrum is {−|supp P|} over Pauli strings P, so ‖𝒟₀‖ = n follows in one line (I
checked). The downstream algorithmic delta is honestly reported as: no circuit improvement, no
mixing-time improvement, exactly one numbered statement of GCDK affected, and a ~5× improvement over
the elementary *constructive* route at realistic β‖H‖. The 10³ headline is against the authors'
own reconstruction of an 𝒪(·) that GCDK never asserted — the paper says so, repeatedly and
correctly, which is to its credit but also drains the number of force. And Leng–Jiang–Lin
(arXiv:2604.22996, April 2026) — which I read — gives a route whose cost does not contain ‖𝖣‖ at
all; the paper positions against it honestly, but the effect is to narrow the relevance further.

### 2.4 Novelty

The theorem statement is new and the sharpness is new. The *technique* is presented as an import
("the step we want to advertise", "a positivity criterion from interpolation theory settles a
constant in quantum algorithms"), and I think that oversells. After the congruence by diag(√x)
that the paper itself uses in Thm 6, eq. (7) is exactly the Pick matrix [(1 − m_i m̄_j)k(x_i,x_j)]
for the Szegő kernel k(x,y) = 1/(x+ȳ) of H²(right half-plane), and m(z) = z/(z+λ) is a Schur-class
function there because |z| < |z+λ| whenever Re z > 0 and λ > 0. Positivity is then the *definition*
of a contractive multiplier — a textbook one-liner, shorter than either of the paper's two proofs.
That does not diminish the result (finding the right classical fact is most of the work), but it
does mean the technique-transfer should be advertised at its true altitude. Conversely, this
viewpoint explains Thm 6 for free: min(1, x/λ) is not the boundary value of any analytic function
on the half-plane, so there is no Schur-class multiplier to appeal to. I would put that sentence in
the paper.

### 2.5 Clarity

Very good in the body, poor in the abstract. The abstract packs the sharp constant, the
reconstruction, the crossover, the certificate caveat and the Metropolis witness into six sentences
and contains an outright self-contradiction: "the published constant, *our reconstruction* of an
𝒪(·) they never claimed, is ≈650–1250". It is either the published constant or a reconstruction of
something never published; the phrase as written will be read by a hurried PC member as "GCDK's
constant is 650–1250", which is exactly what the rest of the paper works hard to prevent. The
"Attribution, said out loud" paragraph, the boxed "Consequence" quote and the "Scope warning" inside
Thm 8 are excellent and should be kept verbatim. Figures are clean and readable; the house style is
consistent.

### 2.6 Fit and timing for QIP 2027

Fit is real but narrow: this is a quantum-algorithms/operator-theory contribution with a
Gibbs-sampling motivation, aimed at an audience that also cares about parent Hamiltonians. The
Hamiltonian-complexity-adjacent QIP audience will take away one usable fact (the sharp ‖𝖣‖ bound
and hence the sharp relative-gap certificate for the Glauber parent Hamiltonian) and one interesting
open question (which weights admit ½). Timing is fine — GCDK v2 is January 2026 and the conjecture
is still open in it (I confirmed the sentence is still at l. 2170 of the current source) — though
the April 2026 walk-free route slightly erodes the motivation, as the paper concedes.

Format: 17 pages, single article. If QIP 2027 keeps the short-extended-abstract + full-version
structure, this needs restructuring.

---

## 3. REQUIRED changes

1. **Fix the R2/R4 inconsistency in the reconstructed band — three places.**
   §5 currently reads "the reconstructed published certificate $3.89\cdot10^{3}n$ (reading R0) to
   $5.77\cdot10^{3}n$ (R2), i.e. $\Delta/\|\mathsf D\|\ge1/(7.78\cdot10^{3}n)$ down to
   $1/(1.15\cdot10^{4}n)$", and then, in the same paragraph, "by a factor
   $1.04$--$1.99\cdot10^{3}$". These are incompatible: with R2 on top the gain is 1.04–1.54·10³;
   the quoted 1.99·10³ is R4 (7.46·10³ n, 1/(1.49·10⁴ n)), which is also what Figure 3's legend
   plots. Pick R0–R4 (consistent with the bracket "≈650–1250", with 2C_pub ∈ [1.30, 2.49]·10³ at
   l. 624, and with the figure) and correct §5's numbers to 3.89·10³ n → 7.46·10³ n and
   1/(7.78·10³ n) → 1/(1.49·10⁴ n). Correspondingly, §4.2's "Route (N) exceeds route (G) only when
   $\ln(1+\beta\|H\|)>4.07\cdot10^{3}$ (reading R0) or $>6.03\cdot10^{3}$ (R2)" should quote the
   extreme readings, R0 → 4.07·10³ and R4 → 7.81·10³, and the abstract's
   "below $\beta\|H\|\approx e^{4070}$--$e^{6032}$" should become $e^{4070}$–$e^{7810}$ to match
   the "≈650–1250" it sits next to.

2. **Prove or delete the n-independence in Theorem 5.** "Consequently $\|\mathsf D\|=\Omega(n)$
   and, with Theorem 4, $\|\mathsf D\|=\Theta(n)$ for the model at $\beta=0$ and, by continuity of
   the spectrum in $\beta$, for all $\beta$ below an $n$-independent threshold." Continuity at
   fixed *n* does not give an *n*-independent threshold. This does not need new mathematics — the
   estimate is already in GCDK: their Theorem at l. 1480–1492 bounds
   ‖𝒟_{β,0}^{a,α} − 𝒟_{0,0}^{a,α}‖_{2→2} ≤ 0.38βhℓ plus an exponentially decaying tail, *per
   site*, so summing over the 3n terms gives ‖𝖣_β − 𝖣_0‖ ≤ C(β)·3n with C(β) → 0 as β → 0, and
   hence ‖𝖣_β‖ ≥ (1 − 3C(β))n for β below a threshold that depends only on the locality
   parameters. Either write that half-line with the citation, or restrict the theorem to β = 0 and
   say the extension is observed on the 112 instances tested.

3. **Attribute the β = 0 computation.** Theorem 5 is presented as new, but GCDK compute the same
   object: at l. 1466–1472 they establish 𝒟₀[X] = Σ_{a∈Λ}(½tr_a[X] − X), "the generator of the
   local depolarizing channel with spectral gap γ₀ = 1", whose spectrum is {−|S|} over Pauli
   supports S, so ‖𝖣‖ = n at β = 0 is immediate from their line. Given the paper's own standard —
   "**Attribution, said out loud.** *Only the ½ is new.*" — Theorem 5 must carry the same pointer:
   state that the β = 0 discriminant is GCDK's unperturbed 𝒟₀ and that ‖𝒟₀‖ = n follows from their
   identification, with the paper contributing the exact ¼𝖳 − (3n/4)I form and the comparison to
   3.75n.

4. **Rewrite the abstract's description of C_pub.** "the published constant, *our reconstruction*
   of an $\mathcal O(\cdot)$ they never claimed, is $\approx650$--$1250$" is self-contradictory as a
   sentence and is the single most quotable line in the paper. Replace with something that cannot be
   misread, e.g. "GCDK state only $\mathcal O(\cdot)$; following their appendix proof step by step
   yields a constant between ≈650 and ≈1250 depending on the reading — our reconstruction, not
   their claim". While there, name the comparator in "the certified relative gap improves by a
   factor of order $10^{3}$": improves *over that reconstruction*.

5. **Calibrate the technique claim and add the one-line proof of Lemma 2.** §1 says the Pick
   identity is "the step we want to advertise" and that "a positivity criterion from interpolation
   theory settles a constant in quantum algorithms". After the congruence
   P ↦ diag(x^{−1/2})P diag(x^{−1/2}) that you already use in Theorem 6, eq. (7) is verbatim the
   Pick matrix for the Szegő kernel 1/(x+ȳ) of H² of the right half-plane, and m(z) = z/(z+λ) is
   Schur-class there since |z|² < |z+λ|² for Re z > 0, λ > 0; positivity is then the standard
   contractive-multiplier fact and needs no computation at all. Add those two sentences, present
   the algebraic identity and the L² route as two explicit routes to a classical fact rather than
   as the advertised novelty, and — because it costs one further sentence and explains Theorem 6
   conceptually — note that min(1, x/λ) is not the boundary value of any analytic function on the
   half-plane, which is *why* the criterion fails for Metropolis weights.

6. **Make the three reports of the Kwapień sweep agree.** §4.3 says the controlled quantity "stays
   flat at $0.13$--$0.24$"; App. C says "stays flat at $0.09$--$0.24$" and that
   ‖𝒮⁻[A]‖/‖A‖ "climbs to $2.13$"; Table 2's printed range is 0.132–0.240 with maximum
   ‖𝒮⁻[A]‖/‖A‖ = 2.052. I reproduced the table exactly and found 2.1325 / 0.0876 at energy scale
   16 — a row that is not tabulated. Either add that row to Table 2 or state in both places that
   the quoted extremes come from a wider scale sweep than the table shows.

---

## 4. Optional suggestions

1. Say once, in a sentence, what the Hamiltonian-complexity reader should take home. Right now the
   parent-Hamiltonian language appears in the introduction and then never does any work. One
   sentence — "for the Glauber sampler the parent Hamiltonian of |√ρ⟩ has norm between n and 3.75n
   on the Pauli lattice, so its relative gap is certified to Θ(1/n) with an explicit constant" — is
   worth more to this audience than the 10³.
2. State explicitly that ¼‖𝖳‖ + ‖𝒯†[I]‖ is *not* claimed tight as a sum (only the ½ inside is),
   and give the largest observed ratio (0.764) as the record of how loose the sum can be. The paper
   nearly says this; making it a displayed remark would pre-empt the obvious question.
3. Quantify the Leng–Jiang–Lin caveat. §4.4 says their "𝒪(1)-subnormalisation assumption does not
   transfer for free to this weight"; since their Theorem counts queries to a black-box
   block-encoding of B^♯ = 𝒮⁻[A], give the actual subnormalisation the Glauber weight forces
   (Ω(log d) by GCDK's own witness) and what that does to √(J/Δ). It is a one-line addition that
   makes the positioning quantitative rather than rhetorical.
4. Add the scale-16 Kwapień row to Table 2 (see Required 6) — it is the most striking row, since it
   is where ‖𝒮⁻[A]‖/‖A‖ is largest and the controlled quantity is smallest.
5. Give the one-line derivation of η = Z(β/2)/√(d·Z(β)) behind "η = exp(−Θ(β²n))", or cite it. It
   is the only unsupported estimate in the paper and it appears in the sentence that keeps the Θ(n)
   claim honest, so it deserves a footnote.
6. Consider promoting Theorem 3 (rectangular form) next to Theorem 1 and stating the extremal
   problem for general weights, sup over λ, x of ‖Γ^{−1/2}diag(m)Γdiag(m)Γ^{−1/2}‖, in the main
   text; that is the object Open Problem 1 and 2 both turn on, and it is the most reusable thing in
   the paper.
7. If the QIP 2027 CFP retains the extended-abstract + full-version format, restructure: the first
   three pages should be Thm 1 + Thm 2 + the Glauber/Metropolis dichotomy, with §4.2's five-reading
   reconstruction moved to the full version. The reconstruction is the least interesting and most
   error-prone part of the paper and it currently occupies the rhetorical centre.
8. The title is charming but tells a browsing PC member nothing. "The sharp constant in the
   discriminant bound for coherent Glauber Gibbs samplers" as a subtitle already exists — consider
   leading with it.

---

## 5. Verdict

Would I fight for this talk? **No — but I would not fight against it either.**

This is an honest, correct, carefully verified, well-written paper that closes an explicitly stated
conjecture with a clean classical argument and, unusually, spends as much effort telling you what it
does not buy as what it does. I reproduced every number I tried to reproduce, including all five
readings of a constant reconstructed from someone else's appendix, and I found exactly one defect
(an R2/R4 mix-up in the headline band) plus one unproved uniformity claim, both trivially fixable. I
have reviewed far worse papers with far larger claims. The authors deserve to be told that their
verification discipline is a model.

But QIP is a single-track programme, and what is on offer here is a sharp constant in one appendix
lemma of one paper, whose downstream effect the authors themselves demonstrate is a ~5× improvement
over the elementary constructive certificate at any realistic β‖H‖, a log n in an asymptotic
certificate, no circuit, no gap result, and no mixing-time consequence. From the
Hamiltonian-complexity seat specifically, the parent-Hamiltonian content is essentially GCDK's own
depolarizing-generator observation restated, and the Θ(n) claims — which are otherwise scoped with
real care, including the excellent separation of α/Δ from the exp(Θ(β²n)) warm-start factor — have
one uniformity gap. The most exciting thing in the submission is not the ½; it is Open Problem 2,
the characterisation of which detailed-balance weights admit it. If the authors could answer that,
or even give a nontrivial sufficient condition, this would be a clear accept.

As submitted: a strong paper for a specialist venue (QIC/Quantum, or a QIP poster), borderline for a
QIP talk. I would accept it if the programme has room and defer to a PC member who finds the
Nevanlinna–Pick angle more exciting than I do; I would not object if it is cut.

**Score: 0 (borderline). Confidence: 4/5** (I verified the mathematics directly and read both cited
sources in TeX; my uncertainty is about how the PC weighs a sharp-constant result, not about
correctness.)
