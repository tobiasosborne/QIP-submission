# QIP 2027 — Programme Committee review (round 2)

**Reviewer role:** topic chair, quantum algorithms (block-encodings, QSVT, quantum walks, Gibbs
samplers as algorithms)
**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent
quantum Glauber dynamics* (`campaign/paper/main.tex`, 20 pp., body 12 pp.)
**Round:** 2 (revision of a round-1 submission; response letter `response_round1.md` consulted
only to confirm the revisions are real)
**Score: +1** (weak accept) **Confidence: 4**

---

## 1. Summary of the claims, in my own words

Gilyén–Chen–Doriguello–Kastoryano (GCDK, arXiv:2405.20322) build a coherent reweighing scheme
that turns any jump operator into an exactly detailed-balanced CP map. The object that converts
the Lindbladian gap into a query count, for any route that filters the discriminant, is the
discriminant matrix **D** on the doubled space; its operator norm is exactly the smallest
subnormalisation at which **D** can sit inside a unitary. GCDK bound ‖**D**‖ through an appendix
lemma (their Lemma 6) about the composite map A ↦ S_c[(S⁻[A])†S⁻[A]], proved only up to an
unspecified constant, and conjecture in the very next sentence that the sharp constant is ½.

This paper:

1. **Proves the conjecture** (Thm 1): ‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖ for every Hermitian H and
   every A, strictly for A ≠ 0. The proof is one page and entirely classical. In the coordinates
   xᵢ = e^{Eᵢ/2}, the outer map S_c is Schur multiplication by ½Γ with Γᵢⱼ = 2√(xᵢxⱼ)/(xᵢ+xⱼ),
   a Gram matrix with **unit diagonal**; the inner map S⁻ at row k is multiplication by
   mᵢ = xᵢ/(xᵢ+x_k). Lemma 2 is the algebraic identity [(1−mᵢmⱼ)Γᵢⱼ] = Δ(J+λC)Δ, visibly PSD,
   which is the Pick positivity criterion for the Schur-class Möbius self-map z ↦ z/(z+λ) of the
   right half-plane against the Szegő kernel C = [1/(xᵢ+xⱼ)]. Schur's product theorem then turns
   Γᵢᵢ = 1 into the constant ½ and nothing better.
2. **Shows ½ is optimal and never attained** for every d ≥ 2 (Thm 2; κ(1) = 1/8, attained), and
   gives the rectangular/two-Hamiltonian version needed for non-square dilations (Thm 3).
3. **Carries the constant into GCDK's discriminant corollary** (Thm 4):
   ‖**D**‖ ≤ ¼‖𝕋‖ + ‖T†[I]‖, replacing an unquantified O(·). The paper is explicit and repeated
   that *only the ½ is new* — both steps of the assembly are GCDK's own.
4. **Draws a certificate/circuit boundary** (§5.3): the gain is a *cancellation inside* S_c, and
   the natural LCU family 𝓕 (time-average of conjugations) cannot see it, because an LCU only
   adds subnormalisations (Prop 8). Prop 7 writes out the constructive route at
   3/8 + L_{ε′}/2. The paper states plainly that Thm 4 exhibits **no** block-encoding at the
   improved subnormalisation and that uniform singular-value amplification's Θ(α′/α) cost
   exactly cancels the gain.
5. **Scopes the result against the walk-free route** of Leng–Jiang–Lin (§5.5): their cost does
   not contain ‖**D**‖ at all and is quadratically better in the gap; the paper says so.
6. **Shows ½ is Glauber-specific** (Thms 11, 12) and characterises exactly which acceptance
   weights the argument covers: those that are in the closed unit ball of H^∞ in the cogenerator
   coordinate (Prop 13).

---

## 2. Evaluation

### 2.1 Correctness — what I personally checked

I downloaded the arXiv sources of GCDK (2405.20322), Lin–Tong (2002.12508) and
Leng–Jiang–Lin (2604.22996) and re-derived every number I doubted. Findings:

**Attributions to GCDK are accurate, at line-number resolution.** The conjecture is quoted
verbatim and is at l. 2170 of the v2 source, exactly as claimed; it is *still open in v2* (I read
the surrounding text — nothing supersedes it). The ¼‖𝕋‖ step is at l. 2180–2182 and the dilation
at l. 2184, exactly as the footnote says. GCDK's numbering maps as the paper says (Lemma 6 =
`lem:ADiscBound`, Theorem 5 = `thm:SImp`, Proposition 5 = `prop:TruncatedIntegral`, Corollary 3 =
`cor:concreteBounds`, Theorem 19 = `thm:SSOStrength`, Proposition 4 = the Kwapień–Pełczyński
witness). GCDK's Proposition 5 does state ‖S^±‖_{∞→∞} ∈ [½, 1+π⁻¹ln(1+‖H‖/2)], and its proof does
obtain ‖S‖_{∞→∞} ≤ ½+π⁻¹ln(1+‖H‖/2) — but at **l. 2017**, not l. 2021 (see Required 6). GCDK's
Prop 4 is indeed about the *antisymmetric* Kwapień–Pełczyński matrix on the integer ladder and
does give Ω(log d), for both γ_G and γ_M — the Table 2 caption is now correct.

**The mathematics.** The Pick identity (7) I verified symbolically with sympy for free positive
symbols at n = 2,3,4 (`simplify(P − Δ(J+λC)Δ) = 0` in each case). Theorem 1's proof is correct as
written, including the strictness argument (the reduction to distinct nodes and the strict
Lemma-2 application at a single k₀ is airtight). Theorem 3's "verbatim" claim is genuine — the row
index enters only as λ_k and the Schur step is unchanged for rectangular A. Numerically I
maximised the ratio independently: 40 000 random instances (d ≤ 6, energy scales over six
decades, plus degenerate spectra) gave max 0.4911; 30 000 rectangular instances with λ, x over 35
decades gave 0.5000000000000002; L-BFGS-B over (H, A) gave 0.499999998 (d = 2), 0.499999965
(d = 3), 0.499999978 (d = 4). Nothing breaks it.

**Sharpness.** r(T) = ½e^T/(1+e^{T/2})² reproduces the quoted deficits at 60 digits exactly:
6.67·10⁻³, 1.39·10⁻¹¹, 1.93·10⁻²², 3.72·10⁻⁴⁴ at T = 10, 50, 100, 200.

**Metropolis.** Theorem 12's witness I recomputed in exact rational arithmetic from scratch:
S^M[A] = 2^{−1/2}[[1,−1],[1/4,1]], D = [[17/32,−3/8],[−3/8,1]], S_c[D] = [[17/64,−3/20],[−3/20,1/2]],
top eigenvalue 49/128 + 3√1649/640 = 0.57316194222731518159… — digit for digit. Theorem 11's two
Q matrices and their determinants −9/25 and −4/25 are right. My own random search gives a
Metropolis (Ma) supremum 0.5842 at d = 2, matching Fig. 3(a)'s 0.584.

**Proposition 13.** I checked the coordinate algebra: with x = (1+w)/(1−w) one has
Γᵢⱼ = √((1−wᵢ²)(1−wⱼ²))/(1−wᵢwⱼ), the normalised Szegő kernel of the disc, and ψ(w) = f̃((1−w)/(1+w))
is correct (Glauber ⇒ ψ_G(w) = (1+w)/2 ✓, Metropolis ⇒ ψ_M(w) = min(1,(1+w)/(1−w)) with its corner
at w = 0 ✓). The λ-scaling reduction and the normal-families passage are standard and correctly
executed; the two-node Schur–Pick step supplying continuity is the right way to get from a dense
set to (−1,1). I am satisfied this is a genuine (if classical) characterisation, and the paper is
right to claim only the instantiation.

**Open Problem 1's c² = ∞ demonstration.** I re-ran it independently in 300-digit arithmetic:
c² = 1.926, 30.68, 1.014·10⁴, 9.626·10⁶, 2.976·10¹³, 2.06·10²⁰ at d = 4,8,12,16,24,32, with the
Glauber control 0.9619 … 0.9993. Every digit the paper prints is reproduced.

**Downstream numerics.** Table 2 reproduces exactly on my code (d = 17/65/257/1025; ‖A‖ = 3.131 at
d = 1025; the scale-16 row I get 2.132 against the printed 2.133, a last-digit rounding). Every
arithmetic chain in §5.2, §6 and App. B reproduces: L = 4.677, 3/8+L/2 = 2.7135, 17.031n;
L_ε = 8.6515, ε′ = 1.295·10⁻⁸, L_{ε′} = 10.0350, α_N = 33.105n; gains 4.542× and 8.828×;
INNER = ((1+e^{1/4})/(2(1−e^{−1/4})) + 1)² = 37.980 against GCDK's printed 5.8048 shorthand;
crossovers e^{3335.65} (R0) and e^{6406.2} (R4), and e^{84.7} for INNER = 1. `fig3_readings.csv`
is internally consistent with `coeff_of_n = 0.75 + 6·C_pub` and with the 850.5–1632.3 gain.
Theorem 10 (β = 0) I verified symbolically and numerically: 𝕋_a = 4|Ω⟩⟨Ω| − I with spectrum
{3,−1,−1,−1}, **D** = ¼𝕋 − (3n/4)I, ‖**D**‖ = n, against the 3.75n certificate.

**Leng–Jiang–Lin.** I read their source. Their Theorem (appendix, `sec:complexity`) hypothesises
(i) a warm start with |⟨φ|σ^{1/2}⟩|² = Ω(1) and (ii) **(√J, p)-block-encodings** of {B^♯_j} and
{(B^♭_j)^⊤}, and gives O(√(J/Δ)·log(1/ε)) queries. The submission's characterisation — including
that the O(1)-subnormalisation assumption is *part of their statement* — is accurate, not a
strawman. The claimed embedding of GCDK's sampler is also right: with q(ν) = ½sech(ν/4) one has
q(ν)e^{−ν/4} = 1/(1+e^{ν/2}) = f_G(ν) and q(ν)e^{ν/4} = 1 − f_G(ν), so B^♯ = S⁻[A], B^♭ = S⁺[A],
and the "Hermitian jumps" qualifier the paper attaches is exactly the one needed.

**Lin–Tong.** Their Theorem for the case with an a-priori ground-energy bound reads: *"given
through its (α,m,0)-block-encoding U_H … Query complexity O((α/(γΔ))log(1/(γε))) queries to U_H
and O(1/γ) queries to U_I."* The submission's Theorem 9(3) now matches this verbatim, including
both places η enters — the round-1 defect is genuinely fixed. But see Required 4: the quoted
theorem is for an **exact** block-encoding, and the submission hypothesises an inexact one.

**One thing I broke.** §5.1 defines **D** for an arbitrary CP map T[·] = Σ_a A^a[·](A^a)† and then
asserts, with no hypothesis, "*since* **D** ⪯ 0, the negative of the frustration-free parent
Hamiltonian of |√ρ⟩". I built **D** from Eq. (5) for 1500 random CP maps with general
(non-Hermitian) Kraus operators: the largest eigenvalue of **D** reached **+1.98** and
‖**D**|√ρ⟩‖ reached **10.5**. Repeating with Hermitian jumps (GCDK's *self-adjoint* CP map
hypothesis, which they state explicitly — "maps self-adjoint jumps to detailed-balanced ones"),
both hold to 1.3·10⁻¹⁴ and 1.4·10⁻¹⁵, and I recover max ‖S_c[D]‖/‖T†[I]‖ = 0.466 and
max ‖**D**‖/(¼‖𝕋‖+‖T†[I]‖) = 0.751, corroborating the paper's own 0.458 and 0.748. **Theorem 4's
inequality is unaffected** — it is a pure triangle-inequality bound and holds for every CP map —
but Corollary 5, Theorem 9 and the parent-Hamiltonian identification all silently need the
hypothesis. This is a missing hypothesis, not wrong mathematics.

So: I found no mathematical error. I found one missing hypothesis, one wrong line number, one
table row that conflates certificate with circuit, and one universally-quantified claim in the
abstract that is false in the high-temperature corner. All are fixable without new mathematics.

### 2.2 Significance

Mixed, and the paper is honest about why. On the plus side: this resolves a conjecture stated in
print by four of the people who define this subfield, does it with the optimal constant, proves
optimality, and — the part I like most — extracts a *criterion* from the proof (Prop 13) that
tells a sampler designer, before any circuit is written, which acceptance weights admit a
constant-optimal discriminant bound. That is transferable. The Glauber/Metropolis dichotomy is a
real structural finding, not a curiosity: it says the tightest possible constant for a family of
samplers is decided by whether the weight, in the cogenerator coordinate, lies in the H^∞ ball.

On the minus side, and this is the crux for an algorithms audience: **nothing here makes any
algorithm faster.** The improvement is from one certificate to another; the paper proves (Prop 8)
that the natural circuit family cannot realise it and states that amplification's Θ(α′/α) cost
exactly cancels the gain. And the goalposts moved under it: Leng–Jiang–Lin's walk-free route,
which I verified is O(√(J/Δ)) and never block-encodes **D**, is quadratically ahead on the very
model the paper uses for its headline. The submission concedes this in §5.5 in the clearest terms
I have seen in a round-2 revision ("our results say *nothing* about the cost of the walk-free
route"). I respect that enormously — but it does mean the honest algorithmic content is "if you
insist on GCDK's own Szegedy-style plan, here is the optimal subnormalisation", which is a
narrower prize than the abstract's "Θ(n log n) → Θ(n)" makes it sound.

### 2.3 Novelty

The inequality is new (I confirmed the conjecture is still open in the current arXiv version).
The *technique* is not new mathematics — it is Pick's 1915 criterion and Schur's 1911 product
theorem — and the paper says so at length and in the right places ("*That inequality is
classical*, and we say so at its true altitude"). What is new is the identification of GCDK's
composite map with a Pick problem, the Schur step that converts the unit diagonal into ½, the
sharpness, and the H^∞ characterisation. That is a legitimate and well-delimited novelty claim.
The round-1 calibration demand was clearly met.

### 2.4 Clarity

Very good, with one structural annoyance. The proof is genuinely one page and I could referee it
without a pencil. The certificate/circuit box in §5.3 is the right piece of writing and it is now
in exactly one place. The attribution paragraphs ("Attribution, said out loud", "what is *not*
claimed") are unusual and I would like to see more of them at QIP. The annoyance: the paper
carries three parallel comparators (N)/(G)/(T) plus two versions of route (N) (L and L_{ε′}) plus
five readings of C_pub, and the reader has to hold all of it. Table 1 is meant to fix that and
instead introduces the one place where the distinction slips (Required 1).

The verification appendix is exemplary and I want to say so: it let me check the paper in an
afternoon instead of a week, and every number I re-derived came out.

### 2.5 Fit and timing for QIP 2027

Fit: yes, this is squarely a QIP topic, and the 2025–26 Gibbs-sampling wave means the audience is
there. Timing: this is the right year — GCDK v2 is January 2026 and the conjecture is live. But
the same timing cuts the other way: the walk-free routes (Leng–Jiang–Lin; Fang–Lu–Tong–Zhao) are
also 2026 and are what the room will be talking about. A talk on this paper needs to open by
telling the audience what it does *not* do, which the paper is already prepared to do.

---

## 3. REQUIRED changes

1. **Table 1 marks the wrong number as constructive — the one conflation the paper elsewhere
   polices.** The row reads
   > `\textbf{(N)} & $3/8+L/2$, $L:=\norm{\CS}_{\infty\to\infty}$ & $\Theta(\log\beta\norm{H})$ & yes (\cref{prop:Nprime}) & $17.03\,n$`

   Proposition 7 delivers subnormalisation ¼α_𝕋 + (¾ + L_{ε′})α_G², i.e. **33.11 n** on the lattice
   model, not 17.03 n; the 17.03 n value uses the information-theoretic L, for which no circuit is
   exhibited. §6 gets this right ("17.03 n (L as in Prop 6) and 33.11 n (…; the only constructive
   row)"), so the table contradicts the body. Split (N) into two rows — a certificate row
   (3/8+L/2, 17.03 n, constructive **no**) and a circuit row (3/8+L_{ε′}/2, 33.11 n, constructive
   **yes**) — or move the "yes" onto a separate N′ row. Same fix in the Fig. 1 legend if it
   inherits the label.

2. **"never worse than the elementary estimate" is false as universally stated.** Abstract:
   > "a bound simultaneously independent of $\beta\norm{H}$ and never worse than the elementary $\Theta(\log\beta\norm{H})$ estimate it was designed to beat"

   and §1:
   > "it is never larger than the elementary $\Theta(\log\beta\norm{H})$ estimate that \GCDK's lemma exists to beat"

   Proposition 6 defines L := ‖S‖_{∞→∞}, the **true** superoperator norm. At β = 0 the map S
   vanishes identically, so L = 0 and Proposition 6's certificate is (3/8)‖T†[I]‖ < ½‖T†[I]‖ —
   the elementary bound *beats* Theorem 4 there, on precisely the model whose β = 0 value the
   paper computes exactly in Theorem 10. More generally, since a Schur multiplier obeys
   ‖S‖_{∞→∞} ≥ sup_ν|½tanh(ν/4)|, the true L exceeds ¼ only once tanh(β‖H‖/2) > ½, i.e.
   β‖H‖ ≳ 1.10; below that the claim is not established. The statement is true only when the
   comparator is *GCDK's published bound* ½ + π⁻¹ln(1+β‖H‖/2), which is what §5.2 actually
   substitutes. Fix by naming the comparator ("never worse than GCDK's published form of the
   elementary estimate") or by restricting to β‖H‖ ≳ 1.1. The §5.2 sentence "the certificate
   3/8+L/2 then runs 0.690 … at β‖H‖ = 10⁰" needs the same qualifier, since 0.690 is not the value
   of Proposition 6's certificate at β‖H‖ = 1.

3. **State the self-adjointness hypothesis wherever D ⪯ 0 is used.** §5.1 defines **D** for an
   arbitrary CP map and then writes
   > "--- equivalently, since $\bD\preceq0$, the negative of the frustration-free parent Hamiltonian of $\lvert\sqrt\rho\rangle$"

   I falsified this numerically for general Kraus operators (λ_max(**D**) up to +1.98,
   ‖**D**|√ρ⟩‖ up to 10.5 over 1500 instances) and confirmed it for Hermitian jumps. GCDK state
   the hypothesis ("maps *self-adjoint* jumps to detailed-balanced ones"); this paper drops it.
   Add "for a self-adjoint CP map (equivalently, Hermitian jump operators)" to §5.1, to
   Corollary 5, and to Theorem 9 (whose Δ = gap(**D**) = gap(L) and whose target eigenvalue 0 both
   depend on it). Theorem 4 itself needs no change — say so in one clause, since it is a pure
   norm bound and the strongest form of the result.

4. **Theorem 9(3) is quoted from a theorem that assumes an exact block-encoding.** The hypothesis
   is
   > "suppose we are given an $(\alpha,m,\varepsilon_{\mathrm{BE}})$-block-encoding $U$ of $\bD$"

   but Lin–Tong's theorem is stated for an (α,m,**0**)-block-encoding. This is not pedantry here:
   Proposition 7, the paper's own constructive row, produces a block-encoding with error
   ε(α_𝕋+α_G²) = 6nε on the lattice, so the paper's only circuit does not satisfy the hypothesis
   of the cost result it is fed into. Either state (3) for ε_BE = 0 and add one sentence on what
   Proposition 7 must take ε to be, or state the condition explicitly (something of the form
   ε_BE = O(ηΔ) suffices and is achievable at polylog cost). While there, note that Lin–Tong also
   require an a-priori bound μ on the target eigenvalue — here it is 0 exactly, which is in the
   paper's favour and should be said (see Optional 2).

5. **Theorem 9's "(2) is sharp" overstates what Theorem 2 proves.**
   > "Items (1) and (2) are the new content and (2) is sharp"

   What is sharp is the constant ½ in ‖S_c[D]‖ ≤ ½‖T†[I]‖ (Theorem 2), not the assembled bound
   ‖**D**‖ ≤ ¼‖𝕋‖ + ‖T†[I]‖ — which §6 itself reports is loose by 1.31–3.75× on the instances
   tested, and by exactly 3.75× at β = 0. Reword to "(2) is sharp *in the ½*", matching the
   careful phrasing used in the abstract and §5.1.

6. **Wrong line number in the reproducibility footnote.** Footnote to §5.2:
   > "its proof obtains the $\norm{\CS}$ bound one line earlier (l.\,2021 of the v2 source)"

   In the v2 source that step ("*so that* ‖S‖_{∞→∞} ≤ ½ + (1/π)ln(1+‖H‖/2)") is at **l. 2017**;
   l. 2021 is the `\begin{align*}` of the following "Another smooth approximation" display. I
   checked the paper's other three line citations (2170, 2180–2182, 2184) and they are exact, so
   this is a typo — but the paper offers these numbers "for reproducibility", so fix it.

7. **Proposition 8's title contradicts its own item (1).**
   > `\begin{proposition}[why the family $\mathcal F$ stops at $\Theta(\log)$]`

   Item (1) shows that the 𝓕-circuit with M = D pays Ω(log²d); the Θ(log β‖H‖) of item (2) is
   route (N′), which is *not* a single 𝓕 circuit but a three-branch LCU of 𝓕 circuits applied to
   the three terms of (12). Retitle (e.g. "what every circuit in 𝓕 must pay") and add the one
   clause making the relationship between (N′) and 𝓕 explicit. As stated a reader will conclude
   that 𝓕 achieves Θ(log), which the proposition does not show.

8. **Appendix B's error accounting mixes relative and absolute error.**
   > "Each $\tilde{\CS}$ and each quadrature contributes at most $\varepsilon'$ relative error to a term whose subnormalisation is at most $(1+L_\varepsilon)\alpha_G^2$"

   GCDK's Theorem 5 gives an **absolute** guarantee ‖S[A] − S̃[A]‖ ≤ ε for ‖A‖ ≤ 1, hence ≤ εα_G
   for a matrix presented at subnormalisation α_G; the composition through the two
   block-encoding *products* in branches (b) and (c) is not the same bookkeeping. Spell out the
   composition rule you are using (the standard "product of an (α₁,·,δ₁)- and an
   (α₂,·,δ₂)-block-encoding is an (α₁α₂,·,α₁δ₂+α₂δ₁)-block-encoding" suffices) so that the "at
   most eight such contributions" count is checkable. No new mathematics is needed; the
   conclusion will survive.

---

## 4. Optional suggestions

1. **Reorder the abstract.** The strongest, most durable claims are (i) a conjecture of GCDK is
   resolved with the optimal constant, (ii) the constant is decided by an H^∞-ball criterion on
   the acceptance weight. The "Θ(n log n) → Θ(n)" headline is the weakest claim in the paper (it
   is certificate-only, and §5.5 concedes a competitor is quadratically ahead) and it is currently
   the one that occupies the most abstract real estate.
2. **Say that the target eigenvalue is known exactly.** Filtering the top of **D** does not need
   Lin–Tong's binary search, because **D** ⪯ 0 and **D**|√ρ⟩ = 0 pin the target at 0. This is a
   genuine, if small, structural advantage of the discriminant route over generic ground-state
   preparation and costs one sentence in §5.4.
3. **Answer the question the amplification remark provokes.** A reader will ask whether uniform
   SV amplification from 33.11 n down to 3.75 n is even *admissible* (it is: the amplification
   factor 8.8 is below α′/‖**D**‖). Saying so makes the "exactly cancels the gain" point land
   harder, because it rules out the obvious escape rather than leaving it hanging.
4. **Add a "truth at β = 0" column to Table 1** (1.00 n against 3.75 n / 17.03 n / 33.11 n /
   3.19–6.12·10³ n). Theorem 10 already supplies it, and it is the single most informative number
   in §6 for calibrating how much any of these certificates is worth.
5. **State the optimiser budget for Fig. 3(a).** With 15 L-BFGS-B starts I reproduce 0.584 at
   d = 2 but only 0.587 / 0.584 at d = 3, 4, against the reported 0.62 ± 0.04 / 0.621 ± 0.005.
   The reported values are plausible with a bigger budget, but a reader trying to reproduce them
   will land where I did; one sentence on restarts and polish would save them.
6. **One sentence on the self-consistent Metropolis reading (Mb).** The paper computes (Ma)
   numerically and states (Mb) only as a definition. Even "we did not evaluate (Mb)" is better
   than silence, given how carefully everything else is scoped.
7. Table 2, scale-16 row: I get ‖S⁻[A]‖/‖A‖ = 2.132, printed 2.133 (last digit).
8. Consider retiring the phrase "at its true altitude" (used three times). The calibration it
   performs is exactly right; the phrase itself has become a tic.

---

## 5. Verdict

Would I fight for this talk? **Not hard — but I would vote for it and I would defend it against a
reject.**

Here is my honest position. Judged as mathematics and as scholarship this is one of the cleanest
submissions I have refereed this cycle: the theorem is true, the proof is a page, the constant is
optimal, the sharpness is exact, the dichotomy is real, the characterisation is a genuine design
criterion, and I was able to reproduce essentially every printed number — including the ones the
authors could most easily have fudged — from independent code in an afternoon. The revision is
substantive, not cosmetic: the η in the Lin–Tong logarithm is now right (I checked their source),
the L_{ε′} confusion in Proposition 7 is fixed, the family 𝓕 is now defined so that Proposition 8
is a proposition, the reconstruction of GCDK's constant is demoted to an appendix and labelled as
*ours*, and the Leng–Jiang–Lin comparison is quantified and concedes the point. That last item is
what persuades me most: a paper that spends a full subsection explaining that a competing route is
quadratically better and that its own headline says nothing about it has earned the benefit of the
doubt on everything else.

Judged as a QIP *algorithms* talk it is thinner. Nobody's circuit gets faster. The improvement is
certificate-to-certificate; the paper proves the natural circuit family cannot realise it, and
concedes that amplification cannot rescue it. The prize — the optimal subnormalisation for routes
that consume a block-encoding of **D** — is real but narrow, and 2026 has made it narrower. So my
score is a considered +1 rather than a +2: this belongs in the programme, probably as a short
talk, and I would be comfortable if it landed as a poster in a strong year. I would be
uncomfortable seeing it rejected, because the community should reward this standard of
verification and this standard of honesty about what a bound does and does not buy.

The eight required changes are all local. Six are one-line edits; Required 1 and 3 are the two I
would not waive, because they are exactly the certificate-vs-circuit and hypothesis-tracking
disciplines the paper claims for itself.

**Score: +1. Confidence: 4.**
