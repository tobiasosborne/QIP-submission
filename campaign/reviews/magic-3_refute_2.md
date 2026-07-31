# Hostile referee report — `magic-3` (Gaussian rank of `|M⟩^{⊗2}`)

**Target:** `campaign/attempts/magic-3/audition.md`
**Problem:** Cudby–Strelchuk, arXiv:2307.12654, conjecture `χ_G(|M⟩^{⊗2}) = 4` (unrestricted).
**Reviewer:** independent re-derivation + independent code (nothing in
`campaign/attempts/magic-3/` was reused except `fast8.exp_wedge_vec`, which was first
cross-validated against my own exterior algebra to `9·10^{-15}`).
**Date:** 2026-07-31.

My code lives in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/`
(`ext.py`, `t1_setup.py` … `t11_rel.py`).

---

## 0. Executive summary

I tried hard to break this and mostly failed. **Claims 1–10 and 12 are correct.** The
mathematical core — the pencil lemma (Claim 3), the moment identity (Claim 4), the
classification of `{Z∧Z' = e_A+e_B}` (Claim 8) and the resulting non-existence theorem in the
vacuum chart (Claim 9) — survives line-by-line scrutiny and independent recomputation. In one
place I found the author's argument is *weaker than the truth*: Claim 4 holds identically on
the whole constraint variety (I verified this by a Gröbner normal-form computation), so the
"softer caveat" flagged in §6 of the audition is not a caveat at all.

What I did break:

* **Claim 11 (numerics) — GAP.** Several of the tolerances quoted in its table are not
  reproducible from the committed scripts, and the author's own `s09` produces points on `V`
  where `Pf(Z)Pf(Z') = 0.0624726` (relative error `4·10^{-4}`, not the quoted `3·10^{-17}`)
  and `σ ≈ 1.7·10^{-8}` (not `≤ 7·10^{-13}`). The audition's preamble promise "every number
  quoted below is reproducible by running the named script" is false for that table.
* **§7 bullet 4 ("strictly stronger than Cudby–Strelchuk") — FALSE.** The two theorems are
  *incomparable*, not nested. Explicit witness below.
* **§8 "reusable by-product" criterion — FALSE as stated** (it silently drops the vacuum-chart
  hypothesis that the whole argument rests on).
* **`s06.out` contains a hardcoded false line** ("`=> rank 4 (no cubic relation) at generic
  points of V`") that is contradicted by the singular values printed immediately above it.
* The headline `χ_G(|M⟩^{⊗2}) = 4` is **not** established. The audition says so plainly, and
  its obstruction (O) is real: I confirmed the stabiliser computation that shows the chart
  hypothesis cannot be removed by any change of chart inside `Stab([Φ])`.

Overall: **PARTIAL is the right self-assessment**, and the partial result is genuine and
non-trivial. The comparison with the published result is oversold.

---

## 1. Is the re-derived problem statement faithful?

Yes. I checked every line reference against
`campaign/literature/magic/2307.12654/revised_manuscript_2.tex`:

| audition claim | tex | verdict |
|---|---|---|
| line 692 = definition of `χ_G` | ✓ verbatim | ok |
| line 686 `\ket{M} = (\ket{0}+\ket{15})/\sqrt2` | ✓ | ok |
| line 699 `χ_G(\ket M)=2`, `χ_G(\ket M^{⊗k}) ≤ 2^k` | ✓ | ok |
| line 729 conjecture verbatim | ✓ character-for-character | ok |
| line 748 = the symmetry-restricted Prop. | ✓ (`\begin{prop}\label{prop:rank}`) | ok |
| line ~215 `G_n = {U|0⟩^{⊗n}}` (even Gaussian) | ✓ (line 209–211) | ok |
| `f(0,15) = a_0a_{15} − a_3a_{12} + a_5a_{10} − a_6a_9` | ✓ line 297 | ok |

The WLOG "all `|s_i⟩` may be taken even" is correct: the paper's Gaussian states have definite
parity, `Φ` is even, and projecting a decomposition onto the even sector deletes the odd atoms
without lengthening it.

**Setup verified independently** (`t1_setup.py`): with the paper's Majorana convention built
directly from Pauli matrices, `Σ_k (c_k⊗c_k)|ψ⟩|ψ⟩` vanishes to `2.3·10^{-12}` on `exp∧(N)`
for `n = 4,6,8`; `f(0,15)(exp∧ N) = 1.8·10^{-15}`, `f(0,15)(|M⟩) = 1/2`; and
`2|M⟩|M⟩ = 1 + e_A + e_B + e_{[8]} = (1+e_A)∧(1+e_B)` exactly (max deviation `2·10^{-16}`,
all four signs `+1`). `e_A∧e_B = e_{[8]}` with coefficient `+1`.

---

## 2. Claim-by-claim

### Claim 1 (chart description) — **CONFIRMED**

The "if" direction is a correct computation: `ι_i exp∧(N) = (ι_iN)∧exp∧(N)` because `N` is
even, `{b_i,b_j} = −(N_{ij}+N_{ji}) = 0`, the `b_i` are independent because their `a`-parts
are, and `span{b_i}` is maximal isotropic in the 16-dimensional `W`. The "only if" direction
is the standard pure-spinor argument and is correctly executed (`ker(e_c∧·) = e_c∧Λ^•` is the
right fact, and the joint kernel of a maximal isotropic subspace is a line).

Independent numerics: see §1 above. Nothing to attack.

### Claim 2 (graded system) — **CONFIRMED**

Immediate from Claim 1 plus `(exp∧N)_{2k} = N^{∧k}/k!` and `Φ = 1 + T + E`. Constants `2T`
and `24E` are right (`N^{∧2}/2! = T ⇒ N^{∧2} = 2T`; `N^{∧4}/4! = E ⇒ N^{∧4} = 24E`).

### Claim 3 (pencil lemma) — **CONFIRMED**

I checked all five parts.

* (a) trivial.
* (b) The `GL(V₈)`-equivariance `B_{gΩ}(gu,gv) = det(g)B_Ω(u,v)` is right, so `rank B_Ω` is an
  invariant. `rank B_T = 12`: the bidegree bookkeeping is correct (`A∧B ⊆ rad`; on
  `Λ²A⊕Λ²B` it is `⟨,⟩_A ⊕ ⟨,⟩_B`, nondegenerate). `rank B_{X∧X} = 28` for `Pf(X) ≠ 0` by hard
  Lefschetz `L²: Λ² → Λ⁶` on an 8-dimensional symplectic space — the invocation is correct
  (`n = 4`, `k = 2`, `L^{n−k} = L²`).
  *My independent check* (`t7_steps.py`): `rank B_T = 12`, `rank B_{ω∧ω} = 28`,
  `rank B_{X∧X} = 28` for three random `X`. Confirmed.
* (c) correct.
* (d) The Cauchy–Binet step is right: `S = U diag(ν) Uᵀ` gives
  `det S = Σ_{i<j} ν_iν_j d_{ij}²`, and substituting `ν_i = d_{jk}/D` gives
  `det S = d_{12}d_{23}d_{31}/D ≠ 0`. `D ≠ 0` follows from `Σν_i = 1`, as claimed.
  `disc Q = −4 det S`, so `disc Q ≠ 0`.
* (e) I checked the one point that could have hidden a quantifier slip: the statement
  "`m_{20}=m_{02}=0, m_{11}=1` in the basis `(Z,Z')`" does **not** require
  `Z^{∧2}, Z∧Z', Z'^{∧2}` to be linearly independent in `Λ⁴`. The moments are the coordinates
  of the basis-free symmetric tensor `Θ_2 = Σν_i N_i^{⊗2} ∈ Sym²P`; `Q ↔ Θ_2` factors as
  `2ℓ_1ℓ_2` *in `Sym²P`*, and `ev(Θ_2) = 2Z∧Z' = 2T`. Sound.
* The remark handling non-pairwise-non-proportional `s_i` is also fine: `s_1 ∝ s_2` forces
  `N_1 = N_2` (both have `∅`-component 1), and then either `ν_1+ν_2 ≠ 0` (so `N_1 ∥ N_3`,
  `dim P ≤ 1`) or `ν_3N_3 = 0` (so `N_3 = 0`, `dim P ≤ 1`). Either way (b) applies.

### Claim 4 (moment identity `m30 m03 − m21 m12 = 1`) — **CONFIRMED (and stronger than claimed)**

I did **not** follow the author's two-branch argument. Instead (`t2_claim4.py`):

1. **Numerically**, 385 independent random solutions of the constraint system
   (`m00=1, m10=m01=m20=m02=0, m11=1`) give `max |q − 1| = 9.0·10^{-9}`.
2. **Symbolically and uniformly**: with generic unknowns `ν_i, ξ_i, η_i`, a lexicographic
   Gröbner basis of the ideal generated by the six constraints reduces `q − 1` to **exactly
   `0`**. So `q − 1` lies in the ideal, i.e. the identity holds on the *entire* constraint
   variety, with no genericity, no case split, and no need for pairwise non-proportionality.

Consequence: the "softer caveat" the audition raises in §6 (that a uniform proof is still
wanted) is **resolved** — one line of commutative algebra does it. The audition is if anything
too modest here.

### Claim 5 (moment cubic lies in `I_3`, nonzero) — **CONFIRMED**

`ev(c) = Σ_j \binom3j m_{3−j,j} Z^{∧(3−j)}∧Z'^{∧j} = Σν_iN_i^{∧3} = 0` is a correct binomial
expansion. Non-vanishing follows from Claim 4; the alternative argument (three pairwise
non-proportional `p_i` give linearly independent `p_i^{⊗3}` in `Sym³C²`, Vandermonde) is also
correct and independent of Claim 4.

### Claim 6 (two linear conditions on `I_3`) — **CONFIRMED**

I recomputed the `λ_j` from scratch. `λ_2 = (Z∧Z')^{∧2}/E = T∧T/E = 2` since
`T∧T = 2e_A∧e_B = 2E`; `λ_1 = Z^{∧2}∧T/E = 2(Pf(Z_A)+Pf(Z_B)) = 2σ` (the bidegree bookkeeping,
including `e_B∧e_A = E`, is right); `λ_0 = 24π`, `λ_4 = 24π'`, `λ_3 = 2σ'`.
Wedging `ev(c) = 0` with `Z` and `Z'` gives exactly the two displayed equations, and the
substitution `σ=σ'=0 ⇒ a_2 = −4πa_0, a_1 = −4π'a_3 ⇒ a_0a_3 − a_1a_2 = a_0a_3(1−16ππ')`
is correct arithmetic.

*Independent numerics* (`t5_claim69.py`): on a Claim-7 point,
`λ = (−1.761+0.877i, 0, 2, 0, −16.38−8.16i)` matching `(24π, 2σ, 2, 2σ', 24π')` exactly.

### Claim 7 (explicit 11-dimensional family) — **CONFIRMED**

`Pf` is multiplicative on block-diagonal 2-forms, `Pf(Z) = Pf(ζ_A)Pf(ζ_B) = −1/(4t²)`,
`Pf(Z') = t⁴Pf(ζ_A)Pf(ζ_B) = −t²/4`, `ππ' = 1/16`. Dimension `5+5+1 = 11` is right (each
`Pf = const` is a smooth quadric hypersurface in `C⁶`) and the parametrisation is injective.
*Independent check* (`t3_claim8.py`, 40 random members): `max‖Z∧Z'−T‖ = 2.8·10^{-15}`,
`max|σ| = 5.4·10^{-16}`, `max|σ'| = 9.0·10^{-16}`, `max|ππ' − 1/16| = 1.4·10^{-16}`.

### Claim 8 (classification lemma) — **CONFIRMED**

This is the load-bearing new theorem, so I attacked it hardest. Everything holds.

**The bidegree system.** I rebuilt it independently and verified the *exact* forms, not just
their norms (`t3_claim8.py`, `t6_bideg.py`, `t9_22.py`):

* `(4,0): ⟨α,α'⟩ = 1` and `(0,4): ⟨γ,γ'⟩ = 1` — exact (deviation `0.0`).
* `(3,1)`: imposing `M' = −α̃^{-1}α̃'M` kills the `(3,1)` part to `2.3·10^{-15}` (control with
  random `M'`: `12.7`). So the **relative sign** in `α̃M' + α̃'M = 0` is right.
* `(1,3)`: imposing `M' = −Mγ̃'γ̃^{-1}` kills the `(1,3)` part to `5.8·10^{-15}`.
* `(2,2)`: least-squares fit of the `(2,2)` block against `{α⊗γ'+α'⊗γ, Pol(M,M')}` returns
  coefficients `(1, −1)` with residual `10^{-14}` in my index convention (the audition writes
  `+Pol`; this is a convention difference in how `Pol` is indexed and is immaterial — every
  use of `(2,2)` in the proof is either a rank statement or ends in "`c = 0`").
* The `4×4` identities `ũu = −Pf(u)I`, `Pf(ũ) = Pf(u)`, `tr(uṽ) = −2⟨u,v⟩` all check.

**Step 1.** `det(xα̃+yα̃') = Pf(xα+yα')²` and `= Pf(α)²det(xI+yR)` give a perfect-square
characteristic polynomial, hence eigenvalues `κ,κ,κ',κ'` with `κ+κ' = ⟨α,α'⟩/Pf(α) = 1/Pf(α)`
and `κκ' = Pf(α')/Pf(α)`. *Checked on 200 random `(α,α')` with `⟨α,α'⟩=1`*: max pairing error
of the eigenvalues `1.9·10^{-14}`, max `|κ+κ' − 1/Pf(α)| = 1.1·10^{-14}`.

**Step 2.** Eigenvalues of `D(R)` on `Λ²A` are the pairwise sums `2κ, 2κ', κ+κ'(×4)`; with
`κ+κ' ≠ 0` at least 5 are nonzero, and `rank ≥ #(nonzero eigenvalues with algebraic
multiplicity)` is legitimate (Fitting). *Checked*: `min rank D(R) = 6` over 200 random draws.

**Step 3.** `Λ²(M+tRM) = Λ²M + tPol(M,RM) + t²Λ²(RM)` versus
`(I+tD(R)+t²Λ²R)Λ²M` gives `Pol(M,RM) = D(R)Λ²M`; Sylvester's `rank(XY) ≥ rank X + rank Y − 6`
then yields `rank Λ²M ≤ 3`. *Checked*: `rank Λ²M = \binom{rank M}{2}` for `rank M = 0..4`
(`0,0,1,3,6`). So `rank M ≤ 3`.

**Step 4 (`rank M ≤ 1`).** The chain `Λ²M = 0 ⇒ α⊗γ'+α'⊗γ = 0 ⇒ α' = tα, γ' = −tγ ⇒
M' = −tM ⇒ −2tMγ̃ = 0 ⇒ M = 0` is correct **and the relative signs matter**, so I tested it:
with `α' = tα`, `γ' = −tγ`, the linear map `(M,M') ↦ ((3,1),(1,3))` has **rank 32 of 32**
(kernel `0`), whereas the sign-flipped control `γ' = +tγ` has kernel dimension `16`. The
audition's signs are the right ones.

**Step 5 (`rank M = 2`).** The unstated sub-fact — that the co-image functional `γ_0` of
`Λ²M` is *decomposable* — is true (`γ_0 = k_1∧k_2` where `⟨k_1,k_2⟩ = ker M`) and I verified
`rank Λ²M = 1` in that case. Both sub-cases end in a genuine contradiction; the sign/scale of
`Pol` is irrelevant because both branches terminate at "`c = 0`" or "`Pf(α) = 0`".

**Step 6** is redundant given Step 3, but harmless.

**Step 7 (`rank M = 3`).** The delicate one, and it is correct: `ker D(R) ≠ 0` forces exactly
one of `κ,κ'` to vanish, hence `0` has algebraic multiplicity 1 in `D(R)`, hence
`C⁶ = ker D(R) ⊕ im D(R)` (Fitting with a `1×1` Jordan block). `Pf(α')=0` and `α'≠0` make
`α'` decomposable; `ker α̃' = U` is correct (`α'∧w = 0 ⟺ w ∈ U`), so `Λ²U = ⟨α'⟩ ⊆ ker D(R)`
and by multiplicity `ker D(R) = ⟨α'⟩`, so `α' ∉ im D(R)`. If `γ,γ'` were independent the image
of `α⊗γ'+α'⊗γ` would be `span{α,α'} ∋ α'` — contradiction. Hence `γ' = sγ`, then
`(R−sI)M = 0` with `dim col M = 3 > 2 ≥ dim` of any eigenspace of `R`. Clean.

**Case (b) (all four Pfaffians zero).** I reproduced the `SL(A)×SL(B)` normal form
computation from scratch (`t6_bideg.py`, part E). With `α = e_{12}, α' = e_{34},
γ = e_{56}, γ' = e_{78}`:
the kernel of `(M,M') ↦ ((3,1),(1,3))` is **8-dimensional**, and its support is exactly
`M` on rows/cols `{3,4}` and `M'` on rows/cols `{1,2}` — precisely as claimed. On that
stratum the coefficients of `e_1e_2e_7e_8` and `e_3e_4e_5e_6` in `Z∧Z'` are **identically 1**
(unique value over 200 random draws), while `T` has `0` there, so `‖Z∧Z'−T‖² ≥ 2`. I measured
`min ‖Z∧Z'−T‖² = 4.04` over 500 random points of the stratum. Case (b) is empty.

**Deduction of the dichotomy.** The two symmetries are correctly justified: `e_i ↔ e_{i+4}` is
a product of four transpositions hence in `SL(V₈)`, fixes `T` and `E` (`e_B∧e_A = e_A∧e_B`),
and maps `M ↦ −Mᵀ`; and `Z∧Z' = Z'∧Z` for even forms. The contrapositive chain covering all
four Pfaffians is correct.

**Independent global stress test** (`t4b.py`): 200 Levenberg–Marquardt solves of `Z∧Z' = T`
from independent random starts (my seed, analytic Jacobian) **all** converged
(`‖Z∧Z'−T‖ < 10^{-9}`), and the largest *relative* mixed block over all 200 solutions was
`9.4·10^{-23}`. No solution with `M ≠ 0` exists numerically either.

*One caveat about a naive constrained search.* I also ran the obvious falsification test
"minimise `‖Z∧Z'−T‖²` subject to `‖M‖² = 1`" and it reaches `3.8·10^{-7}` — but only by
sending `‖Z‖ → 1625`, i.e. the relative mixed block still `→ 0`. The constraint `‖M‖²=1` is
scale-fixing but not escape-proof, so its infimum is `0` **at infinity**; this is not a
counterexample to Claim 8, and it explains why the author's `s10`/`s12` constrained searches
"never finished". A referee should not read those two scripts as evidence of anything.
I then tried the escape-proof, scale-invariant version (`t11_rel.py`: force *both* mixed
blocks to carry half of `‖Z‖²`, `‖Z'‖²`, with `‖Z‖² = ‖Z'‖² = 8`); over 250 LM restarts it
never even found a feasible point, let alone a low-residual one. Inconclusive as evidence,
but certainly no counterexample. The decisive evidence remains the proof, which I checked
step by step above, plus the 200/200 free solves.

### Claim 9 (main theorem in the vacuum chart) — **CONFIRMED**

The contradiction is exactly as advertised: Claim 4 forces `m30m03 − m21m12 = 1` while
Claims 6+7+8 force `m30m03 − m21m12 = m30m03(1 − 16ππ') = 0`. All inputs verified above.
Rank `≤ 2` in the chart is excluded by Claim 3(b) + the remark, and `χ_G ≤ 4` is trivial, so
the conclusion "no rank-`≤3` decomposition with all three vacuum amplitudes nonzero" is right.

Two purely cosmetic complaints: (i) "`χ_G(|M⟩^{⊗2}) = 4` for every decomposition …" is a
category error — `χ_G` is an invariant of the state, not of a decomposition; (ii) the
statement should say "rank `≤ 3`", not "rank 3".

### Claim 10 (numerics: `q|_{I_3} ≡ 0`) — **CONFIRMED**

Rerunning `s08_decide.py` reproduces the reported output on 8 points (`q` coefficients
`10^{-16}…10^{-25}`). Independently (`t5_claim69.py`), on 12 fresh Claim-7 points with my own
exterior algebra: `dim I_3 = 2` in every case (singular values of the `28×4` evaluation matrix
`[·,·,10^{-15},10^{-15}]`), and `max|q| ≤ 4·10^{-15}` over the kernel basis plus 50 random
kernel combinations. The audition's honest disclaimer ("what this does not establish: that
these points exhaust the components of `V`") is now moot given the proof of Claim 8.

### Claim 11 (structure of `V`; stress tests) — **GAP**

The *content* is correct (and now theorem), but the claim as written is a numerics claim with
quoted tolerances, and those do not survive re-running the author's own code.

1. **Not reproducible from the named script.** The audition promises in its preamble that
   "every number quoted below is reproducible by running the named script". `s07_structure.py`
   does **not** print `‖Z_{AB}‖+‖Z'_{AB}‖`, `Pf(Z)Pf(Z')`, or `‖Z' − t(Z_A−Z_B)‖/‖Z'‖`. The
   audition attributes the first five rows to "the inline test reported in the work log",
   which is not in the repository. Those five rows are unreproducible as committed.
2. **The quoted precisions are wrong for the author's own solutions.** Rerunning
   `s09_verify_claims.py` part (E)/(F) I get points of `V` with
   `Pf(Z)Pf(Z') = 0.0624726134` (relative error `4·10^{-4}`, versus the claimed `± 3·10^{-17}`)
   and `σ = 1.66·10^{-8}` (versus the claimed `≤ 7·10^{-13}`).
   The reason is visible in `s07`'s own output: the scaling symmetry `(Z,Z') ↦ (sZ, Z'/s)` is
   not fixed by the ALS, so it returns solutions with `Pf(Z) ≈ 1.1·10^5` and
   `Pf(Z') ≈ 5.8·10^{-7}`; the product `ππ'` is then a catastrophic cancellation. The table's
   error bars are cherry-picked from the well-conditioned members of one seed.
   (My own 200 solves give a *worst* relative mixed block of `9.4·10^{-23}`, an order of
   magnitude larger than the quoted `≤ 6·10^{-24}` — same phenomenon.)
3. Minor: `s07` prints the Hilbert function as `(1,2,3,2)`; the audition quotes `(1,2,3,2,1)`.
   The final `1` is correct (`Z^{∧4} ≠ 0` since `Pf(Z) ≠ 0`) but is not what the script says.

None of this affects Claims 7–9. It is a reproducibility/precision defect in a claim
explicitly labelled NUMERICS, so I grade it GAP rather than FALSE.

### Claim 12 (no rank-3 found by global search) — **CONFIRMED**

I read/re-ran the author's `s04` (committed output: 13 restarts, all `0.25`) and wrote my own
search (`t10_rank3.py`): 84 complex parameters `N_1,N_2,N_3` with the coefficients eliminated by
exact least squares, my own seeds and scale schedule. Best residual over restarts:
`‖Φ − proj‖² = 1.00000000` with `‖Φ‖² = 4`, i.e. relative `0.25` — the same "3 of the 4
amplitudes" plateau. I should stress how thin this evidence is on *both* sides: a single LM
restart with 168 real parameters and a numerical Jacobian costs minutes, so `s04` managed
13 restarts and my own run managed 2 in 700 s. As a falsification attempt this is close to
worthless; the *proof* of Claim 9 is what carries the weight, exactly as the audition says. Consistent with the authors of the source paper and with the audition.
The audition's own caveats about formulation B's spurious `a+b=1` branch and about
formulation C having had only one restart are accurate and appropriately flagged; I confirm
that `s06.out` PART 4's `7.068e-32` is *not* a rank-3 decomposition (it is the trivial
`dim I_3 = 2` fact re-found by an optimiser).

---

## 3. Claims outside the numbered list

### §1 openness — **UNVERIFIABLE (by me)**

My web-search budget for this session was also exhausted (200/200), so I could not
independently re-run the openness check. The ground-truth entry in
`campaign/literature/magic/open_problems_verified.json` independently records `verdict: OPEN`
with its own search trail, and the 2025-revised source manuscript still states the conjecture
as open. I have no evidence against openness, but I cannot certify it.

### §2 kill criteria — **CONFIRMED**

`dim S_8 = 28`, `P(Δ_+) = P^{127}`, expected `dim σ_3 = 3·28+2 = 86 < 127`, secants never
exceed the expected dimension, generic Gaussian rank `≥ ⌈128/29⌉ = 5`. All correct. The
diagnosis that the dossier's Kruskal-averaging route needs identifiability at a highly
non-generic point (and that `P_G` does not map `S_8` to itself) is fair.

### §6 obstruction (O) and the stabiliser computation — **CONFIRMED**

I computed `Lie Stab_{so(16,C)}([Φ])` from scratch (`t8_stab.py`: 120 generators
`a_i^†a_j, a_i^†a_j^†, a_ia_j` acting on the 128-dimensional even sector). Result:
**`dim Stab([Φ]) = 42`** exactly as claimed (and `Stab([Φ]) = Stab(Φ)`, i.e. no element acts
by a nonzero scalar). The module generated by the vacuum under this algebra has dimension
**64**, and `e_1∧e_5` is at distance `1.0` from it. So the audition's claim that no change of
chart inside `Stab(Φ)` can reach the `⟨0|s⟩ = 0` states is correct, and gap (O) is genuinely
irreducible by that route. The stratification bookkeeping `(p,q) ∈ {(0,0),(1,1),(2,0),(2,2)}`
also checks out combinatorially.

### §7 bullet 4: "strictly stronger than Cudby–Strelchuk's `Z_3Z_4` restriction" — **FALSE**

This is the one substantive overclaim. The two theorems quantify over **incomparable** sets of
decompositions.

* Audition: no rank-3 decomposition whose three atoms lie in the vacuum chart `U = {⟨0|s⟩ ≠ 0}`.
* Cudby–Strelchuk (Prop. in `sec:app.rank`): no rank-3 decomposition whose three atoms lie in
  `S_sym = {Gaussian s : O_j s = s}`.

`S_sym ⊄ U`. **Witness:** `|00110000⟩ = e_3∧e_4` is an even computational basis state, hence a
Gaussian state; it satisfies `Z_3Z_4|s⟩ = (−1)(−1)|s⟩ = |s⟩` and `Z_7Z_8|s⟩ = |s⟩`, so
`s ∈ S_sym`; and `⟨0^{⊗8}|s⟩ = 0`, so `s ∉ U`.
(Verified in `t12_witness.py`: for `|00110000⟩` the paper's own criterion gives
`‖Σ_k (c_k⊗c_k)|ψ⟩|ψ⟩‖ = 0.00e+00` exactly, and both `Z_3Z_4` and `Z_7Z_8` eigenvalues are `+1`.)
Moreover the source paper's appendix *explicitly*
treats the cases `a_0^i = 0` (subsections "`a_0^2 = 0, a_0^i ≠ 0`" and
"`a_0^1 = a_0^2 = 0`"), so the published proposition really does cover atoms outside the chart.
Conversely `U ⊄ S_sym`, so neither theorem implies the other.

The honest phrasing is: *"a different, arguably more natural restriction — dense open rather
than closed — but not a strengthening of the published result."* As written the audition's
§7.4 and its "Biggest risk" paragraph both assert strict improvement, which is not true.
(To be fair to the audition: the published appendix's third case is itself only sketched —
"the reasoning follows much as the above, and we exclude the details" — so the published
result is not fully proved either. That is a mitigating remark, not a rescue of the
containment claim.)

### §8 "reusable by-product" — **FALSE as stated**

> "`χ_G(ψ) ≥ 4` for *any* even 8-mode `ψ` with `ψ_∅ ≠ 0`, `ψ_2 = 0` and whose degree-4 part
> `Ψ_4` satisfies `Ψ_4 ≠ Z∧Z'` for all `Z,Z'`"

The derivation (Claims 2–3 applied to a general `Ψ_4`) requires **all three atoms** to have
nonzero vacuum amplitude — exactly the hypothesis (O) the audition otherwise flags. Without it
the criterion is unproved; with it, it should read `χ_G(ψ) ≥ 4` *in the vacuum chart*. Anyone
reusing this "for free" would be reusing a false statement.

### Script hygiene — one hardcoded false line

`s06_core.py:102` unconditionally prints

```
   => rank 4 (no cubic relation) at generic points of V
```

immediately after printing singular values `[5.229e+01, 3.606e+00, 2.350e-16, 1.278e-16]`,
i.e. **rank 2**. The `s06.out` committed in the directory therefore contains a statement that
is the exact opposite of the audition's (correct) Claim 10. It does not propagate into any
claim, but it is the kind of thing that will be quoted back at the author.

---

## 4. Does the whole add up to the headline?

No, and the audition does not pretend otherwise. What is actually established is:

* a genuinely new structural lemma (Claim 3) reducing rank-3 membership in the vacuum chart to
  a 2-dimensional pencil,
* a complete and correct classification of `{(Z,Z') : Z∧Z' = e_A+e_B}` (Claim 8) — the one
  piece I most expected to break, and it did not,
* a correct non-existence theorem on a Zariski-dense open subset of `(S_8)³` (Claim 9).

That is a real theorem and, in my judgement, worth writing up. But it is **not**
`χ_G(|M⟩^{⊗2}) = 4`, and it is **not** a strict improvement over the published
symmetry-restricted proposition. The remaining gap (O) is correctly identified, correctly
argued to be irreducible by chart change, and the estimated 3–5 pages / ~45% success
probability seem to me, if anything, optimistic: the `(1,1)` stratum lives in
`Λ^{od}A ⊗ Λ^{od}B`, where the entire graded bookkeeping of Claim 2 (`a_∅ = 1` normalisation,
`exp∧` chart, the pencil) has to be rebuilt from nothing.

**Recommended edits before this is shown to anyone else:** (1) delete or restate the "strictly
stronger than Cudby–Strelchuk" claim in §7.4 and in "Biggest risk"; (2) add the missing chart
hypothesis to the §8 by-product; (3) replace Claim 4's two-branch proof with the one-line
ideal-membership statement (it is true and removes the only self-flagged soft spot);
(4) fix `s06_core.py:102`; (5) re-derive Claim 11's table with the scaling symmetry fixed
(e.g. normalise `‖Z‖ = ‖Z'‖`) or drop the error bars.
