# Hostile referee report — `magic-3`: Gaussian rank of `|M⟩^{⊗2}`

**Target.** `campaign/attempts/magic-3/audition.md`
**Problem.** Cudby–Strelchuk, arXiv:2307.12654: prove `χ_G(|M⟩^{⊗2}) = 4` (unrestricted).
**Referee.** All verification below uses code I wrote from scratch in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/ref/`
(`ext.py`, `bideg.py`, `solve2.py`, `stress1.py`, `stress4.py`, `checks.py`, `claim4.py`,
`claim6.py`, `stab.py`, `outchart.py`). Nothing from the author's directory was reused;
the author's scripts were separately re-run for reproducibility.
**Date.** 2026-07-31.

> Full disclosure on my own code: my first `wedge_sign` implementation carried a
> `(-1)^{C(deg v,2)}` twist, which silently turned `exp∧(N)` into `exp∧(-N)` and passed the
> Gaussianity test anyway. I caught it by checking `e_{12}∧e_{34} = +e_{1234}` and fixed it
> before any of the numbers below were produced. Every result quoted here is from the
> corrected code, whose wedge is verified associative (`8·10^{-14}`) and graded-commutative.

---

## 0. Executive summary

I attacked this hard and could not break the mathematical core. **Claims 1–10 and 12 are
correct**; the load-bearing new results — the pencil lemma (Claim 3), the moment identity
(Claim 4), and above all the complete classification of `{(Z,Z') : Z∧Z' = e_A+e_B}`
(Claim 8) — survive line-by-line reading and independent recomputation.

What I did break, and what I want on the record:

1. **The headline is not established.** The audition says so itself (verdict PARTIAL), and
   its obstruction (O) is real: I independently confirmed `dim Lie Stab_{so(16)}([Φ]) = 42`
   and — more to the point — that *every* element of that 42-dimensional stabiliser preserves
   the splitting `Λ^{ev}A⊗Λ^{ev}B ⊕ Λ^{od}A⊗Λ^{od}B` (max off-block norm `2.6·10^{-15}` over
   a basis). So Gaussian states in the `(od,od)` block (e.g. `e_1∧e_5`, which I checked is a
   genuine pure even Gaussian state) are unreachable from the vacuum chart. The gap is
   structural, not bookkeeping.
2. **§7 item 4, "strictly stronger … than Cudby–Strelchuk's `Z_3Z_4`-symmetry restriction":
   FALSE.** The two theorems are incomparable. C–S's Prop. (tex line 748) covers *all*
   `Z_3Z_4`-symmetric rank-3 decompositions, explicitly including those with some `a_0^i = 0`
   ("*Cases where some `a_0^i = 0` become more complicated, spawning sub-cases … Nonetheless,
   it is possible to find a contradiction in all cases*", tex ≈ line 800). The audition's
   Claim 9 covers only `a_0^i ≠ 0`. Neither implies the other.
3. **§8 "reusable by-product" criterion: FALSE as stated.** It asserts `χ_G(ψ) ≥ 4` for any
   even 8-mode `ψ` with `ψ_∅ ≠ 0`, `ψ_2 = 0`, `Ψ_4 ∉ {Z∧Z'}`. The entire derivation requires
   the *three Gaussian atoms* to have nonzero vacuum amplitude — a hypothesis on the `s_i`,
   not on `ψ`. Dropping it is exactly obstruction (O). The correct statement is
   "`χ_G(ψ) ≥ 4` among decompositions in the vacuum chart".
4. **A sign error in the `(2,2)` bidegree equation of Claim 8.** In the natural conventions
   (verified numerically, `bideg.py`) the equation is `α⊗γ' + α'⊗γ − Pol(M,M') = 0`, not
   `+ Pol(M,M') = 0` as printed. Harmless — every use is a rank or subspace-intersection
   statement, and the two branches of Step 5 flip into each other — but it should be fixed.
5. **`s06_core.py:102` prints a hardcoded falsehood**: "`=> rank 4 (no cubic relation) at
   generic points of V`", immediately after printing singular values
   `[5.2e+01, 3.6e+00, 2.4e-16, 1.3e-16]`, i.e. rank **2**. Rank 2 is what Claims 5/8/10
   actually need (`dim I_3 = 2`), so the audition text is right and the script line is wrong,
   but a delivered artifact should not contain a false printed conclusion.
6. **Claim 11's error table is optimistic.** Re-running the author's own `s09` part (E) gives
   points of `V` with `Pf(Z)Pf(Z') = 0.0624726134` (rel. error `4·10^{-4}`, not the tabulated
   `±3·10^{-17}`) and `σ = 1.66·10^{-8}` (not `≤ 7·10^{-13}`), because their ALS lands on
   badly scaled solutions (`‖Z‖ ~ 3·10^5`). This is a conditioning artefact of their solver,
   not a mathematical problem — my own Gauss–Newton gets `σ ≤ 1.5·10^{-14}` and
   `Pf(Z)Pf(Z')= 1/16` to `10^{-11}` on 60 solutions — but it contradicts the audition's
   opening promise that "every number quoted below is reproducible by running the named
   script".

Nothing above touches the correctness of Claims 1–9. The verdict PARTIAL is, in my judgement,
honest and if anything slightly under-sold on the mathematics and over-sold on the comparison
with the published theorem.

---

## 1. Faithfulness of the re-derived problem statement — CONFIRMED

Checked against `campaign/literature/magic/2307.12654/revised_manuscript_2.tex`:

* line 692: definition of `χ_G` — quoted correctly;
* line 686: `|M⟩ = (|0⟩+|15⟩)/√2`, "*Clearly, `|M⟩` has Gaussian rank `χ_G(|M⟩) = 2`.
  Trivially, `χ_G(|M⟩^{⊗k}) ≤ 2^k`*" — correct;
* line 729: the conjecture, quoted verbatim and matching `open_problems_verified.json`;
* line 748: the proved symmetry-restricted proposition — correctly identified as the
  published state of the art;
* line 297, `eq:f_0_15`: `f(0,15) = a_0a_{15} − a_3a_{12} + a_5a_{10} − a_6a_9` — the
  audition's translation into `a_∅a_{1234} − a_{12}a_{34} + a_{13}a_{24} − a_{14}a_{23}` is
  correct under the MSB-first↔mode dictionary (`3↦{3,4}`, `12↦{1,2}`, `5↦{2,4}`, `10↦{1,3}`,
  `6↦{2,3}`, `9↦{1,4}`), i.e. `a_{1234} = Pf(N)`.

Two remarks.

* The audition's §3 point 1 argues "one may assume WLOG all `|s_i⟩` are even" via "odd
  Gaussian states have zero even part". No WLOG is needed: the paper *defines* Gaussian
  states to be even (line 207, `G_n := {U|0⟩^{⊗n} : U ∈ 𝒢_n}`, "*Since MGCs preserve the
  parity of inputs, these states are of definite even parity*"). Harmless, but the stated
  justification is a non-sequitur (an odd Gaussian state's "even part" is zero, so the
  argument as written proves nothing about whether odd atoms could help).
* I independently confirmed the setup (`ext.py`): under Jordan–Wigner
  `2·|M⟩⊗|M⟩ = 1 + e_A + e_B + e_{[8]}` with **all four signs `+1`** (`‖2·MM − Φ‖ = 4·10^{-16}`),
  `exp∧(N)` satisfies the paper's `Λ|ψ⟩|ψ⟩ = 0` criterion (`5·10^{-16}` on random complex `N`),
  and `Φ` does not (`‖ΛΦΦ‖ = 16`).

---

## 2. Claim-by-claim

### Claim 1 (chart description) — **CONFIRMED**

"If": `ι_i exp∧(N) = (ι_iN)∧exp∧(N)` because `ι_i` is an antiderivation and `N` is even;
`b_i := a_i − Σ_j N_{ij}a_j^†` then annihilate `exp∧(N)`, are linearly independent (their
`a`-parts are), and `{b_i,b_j} = −N_{ji} − N_{ij} = 0`. Correct.
"Only if": `W_ψ ∩ span{a_i^†} = 0` because every element of `e_c∧Λ^•` has zero `∅`-component;
hence `W_ψ` is a graph, isotropy forces antisymmetry, and pure spinors with the same
annihilator are proportional. Correct.

*Nitpick.* The step "that is precisely the definition of a pure Gaussian (pure-spinor) state"
silently invokes the equivalence "annihilated by a maximal isotropic subspace of
`span{a_i,a_i^†}`" ⟺ "`U|0⟩^{⊗n}` for a matchgate circuit `U`" — standard (Cartan), but it is
*not* the definition used in the source tex, and no citation is given. The numerical
corroboration via the paper's own `Λ`-criterion (which I reproduced independently) closes
this in practice.

### Claim 2 (graded system) — **CONFIRMED**

Pure bookkeeping: `Φ_0 = 1`, `Φ_2 = 0`, `Φ_4 = T`, `Φ_6 = 0`, `Φ_8 = E`, and
`(exp∧N)_{2k} = N^{∧k}/k!`. Correct.

### Claim 3 (pencil lemma) — **CONFIRMED**

* (a) `dim P ≤ 2` from `Σν_iN_i = 0`, `ν_i ≠ 0`. ✓
* (b) The `GL(V_8)`-invariant `rank B_Ω`, `B_Ω(u,v)E := u∧v∧Ω`. Equivariance
  `B_{gΩ}(gu,gv) = det(g)B_Ω(u,v)` ✓. I recomputed both ranks from scratch (`checks.py`):
  **`rank B_T = 12`**, **`rank B_{X∧X} = 28`** for random `X`, and `28` for the standard
  symplectic `ω` (hard Lefschetz `L²:Λ²→Λ^6`). The contradiction `28 = 12` is real.
  The `A∧B ⊆ rad B_T` argument (bidegree `≥ 5` in `A`) is correct.
* (c) If `p_1 ∥ p_2` then the `Y`-component of `Σν_ip_i = 0` gives `ν_3v = 0`. ✓ (also
  covers `p_1 = 0`).
* (d) Cauchy–Binet: `S = U diag(ν) U^T` ⟹ `det S = Σ_{i<j}ν_iν_j d_{ij}²`; the kernel of `U`
  is `(d_{23},d_{31},d_{12})` by Cramer; `Σν_i = 1` fixes the scale; the telescoping
  `det S = d_{12}d_{23}d_{31}/D ≠ 0` is right. ✓
* (e) `disc Q ≠ 0` ⟹ `Q = 2ℓ_1ℓ_2` with independent factors; `ev` is an algebra map because
  2-forms commute; `Z := ev(ℓ_1)`, `Z' := ev(ℓ_2)`, `Z∧Z' = T`. ✓

The remark that non-pairwise-non-proportional `s_i` collapse to `dim P ≤ 1` and are killed by
(b) is correct, including the rank-1 sub-case (`N_1 = 0`, `N^{∧2} = 0 ≠ 2T`).

### Claim 4 (moment identity `m_{30}m_{03} − m_{21}m_{12} = 1`) — **CONFIRMED**

I re-derived it with my own `sympy` (`claim4.py`): solving
`{m00=1, m10=m01=0, m20=m02=0, m11=1}` for `(ν_1,ν_2,ν_3,η_1,η_2,η_3)` in terms of
`(ξ_1,ξ_2,ξ_3)` yields a single branch on which `m_{30}m_{03} − m_{21}m_{12}` simplifies to
exactly `1`.

I also redid case (ii) by hand and it is right: `σc(c−ξ_3) = 0` follows from
`m_{10} = m_{20} = 0`; `c = 0` is excluded by `m_{11} = 1`; hence `σ = 0`, `ν_3 = 1`,
`ξ_3 = 0`; then `A := ν_1(η_1−η_2) = 1/c`, `η_3 = −1/c`, `η_1+η_2 = −1/c`, and
`m_{30} = 0`, `m_{21} = c`, `m_{12} = −1/c`, so `q = 0 − c(−1/c) = 1`. Note `η_1 ≠ η_2` is
*forced* (by `cA = 1`), so no extra sub-case is needed. Case (iii) (all `ξ_i` equal) is
correctly excluded. The case split (i)/(ii)/(iii) is exhaustive.

*Residual scruple, matching the audition's own "softer caveat":* I attempted a uniform,
branch-free proof by Gröbner normal form (ideal saturated by `ν_1ν_2ν_3 d_{12}d_{13}d_{23}`,
`claim4b.py`) and it did not terminate in my budget, so I cannot certify the uniform version.
The two-branch argument is nevertheless complete, so this is a presentation issue, not a gap.

### Claim 5 (moment cubic is a nonzero element of `I_3`) — **CONFIRMED**

`ev(c) = Σν_iN_i^{∧3} = 0` by Claim 2(`k=3`); `c ≠ 0` by Claim 4. The parenthetical
alternative (three distinct evaluation functionals on binary cubics are independent) is also
correct and is a genuinely Claim-4-independent argument.

### Claim 6 (two linear conditions on `I_3`) — **CONFIRMED**

I recomputed `λ_0 = 24π`, `λ_1 = 2σ`, `λ_2 = T∧T/E = 2`, `λ_3 = 2σ'`, `λ_4 = 24π'` by hand
(the `λ_1` computation via the `(0,4)` part `Z_B∧Z_B = 2Pf(Z_B)e_B` and `e_B∧e_A = +E` is
correct — the sign is `(+1)^{16}`), and verified the resulting linear condition numerically on
8 independent solutions of `Z∧Z' = T` produced by my own solver (`claim6.py`):
`max |24π a_0 + 6σ a_1 + 6a_2 + 2σ' a_3| ≤ 3.6·10^{-15}` over a basis of `I_3`, with
`dim I_3 = 2` in every case. The substitution to `a_0a_3 − a_1a_2 = a_0a_3(1 − 16ππ')` is
straightforward. ✓

### Claim 7 (explicit 11-dimensional family) — **CONFIRMED**

Algebra verified by hand and numerically (`stress2.py`, `‖Z∧Z'−T‖ = 0` to machine precision,
`Pf(Z)Pf(Z') = 1/16`). The parametrisation `(ζ_A, ζ_B, t) ↦ (Z,Z')` is injective (project to
recover `ζ_A, ζ_B`, then `t`), so `dim = 5+5+1 = 11` is right.

*Typographical slip:* the displayed chain
`t(2Pf(ζ_A)e_A − 2Pf(ζ_B)e_B) = t(2·(1/(2t))e_A + 2·(1/(2t))e_B)` silently uses
`−Pf(ζ_B) = +1/(2t)`; the equality is correct but as printed the second `+` looks like a sign
error. Fix the display.

### Claim 8 (classification of `{Z∧Z' = e_A+e_B}`) — **CONFIRMED**

This is the paper's real contribution and I put most of my effort here.

**(i) The five bidegree equations, with signs.** I derived them from scratch numerically
(`bideg.py`, random `α,α',γ,γ',M,M'`), using the identifications
`Λ³A ≅ A` via `ι_{e_i^*}e_A` and `Λ²A⊗Λ²B ≅ Hom(Λ²B,Λ²A)`:

| bidegree | audition | what I get |
|---|---|---|
| (4,0) | `⟨α,α'⟩ = 1` | ✓ exactly |
| (0,4) | `⟨γ,γ'⟩ = 1` | ✓ exactly |
| (3,1) | `α̃M' + α̃'M = 0` | ✓ exactly (ratio `+1` in all 16 entries) |
| (1,3) | `Mγ̃' + M'γ̃ = 0` | ✓ (my component is `−(Mγ̃'+M'γ̃)`; irrelevant, RHS `= 0`) |
| (2,2) | `α⊗γ' + α'⊗γ + Pol(M,M') = 0` | **`α⊗γ' + α'⊗γ − Pol(M,M') = 0`** |

The relative `(3,1)`/`(1,3)` signs are the ones that matter (Step 4 needs
`M(−tγ̃) + (−tM)γ̃ = −2tMγ̃ = 0`, not a cancellation), and they are as the audition states.
The `(2,2)` sign is wrong as printed but every downstream use is sign-blind (see below).

**(ii) Steps 1–7.** Each step checks out:

* Step 1: `det(xα̃+yα̃') = Pf(xα+yα')²` and `= Pf(α)²det(xI+yR)` give the perfect-square
  characteristic polynomial, so `R` has eigenvalues `κ,κ,κ',κ'` with `κ+κ' = ⟨α,α'⟩/Pf(α) = 1/Pf(α)`
  and `κκ' = Pf(α')/Pf(α)`. Verified numerically in the author's `s09` part (D) and by the
  supporting identities `ũu = −Pf(u)I`, `Pf(ũ) = Pf(u)`, `tr(uṽ) = −2⟨u,v⟩`, which I
  reproduced (`bideg.py`, residuals `≤ 3·10^{-15}`).
* Step 2: eigenvalues of `D(R)` are the pairwise sums — I verified this numerically for
  random non-symmetric `R` — giving `2κ, 2κ', (κ+κ')×4`; `κ+κ' ≠ 0` forces at least 5 nonzero,
  so `rank D(R) ≥ 5`. ✓
* Step 3: `Λ²(XY) = Λ²X·Λ²Y` and `Λ²(I+tR) = I + tD(R) + t²Λ²(R)` give
  `Pol(M,RM) = D(R)Λ²M` — I verified this identity numerically
  (`‖Pol(M,RM) − D(R)Λ²M‖ = 7·10^{-15}`). Sylvester's inequality with `n = 6` then gives
  `rank Λ²M ≤ 3`, i.e. `rank M ≤ 3`. ✓
* Step 4 (`rank M ≤ 1`): correct, and independent of the `(2,2)` sign because `Λ²M = 0`
  kills the `Pol` term outright.
* Step 5 (`rank M = 2`): correct. Both sub-cases end in "`Pf(α) = 0`/`Pf(γ) = 0`
  contradiction, or `c = 0` contradiction"; flipping the `Pol` sign just swaps which of the
  two you land in, so the conclusion is unchanged.
* Step 6 (`rank M = 4`): `rank Λ²M = 6 > 3`. ✓
* Step 7 (`rank M = 3`): the chain `ker D(R) ≠ 0` ⟹ exactly one of `κ,κ'` is `0` ⟹
  algebraic multiplicity of eigenvalue `0` in `D(R)` is `1` ⟹ `C^6 = ker D(R) ⊕ im D(R)` and
  `ker D(R) = Λ²(ker R) = ⟨α'⟩` ⟹ `α' ∉ im D(R)` ⟹ `γ ∥ γ'` ⟹
  `col M ⊆ ker(R − sI)` of dimension `≤ 2 < 3`. Every link is sound. ✓

**(iii) The dichotomy deduction and case (b).** The symmetries `e_i ↔ e_{i+4}` (four
transpositions ⟹ `det = +1`; fixes `T` and `E`) and `Z ↔ Z'` are correctly used to reduce to
`Pf(α) ≠ 0`. In case (b) the simultaneous `SL(A)×SL(B)` normal form
`α = e_{12}, α' = e_{34}, γ = e_{56}, γ' = e_{78}` is legitimate (`α∧α' = e_A` forces a
determinant-1 basis, independently in `A` and `B`), the disjoint row/column supports force
`M` into rows/cols `{3,4}` and `M'` into rows/cols `{1,2}`, and then
`im Pol(M,M') ⊆ ⟨e_{13},e_{14},e_{23},e_{24}⟩` misses `span{α,α'}`. I re-implemented this
from scratch: over 500 random draws on the allowed support, the coefficient of `e_1e_2e_7e_8`
and of `e_3e_4e_5e_6` in `Z∧Z'` is **exactly `1`** (max deviation `0.00e+00`), while `T` has
`0` there, so `‖Z∧Z'−T‖² ≥ 2` on the whole stratum. ✓

**(iv) Adversarial numerics.** I tried to produce a counterexample with a nonzero `A–B`
block, from scratch (`solve2.py`, `stress1.py`, `stress4.py`):

* 40 complex Gauss–Newton solves from independent random starts: all converge
  (`‖Z∧Z'−T‖ ≤ 9·10^{-16}`), all with `‖Z_{AB}‖ ≤ 1.3·10^{-28}`, `σ, σ' ≤ 1.5·10^{-14}`, and
  `Pf(Z)Pf(Z') = 1/16` to `≥ 10` digits.
* 20 further solves from starts **concentrated entirely in the mixed block**
  (`Z_{AB}, Z'_{AB} ~ 10×N(0,1)`, `Z_A,Z_B ~ 0.05×N(0,1)`): all converge, all with relative
  mixed block `≤ 8·10^{-25}`.
* Jacobian rank at solutions is `45/56` in 5/5 cases, i.e. `dim_C V = 11`, matching Claim 7's
  family exactly (and since `Pf(Z) ≠ 0` makes `L_Z:Λ²→Λ⁴` injective by hard Lefschetz, the
  fibre over `Z` is a single point, so `dim V = 11` is the sharp consistency check).
* A holomorphic "force the mixed block" test (impose `Z_{e_1∧e_5} = 1`, which is legitimate
  because `(Z,Z') ↦ (λZ, λ^{-1}Z')` preserves `Z∧Z'`) drives the residual to `10^{-14}` — but
  only by sending `‖Z‖ → 7·10^6` with `‖Z'‖ → 8·10^{-7}`, i.e. the *relative* mixed block goes
  to zero. That is convergence to the Claim-8 locus, not a counterexample.

I could not find any solution of `Z∧Z' = e_A+e_B` with a nonzero mixed block, and the proof
survives reading. **CONFIRMED.**

### Claim 9 (main theorem, vacuum chart) — **CONFIRMED** (with a wording objection)

The contradiction is `1 = m_{30}m_{03} − m_{21}m_{12} = m_{30}m_{03}(1 − 16ππ') = 0`.
I checked the consistency of the whole pipeline by an independent route: on the Claim-7
family, `P = span{Z,Z'} = span{ζ_A,ζ_B}`, and writing `N_i = a_iζ_A + b_iζ_B` the `k=2`
equation forces `m_{11}^{(ζ)} = 0`, `m_{20}^{(ζ)} = 2t`, `m_{02}^{(ζ)} = −2t` (because
`ζ_A∧ζ_B ≠ 0` has bidegree `(2,2)`), while the `k=3` equation forces
`m_{21}^{(ζ)} = m_{12}^{(ζ)} = 0` (because `ζ_A^{∧3} = ζ_B^{∧3} = 0`). Changing basis to
`(Z,Z')` via `ξ = (a+b)/2`, `η = (a−b)/(2t)` gives `m_{20} = m_{02} = 0`, `m_{11} = 1` —
consistent with Claim 3 — and
`m_{30}m_{03} − m_{21}m_{12} = (m_{30}^{(ζ)2} − m_{03}^{(ζ)2})/(64t³) − (\text{same}) = 0`,
independently reproducing Claim 6's conclusion without using Claim 6. The clash with Claim 4
is genuine.

*Objection to the wording.* The italic "Equivalently: `χ_G(|M⟩^{⊗2}) = 4` for every
decomposition whose three Gaussian states satisfy `⟨0^{⊗8}|s_i⟩ ≠ 0`" is not a sentence:
`χ_G` is a single number, not a per-decomposition quantity. The boxed statement above it is
the correct one and should be the only one.

*Objection to the comparison (repeated from §0).* The claim in §7 item 4 that this is
"strictly stronger … than Cudby–Strelchuk's `Z_3Z_4`-symmetry restriction" is **false**:
C–S's Prop. covers `Z_3Z_4`-symmetric decompositions *with* `a_0^i = 0` as well, which
Claim 9 does not. The honest statement is "incomparable, and arguably more natural".

### Claim 10 (numerics: `q|_{I_3} ≡ 0`) — **CONFIRMED**

`s08_decide.py` reproduces exactly (8/8 points, `q` coefficients `10^{-16}…10^{-25}`).
Independently, on 8 solutions from *my* solver (`claim6.py`) I get `dim I_3 = 2` and
`max|q|_{I_3}| ≤ 3.1·10^{-16}` including the mixed `αβ` coefficient. The audition's stated
limitation ("what this does not establish: that these points exhaust the components of `V`")
is exactly right — and is now moot, since Claim 8 proves it.

### Claim 11 (structure of `V`, stress tests) — **GAP** (numerical hygiene, not mathematics)

The mathematical content is now theorem (Claims 7–8) and I confirmed all of it independently.
But the quoted table is not reproducible from the committed scripts:

* re-running `s09_verify_claims.py` part (E) on this machine gives, on the author's own ALS
  points, `Pf(Z)Pf(Z') = 0.0625000061` and `0.0624726134` (relative error up to `4·10^{-4}`),
  versus the tabulated `0.06250000 ± 3·10^{-17}`; and `σ = 9.7·10^{-10}`, `1.66·10^{-8}`,
  versus the tabulated `≤ 7·10^{-13}`. The cause is visible in the same output: those
  solutions have `Pf(Z) ~ 3·10^5` and `‖Z‖` correspondingly huge, so the alternating
  least-squares has drifted far down the scaling orbit `(Z,Z') → (λZ, λ^{-1}Z')`. There is no
  scale-fixing in the solver.
* `s10.out` and `s12.out` are **empty (0 bytes)**. The audition says so, but then the row
  "`s10_lemma_tests.py` and `s12_degenerate_stratum.py` … kept as independent checks a
  referee may want to run" oversells them: they produced nothing and I could not get them to
  finish either.

Fix: fix the scale (e.g. normalise `‖Z‖ = ‖Z'‖`) or refine with Newton, as my `solve2.py`
does; then the table's tolerances are attainable (`σ ≤ 1.5·10^{-14}`, `ππ' = 1/16` to
`10^{-11}`, relative mixed block `≤ 8·10^{-25}` across 60 solutions).

### Claim 12 (global search finds nothing) — **CONFIRMED as stated, weak as evidence**

`s04.out` reproduces the reported picture (formulation A: `2.500000e-01` from 13 starts across
three scales). I could not re-run `s04_rank3_search.py` to completion under this machine's
load, but the residual `1/4` is exactly the "3 of 4 amplitudes" solution the source paper also
reports, so it is the expected answer. The dead-end #3 analysis is correct: in formulation B
the factor `(1−a−b)` degenerates on `a+b = 1`, where e.g. `X = Y` makes the residual
identically zero — hence the `10^{-134}` "solutions" are spurious. Good catch by the author,
correctly flagged.

The caveat that only **one** restart of formulation C completed is a real weakness; `s11.out`
contains a single line. As evidence for the unrestricted conjecture, Claim 12 is worth very
little; the author says as much.

*My own independent replication and out-of-chart stress test* (`outchart.py`). Because the
entire theorem lives in the vacuum chart, I set up a search over the **full** even spinor
variety, parametrising each atom as `(∏_{i∈S} c_{2i−1}) exp∧(N)` — a particle–hole
Bogoliubov transform for an even subset `S`, which is exactly the chart `{a_S ≠ 0}` — over
chart triples including the `(1,1)` class `S = {1,5}` that the audition identifies as the
hard one. Results actually obtained:

* chart triple `(∅,∅,∅)` (= their formulation A, but my own exterior algebra and my own
  starts): **best `dist² = 2.500000e-01`**, independently reproducing Claim 12's value;
* the out-of-chart triples did **not** complete inside my wall-clock budget (this machine was
  running at load ≈ 78 on 12 cores throughout, and one Levenberg–Marquardt restart with 168
  parameters and a numerical Jacobian costs several minutes here). **I therefore report no
  out-of-chart evidence in either direction.** Obstruction (O) is untouched by my numerics
  as well as by the author's.

---

## 3. The obstruction (O) — the audition's self-assessment is correct

I verified the two structural facts §6 rests on:

* `dim Lie Stab_{so(16,C)}([Φ]) = 42` (rank of the `128×121` system is `79`), matching the
  claimed `sl(A) ⊕ sl(B) ⊕ (12\text{-dim})`;
* **every** basis element of that 42-dimensional stabiliser maps `Λ^{ev}A⊗Λ^{ev}B` into
  itself (max off-block operator norm `2.6·10^{-15}`). Hence the connected stabiliser cannot
  move a Gaussian state out of the `(od,od)` block, and `e_1∧e_5` — which I checked is a bona
  fide pure even Gaussian state (its annihilator `{a_1^†,a_5^†,a_2,a_3,a_4,a_6,a_7,a_8}` is
  maximal isotropic) — is unreachable. The full-block particle–hole involutions `PH_A`, `PH_B`
  also preserve the block (`|A| = |B| = 4` is even), so the extra components do not help
  either.

So the audition's "(O) is a genuine, irreducible gap rather than a bookkeeping issue" is
correct, and its ~45% self-assessed probability of closing §7 is not obviously optimistic.

---

## 4. Does this constitute the claimed progress?

**No, not the headline.** `χ_G(|M⟩^{⊗2}) = 4` is not proved. What is proved is:

1. a genuinely new structural lemma (Claim 3) reducing rank-3 membership in the chart to a
   `2`-plane of 2-forms with `Z∧Z' = e_A+e_B`;
2. a complete, unconditional classification of that solution set (Claim 8) — in my view the
   most valuable output, independently interesting, and I could not find it in the literature
   either;
3. a non-existence theorem on a Zariski-dense open subset of `(S_8)³` (Claim 9).

That is real progress on an open problem and is more than the source paper has, in a
*different* direction from the source paper's Proposition — but it is neither the conjecture
nor a strengthening of the published result, and the audition's §7 item 4 should be corrected
to say so. The audition's own verdict (**PARTIAL**) is accurate.

---

## 5. Reproduction

Author's scripts (all re-run by me):
```
python3 s01_verify_setup.py     # setup conventions              -- reproduces
python3 s09_verify_claims.py    # sympy Claim 4, Claim 7, 4x4 ids -- reproduces (see Claim 11 caveat)
python3 s08_decide.py           # q|_{I_3} == 0 on 8 points of V  -- reproduces
python3 s13_stratum_b.py        # stratum (b) empty               -- reproduces
```
Referee code (independent):
```
scratchpad/ref/ext.py        exterior algebra + Majoranas from scratch (assoc. checked)
scratchpad/ref/bideg.py      the five bidegree equations, with signs
scratchpad/ref/solve2.py     complex Gauss-Newton for Z^Z' = T
scratchpad/ref/stress1.py    forced-nonzero-mixed-block test
scratchpad/ref/stress4.py    mixed-block-biased starts; dim V via Jacobian rank
scratchpad/ref/checks.py     rank B_T = 12, rank B_{X^X} = 28; case (b) forcing
scratchpad/ref/claim4.py     independent sympy proof of the moment identity
scratchpad/ref/claim6.py     dim I_3 = 2, q|_{I_3} = 0, Claim 6's linear condition
scratchpad/ref/stab.py       dim Lie Stab([Phi]) = 42 and its block-preservation
scratchpad/ref/outchart.py   rank-3 search over the FULL spinor variety (out-of-chart)
```
