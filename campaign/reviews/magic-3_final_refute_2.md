# Hostile referee report — `magic-3` FINAL dossier

**Target.** `campaign/attempts/magic-3/final.md` (deep-solve round, 2026-07-31).
**Problem.** Cudby–Strelchuk, arXiv:2307.12654: `χ_G(|M⟩^{⊗2}) = 4`, unrestricted.
**Referee.** Fresh; I had not seen this material. Everything below was checked with code I
wrote from scratch in
`/tmp/claude-1000/-home-tobias-.../scratchpad/rf2/` (`ext.py`, `bideg.py`, `thm8.py`,
`thmC.py`, `thm4.py`, `misc.py`, `stab2.py`, `stab3.py`, `wtest.py`, `hammer.py`, `crit.py`,
`sweep2.py`, `sweep3.py`, `escape.py`). The author's scripts were re-run separately for
reproducibility only. I read `magic-3_refute_{1,2}.md` **after** forming my own view.
**Date.** 2026-07-31.

---

## 0. Executive summary

The mathematics that this dossier actually claims as theorems is, so far as I can check it,
**correct**. I read every proof line by line and re-derived the load-bearing computations with
independent code. Theorems 1–9, A, B, C and Propositions Q1, Q3, Q4 all survive. In
particular the two items the change log flags as most-changed —

* **Theorem 4** (the new uniform, case-free proof of the moment identity), and
* **Theorem C** (the exact closed form of `Ω(λ) = (U_λ·Φ)~_4`)

— I re-derived from scratch and confirm. Theorem 4 additionally passes an independent Gröbner
ideal-membership test in my own `sympy` session. The `(2,2)` sign fix is right: my own
from-scratch least-squares fit returns coefficients exactly `(1, 1, −1)`, so the audition's
`+Pol` was indeed wrong and `−Pol` is correct.

The dossier is also, to its credit, **honest about not proving the headline**. §9 is a genuine
limitations section, not a fig leaf.

What I broke, in descending order of seriousness:

1. **A FALSE numeric claim at exactly the load-bearing point.** §6 ("For the family arising
   below, `dim stab = 15` uniformly"), §7.6 (table row) and §9 item 2 ("`dim
   stab_{𝔤𝔩(8)}(Ω(λ)) = 15` for every `λ` tested … Structural reason: `Ω(λ)` is
   `SL(4)`-invariant, and `dim 𝔰𝔩(4) = 15`") are **false at `λ = 1`**, i.e. at `Ω_*` itself —
   the one point on which the whole reduction and the whole numerical certificate rest. I
   compute `dim stab_{𝔤𝔩(8)}(Ω_*) = 21`, and I verified it at **group** level by exponentiating
   all 21 null directions and checking `Λ⁴(exp(tg))Ω_* = Ω_*` to `8.9·10⁻¹⁶`. The value 15 is
   correct for *generic* members of the family (I checked `λ = 2, 3, 1/2` and `(a,b,c) =
   (1,1,1), (1,2,3), (17,17,4), (1,−1,1), (4,1,2), (1,1,0.37)` — all 15). It fails precisely
   on the locus `ab/c² = 4`, which is exactly `λ = ±1, ±i`. **The dossier chose the unique
   exceptional, most-degenerate member of its own one-parameter family and asserted it was
   generic.** The cited evidence (`s20_chartfree.py` PART 2) tests a *different* family
   (`exp(C_ξ)` for random integer 28-vectors `ξ`) and never evaluates `Ω_*` at all.
2. **The numerical certificate's "plateau" is a pre-existing theorem's upper bound, and the
   dossier's reading of it is inverted.** Proposition Q1 already gives `2e_B + Θ ∈ W`, hence
   `dist(Ω_*, W)² ≤ ‖2e_A‖² = 4` **unconditionally**. The reported minimum *is* 4. I verified
   further that my explicit Q1 solution for `2e_B+Θ` is an **exact critical point** of
   `‖Z∧Z'−Ω_*‖²` (`‖grad‖ = 3.0·10⁻¹⁵`) with a **positive-semidefinite Hessian** (smallest
   eigenvalue `−1.6·10⁻⁷ ≈ 0`): a genuine, highly degenerate local minimum with a large
   attracting basin. So §7.2's "*A striking exact value … An exact rational plateau value is
   what one expects from a genuine positive distance to an algebraic set … is further
   evidence*" is exactly backwards. Every "NOT in W" row of the §7.2/`s25`/`s26_nf` tables
   sits at precisely the corresponding trivial bound (`(1,1,1)→1`, `(1,1,2)→1`, `(1,2,3)→1`,
   `(1,−1,1)→1`, `(1,1,10)→1`, `(2,2,1)→4`, all `= min(‖a e_A‖², ‖b e_B‖²)`), i.e. the solver
   has never on this family beaten the free upper bound.
3. **`§10`'s fallback abstract contains a sentence that is simply not true**: "*which we verify
   numerically to 30 significant digits of margin but do not prove*". There is no 30-digit
   margin on anything. The "30 orders of magnitude" is the residual of the *controls that lie
   in `W`*, not any margin on non-membership. This is the single most puncturable sentence in
   the document and a QIP referee will strike it in the first ten minutes.
4. **`§0(V)` over-states Proposition Q2** — "*any hypothetical solution must have `M`
   invertible (Prop. Q2)*" drops Q2's own hypothesis `Pf(α) ≠ 0`. The stratum
   `Pf(α)=Pf(α')=Pf(γ)=Pf(γ')=0` is untreated, and (unlike case (b) of Theorem 8) it cannot be
   dispatched by the same normal-form argument, because there `Ω_{(2,2)} = −c·Id ≠ 0`.
5. **Two internally falsifiable numeric sentences.**
   * §0(VI): "*against ≤ 6·10⁻³² for every control 4-form that is in `W` — including … `e_B + Θ`*".
     The dossier's own §7.2 table gives `e_B+Θ = 3.4·10⁻²⁹`, three orders above `6·10⁻³²`.
   * §7.2: "*no restart of any kind ever descended below `10⁻²` for any member of the family
     with `abc ≠ 0`*". `s26_nf.out` row `(1,1,10)`, `abc ≠ 0`, reports `1.661·10⁻³` in exactly
     the relative units the section defines.
6. **Provenance failures in the committed artefacts.**
   * `s27.out` is **stale relative to the committed `s27_certify.py`**. I re-ran the script:
     the numbers reproduce but the *labels* do not. `s27.out`'s "`control: a=0 -> e_B+Theta
     min 1.250e-01`" is actually the `e_A+e_B+Θ` row, and "`control: a=0, b=1,c=1 (IN W)
     3.425e-29`" is the `e_B+Θ` row. §7.2's "Provenance, exactly" paragraph reinterprets them
     *correctly*, but a referee running the committed code gets output that contradicts the
     committed output file. In a dossier whose opening promise is "every number quoted below
     is reproducible by running the named script", this is the worst single failure.
   * §5 attributes three numbers to `s28_bidegree.py` — "(3,1) block to `2.7·10⁻¹⁵` (control
     with a random `M'`: `10.1`)" and "(1,3) block to `2.0·10⁻¹⁵`" — that **do not appear
     anywhere in the repository**. The committed `s28_bidegree.py` computes no such thing; it
     prints a "(3,1) ratio spread = `2.026e+16`" diagnostic instead. (The underlying
     mathematics is nevertheless right — I verified both blocks independently.)
   * `s20_chartfree.py` PART 0 prints "`=> dim W = 55`", contradicting §6's own (correct)
     inference `dim W = 54`. Script bug; the dossier is right.
   * `s27_certify.py` still prints "`VERDICT (N1): … Omega_* is NOT of the form Z^Z'`" and a
     `VERDICT (N2)` that §7.3 explicitly disowns.
7. **The §0 quotation of the conjecture is not verbatim.** The dossier writes, inside quotation
   marks, *"we conjecture that the Gaussian rank of 2 copies of `|M⟩` is `χ_G(|M⟩^{⊗2}) = 4`"*.
   Tex line 729 reads `… is $\chi_2(\ket{M}) = 4$`. Faithful in content, wrong as a quotation.
8. **A relevant paper is missing from the framing.** Reardon-Smith, *The fermionic linear
   optical extent is multiplicative for 4 qubit parity eigenstates*, arXiv:2407.20934 (2024),
   proves `ξ_FLO(|ψ⟩⊗|M⟩) = ξ_FLO(|ψ⟩)ξ_FLO(|M⟩)` for every even 4-qubit `|M⟩` — the *extent*
   analogue of the multiplicativity data point §8.1 advertises as new. It is not in
   `campaign/literature/magic/` and not cited. (Usefully for the dossier, it also says
   explicitly that "*little is known about the behaviour of the FLO rank for products of FLO
   magic states, with [Cudby–Strelchuk] being the state-of-the-art*", which independently
   corroborates openness.)

Against all of that I record one **new piece of evidence in the dossier's favour** that it did
not produce itself, and which is stronger than anything in §7.2 (§4.4 below): forcing
`Z∧Z' ∈ ⟨e_A,e_B,Θ⟩` with the normalisation `a = 1` and solving the resulting *square-ish*
system converges cleanly (150/150 solves, residual `< 10⁻²⁰`, zero failures) and lands on
`(a,b,c) = (1,0,0)` **every single time**. That is a genuinely different kind of test from a
distance-plateau: the solver is not stuck, it converges to exact points of `W`, and the image
in the family is always on the boundary.

**Bottom line.** The theorem content is sound and the reduction (Thms A+B+C) is a real asset.
But the dossier mis-describes its own certificate, contains a false structural claim at the
exact point that carries the reduction, and ships an abstract sentence that is untrue.
`submission_ready = false` — not because the mathematics fails, but because I would be
embarrassed to have items 1, 3 and 6 found by a referee with my name next to them. All are
fixable in a day.

---

## 1. Faithfulness of the problem statement and every citation — CONFIRMED with one defect

Checked line by line against `campaign/literature/magic/2307.12654/revised_manuscript_2.tex`
(which the arXiv abstract page confirms is **v4, 8 Sep 2025**, the current version):

| dossier claim | tex | verdict |
|---|---|---|
| line 692 = definition of `χ_G` (least `k`, `c_i ∈ ℂ`, `|s_i⟩` Gaussian) | ✓ | CONFIRMED |
| line 686 `|M⟩ = (|0⟩+|15⟩)/√2` | ✓ | CONFIRMED |
| line 699 `χ_G(|M⟩)=2`, `χ_G(|M⟩^{⊗k}) ≤ 2^k` | ✓ verbatim (incl. the source's own missing paren) | CONFIRMED |
| line 729 the conjecture | tex says `$\chi_2(\ket{M}) = 4$`, dossier's quotation marks contain `χ_G(|M⟩^{⊗2}) = 4` | **NOT VERBATIM** |
| line 748 the symmetry-restricted proposition | ✓ `\begin{prop}\label{prop:rank}` | CONFIRMED |
| line ~209 Gaussian states are even, `G_n = {U|0⟩^{⊗n}}`, MGCs preserve parity | ✓ lines 207–211 | CONFIRMED |
| line 297 `f(0,15) = a_0a_{15} − a_3a_{12} + a_5a_{10} − a_6a_9` | ✓ verbatim | CONFIRMED |
| line 813 "*further results … will require new techniques*" (§8.2) | ✓ verbatim | CONFIRMED |
| line 1341 "*the reasoning follows much as the above, and we exclude the details*" (§8.2, §8.3) | ✓ verbatim | CONFIRMED |
| §8.3 "*the source's appendix explicitly treats `a_0^i = 0` in sub-cases*" | ✓ two sub-sections, `a_0^2=0` and `a_0^1=a_0^2=0` | CONFIRMED |

One further nuance the dossier gets slightly **too generous to C–S**: §8.3 says
"*Cudby–Strelchuk prove (tex line 748) …*", but line 1226 of the source says "*We give a
**sketch proof** of \autoref{prop:rank}*" — the whole appendix, not just the third case, is
declared a sketch. This does not hurt any magic-3 claim (if anything it helps the
incomparability framing), but the dossier's mitigating remark "*the published appendix's third
case is itself only sketched*" understates the situation.

**Setup, independently verified** (my `ext.py`): with `a_i^† = e_i∧·`,
`Φ = 2|M⟩⊗|M⟩ = 1 + e_{1234} + e_{5678} + e_{[8]} = (1+e_A)∧(1+e_B)`, all four coefficients
`+1`. `‖Ω_*‖² = 2²+2²+6 = 14`, `Θ∧Θ/E = 6`, `e_A∧Θ = 0`, `e_A∧e_B/E = +1`, and
`Θ = −Σ_{i<j} θ_{ij} = −Id_6` in the dossier's stated bases. All CONFIRMED.

The two remarks in §2 are correct and worth keeping: Gaussian states are *defined* even in the
source (so no "WLOG even" is needed), and `Stab_{Spin(8)}(1+e_A) ≅ Spin(7)` explains the
numerically observed `dim Stab(Φ) = 42 = 21+21`.

---

## 2. The theorems, line by line

### Theorem 1 (chart) — CONFIRMED
Both directions are correct. `ι_i exp^∧(N) = (ι_iN)∧exp^∧(N)`, `{b_i,b_j} = 0`, Cartan's purity
criterion correctly invoked (change-log item 10 properly discharged). The "only if" argument
(`W_ψ ∩ span{a_i^†} = 0` because `ker(e_c∧·) = e_c∧Λ^•` has no `∅`-component) is right.

### Theorem 2 — CONFIRMED (immediate).

### Theorem 3 (pencil lemma) — CONFIRMED
(a) trivial. (b) correct, including the degenerate sub-case `p_1 = p_2 = 0` (excluded by
`dim P = 2`). (c) I re-did the Cauchy–Binet step by hand: `det S = Σ_{i<j}ν_iν_j d_{ij}²`, the
kernel of `[u_1u_2u_3]` is `(d_{23},d_{31},d_{12})`, `ν_i = d_{jk}/D`, and
`det S = d_{12}d_{23}d_{31}/D ≠ 0` — all correct, including the `D ≠ 0` justification. (d) the
`Sym²P` formulation is the right one and the *Note* answering refuter 2 is correct: no
independence of `Z^{∧2},Z∧Z',Z'^{∧2}` in `Λ⁴` is needed.

### Theorem 4 (moment identity, NEW uniform proof) — CONFIRMED, and it is a good proof
Every line checks: `det M₂ = −1` forces `det(V)²ν_1ν_2ν_3 = −1`, hence `V` invertible and
`{1,x,y}` a basis of functions on the three (necessarily distinct) points; the six evaluations
give `l = (0,m_{21},m_{30})`, `k = (1,m_{12},m_{21})`, `r = (0,m_{03},m_{12})`; the two
evaluations of `L(x²y²)` give `m_{21}m_{12}+m_{30}m_{03}` and `1+2m_{21}m_{12}`. The
substitution step is legitimate because `L` depends only on values at its support.
**Independent confirmation:** in my own `sympy` session, `q := m_{30}m_{03} − m_{21}m_{12} − 1`
**reduces to exactly `0`** modulo a lex Gröbner basis of the six constraints, and
`sympy.solve` returns a single branch on which `q = 0`. The author's `s22_claim4_uniform.py`
also reproduces parts (A)–(E) verbatim when re-run. This item is fully repaired.

### Theorem 5, Theorem 6 — CONFIRMED
I recomputed `λ_0 = 24π`, `λ_1 = 2σ`, `λ_2 = 2`, `λ_3 = 2σ'`, `λ_4 = 24π'` including the
`e_B∧e_A = +E` sign. The two displayed linear conditions and the corollary
`a_0a_3 − a_1a_2 = a_0a_3(1−16ππ')` are right.

### The bidegree system and the `(2,2)` sign (change-log item 2) — CONFIRMED
My own from-scratch code (`bideg.py`, seed 20260731, random complex `α,α',γ,γ',M,M'`):
`(4,0)` and `(0,4)` identifications exact to `3·10⁻¹⁶`; the `(3,1)` block equals
`α̃M' + α̃'M` up to a row-wise `(−1)^p` from the `Λ³A ≅ A^*` convention (so the *equation* is
correct); likewise `(1,3)`; and the least-squares fit of the `(2,2)` block against
`{α⊗γ', α'⊗γ, Pol(M,M')}` returns `(1, 1, −1)` with residual `1.5·10⁻¹⁴`. **The `−Pol` fix is
correct.** I also confirm `Pol(M,RM) = D(R)Λ²M` (`3·10⁻¹⁶`) and that `D(R)` has eigenvalues
the pairwise sums of those of `R` (`2.8·10⁻¹⁵`).

*Residual sign slip, harmless:* with `Θ = −Id_6` the `(2,2)` equation for
`Ω = a e_A + b e_B + cΘ` is `D(R)Λ²M = −c·Id − K`, not `c·Id − K` as printed in Prop Q2; and in
Theorem 8 Steps 3/5 it is `D(R)Λ²M = −K`, not `+K`. Every use is a rank/image statement, so
nothing breaks — but this is the *third* sign in the same block that has needed correcting, and
the paper must print it right.

### Theorems 7 and 8 (classification) — CONFIRMED, all seven steps
I checked Step 1 (`det(xα̃+yα̃')` is the square of a binary quadratic; verified numerically that
`R` has eigenvalues `κ,κ,κ',κ'` with `κ+κ' = ⟨α,α'⟩/Pf(α)` and `κκ' = Pf(α')/Pf(α)`), Step 2
(Fitting rank bound, `rank D(R) ≥ 5`), Step 3 (Sylvester, `rank Λ²M = C(rank M,2) ≤ 3`),
Step 4, Step 5 (both branches), Step 6, and Step 7 — Step 7 in particular is a genuinely
delicate argument (`ker R = supp(α')`, algebraic multiplicity 1, Fitting splitting,
`α' ∉ im D(R)`, then `col M ⊆ ker(R−sI)` with all eigenspaces of dimension `≤ 2`) and it is
**correct as written**. Case (b) is correct: in the `SL(A)×SL(B)` normal form the `(3,1)` and
`(1,3)` supports are disjoint, forcing `im M ⊆ ⟨e_3,e_4⟩`, `im M' ⊆ ⟨e_1,e_2⟩`, whence
`Pol(M,M')` lands in `span{e_{13},e_{14},e_{23},e_{24}}` which meets `span{α,α'}` trivially.
The "deduction of the dichotomy" from symmetries (α) and (β) is also correct (I checked that
(α) maps the Theorem-7 family to itself with `t → −t`).

### Theorem 9 — CONFIRMED
The `dim P ≤ 1` case via `rank B_Ω` is correct, and I independently confirm `rank B_T = 12`
and `rank B_{X∧X} = 28` for `Pf(X) ≠ 0` (3/3 random draws). The contradiction with Theorem 4
is exactly as stated.

### Theorem A + Corollary A′ (chart lemma) — CONFIRMED
The argument is standard but sound: `U ↦ (U·s_i)_∅ = ±β(U^{-1}e_{[8]}, s_i)` is a regular
function on the connected (hence irreducible) group `Spin(16,ℂ)`; it is not identically zero
because `Spin(16,ℂ)` is transitive on nonzero pure even spinors (the vacuum-line stabiliser is
the parabolic whose Levi `GL(8)` acts on the line by `det^{1/2}`, which surjects onto `ℂ^×`, so
the orbit of the *vector* is the punctured cone); a finite intersection of nonempty opens in an
irreducible variety is dense open; and a nonempty open meets any dense set. `S₈` spans `Δ_+`
because it contains every `e_S`, `|S|` even. The Remark on why this retires the audition's §7
is correct and is, in my view, the single best idea in the dossier.

### Theorem B + Corollary B′ — CONFIRMED
All five cases of Theorem B are complete (the `m=2` case correctly uses `ν_1+ν_2 = 1`).
`Ω(U) := φ_4 − ½φ_2^{∧2}` is indeed `(exp(X∧)φ)_4` for `X = −φ_2`; `exp(X∧)` is a genuine
element of `Spin(16,ℂ)` acting on the chart by `N ↦ N+X`, hence preserves both "pure even
Gaussian" and "nonzero vacuum amplitude" and preserves decomposition length. `Ω : 𝒱 → Λ⁴V₈`
is a morphism, `Λ⁴V₈ \ W̄` is open, so `𝒟` is a nonempty open and therefore dense; Corollary
A′ then applies. The "*Why `W̄` and not `W`*" paragraph is correct and necessary.

**Lemma W1** correct (`dim W ≤ 55`); I confirm the differential of `(Z,Z')↦Z∧Z'` has rank 54 at
5/5 random points, so `dim W = 54`. **Lemma W2** correct; I confirm the calibration
`dim stab(T) = 30`, `dim stab(random Z∧Z') = 12`, `dim stab(random 4-form) = 0`, and hence
that §8.2's "for a random even 8-mode state, `U = 1` already works, `χ_G ≥ 4` by a 5-line
computation" is a correct and cute corollary.

### Theorem C — CONFIRMED exactly, by independent exact computation
In my own exterior algebra with `sympy` rationals, `Ψ(λ) = exp(λC)Φ` has
`Ψ_0 = 1+λ⁴`, `Ψ_2 = −λ³ m_I`, `Ψ_4 = e_A + e_B + λ²Θ`, `Ψ_6 = λ(e_{123567}+e_{124568}+
e_{134578}+e_{234678})`, `Ψ_8 = E`; hence
`Ω(λ) = (e_A+e_B)/(1+λ⁴) + λ²/(1+λ⁴)²·Θ` and `Ω(1) = ¼(2e_A+2e_B+Θ)`. Every sign matches.
`C = Σ ι_iι_{i+4} ∈ Λ²V₈^* ⊂ 𝔰𝔬(16,ℂ)` is nilpotent so `exp(λC) ∈ Spin(16,ℂ)`. The
`SL(4)`-invariance argument and the `Λ⁴(A⊕A^*)` weight decomposition are correct, and the
Remark's claim that `ab/c² = (1+λ⁴)²/λ⁴` attains **every** nonzero complex value is correct
(`w + 2 + 1/w` over `w ∈ ℂ^× \ {−1}`). So the reduction really can be run at any convenient
`(a,b,c)` with `abc ≠ 0` — which, as §3 below argues, is what should have been done.

### Propositions Q1, Q3, Q4 — CONFIRMED
Q1: I constructed the `a=0` solution explicitly and verified `2e_B + Θ = Z∧Z'` to `8.9·10⁻¹⁶`.
Q3: re-derived; the conclusion `abc = 0` survives the sign muddle. Q4: the `T`-weight
decomposition of `Λ²V₈` is right, `Θ = −Σθ_{ij}` verified, and all three cases are correct.

### Proposition Q2 — CONFIRMED as stated; **§0(V)'s summary of it is a GAP**
The proposition itself carries the hypothesis `Pf(α) ≠ 0`. §0's bullet — "*any hypothetical
solution must have `M` invertible (Prop. Q2)*" — drops it. By symmetries (α) and (β) the cases
`Pf(γ)≠0`, `Pf(α')≠0`, `Pf(γ')≠0` do reduce to Q2, but the stratum where **all four**
Pfaffians vanish is untreated, and the Theorem-8 case-(b) trick does not transfer because
there `Ω_{(2,2)} = −c·Id ≠ 0` kills the "supports are disjoint, so both vanish" step. Fix the
summary sentence or prove the missing stratum.

---

## 3. The `dim stab = 15` claim is FALSE at `Ω_*`, and this matters

**Computation.** Building the `64 × 70` matrix of `g ↦ g·Ω` for `g` ranging over the standard
basis of `𝔤𝔩(8)`, I get (all cross-checked against `dim stab(e_A) = 47` and
`dim stab(T) = 30`, both of which I derive by hand):

| `Ω` | `ab/c²` | `dim stab_{𝔤𝔩(8)}` |
|---|---|---|
| `Ω(λ)`, `λ = 2` | `289/16` | 15 |
| `Ω(λ)`, `λ = 3` | `6724/81` | 15 |
| `Ω(λ)`, `λ = 1/2` | `289/16` | 15 |
| `(1,1,1)` | 1 | 15 |
| `(1,2,3)` | 2/9 | 15 |
| `(17,17,4)` | 289/16 | 15 |
| `(1,−1,1)` | −1 | 15 |
| `(4,1,2)` | 1 | 15 |
| `(1,1,0.37)` | 7.30 | 15 |
| **`Ω(λ)`, `λ = 1` (`= Ω_*/4`)** | **4** | **21** |
| **`Ω(λ)`, `λ = −1` and `λ = i`** | **4** | **21** |
| **`Ω_* = (2,2,1)`** | **4** | **21** |

The singular values of the `64×70` map at `Ω_*` are `{5.29, 4×7, 2×35, 0×21}` — clean, no
tolerance question. I then took all 21 null directions, exponentiated, and applied the exact
`Λ⁴` group action: `max‖Λ⁴(exp(tg))Ω_* − Ω_*‖ = 8.9·10⁻¹⁶` for `t = 0.1, 0.37`. So
`dim stab_{𝔤𝔩(8)}(Ω_*) = 21`, not 15, at group level.

**The jump is a sharp, `GL`-invariant phenomenon, and it is not an accident of `a = b`.**
Testing further points: `(4,1,1)`, `(1,4,1)`, `(9,1,1.5)`, `(1,1,0.5)`, `(2,2,−1)` all give
**21**; `(2,−2,1)` (i.e. `ab/c² = −4`) gives **15**. The locus is exactly

> `ab/c² = 4`,  equivalently  `(1+λ⁴)²/λ⁴ = 4`,  equivalently  `(λ⁴−1)² = 0`,  i.e. `λ⁴ = 1`.

So the exceptional set in the Theorem-C family is precisely `λ ∈ {1, −1, i, −i}` — and the
dossier picked `λ = 1`. Moreover the 21-dimensional stabiliser is not some accidental
solvable thing: I verified it is closed under bracket (residual `9.2·10⁻¹⁶`), its Killing
form has **full rank 21** (so it is *semisimple*), and a generic element has centraliser of
dimension **3**. A 21-dimensional complex semisimple Lie algebra of rank 3 is `𝔰𝔬(7)` or
`𝔰𝔭(6)` (types `B₃`/`C₃`). In other words `Ω_*` is a genuinely distinguished, maximally
symmetric point of the family, not a generic one.

**Consequences.**
* §6's "For the family arising below, `dim stab = 15` uniformly", §7.6's table row, and §9
  item 2's "for every `λ` tested … `dim 𝔰𝔩(4) = 15`" are **FALSE at the only `λ` that is used**.
* The cited evidence does not support the claim even where it is true: `s20_chartfree.py`
  PART 2 evaluates `exp(C_ξ)Φ` for random *integer 28-vectors* `ξ`, a strictly larger family
  than `Ω(λ)`, and never evaluates `Ω_*`.
* Mathematically the point is not cosmetic. `Ω_*` is the **most symmetric member** of its own
  one-parameter family: its `GL(8)`-orbit has dimension `64−21 = 43` against the generic
  `64−15 = 49`. The dossier's Theorem C, its headline question (Q), and its 60-restart
  certificate are all pinned to the single exceptional, most degenerate point of a family
  that the Remark in §6 explicitly says may be run at *any* `abc ≠ 0`. That is exactly
  backwards: a referee will (rightly) ask for the certificate at a generic `λ`, e.g. `λ = 2`
  giving `(17,17,4)`.
* Lemma W2's conclusion ("never fires", needs `≤ 8`) is unaffected — 21 is further from 8 than
  15 is. So no downstream theorem breaks. But the sentence is false and the "structural
  reason" offered is incomplete.

---

## 4. Numerics — reproduced, stress-tested, and re-framed

I wrote my own complex Levenberg–Marquardt with analytic Jacobian and gauge rebalancing
(`wtest.py`, `hammer.py`), independent of `ext8.py`/`fast8.py`.

### 4.1 What reproduces exactly

* **§7.1 Claim 11.** Re-running `s24_claim11_redo.py 40` reproduces the §7.1 table entry for
  entry (`6.21e-17 / 1.57e-16 / 4.46e-16`; mixed block `6.27e-31 / 1.93e-30 / 1.94e-29`;
  `|Pf Pf − 1/16| = 1.73e-18 / 2.08e-17 / 9.02e-17`; `σ, σ'` at `0.00e+00` min). 39/40 accepted.
  The gauge fix demanded by both earlier referees is genuinely in place. **CONFIRMED.**
* **§7.4 Proposition Q4.** `s29_weightcase.py` reproduces `13.000000` on all twelve `ε_i−ε_j`
  classes, `5.04…5.28` on the six `ε_i+ε_j`, `8.562758` on the zero-weight space, min
  `5.039926`. **CONFIRMED.** (The `13.000000` is trivially `14 − 1`, i.e. the optimal scaling
  against a single `θ_{ij}`.)
* **§7.5 Claim 12.** `s04_rank3_search.py` formulation A reproduces `2.500000e-01` from every
  scale; formulation B reproduces the spurious `10⁻¹²¹` branch. `s08_decide.py` reproduces
  `dim I_3 = 2` and `q ≡ 0` (coefficients `10⁻¹⁷…10⁻²⁵`) at 8/8 points. **CONFIRMED.**
* **§7.6 structural table.** `rank B_T = 12`, `rank B_{X∧X} = 28`, differential rank `54`,
  `dim stab(T) = 30`, `dim stab(Z∧Z') = 12`, `dim stab(random) = 0`, `Θ = −Id_6`, `(1,1,−1)`
  fit, `Θ∧Θ/E = 6`, `e_A∧Θ = 0` — all **CONFIRMED** by my own code. The one FALSE row is the
  `dim stab` row (§3 above).
* **Claim N1 controls and targets.** My independent solver returns: random `Z∧Z'` `2.4·10⁻³²`;
  `T` `6.0·10⁻³³`; `Θ` `3.5·10⁻³³`; `e_B+Θ` `2.1·10⁻³¹`; `2e_B+Θ` `2.1·10⁻³¹`; random 4-form
  `6.3·10⁻²`; `e_A+e_B+Θ` `1.250·10⁻¹` (absolute `1.000000`); and, over **240 starts**
  (200 random over five scales plus 40 seeded at explicit Proposition-Q1 solutions with noise),
  `Ω_*` gives `min ‖Z∧Z'−Ω_*‖² = 4.00000000`, relative `2.857143·10⁻¹`. These agree with the
  dossier. So the reported numbers are real and reproducible with wholly independent code.

### 4.2 The plateau is the free upper bound — the certificate is weaker than advertised

Proposition Q1 gives `2e_B + Θ ∈ W`. Hence **unconditionally**
`dist(Ω_*, W)² ≤ ‖Ω_* − (2e_B+Θ)‖² = ‖2e_A‖² = 4`. The certificate's headline number *is* 4
(`2.857·10⁻¹ × 14`). So the "striking exact rational value" is not a discovery about `W̄`; it
is the value Proposition Q1 hands you for free, and the certificate's actual content is
"60 restarts failed to beat a bound we already had".

I confirmed the mechanism. Taking my explicit Q1 solution `(Z,Z')` for `2e_B+Θ`:

```
residual^2 at that point                 = 4.0     (= ||2 e_A||^2)
|| grad_{(Z,Z')} ||Z^Z' - Omega_*||^2 || = 3.0e-15   -> exact critical point
smallest Hessian eigenvalue              = -1.6e-07  -> PSD to numerical precision
```

i.e. the trivial boundary point is a genuine, highly degenerate local minimum with a large
attracting basin.

To be scrupulously fair to the dossier: the plateau is **not** simply one trapping basin. In
my 50-restart run the best minimiser found for `Ω_*` sits at `4.000016` with family
coordinates `(1.064, 1.568, 0.789)` and an **off-family** component of squared norm `2.671`
(check: `0.876 + 0.187 + 6·0.211²·… = 4.00` ✓) — a genuinely different critical point from the
Q1 boundary solution, at the same value. Likewise at `(1,1,1)` the minimiser is
`(0.1497, 0.8503, 1)` with off-family part `0.2546` and residual exactly `1.000000` (note
`a + b = 1.0000`). So several distinct branches all pile up at *exactly* the free bound and
none goes below it, which is better evidence than a single attracting basin would be.

But the inference the dossier draws remains wrong. "All 60 restarts agree" at a value that
Proposition Q1 hands you for free is not a 30-order-of-magnitude certainty about `W̄`; and
§7.2's sentence ("*An exact rational plateau value is what one expects from a genuine positive
distance to an algebraic set … is further evidence*") is inverted — the rationality of `4` is
explained entirely by `‖2e_A‖²`, with no reference to `dist(Ω_*, W̄)` at all. That paragraph
must go.

The same pattern holds across the whole family. In the dossier's own tables every "NOT in W"
row equals the trivial bound `min(‖a e_A‖², ‖b e_B‖²)` exactly: `(1,1,1) → 1`, `(1,1,2) → 1`,
`(1,2,3) → 1`, `(1,−1,1) → 1`, `(1,1,10) → 1`, `(1,1,0.1) → 1`, `(2,2,1) → 4`. My own
continuation confirms it is not an artefact of one solver: for `Ω(a) = a e_A + 2e_B + Θ`,
45 starts per point (30 random over 5 scales + 15 seeded at Q1 solutions with noise):

| `a` | min `‖Z∧Z'−Ω(a)‖²` | `a²` |
|---|---|---|
| 0.00 | 0.000000 | 0 |
| 0.25 | 0.062500 | 0.0625 |
| 0.50 | 0.250000 | 0.25 |
| 1.00 | 1.000000 | 1 |
| 1.50 | 2.250000 | 2.25 |
| 2.00 | 4.000000 | 4 |
| 3.00 | **3.983373** | (bound is `min(a²,4) = 4`) |
| 4.00 | **3.973637** | (bound is `4`) |

Exact to six digits at every `a ≤ 2` — the `a = 2` row is an independent reproduction of the
dossier's headline `2.857·10⁻¹ × 14 = 4`. Note what happens **just past** `a = 2`: at `a = 3`
and `a = 4` the solver returns `3.98` and `3.97`, i.e. it *does* beat the family-boundary
bound `4`. So `a = 2` — again exactly `Ω_*` — is the corner where the "drop `e_A`" branch,
the "drop `e_B`" branch and an off-family branch all meet near the same value. That is a
further reason the flat agreement of restarts at `a = 2` is less informative than it looks. Two readings are possible and the dossier should state both:
(i) `dist²(a) ≡ a²` identically, which would be a rigid algebraic fact supporting (Q); or
(ii) the solver never escapes the `a = 0` stratum on this family. The dossier asserts only
reading (i), and asserts it as a 30-order-of-magnitude certainty.

**The one genuine mitigation**, which the dossier does not point out and which I verified
directly: at `(17,17,4)` the solver reports `64.0029`, whereas the best *family-boundary*
distance there is `min(289, 289, 6·16) = 96`. Inspecting the minimiser, its coordinates in
`⟨e_A,e_B,Θ⟩` are `(17.0007, 16.9992, 1.3333) ≈ (17,17,4/3)` with an **off-family component of
squared norm `21.34`** — i.e. the nearest point of `W` there is genuinely off the
3-parameter family, not on its boundary (`(8/3)²·6 + 21.34 = 64.0` ✓). The same happens at
`(1,1,10)`: the minimiser has family coordinates `(0.3752, 0.6248, 10)` with off-family part
`0.469` (and, curiously, `a+b = 1.0000` exactly). So the solver demonstrably *can* leave the
boundary stratum when better points exist. That it nevertheless
returns exactly `‖2e_A‖²` at `Ω_*` from every restart is therefore not *nothing*; but it is a
long way from "no ambiguity" and "30 orders of magnitude". The dossier should say precisely
this.

### 4.3 Two sentences that the dossier's own outputs falsify

* §0(VI) "*against `≤ 6·10⁻³²` for every control 4-form that is in `W` — including `T` itself,
  `Θ` itself, and `e_B + Θ`*". §7.2's own table gives `e_B+Θ = 3.4·10⁻²⁹`. **FALSE.**
* §7.2 "*no restart of any kind ever descended below `10⁻²` for any member of the family with
  `abc ≠ 0`*". `s26_nf.out`: `(1,1,10)`, `abc ≠ 0`, `1.661·10⁻³`. **FALSE** in the relative
  units §7.2 defines.
* Related, and unmentioned anywhere in the dossier: `s25.out`'s final block, headed
  "**THE ACTUAL FAMILY** `Omega(xi)`", reports residuals `9.39·10⁻⁶ … 3.95·10⁻⁴` and declares
  all five "NOT in W". Those are one to four orders from zero, nowhere near the "no ambiguity"
  separation §0(VI) advertises. They belong to the larger `exp(C_ξ)` family rather than to
  `a e_A+b e_B+cΘ`, but a referee opening the committed outputs finds them immediately and the
  dossier owes them a sentence.

### 4.4 A better test, which the dossier should adopt (and which favours it)

Rather than minimising the distance to a fixed `Ω_*` — an ill-conditioned problem with a
known degenerate minimiser — solve the **square-ish system** "drive `Z∧Z'` into
`⟨e_A,e_B,Θ⟩` with `a` normalised to 1":

> `P^⊥(Z∧Z') = 0` (67 complex equations) together with `(Z∧Z')_{e_A} = 1`.

This is 68 equations in 56 unknowns but it is *solvable* (the boundary strata are in `W`), and
crucially the solver either converges to an exact point of `W` or fails — there is no plateau
to get stuck on. Result (`sweep2.py`, seed 5, 150 random starts over 5 scales):

```
solved 150/150   (residual < 1e-20, zero failures)
pattern (|a|>0,|b|>0,|c|>0) counts: {(1, 0, 0): 150}
```

Every single converged solution has `b = c = 0`, i.e. `Z∧Z' = e_A`. Repeating with **both**
`a = 1` and `c = 1` forced (so that `ac ≠ 0` by construction and only `b` may degenerate,
`sweep3.py`, seed 11):

```
solved 120/120   (residual < 1e-20, zero failures)
pattern (|a|>0,|b|>0,|c|>0) counts: {(1, 0, 1): 120}
```

`b = 0` every single time. **No point of `W` with `abc ≠ 0` was found in 270 clean solves
across the two normalisations.** This is a materially stronger and better-conditioned piece of
evidence for (Q) than the distance plateau of §7.2, and it is free. I recommend it replace or
supplement §7.2 in any submission. (It is not a proof: random starts explore only the
attracting components of the solution variety.)

### 4.5 §7.3 (N2) — honest, and correctly disowned
The dossier's self-assessment is right: `rank3_residual`'s shrinking-step random descent
stalls at `1.379727` on the in-chart control `Φ` whose true plateau is `0.25` (which
`s04_rank3_search.py` reaches, as I re-verified). No conclusion may be drawn, and the dossier
draws none. Note that the committed script nonetheless *prints* "VERDICT (N2): no rank-3
decomposition found … residual bounded away from 0" — delete it.

---

## 5. Reproducibility and artefacts

The dossier's opening promise is "*every number quoted below is reproducible by running the
named script with the seed hard-coded in it*". That promise fails in three places.

1. **`s27.out` does not match `s27_certify.py`.** I re-ran `python3 s27_certify.py 60 1`. The
   *values* reproduce bit-for-bit (`5.528e-32, 1.189e-32, 2.483e-32, 1.250e-01, 3.425e-29`)
   but under different *labels*: the committed `.out` calls the `1.250e-01` row
   "`control: a=0 -> e_B+Theta`" whereas the script computes `e_A+e_B+Theta (abc != 0)` there,
   and calls the `3.425e-29` row "`control: a=0, b=1,c=1 (IN W)`" where the script computes
   "`control: e_B+Theta, a=0 (IN W)`". (Timestamps confirm the script was edited at 04:43
   during a run whose output was still being flushed at 04:44.) §7.2's "Provenance, exactly"
   paragraph maps them **correctly** — but the artefact contradicts the code, and this is the
   single decisive certificate of the dossier. Regenerate `s27.out`.
2. **§5's `(3,1)`/`(1,3)` numbers have no source.** "`2.7·10⁻¹⁵`", "`10.1`", "`2.0·10⁻¹⁵`" are
   attributed to `s28_bidegree.py`; that script computes neither quantity, and a repo-wide
   grep finds the strings nowhere. The committed script prints "(3,1) ratio spread
   `2.026e+16`" instead. (The mathematics is right — I verified both blocks — but the
   provenance is invented.) This is the same failure mode as change-log item 5, which the
   deep-solve round was supposed to have retired.
3. **`s20_chartfree.py` PART 0 prints "`=> dim W = 55`"**, contradicting §6's own correct
   `dim W = 54`. Fix the script (generic differential rank = dimension of the image over `ℂ`).

---

## 6. Openness — CONFIRMED, and better than the recorded evidence

§9 item 6 says the web budget was exhausted and that the recorded evidence is 34 citing papers
plus `open_problems_verified.json`'s trail. `WebSearch` is indeed exhausted in my session too,
but `WebFetch` and the alphaXiv MCP are not, so I ran an **independent** check:

* arXiv abstract page for 2307.12654: versions v1 (24 Jul 2023), v2, v3 (8 Apr 2024),
  **v4 (8 Sep 2025)**. The local `revised_manuscript_2.tex` is therefore current. The abstract
  still says only "*The Gaussian rank of 2 instances of our canonical magic state is 4 under
  symmetry-restricted decompositions*" and "*numerical analysis suggests the absence of
  low-rank decompositions*".
* Semantic Scholar citation graph: **33 citing papers** (2023–2026). I scanned every title and
  abstract. None mentions Gaussian-rank lower bounds, secants of spinor varieties, or
  resolving Cudby–Strelchuk.
* Reardon-Smith, arXiv:2407.20934 (2024), states in its Outlook: "*Little is known about the
  behaviour of the FLO rank for products of FLO magic states, with the investigations in
  [Cudby–Strelchuk] being the state-of-the-art.*"

So the openness sweep **is what it claims to be**, and my independent replication agrees with
it. §9 item 6's honesty about not having re-run it is appropriate, but the risk is smaller
than the dossier fears.

**However** — see §7 below — the same sweep turned up a paper that the dossier's framing needs
and does not have.

---

## 7. Framing: is every sentence earned?

Mostly yes. §9 is exemplary and §8.3 (the "incomparable, not stronger" restatement, with the
`|00110000⟩ = e_3∧e_4 ∈ S_sym \ U₀` witness, which I verified by hand, and the converse
witness `1 + e_3∧e_5 ∈ U₀ \ S_sym`) is exactly right and correctly executes change-log item 3.

Sentences that are **not** earned:

| where | sentence | problem |
|---|---|---|
| §10 abstract | "*which we verify numerically to 30 significant digits of margin but do not prove*" | **FALSE.** No margin of any kind is 30 digits. The 30 orders are the residuals of the *in-`W` controls*. The actual statement is "a nonconvex minimiser plateaus at the value Prop Q1 already gives for free". Delete or rewrite completely. |
| §0(VI), §7.2 | "*The gap is 27–30 orders of magnitude … there is no ambiguity in the classification*" | Same problem, plus the `e_B+Θ = 3.4·10⁻²⁹` inconsistency, plus the `s25.out` rows at `10⁻⁵`. |
| §7.2 | "*An exact rational plateau value is what one expects from a genuine positive distance to an algebraic set … further evidence*" | Inverted. The value is `‖2e_A‖²`, the free upper bound from Prop Q1. |
| §0(V) | "*any hypothetical solution must have `M` invertible (Prop. Q2)*" | Drops Q2's `Pf(α) ≠ 0` hypothesis. |
| §6 / §7.6 / §9.2 | "*`dim stab = 15` uniformly / for every `λ` tested*" | FALSE at `λ = 1`, i.e. at `Ω_*`; it is 21. |
| §0 | the quotation of line 729 | not verbatim (`χ_2(|M⟩)`, not `χ_G(|M⟩^{⊗2})`) |
| §8.1 bullet 2 | "*the multiplicativity question for fermionic Gaussian rank gains its first nontrivial data point beyond `k = 1`*" | Must be positioned against Reardon-Smith arXiv:2407.20934, which **proves** multiplicativity of the fermionic linear-optical *extent* for all even 4-qubit magic states. Different quantity, but a referee will ask, and the paper is not in the literature directory or the bibliography. |
| §8.2 bullet 3 | "*Neither referee could find it in the literature*" | UNVERIFIABLE by me, and risky: pencils of skew forms and the variety `{Z∧Z' = ω}` are classical (Kronecker). A real literature check is needed before claiming novelty for Theorems 7–8. |
| §10 shape table | §8 marked "done" | §8 contains the numerical certificate, which §9 item 1 correctly says is not a result. |

The **fallback abstract minus the last clause** is honest and is a real QIP-length paper. With
`§10`'s last clause repaired to something like "*…whether the 4-form `2e_A+2e_B+Θ` on `ℂ⁸` is a
wedge of two 2-forms, a question we reduce to 70 integer quadratics in 56 unknowns, settle in
the `T`-weight case and in the `M ∝ I` case, and for which extensive numerical search finds no
solution*", I would have no objection to the framing.

---

## 8. Verdicts

| claim | verdict |
|---|---|
| Faithfulness of the translation; `Φ = (1+e_A)∧(1+e_B)` | CONFIRMED |
| All tex line references (686/692/699/729/748/297/207–211/813/1341) | CONFIRMED except the line-729 quotation is not verbatim |
| Theorem 1 (chart), Theorem 2 (graded system) | CONFIRMED |
| Theorem 3 (pencil lemma) | CONFIRMED |
| Theorem 4 (moment identity, NEW uniform proof) | CONFIRMED (independent Gröbner check) |
| Theorems 5, 6 | CONFIRMED |
| `(2,2)` sign fix to `−Pol`; `Θ = −Id_6` | CONFIRMED (my own fit gives `(1,1,−1)`) |
| Theorems 7, 8 (classification), all 7 steps + case (b) | CONFIRMED |
| Theorem 9 (vacuum chart) | CONFIRMED |
| Theorem A + Corollary A′ (chart lemma) | CONFIRMED |
| Theorem B + Corollary B′ (degree-4 criterion) | CONFIRMED |
| Lemma W1 (`dim W ≤ 55`), Lemma W2 | CONFIRMED (`dim W = 54`) |
| Theorem C (exact `Ω(λ)`; reduction to (Q)) | CONFIRMED |
| Props Q1, Q3, Q4 | CONFIRMED |
| Prop Q2 as stated | CONFIRMED |
| §0(V) "any hypothetical solution must have `M` invertible" | GAP (drops `Pf(α) ≠ 0`; all-four-Pfaffians-zero stratum untreated) |
| §7.1 Claim 11 table | CONFIRMED (reproduced entry for entry) |
| §7.4 Prop Q4 table | CONFIRMED (reproduced) |
| §7.5 Claim 12 (`0.25`), `s08` `q ≡ 0` | CONFIRMED (reproduced) |
| §7.6 structural table, all rows except one | CONFIRMED |
| §7.6 / §6 / §9.2 `dim stab_{𝔤𝔩(8)} = 15` on the family | **FALSE** — it is 21 at `Ω_*` (`λ = ±1, ±i`, `ab/c² = 4`); 15 only off that locus; verified at group level |
| Claim N1 numbers themselves | CONFIRMED (reproduced independently) |
| Claim N1 as *evidence* ("27–30 orders", "no ambiguity", "exact rational plateau is further evidence") | **FALSE as framed** — the plateau equals the free upper bound `‖2e_A‖² = 4` from Prop Q1, and the corresponding point of `W` is an exact critical point with PSD Hessian |
| §0(VI) "`≤ 6·10⁻³²` for every control in `W` incl. `e_B+Θ`" | **FALSE** (`3.4·10⁻²⁹` in the dossier's own table) |
| §7.2 "no restart ever below `10⁻²` for `abc ≠ 0`" | **FALSE** (`s26_nf.out` `(1,1,10)` → `1.661·10⁻³`) |
| §7.3 (N2) out-of-chart | CONFIRMED as an honest non-result |
| §5's `(3,1)`/`(1,3)` numbers attributed to `s28_bidegree.py` | **UNVERIFIABLE / no source** (the script computes no such thing; the math is nevertheless right) |
| `s27.out` matches `s27_certify.py` | **FALSE** (stale labels; values reproduce, labels do not) |
| `s20_chartfree.py` "`dim W = 55`" | **FALSE** (it is 54; the dossier text is right, the script is wrong) |
| Openness (`verdict: OPEN`) | CONFIRMED — independently replicated (v4 8 Sep 2025; 33 citing papers, none resolving; Reardon-Smith 2407.20934 states the rank question is open) |
| §8.1 "first nontrivial multiplicativity data point" | GAP in framing — must cite arXiv:2407.20934 (extent multiplicativity) |
| §8.2 "neither referee could find it in the literature" (Thms 7–8 novelty) | UNVERIFIABLE |
| §10 abstract "verify numerically to 30 significant digits of margin" | **FALSE** |
| *(referee's own addition)* no point of `W` in `⟨e_A,e_B,Θ⟩` with `abc ≠ 0` | 270/270 clean solves under two independent normalisations all land on the boundary — **new supporting evidence for (Q)**, stronger than §7.2's plateau |

---

## 9. What I would require before submission

1. Recompute `dim stab_{𝔤𝔩(8)}(Ω(λ))` **at `λ = 1`**, correct §6/§7.6/§9.2 to `21`, and explain
   the extra `6` dimensions (or drop the "structural reason" sentence).
2. **Re-run the whole certificate at a generic `λ`** (e.g. `λ = 2`, `(17,17,4)`), and state
   Theorem C for that member. The Remark in §6 already licenses this; there is no reason to
   pin the paper to the exceptional point.
3. Rewrite §7.2 to say what the numerics actually shows: (a) `dist² ≤ 4` is a **theorem**
   (Prop Q1); (b) many restarts never beat it; (c) the minimiser is a degenerate critical
   point, so restart-agreement is weak; (d) the solver *can* beat the family boundary when
   better points exist (`(17,17,4) → 64 < 96`). Delete the "exact rational plateau is further
   evidence" paragraph and the "30 orders / no ambiguity" language.
4. Adopt the `sweep2` formulation of §4.4 (force `Z∧Z' ∈ ⟨e_A,e_B,Θ⟩`, normalise `a = 1`, solve
   the square system). 150/150 clean solves all landing on `(1,0,0)` is better evidence than
   anything currently in §7.2, and it costs nothing.
5. Restore the `Pf(α) ≠ 0` hypothesis in §0(V), or close the all-Pfaffians-zero stratum.
6. Regenerate `s27.out`; delete the two `VERDICT` prints; fix `s20_chartfree.py`'s `dim W`;
   either produce the `(3,1)`/`(1,3)` numbers §5 quotes or delete them.
7. Fix the line-729 quotation; cite arXiv:2407.20934; do a real literature check on the
   novelty of Theorems 7–8.
8. Delete the "30 significant digits of margin" clause from the abstract.

**`submission_ready = false`.** The theorems are sound and the Thm A/B/C reduction is a real
contribution; but as written the document contains a false structural claim at the exact point
its reduction rests on, an abstract sentence that is untrue, a certificate whose evidential
weight is materially over-stated, and committed artefacts that contradict the committed code.
I would not want my name adjacent to it in this state. Every one of the eight items above is a
day's work.
