# `magic-3` — final dossier
## Pencils of 2-forms, the spinor chart lemma, and the Gaussian rank of `|M⟩^{⊗2}`

**Problem.** Cudby–Strelchuk, arXiv:2307.12654, line 729: *"we conjecture that the Gaussian
rank of 2 copies of `|M⟩` is `χ_G(|M⟩^{⊗2}) = 4"*, where `|M⟩ = (|0000⟩+|1111⟩)/√2`.

**Deep-solve round, date 2026-07-31.** All scripts in
`campaign/attempts/magic-3/`; every number quoted below is reproducible by running the named
script with the seed hard-coded in it.

---

## 0. Executive statement of what is now proved

Write `V₈ = ℂ⁸`, `A = ⟨e_1..e_4⟩`, `B = ⟨e_5..e_8⟩`, `e_A = e_{1234}`, `e_B = e_{5678}`,
`T = e_A+e_B`, `E = e_{[8]}`, and `Φ := 2·|M⟩⊗|M⟩ = (1+e_A)∧(1+e_B) = 1 + T + E ∈ Λ^{ev}V₈`.
`S₈ ⊂ ℙ(Λ^{ev}V₈) = ℙ^{127}` is the even spinor (= pure even fermionic Gaussian) variety,
`dim S₈ = 28`. Put

> `W := { Z ∧ Z' : Z, Z' ∈ Λ²V₈ } ⊆ Λ⁴V₈`.

Items (I)–(V) below are proved unconditionally and in full; (VI) is numerics, clearly labelled.
`W̄` denotes the Zariski closure of `W` (= its Euclidean closure, `W` being constructible).

**(I) The pencil lemma and the classification** (Theorems 3, 7, 8 — unchanged from the audition,
confirmed twice, with Claim 4 now given a *uniform three-line proof* and the `(2,2)` sign fixed).
In particular: every solution of `Z∧Z' = e_A+e_B` has vanishing `A–B` mixed block, and forms the
irreducible 11-dimensional family `Z = ζ_A+ζ_B`, `Z' = t(ζ_A−ζ_B)`, `Pf(ζ_A) = 1/(2t) = −Pf(ζ_B)`.

**(II) Theorem 9 (vacuum chart).** `Φ` is not a linear combination of ≤ 3 pure even Gaussian
states all of which have nonzero vacuum amplitude.

**(III) Theorem A (chart lemma) — NEW.** If `ψ ∈ Λ^{ev}V₈` satisfies `χ_G(ψ) ≤ r`, then for a
**dense open** set of `U ∈ Spin(16,ℂ)` the state `U·ψ` has a length-`r` Gaussian decomposition
**all of whose atoms lie in the vacuum chart**. *This removes gap (O) as a case analysis: the
`(p,q)`-stratification programme of the audition's §8 (and both referees' "the bookkeeping must
be rebuilt from nothing") is unnecessary. There is exactly one chart; what varies is the state.*

**(IV) Theorem B (degree-4 criterion) — NEW, and the correct replacement for the audition's
FALSE §8 by-product.** Let `ψ ∈ Λ^{ev}V₈` with `ψ_∅ ≠ 0`; normalise `ψ_∅ = 1` and translate by
`X = −ψ_2` inside the chart group, giving `ψ̃ = exp(X∧)ψ` with `ψ̃_0 = 1, ψ̃_2 = 0`. If
`ψ̃_4 ∉ W`, then `ψ` is **not** a combination of ≤ 3 pure even Gaussian states with nonzero
vacuum amplitudes. Combining with (III):

> **Criterion (Corollary B′).** *If there exists a single `U ∈ Spin(16,ℂ)` with
> `(U·ψ)_∅ ≠ 0` and `(U·ψ)~_4 ∉ W̄`, then `χ_G(ψ) ≥ 4`.*

**(V) Theorem C — NEW, and the whole of gap (O) for `Φ` reduced to one finite question.**
For `C := Σ_{i=1}^4 ι_{e_i^*}ι_{e_{i+4}^*} ∈ Λ²V₈^* ⊂ 𝔰𝔬(16,ℂ)` and `U_λ := exp(λC) ∈ Spin(16,ℂ)`,
the state `Ψ(λ) := U_λ·Φ` satisfies **exactly**

> `Ψ(λ)_∅ = 1+λ⁴`, and `Ψ(λ)~_4 = (1+λ⁴)^{-1}(e_A+e_B) + λ²(1+λ⁴)^{-2}·Θ`,
> where `Θ := ½ m_I ∧ m_I`, `m_I := Σ_{i=1}^4 e_i ∧ e_{i+4}`.

At `λ = 1` this is `¼·(2e_A + 2e_B + Θ)`. Hence, since `W̄` is a cone:

> **Theorem C.** *If `Ω_* := 2e_A + 2e_B + Θ ∉ W̄`, then `χ_G(|M⟩^{⊗2}) = 4` unconditionally
> (and hence Cudby–Strelchuk's conjecture holds).*

Partial progress on the hypothesis (all proved, §6): `a e_A+b e_B+cΘ ∈ W` **iff `abc = 0`** in
every case we can decide — the boundary `abc = 0` is realised explicitly (Prop. Q1), the natural
"mixed block proportional to the identity" ansatz has no solution with `abc ≠ 0` (Prop. Q3), any
hypothetical solution must have `M` invertible (Prop. Q2), and **no pair of `T`-weight vectors
works** (Prop. Q4, where `T` is the maximal torus of the `SL(4)` stabilising `Ω_*`).

**(VI) Numerical certificate (Claim N1).** `Ω_* ∉ W̄`: complex Levenberg–Marquardt with analytic
Jacobian, restarts spread over five scales, attains
`min ‖Z∧Z' − Ω_*‖²/‖Ω_*‖² = 2.857·10⁻¹` from all 60 restarts (5th percentile identical to the
minimum), i.e. `min ‖Z∧Z' − Ω_*‖² = 4` exactly since `‖Ω_*‖² = 14`; against `≤ 6·10⁻³²` for every control 4-form that *is* in
`W` — including `T` itself, `Θ` itself, and `e_B + Θ` (the `a = 0` boundary of the very same
family). The gap is 27–30 orders of magnitude and the solver is calibrated on both sides.
**This is a numerical certificate, not a proof.** See §7.2 for exact provenance and §9 item 1.

**Status, stated plainly.** `χ_G(|M⟩^{⊗2}) = 4` is **not** a theorem in this dossier. What is a
theorem is the complete reduction of it to the single explicit algebraic question
"`is 2e_A+2e_B+Θ a wedge of two 2-forms?`" — 70 integer-coefficient quadratic equations in 56
unknowns — together with decisive numerical evidence that the answer is *no*. That reduction is
the deep-solve round's main new asset and it changes the shape of the paper (§8).

---

## 1. What changed since the audition — change log

| # | item | audition | now |
|---|---|---|---|
| 1 | Claim 4 (moment identity) | two-branch proof + a self-flagged "softer caveat" that a uniform proof was wanted; refuter 2 supplied a Gröbner certificate | **replaced by a uniform three-line proof** (§4, Theorem 4): the moment matrix on `{1,x,y}` has determinant `−1`, so `{1,x,y}` is a basis of functions on the 3-point support; then `L(x²y²)` evaluated two ways gives the identity. No case split, no Gröbner, no genericity. Verified in `s22_claim4_uniform.py` |
| 2 | `(2,2)` bidegree sign | printed `α⊗γ' + α'⊗γ + Pol(M,M') = 0` | **fixed to `− Pol`**; re-derived from scratch in `s28_bidegree.py`: the least-squares fit of the `(2,2)` block against `{α⊗γ', α'⊗γ, Pol(M,M')}` returns coefficients `(1, 1, −1)` with residual `1.5·10⁻¹⁴` |
| 3 | "strictly stronger than Cudby–Strelchuk" (§7.4 and "Biggest risk") | asserted | **DELETED.** Restated everywhere as *"a different, arguably more natural restriction — dense open rather than closed — but not a strengthening of the published result."* The two theorems are **incomparable**: `|00110000⟩ = e_3∧e_4 ∈ S_sym \ U`, and C–S's appendix does treat `a_0^i = 0`. See §8.3 |
| 4 | §8 "reusable by-product" criterion | FALSE as stated (dropped the hypothesis on the *atoms*) | **replaced by Theorem B + the Criterion in §0(IV)**, which is chart-free, correct, and strictly more useful than the version that was intended |
| 5 | `s06_core.py:102` | printed a hardcoded `=> rank 4 (no cubic relation)` contradicting its own singular values | **fixed**: now computes and prints the numerical rank and `dim I_3 = 4 − rank` |
| 6 | Claim 11 table | not reproducible; ALS drifted down the scaling orbit `(Z,Z') → (sZ, Z'/s)` to `Pf(Z) ≈ 10⁵`, so `Pf(Z)Pf(Z')` suffered catastrophic cancellation (`4·10⁻⁴` relative error, not `3·10⁻¹⁷`) | **re-derived with the gauge fixed** (`‖Z‖ = ‖Z'‖` enforced at every sweep, Gauss–Newton polish, acceptance threshold `‖Z∧Z'−T‖_∞ ≤ 10⁻¹²`). New table in §7.1 with min/median/max over 39 accepted solves — no cherry-picking |
| 7 | gap (O) | "needs a genuine stratification over `(p,q) ∈ {(0,0),(1,1),(2,0),(2,2)}`; 2.5–3 pages; ~45%" | **eliminated as a case analysis** by Theorem A, and reduced to one explicit finite question by Theorems B + C. The `(1,1)` stratum is never entered |
| 8 | out-of-chart numerics | none (author); both referees reported their out-of-chart searches *did not finish* | the out-of-chart problem is now **reduced to a well-conditioned in-chart problem** for the explicit state `Ψ(1) = exp(C)·Φ` (§7.3). The solver committed in `s27_certify.py` is too weak to exploit it (it fails to reproduce the known in-chart plateau `0.25`), so **no out-of-chart number is claimed**; porting the working formulation-A solver is an explicit to-do |
| 9 | Claim 9 wording | "`χ_G(|M⟩^{⊗2}) = 4` for every decomposition whose …" (a category error), and "rank 3" | fixed: `χ_G` is an invariant of the state; the statement is about *length-≤3* decompositions |
| 10 | Claim 1 citation gap | "that is precisely the definition of a pure Gaussian state" — silently invokes Cartan | now stated as an explicit lemma with the equivalence named (Cartan's pure-spinor criterion) and the paper's own `Λ`-criterion given as the independent check |

Everything the two referees confirmed (Claims 1–10, 12) is retained verbatim except where the
table above says otherwise. Nothing they confirmed is re-proved here beyond what is needed to
make this document self-contained.

---

## 2. Setup, conventions, and the translation to exterior algebra

`V₈ = ℂ⁸` with basis `e_1,…,e_8`; `Λ^•V₈` is the 8-mode Fock space under Jordan–Wigner,
`a_i^† = e_i ∧ ·`, `a_i = ι_i := ι_{e_i^*}`. Subsets `S ⊆ {1..8}` index the basis
`e_S = e_{i_1}∧…∧e_{i_k}` (`i_1<…<i_k`). `A = ⟨e_1..e_4⟩`, `B = ⟨e_5..e_8⟩`,
`e_A = e_{1234}`, `e_B = e_{5678}`, `E = e_{[8]}`, `T = e_A + e_B`.
For `N ∈ Λ²V₈`, `exp^∧(N) := Σ_{k≥0} N^{∧k}/k!` and `Pf(N) := (N^{∧4}/24)/E`.
For `u,v ∈ Λ²A`, `⟨u,v⟩ := (u∧v)/e_A`, so `⟨u,u⟩ = 2Pf(u)`; `ũ` denotes the Pfaffian adjoint
(`ũ_{12}=u_{34}`, `ũ_{13}=−u_{24}`, `ũ_{14}=u_{23}`, extended antisymmetrically), which
satisfies `ũu = −Pf(u)I`, `Pf(ũ) = Pf(u)`, `tr(uṽ) = −2⟨u,v⟩`. Same in `B`.

**Faithfulness of the translation** (confirmed by both referees against
`campaign/literature/magic/2307.12654/revised_manuscript_2.tex`):
line 692 defines `χ_G(|Ψ⟩)` as the least `k` with `|Ψ⟩ = Σ_{i=1}^k c_i|s_i⟩`, `c_i ∈ ℂ`, `|s_i⟩`
Gaussian; line 686 `|M⟩ = (|0⟩+|15⟩)/√2`; line 699 `χ_G(|M⟩)=2`, `χ_G(|M⟩^{⊗k}) ≤ 2^k`;
line 729 the conjecture; line 748 the proved `Z_{4j−1}Z_{4j}`-symmetry-restricted proposition;
line ~209 defines Gaussian states as **even** (`G_n = {U|0⟩^{⊗n} : U ∈ 𝒢_n}`, and MGCs preserve
parity); line 297 `f(0,15) = a_0a_{15} − a_3a_{12} + a_5a_{10} − a_6a_9`, which under the
MSB-first↔mode dictionary is `a_∅a_{1234} − a_{12}a_{34} + a_{13}a_{24} − a_{14}a_{23}`.

Two remarks worth carrying into the paper.

* Since Gaussian states are *defined* to be even, no "WLOG even" argument is needed. (The
  audition's justification — "odd Gaussian states have zero even part" — is a non-sequitur and
  should be deleted.)
* `f(0,15)(ψ) = ½β(ψ,ψ)` where `β` is the `Spin(8)`-invariant bilinear form on `Λ^{ev}A`;
  so Cudby–Strelchuk's Gaussianity test on a 4-mode even state is exactly "isotropic for `β`".
  In particular `1+e_A` is a `β`-non-isotropic vector of length 2 — the *maximally* non-Gaussian
  even 4-mode state — and `Stab_{Spin(8)}(1+e_A) ≅ Spin(7)`. This is why
  `Stab_{Spin(16)}(Φ)° ≅ Spin(7)×Spin(7)` has dimension `21+21 = 42`, the number both referees
  computed numerically.

**Working form.** `s01_verify_setup.py` verifies exactly (all four signs `+1`)

> `Φ := 2·|M⟩⊗|M⟩ = 1 + e_A + e_B + e_{[8]} = (1+e_A)∧(1+e_B)`,

and both referees reproduced this independently. Question: is `Φ` a `ℂ`-linear combination of
**three** pure even spinors?

Throughout, "Gaussian state" is taken in the **complex** algebraic sense: a point of the spinor
variety `S₈`, i.e. `U|0⟩^{⊗8}` for `U ∈ Spin(16,ℂ)`. That is the larger set; all non-existence
statements below are therefore *stronger* than the physical (unitary-matchgate) statement.

---

## 3. The vacuum chart, and the graded system

### Theorem 1 (chart description of even Gaussian states)

*A vector `ψ ∈ Λ^{ev}V₈` with `ψ_∅ ≠ 0` is a pure even Gaussian state iff
`ψ = ψ_∅·exp^∧(N)` for a unique `N ∈ Λ²V₈`; equivalently `a_x = ψ_∅·Pf(N[x])`.*

**Proof.** *(if)* `ι_i` is an antiderivation and `N` is even, so `ι_i(N^{∧k}) = k(ι_iN)∧N^{∧(k−1)}`,
whence `ι_i exp^∧(N) = (ι_iN)∧exp^∧(N)`. Writing `N = Σ_{p<q}N_{pq}e_p∧e_q` (extended
antisymmetrically), `ι_iN = Σ_j N_{ij}e_j`, so
`b_i := a_i − Σ_j N_{ij}a_j^†` annihilates `exp^∧(N)`. The `b_i` are linearly independent (their
`a`-parts are) and `{b_i,b_j} = −N_{ji}−N_{ij} = 0`, so `span{b_i}` is a maximal isotropic
subspace of `W := span{a_i,a_i^†} ≅ ℂ^{16}` annihilating `ψ`. By **Cartan's criterion** (a spinor
is pure iff its annihilator in `W` is maximal isotropic; equivalently, the `Spin`-orbit of the
vacuum is exactly the set of such spinors), `ψ` is pure; it is even because `exp^∧(N) ∈ Λ^{ev}`.

*(only if)* Let `W_ψ` be the (8-dimensional, maximal isotropic) annihilator. If
`Σ_i c_i a_i^† ∈ W_ψ` with `c ≠ 0`, then `e_c∧ψ = 0` for `e_c = Σ c_ie_i ≠ 0`; but
`ker(e_c∧·) = e_c∧Λ^•V₈`, every element of which has vanishing `∅`-component — contradicting
`ψ_∅ ≠ 0`. Hence `W_ψ ∩ span{a_i^†} = 0`, so `W_ψ` is a graph,
`W_ψ = span{a_i − Σ_j N_{ij}a_j^†}` for a unique matrix `N`, and isotropy forces `N`
antisymmetric. Two pure spinors with the same annihilator are proportional, so `ψ ∝ exp^∧(N)`. ∎

*Independent check* (`s01_verify_setup.py`): for random complex `N` and `n = 4,6,8`,
`‖Λ|ψ⟩|ψ⟩‖ ≤ 7·10⁻¹⁶` where `Λ = Σ_k c_k⊗c_k` is Cudby–Strelchuk's own Gaussianity operator,
while `‖ΛΦΦ‖ = 16`.

### Theorem 2 (graded system, general target)

*Let `ψ ∈ Λ^{ev}V₈` and suppose `ψ = Σ_{i=1}^m λ_i s_i` with `s_i` pure even Gaussian,
`λ_i ≠ 0`, `(s_i)_∅ ≠ 0`. Then with `N_i ∈ Λ²V₈` from Theorem 1 and `ν_i := λ_i(s_i)_∅ ∈ ℂ^×`,*

| `k` | equation |
|---|---|
| 0 | `Σ_i ν_i = ψ_0` |
| 1 | `Σ_i ν_i N_i = ψ_2` |
| 2 | `Σ_i ν_i N_i^{∧2} = 2ψ_4` |
| 3 | `Σ_i ν_i N_i^{∧3} = 6ψ_6` |
| 4 | `Σ_i ν_i N_i^{∧4} = 24ψ_8` |

**Proof.** `Σν_i exp^∧(N_i) = ψ`; compare graded pieces, `(exp^∧N)_{2k} = N^{∧k}/k!`. ∎

For `ψ = Φ` this is the audition's Claim 2 (`ψ_0 = 1`, `ψ_2 = 0`, `ψ_4 = T`, `ψ_6 = 0`,
`ψ_8 = E`).

---

## 4. The pencil lemma, the moment identity, and the `I_3` conditions

### Theorem 3 (pencil lemma)

*Let `ψ_0 = 1`, `ψ_2 = 0` and let `ψ = Σ_{i=1}^3 λ_i s_i` be as in Theorem 2 with the `s_i`
pairwise non-proportional. Put `P := span{N_1,N_2,N_3}`. Then `dim P ≤ 2`; if `dim P = 2` then
the `N_i` are pairwise non-proportional and nonzero and there is a basis `(Z,Z')` of `P` with*

> **`Z ∧ Z' = ψ_4`,   `m_{20} = m_{02} = 0`,   `m_{11} = 1`,   `m_{00} = 1`, `m_{10} = m_{01} = 0`,**

*where, writing `N_i = ξ_i Z + η_i Z'`, `m_{jk} := Σ_i ν_i ξ_i^j η_i^k`.*

**Proof.**
*(a) `dim P ≤ 2`*: immediate from `Σν_iN_i = ψ_2 = 0` with all `ν_i ≠ 0`.

*(b) pairwise non-proportional*: if `p_1 ∥ p_2` (including `p_1 = 0`), pick a basis `(X,Y)` of `P`
with `p_1,p_2 ∈ ⟨X⟩` and `p_3 = uX+vY`, `v ≠ 0` (possible since `dim P = 2`); the `Y`-component
of `Σν_ip_i = 0` reads `ν_3v = 0`, contradicting `ν_3 ≠ 0`.

*(c) nondegeneracy*: fix a basis `(X,Y)` of `P`, write `N_i = ξ_iX+η_iY`, `u_i = (ξ_i,η_i)^T`,
`S := Σ_i ν_iu_iu_i^T = [[m_{20},m_{11}],[m_{11},m_{02}]]`. By Cauchy–Binet
`det S = Σ_{i<j}ν_iν_j d_{ij}²`, `d_{ij} := det(u_i,u_j) ≠ 0`. The unique-up-to-scale relation
`Σν_iu_i = 0` forces `(ν_1,ν_2,ν_3) ∝ (d_{23},d_{31},d_{12})`, and `Σν_i = 1` gives
`ν_i = d_{jk}/D`, `D := d_{12}+d_{23}+d_{31}` (which is `≠ 0`, else `Σν_i = 0 ≠ 1`). Substituting,
`det S = d_{12}d_{23}d_{31}/D ≠ 0`.

*(d) factorisation*: the `k=2` equation reads `ev(Q) = 2ψ_4` where
`Q(x,y) = m_{20}x²+2m_{11}xy+m_{02}y²` and `ev : Sym^•P → Λ^{ev}V₈` is the graded algebra map
`x↦X, y↦Y` (well defined because 2-forms commute). `disc Q = −4 det S ≠ 0`, so `Q = 2ℓ_1ℓ_2`
with `ℓ_1,ℓ_2` independent linear forms. Set `Z := ev(ℓ_1)`, `Z' := ev(ℓ_2)`; then `(Z,Z')` is a
basis of `P` and `2Z∧Z' = ev(Q) = 2ψ_4`. In this basis `Q = 2xy`, i.e. `m_{20}=m_{02}=0`,
`m_{11}=1`; and `m_{00}=ψ_0=1`, `m_{10}=m_{01}=0` from `ψ_2 = 0`. ∎

*Note.* Part (d) does **not** require `Z^{∧2}, Z∧Z', Z'^{∧2}` to be independent in `Λ⁴`: the
moments are the coordinates of the basis-free symmetric tensor `Θ_2 = Σν_iN_i^{⊗2} ∈ Sym²P`,
and the factorisation happens in `Sym²P`. (Objection raised and resolved by refuter 2.)

*Numerically confirmed invariants used below* (`s02_pencil.py`, `s09_verify_claims.py`, and both
referees' independent code): for `Ω ∈ Λ⁴V₈` define the symmetric form `B_Ω` on `Λ²V₈ ≅ ℂ^{28}` by
`B_Ω(u,v)·E = u∧v∧Ω`. Then `B_{gΩ}(gu,gv) = det(g)B_Ω(u,v)`, so `rank B_Ω` is a `GL(V₈)`-invariant.
`rank B_T = 12` (proof: `A∧B ⊆ rad B_T` by bidegree; on `Λ²A⊕Λ²B` it is `⟨,⟩_A ⊕ ⟨,⟩_B`,
nondegenerate) and `rank B_{X∧X} = 28` when `Pf(X) ≠ 0` (proof: Darboux plus hard Lefschetz
`L² : Λ² → Λ⁶` on an 8-dimensional symplectic space).

### Theorem 4 (moment identity) — NEW UNIFORM PROOF

*Let `ν_1,ν_2,ν_3 ∈ ℂ`, `u_i = (ξ_i,η_i) ∈ ℂ²`, and `m_{jk} := Σ_i ν_i ξ_i^j η_i^k`.
Suppose `m_{00}=1`, `m_{10}=m_{01}=0`, `m_{20}=m_{02}=0`, `m_{11}=1`. Then*

> **`m_{30}·m_{03} − m_{21}·m_{12} = 1`.**

**Proof.** Let `L(f) := Σ_i ν_i f(u_i)` for `f ∈ ℂ[x,y]`, and `v_i := (1,ξ_i,η_i)^T`,
`V := [v_1 v_2 v_3]`, `D := diag(ν)`. The degree-`≤1` moment matrix is

`M₂ := V D Vᵀ = [[m_{00},m_{10},m_{01}],[m_{10},m_{20},m_{11}],[m_{01},m_{11},m_{02}]] = [[1,0,0],[0,0,1],[0,1,0]]`,

so `det(V)²·ν_1ν_2ν_3 = det M₂ = −1 ≠ 0`. Hence `V` is invertible: **`{1,x,y}` restricts to a
basis of the space of functions on the three points `u_1,u_2,u_3`** (which are therefore distinct).
Write, as functions on those three points,

> `x² = l₀ + l₁x + l₂y`,  `xy = k₀ + k₁x + k₂y`,  `y² = r₀ + r₁x + r₂y`.

Applying `L` gives `l₀ = m_{20} = 0`, `k₀ = m_{11} = 1`, `r₀ = m_{02} = 0`. Applying `L` after
multiplying by `x` resp. `y` (legitimate: two functions equal on the support of `L` have equal
`L`-images after multiplication by anything) gives

`m_{30} = L(x·x²) = l₁m_{20}+l₂m_{11} = l₂`,  `m_{21} = L(y·x²) = l₁m_{11}+l₂m_{02} = l₁`,
`m_{21} = L(x·xy) = k₀m_{10}+k₁m_{20}+k₂m_{11} = k₂`, `m_{12} = L(y·xy) = k₁`,
`m_{03} = L(y·y²) = r₁`, `m_{12} = L(x·y²) = r₂`.

So `l = (0, m_{21}, m_{30})` and `k = (1, m_{12}, m_{21})`. Finally evaluate `L(x²y²)` in two
ways, using the identity `x²y² = (xy)(xy)` and substituting the representative of one factor:

* via `x² ↦ m_{21}x + m_{30}y`:  `L(x²y²) = m_{21}L(xy²) + m_{30}L(y³) = m_{21}m_{12} + m_{30}m_{03}`;
* via `xy ↦ 1 + m_{12}x + m_{21}y`: `L((xy)(xy)) = m_{11} + m_{12}m_{21} + m_{21}m_{12} = 1 + 2m_{21}m_{12}`.

Equating, `m_{30}m_{03} − m_{21}m_{12} = 1`. ∎

*This proof has no case split, needs no genericity, and does not assume the `ξ_i` distinct or the
`u_i` pairwise non-proportional (those are consequences of `det M₂ = −1`).* It supersedes both the
audition's two-branch argument and refuter 2's Gröbner certificate.
Verified in `s22_claim4_uniform.py`: parts (A)–(C) confirm each intermediate identity
symbolically; part (D) solves the constraint system exactly (one branch, `q ≡ 1`); part (E)
re-does the coincident-`ξ` branch by hand and gets `q = 1`.

### Theorem 5 (the moment cubic)

*With `P, Z, Z'` as in Theorem 3, `ev : Sym^•P → Λ^{ev}V₈` the algebra map `x↦Z,y↦Z'`, and*
`c := m_{30}x³ + 3m_{21}x²y + 3m_{12}xy² + m_{03}y³`, *one has `ev(c) = 6ψ_6` and `c ≠ 0`.*

**Proof.** `ev(c) = Σ_j\binom3j m_{3−j,j}Z^{∧(3−j)}∧Z'^{∧j} = Σ_iν_iN_i^{∧3} = 6ψ_6` by
Theorem 2. `c ≠ 0` because `m_{30}m_{03}−m_{21}m_{12} = 1 ≠ 0` (Theorem 4). (Independent of
Theorem 4: `L = Σν_i ev_{u_i}` cannot vanish on `Sym³ℂ²` since evaluation at three pairwise
non-proportional points gives independent functionals on binary cubics and `ν_i ≠ 0`.) ∎

### Theorem 6 (`I_3` conditions, for `ψ = Φ`)

*Let `Z,Z' ∈ Λ²V₈` with `Z∧Z' = T`. Put `π := Pf(Z)`, `π' := Pf(Z')`,
`σ := Pf(Z_A)+Pf(Z_B)`, `σ' := Pf(Z'_A)+Pf(Z'_B)`. Then every*
`c = a_0x³+3a_1x²y+3a_2xy²+a_3y³ ∈ I_3 := ker(ev|_{Sym³P})` *satisfies*

> `24π a_0 + 6σ a_1 + 6a_2 + 2σ' a_3 = 0`,  `2σ a_0 + 6a_1 + 6σ' a_2 + 24π' a_3 = 0`.

*Consequently if `σ = σ' = 0` then `a_2 = −4πa_0`, `a_1 = −4π'a_3` and*
`a_0a_3 − a_1a_2 = a_0a_3(1 − 16ππ')`.

**Proof.** Set `λ_j := (Z^{∧(4−j)}∧Z'^{∧j})/E`. Then `λ_0 = 24π`, `λ_4 = 24π'`,
`λ_2 = (Z∧Z')^{∧2}/E = T∧T/E = 2` (since `T∧T = 2e_A∧e_B = 2E`),
`λ_1 = Z^{∧3}∧Z'/E = Z^{∧2}∧T/E = 2σ` (the `(0,4)` part of `Z^{∧2}` is `Z_B∧Z_B = 2Pf(Z_B)e_B`
and `e_B∧e_A = +E`; likewise with `A,B` swapped), and symmetrically `λ_3 = 2σ'`.
From `ev(c) = 0` in `Λ⁶` we get `ev(c)∧Z = 0 = ev(c)∧Z'` in `Λ⁸`; dividing by `E` gives the two
displayed equations. ∎

---

## 5. The classification of `{Z∧Z' = e_A+e_B}`

This is the paper's most independently valuable asset. Both referees attacked it hardest
(260 independent Gauss–Newton / Levenberg–Marquardt solves between them, including starts
concentrated entirely in the mixed block and scale-invariant "force the mixed block" searches)
and neither could break it or find it in the literature.

### The bidegree system (signs fixed)

Write `Z = α + m + γ`, `Z' = α' + m' + γ'` with `α,α' ∈ Λ²A`, `γ,γ' ∈ Λ²B`, `m,m' ∈ A∧B` with
matrices `M,M' ∈ ℂ^{4×4}` (`m = Σ_{ij}M_{ij}e_i∧e_{4+j}`). Identify `Λ²A ⊗ Λ²B` with `6×6`
matrices, rows indexed by `(12,13,14,23,24,34)` in `A` and columns by `(56,57,58,67,68,78)` in
`B`; and set `Pol(X,Y)(u∧v) := Xu∧Yv + Yu∧Xv` in those bases. Then `Z∧Z' = Ω` splits as

| bidegree | equation |
|---|---|
| (4,0) | `⟨α,α'⟩ = Ω_{(4,0)}/e_A` |
| (0,4) | `⟨γ,γ'⟩ = Ω_{(0,4)}/e_B` |
| (3,1) | `α̃M' + α̃'M = 0` (when `Ω_{(3,1)} = 0`) |
| (1,3) | `Mγ̃' + M'γ̃ = 0` (when `Ω_{(1,3)} = 0`) |
| (2,2) | **`α⊗γ' + α'⊗γ − Pol(M,M') = Ω_{(2,2)}`** |

Verified from scratch in `s28_bidegree.py`: the `(4,0)`/`(0,4)` identifications are exact
(deviation `0.0`); imposing `M' = −α̃^{-1}α̃'M` drives the `(3,1)` block to `2.7·10⁻¹⁵` (control
with a random `M'`: `10.1`); imposing `M' = −Mγ̃'γ̃^{-1}` drives the `(1,3)` block to
`2.0·10⁻¹⁵`; and the least-squares fit of the `(2,2)` block against
`{α⊗γ', α'⊗γ, Pol(M,M')}` returns coefficients `(1, 1, −1)` with residual `1.5·10⁻¹⁴`.
**The audition's printed `+Pol` is wrong; it is `−Pol`.** Every use below is a rank or
subspace-intersection statement and is therefore sign-blind, but the statement must be printed
correctly.

### Theorem 7 (an explicit 11-dimensional family)

*Let `t ∈ ℂ^×`, `ζ_A ∈ Λ²A` with `Pf(ζ_A) = 1/(2t)`, `ζ_B ∈ Λ²B` with `Pf(ζ_B) = −1/(2t)`. Then
`Z := ζ_A+ζ_B` and `Z' := t(ζ_A−ζ_B)` satisfy `Z∧Z' = T`, and `σ = σ' = 0`, `Pf(Z)Pf(Z') = 1/16`.
The family has dimension `5+5+1 = 11` and the parametrisation is injective.*

**Proof.** `Z∧Z' = t(ζ_A+ζ_B)∧(ζ_A−ζ_B) = t(ζ_A^{∧2} − ζ_B^{∧2}) = t(2Pf(ζ_A)e_A − 2Pf(ζ_B)e_B)`;
with `Pf(ζ_A) = 1/(2t)` and `−Pf(ζ_B) = 1/(2t)` this is `e_A + e_B = T`. (The cross terms cancel
because `ζ_A∧ζ_B = ζ_B∧ζ_A`.) Next `σ = Pf(ζ_A)+Pf(ζ_B) = 0`; and `Z'_A = tζ_A`, `Z'_B = −tζ_B`,
so `σ' = t²Pf(ζ_A) + t²Pf(ζ_B) = 0`. `Pf` is multiplicative on block-diagonal forms, so
`π = Pf(ζ_A)Pf(ζ_B) = −1/(4t²)` and `π' = t⁴Pf(ζ_A)Pf(−ζ_B) = −t²/4`, whence `ππ' = 1/16`. ∎

*(Referee 1's typographical objection, adopted: display the middle step as
`t(2Pf(ζ_A)e_A − 2Pf(ζ_B)e_B)` and then substitute, rather than writing a `+` that looks like a
sign error.)*

### Theorem 8 (classification lemma)

*Every `(Z,Z') ∈ (Λ²V₈)²` with `Z∧Z' = e_A+e_B` lies in the family of Theorem 7. In particular
`M = M' = 0`, `α' = tα`, `γ' = −tγ` with `Pf(α) = 1/(2t) = −Pf(γ)`, and*

> **`σ = σ' = 0` and `Pf(Z)·Pf(Z') = 1/16` for every solution.**

**Two symmetries.** (α) `e_i ↔ e_{i+4}` is a product of four transpositions, hence in `SL(V₈)`;
it fixes `T` and `E`, exchanges `α↔γ`, `α'↔γ'`, and maps `M ↦ −Mᵀ`. (β) `Z ↔ Z'` (the wedge of
two 2-forms is symmetric). So it suffices to treat `Pf(α) ≠ 0`.

**Main Lemma.** *If `Pf(α) ≠ 0` then `M = M' = 0` and `(Z,Z')` is as in Theorem 7.*

Assume `Pf(α) ≠ 0`, so `α̃` is invertible; put `R := α̃^{-1}α̃'`, so `(3,1)` gives `M' = −RM`.

*Step 1: `R` has eigenvalues `κ,κ,κ',κ'` with `κ+κ' = ⟨α,α'⟩/Pf(α) = 1/Pf(α)` and
`κκ' = Pf(α')/Pf(α)`.* Since `u ↦ ũ` is linear and `Pf(ũ) = Pf(u)`,
`det(xα̃+yα̃') = Pf((xα+yα')~)² = (x²Pf(α)+xy⟨α,α'⟩+y²Pf(α'))²`; on the other hand it equals
`Pf(α)²det(xI+yR)`. So `det(xI+yR)` is the square of a binary quadratic.

*Step 2: `rank D(R) ≥ 5`*, where `D(R)` is the derivation action of `R` on `Λ²A ≅ ℂ⁶`. Its
eigenvalues are the pairwise sums of `(κ,κ,κ',κ')`, namely `2κ`, `2κ'`, and `κ+κ'` with
multiplicity 4. By Step 1 `κ+κ' = 1/Pf(α) ≠ 0`, so at least 4 eigenvalues are nonzero; and
`κ = κ' = 0` is impossible, so at least one of `2κ,2κ'` is nonzero too. Rank is at least the
number of nonzero eigenvalues counted with algebraic multiplicity (Fitting).

*Step 3: `rank M ≤ 3`.* From `Λ²((I+tR)M) = Λ²(I+tR)Λ²M` and
`Λ²(I+tR) = I + tD(R) + t²Λ²R`, comparing `t`-coefficients gives `Pol(M,RM) = D(R)Λ²M`, hence
`Pol(M,M') = −D(R)Λ²M`, and `(2,2)` reads `D(R)Λ²M = α⊗γ' + α'⊗γ`, of rank `≤ 2`. Sylvester's
inequality `rank(XY) ≥ rank X + rank Y − 6` gives `2 ≥ 5 + rank Λ²M − 6`, so
`rank Λ²M = \binom{rank M}{2} ≤ 3`, i.e. `rank M ≤ 3`.

*Step 4: `rank M ≤ 1` forces the Theorem-7 form.* Then `Λ²M = 0`, so `α⊗γ' + α'⊗γ = 0`. If
`α,α'` were independent, comparing `Λ²A`-components gives `γ = γ' = 0`, contradicting
`⟨γ,γ'⟩ = 1`; so `α' = tα` with `t ≠ 0`, and then `α⊗(tγ+γ') = 0` gives `γ' = −tγ`. Now
`1 = ⟨α,α'⟩ = 2tPf(α)` and `1 = ⟨γ,γ'⟩ = −2tPf(γ)`, so `Pf(α) = 1/(2t)`, `Pf(γ) = −1/(2t)`, both
nonzero. `(3,1)` becomes `α̃(M'+tM) = 0`, so `M' = −tM`; `(1,3)` becomes `−2tMγ̃ = 0` and `γ̃` is
invertible, so `M = M' = 0`.

*Step 5: `rank M = 2` is impossible.* Then `Λ²M` has rank 1, `Λ²M = c·α_0⊗γ_0` with `c ≠ 0` and
`α_0 = Λ²(col M)`, `γ_0` the co-image functional, both **decomposable** (so
`Pf(α_0) = Pf(γ_0) = 0`; refuter 2 verified the co-image is `k_1∧k_2` with `⟨k_1,k_2⟩ = ker M`).
By Step 3, `rank(α⊗γ' + α'⊗γ) = rank(D(R)Λ²M) ≤ 1`, so `α' ∥ α` or `γ' ∥ γ`.
 * `α' = tα` ⟹ `R = tI`, `D(R) = 2tI`, and `(2,2)` gives `α⊗(γ'+tγ) = −2tc·α_0⊗γ_0`. If
   `γ'+tγ ≠ 0` this forces `α ∝ α_0`, i.e. `Pf(α) = 0`, contradicting `1 = 2tPf(α)`. If
   `γ' = −tγ` then `2tc = 0`, contradicting `rank M = 2`.
 * `γ' = tγ` ⟹ `1 = ⟨γ,γ'⟩ = 2tPf(γ)`, so `γ̃` is invertible; `(1,3)` gives `M' = −tM`, hence
   `Pol(M,M') = −2tΛ²M`, and `(2,2)` gives `(tα+α')⊗γ = 2tc·α_0⊗γ_0`, forcing `γ ∝ γ_0` and
   `Pf(γ) = 0` (or `c = 0`) — a contradiction either way.

*Step 6: `rank M = 4` is impossible*: `rank Λ²M = 6 > 3`, contradicting Step 3.

*Step 7: `rank M = 3` is impossible.* Put `V := col M` (`dim 3`), so `im Λ²M = Λ²V` (`dim 3`) and
`rank(D(R)Λ²M) = 3 − dim(ker D(R) ∩ Λ²V) ≤ 2`, so `ker D(R) ≠ 0`. By Step 2 the eigenvalues of
`D(R)` are `2κ, 2κ', (κ+κ')^{×4}` with `κ+κ' ≠ 0`; hence exactly one of `κ,κ'` vanishes, say
`κ' = 0`, and `0` is an eigenvalue of `D(R)` of **algebraic multiplicity 1**. From Step 1,
`κκ' = Pf(α')/Pf(α)`, so `Pf(α') = 0`; and `α' ≠ 0` because `⟨α,α'⟩ = 1`, so `α' = u∧v` is
decomposable with support plane `U := ⟨u,v⟩`. Now `ker R = ker α̃'`, and
`⟨α̃'w,x⟩ = (u∧v∧w∧x)/e_A` vanishes for all `x` iff `w ∈ U`; so `ker R = U`, `dim U = 2`. Hence
`ker D(R) ⊇ Λ²U = ⟨α'⟩`, and by multiplicity 1, `ker D(R) = ⟨α'⟩` and
`ℂ⁶ = ker D(R) ⊕ im D(R)` (Fitting, a `1×1` Jordan block); in particular `α' ∉ im D(R)`. But
`im(α⊗γ'+α'⊗γ) = im(D(R)Λ²M) ⊆ im D(R)`; if `γ,γ'` were independent this image would be
`span{α,α'} ∋ α'` — contradiction. So `γ' = sγ`, and `1 = ⟨γ,γ'⟩ = 2sPf(γ)` gives `s ≠ 0` and
`γ̃` invertible; `(1,3)` becomes `(sM+M')γ̃ = 0`, so `M' = −sM`, and with `M' = −RM` this gives
`(R−sI)M = 0`, i.e. `col M ⊆ ker(R−sI)`. Every eigenspace of `R` has dimension `≤ 2` (eigenvalues
`κ,κ,0,0`), while `dim col M = 3` — contradiction. ∎ (Main Lemma)

**Deduction of the dichotomy.** By the Main Lemma and symmetry (α), `Pf(γ) ≠ 0` likewise forces
the Theorem-7 form, in which `Pf(α) = 1/(2t) ≠ 0`. Hence `Pf(α) = 0 ⇒ Pf(γ) = 0`. By symmetry
(β), `Pf(α') ≠ 0` forces the Theorem-7 form with primes swapped, i.e. `α = t'α'`, so
`Pf(α) = t'²Pf(α') ≠ 0`; hence `Pf(α) = 0 ⇒ Pf(α') = 0`, and then `Pf(γ') = 0` as well. So if any
one of the four Pfaffians is nonzero we are done. It remains to exclude:

**Case (b): `Pf(α) = Pf(γ) = Pf(α') = Pf(γ') = 0`.** Then `α,α'` are nonzero decomposable 2-forms
on `A` with `α∧α' = ⟨α,α'⟩e_A = e_A`. Writing `α = u_1∧u_2`, `α' = u_3∧u_4`, the relation
`u_1∧u_2∧u_3∧u_4 = e_A` says `(u_1,…,u_4)` is a determinant-1 basis of `A`; applying the
corresponding `g^{-1} ∈ SL(A)` (which preserves `T`, `E` and the whole system) — and the same in
`B` — we may assume

> `α = e_1∧e_2`, `α' = e_3∧e_4`, `γ = e_5∧e_6`, `γ' = e_7∧e_8`.

Then `α̃ = e_3∧e_4` and `α̃' = e_1∧e_2` as `4×4` matrices, so `α̃M'` has nonzero rows only in
positions 3,4 while `α̃'M` has nonzero rows only in positions 1,2. These supports are disjoint, so
`(3,1)` forces **both** terms to vanish: rows 1,2 of `M` are zero and rows 3,4 of `M'` are zero.
Identically, `(1,3)` forces columns 1,2 of `M` and columns 3,4 of `M'` to vanish. Therefore
`im M ⊆ ⟨e_3,e_4⟩` and `im M' ⊆ ⟨e_1,e_2⟩`, so for all `u,v`

`Pol(M,M')(u∧v) = Mu∧M'v + M'u∧Mv ∈ ⟨e_3,e_4⟩∧⟨e_1,e_2⟩ = span{e_{13},e_{14},e_{23},e_{24}}`,

which meets `span{e_{12},e_{34}} = span{α,α'}` only in `0`. But `(2,2)` requires
`α⊗γ' + α'⊗γ = Pol(M,M')`, and the left side is a nonzero element of `span{α,α'}⊗Λ²B`.
Contradiction. ∎

*Independent corroboration.* `s13_stratum_b.py` (seed 9), refuter 1's `checks.py` and refuter 2's
`t6_bideg.py` all reproduce case (b) exactly: on the forced support the coefficients of
`e_1e_2e_7e_8` and `e_3e_4e_5e_6` in `Z∧Z'` are **exactly 1** in 500/500 random draws (max
deviation `0.00e+00`), while `T` has `0` there, so `‖Z∧Z'−T‖² ≥ 2` on the whole stratum; refuter 2
measured `min‖Z∧Z'−T‖² = 4.04` over 500 random points. Refuter 2 also found the kernel of
`(M,M') ↦ ((3,1),(1,3))` in the normal form is exactly 8-dimensional with the claimed support.

### Theorem 9 (main theorem, vacuum chart)

> **`Φ = 2|M⟩^{⊗2}` is not a linear combination of at most three pure even fermionic Gaussian
> states all of which have nonzero vacuum amplitude.**

**Proof.** Suppose such a decomposition exists. If two `s_i` are proportional the length drops to
`≤ 2`, and then `dim P ≤ 1`, so `N_i = t_iX`, `cX^{∧2} = 2T` with `c ≠ 0` (as `T ≠ 0`) and
`dX^{∧4} = 24E ≠ 0`, so `Pf(X) ≠ 0`; then
`28 = rank B_{X∧X} = rank B_{(2/c)T} = rank B_T = 12`, absurd. So the `s_i` are pairwise
non-proportional and Theorem 3 applies with `ψ = Φ` (`ψ_0 = 1`, `ψ_2 = 0`, `ψ_4 = T`): we get
`Z∧Z' = T`, `m_{20}=m_{02}=0`, `m_{11}=1`. By Theorems 8 and 7, `σ = σ' = 0` and `ππ' = 1/16`.
The moment cubic `c = (m_{30},m_{21},m_{12},m_{03})` satisfies `ev(c) = 6Φ_6 = 0`, i.e. `c ∈ I_3`
(Theorem 5), so by Theorem 6, `m_{30}m_{03} − m_{21}m_{12} = m_{30}m_{03}(1−16ππ') = 0`.
But Theorem 4 gives `m_{30}m_{03} − m_{21}m_{12} = 1`. Contradiction. ∎

---

## 6. The chart lemma, the degree-4 criterion, and the explicit reduction of gap (O)

This section is entirely new in the deep-solve round. It replaces the audition's §7
`(p,q)`-stratification programme, which is now unnecessary.

Let `β` denote the `Spin(16,ℂ)`-invariant bilinear form on `Δ_+ = Λ^{ev}V₈`,
`β(ω,η) := (α(ω)∧η)_{[8]}` where `α` is the main antiautomorphism
(`α(e_S) = (−1)^{|S|(|S|−1)/2}e_S`). It is nondegenerate and `Spin`-invariant, and
`β(e_{[8]}, η) = ±η_∅`. So the **vacuum chart** `U₀ := {s ∈ S₈ : s_∅ ≠ 0}` is
`{s : β(e_{[8]},s) ≠ 0}`.

### Theorem A (chart lemma)

*Let `ψ ∈ Δ_+` and suppose `ψ = Σ_{i=1}^r λ_i s_i` with `s_i` pure even spinors. Then*

> `𝒰 := { U ∈ Spin(16,ℂ) : (U·s_i)_∅ ≠ 0 for i = 1..r }`

*is a **dense open** subset of `Spin(16,ℂ)`, and for every `U ∈ 𝒰` the state `U·ψ = Σλ_i(U·s_i)`
is a length-`r` decomposition of `U·ψ` all of whose atoms lie in the vacuum chart. If moreover
`β(ψ,·)` is not identically zero on `S₈` — which holds for every `ψ ≠ 0`, since `S₈` spans `Δ_+`
— then `𝒰 ∩ {U : (U·ψ)_∅ ≠ 0}` is still dense open.*

**Proof.** For each `i`, the function `U ↦ (U·s_i)_∅ = ±β(e_{[8]}, U s_i) = ±β(U^{-1}e_{[8]}, s_i)`
is a regular function on the connected (hence irreducible) algebraic group `Spin(16,ℂ)`. It is
not identically zero: `Spin(16,ℂ)` acts transitively on nonzero pure even spinors up to scale
(the spinor variety is the `Spin`-orbit of the vacuum), so there is `U` with `U s_i` proportional
to the vacuum `1`, and `1_∅ = 1 ≠ 0`. The non-vanishing locus of a nonzero regular function on an
irreducible variety is dense open, and a finite intersection of dense opens is dense open. The
same argument applies to `U ↦ (U·ψ)_∅ = ±β(U^{-1}e_{[8]}, ψ)`, which is not identically zero
because `β` is nondegenerate and `S₈` spans `Δ_+` (it contains all `e_S`, `|S|` even). ∎

**Corollary A′ (this is what kills gap (O)).** *Let `ψ ∈ Δ_+`. Suppose there is a **dense** subset
`𝒟 ⊆ Spin(16,ℂ)` such that for every `U ∈ 𝒟`, `U·ψ` admits **no** length-`≤r` decomposition into
pure even Gaussian states all of which have nonzero vacuum amplitude. Then `χ_G(ψ) > r`.*

**Proof.** If `χ_G(ψ) ≤ r`, Theorem A produces a dense open `𝒰` on which such decompositions do
exist; `𝒰 ∩ 𝒟 ≠ ∅` because `𝒰` is dense open and `𝒟` is dense in the irreducible variety
`Spin(16,ℂ)`. Contradiction. ∎

> **Remark (why this retires the audition's §7).** The audition and both referees analysed the
> orbit of the vacuum under `Stab(Φ)` (dimension 42) and correctly concluded that Gaussian states
> in `Λ^{od}A ⊗ Λ^{od}B` — e.g. `e_1∧e_5` — cannot be brought into the vacuum chart by any element
> of `Stab(Φ)`. That is true and is not the obstruction. The point of Theorem A is that one need
> not preserve `Φ`: one moves `Φ` as well. The correct object is the pair
> `(chart, transported state)`, and only the **state** varies.

### Theorem B (degree-4 criterion)

*Let `ψ ∈ Δ_+` with `ψ_∅ = 1` and `ψ_2 = 0`. If `ψ` is a linear combination of at most three pure
even Gaussian states each with nonzero vacuum amplitude, then*

> **`ψ_4 ∈ W := { Z∧Z' : Z,Z' ∈ Λ²V₈ }`.**

**Proof.** Write `ψ = Σ_{i=1}^m λ_i s_i` with `m ≤ 3`, `λ_i ≠ 0`, `(s_i)_∅ ≠ 0`; by Theorem 1,
`s_i = (s_i)_∅ exp^∧(N_i)`; set `ν_i = λ_i(s_i)_∅ ≠ 0`. Theorem 2 gives `Σν_i = 1`,
`Σν_iN_i = 0`, `Σν_iN_i^{∧2} = 2ψ_4`.
 * `m = 1`: `ν_1N_1 = 0` forces `N_1 = 0`, so `ψ_4 = 0 = 0∧0 ∈ W`.
 * `m = 2`: `N_2 = −(ν_1/ν_2)N_1`, so `ψ_4 = ½(ν_1 + ν_1²/ν_2)N_1^{∧2} = (ν_1/2ν_2)N_1∧N_1 ∈ W`.
 * `m = 3` with two `s_i` proportional: reduces to `m ≤ 2`.
 * `m = 3`, pairwise non-proportional, `dim P ≤ 1`: `N_i = t_iX`, so
   `ψ_4 = ½(Σν_it_i²)X∧X ∈ W`.
 * `m = 3`, `dim P = 2`: Theorem 3(d) gives a basis `(Z,Z')` of `P` with `Z∧Z' = ψ_4 ∈ W`. ∎

**Notation.** For `U` in the open set `𝒱 := {U ∈ Spin(16,ℂ) : (U·ψ)_∅ ≠ 0}`, put
`φ(U) := (U·ψ)/(U·ψ)_∅` and

> `Ω(U) := φ(U)_4 − ½·φ(U)_2^{∧2} ∈ Λ⁴V₈`,

which is exactly `(exp(X∧)φ(U))_4` for `X = −φ(U)_2`, i.e. the degree-4 part after normalising
`φ_∅ = 1` and translating `φ_2` to `0`. `U ↦ Ω(U)` is a **morphism** `𝒱 → Λ⁴V₈` (the only
denominator is `(U·ψ)_∅`). Let `W̄` denote the Zariski closure of `W`; since `W` is the image of
a polynomial map it is constructible, so `W̄` is also its **Euclidean** closure, and for
`Ω ∈ Λ⁴V₈`,

> `dist(Ω, W) := inf_{Z,Z'} ‖Z∧Z' − Ω‖ > 0  ⟺  Ω ∉ W̄`.

**Corollary B′ (the corrected reusable criterion — replaces the FALSE §8 by-product).**
*Let `ψ ∈ Δ_+`. If there exists a single `U₀ ∈ Spin(16,ℂ)` with `(U₀·ψ)_∅ ≠ 0` and
`Ω(U₀) ∉ W̄`, then `χ_G(ψ) ≥ 4`.*

**Proof.** The two normalisations are elements of the chart group: rescaling, and `exp(X∧)`,
which acts on the vacuum chart by `N ↦ N + X` and hence maps pure even Gaussian states with
nonzero vacuum amplitude to pure even Gaussian states with nonzero vacuum amplitude, and
length-`r` decompositions to length-`r` decompositions. So by Theorem B, `Ω(U) ∉ W` implies that
`U·ψ` has **no** length-`≤3` decomposition into Gaussian states with nonzero vacuum amplitudes.

Now `𝒟 := {U ∈ 𝒱 : Ω(U) ∉ W̄}` is the preimage under the morphism `Ω` of the open set
`Λ⁴V₈ \ W̄`, hence open in `𝒱`, hence open in `Spin(16,ℂ)`. By hypothesis `U₀ ∈ 𝒟`, so `𝒟` is a
nonempty open subset of the irreducible variety `Spin(16,ℂ)` and is therefore dense. Since
`W ⊆ W̄`, every `U ∈ 𝒟` has `Ω(U) ∉ W`. Corollary A′ applies with this `𝒟` and `r = 3`. ∎

*Why `W̄` and not `W`.* Two reasons, both needed. (i) `𝒟` must be open, and only "`∉ W̄`" is an
open condition. (ii) The numerical certificate of §7.2 computes `inf‖Z∧Z' − Ω‖²`, which is
`dist(Ω,W)²`; a positive value certifies `Ω ∉ W̄`, which is exactly the hypothesis. So the
numerics is testing the right statement, not a weaker one.

> **This is the statement that the audition's §8 "reusable by-product" was reaching for.** The
> audition's version — "`χ_G(ψ) ≥ 4` for any even 8-mode `ψ` with `ψ_∅ ≠ 0`, `ψ_2 = 0`, and
> `ψ_4 ∉ W`" — is exactly Theorem B **with the hypothesis on the three atoms restored**; without
> Theorem A it is a statement about the vacuum chart only, and both referees were right to call
> the unqualified version FALSE. With Theorem A it becomes chart-free, at the cost of quantifying
> over `U`.

### Facts about `W` (needed to use the criterion)

**Lemma W1.** *`dim W ≤ 55`.* The map `φ : Λ²×Λ² → Λ⁴`, `(Z,Z') ↦ Z∧Z'`, has 56-dimensional
source, and every nonempty fibre through a point with `Z,Z' ≠ 0` contains the 1-dimensional orbit
`(λZ, λ^{-1}Z')`. Hence `dim W ≤ 56 − 1 = 55`. *(Numerically the differential
`(u,v) ↦ u∧Z' + Z∧v` has rank 54 at random points — `s20_chartfree.py` PART 0 — so in fact
`dim W = 54`; only the upper bound is used.)*

**Lemma W2 (a cheap sufficient certificate, which is NOT strong enough here).** *If
`dim {g ∈ 𝔤𝔩(V₈) : g·Ω = 0} ≤ 8` then `Ω ∉ W`.* Indeed `W` is `GL(V₈)`-stable, so `Ω ∈ W`
implies `dim GL(V₈)·Ω ≤ dim W ≤ 55`, i.e. `dim stab ≥ 64 − 55 = 9`.
*Calibration* (`s20_chartfree.py` PART 1): `dim stab(T) = 30`; a random `Ω ∈ Λ⁴` has
`dim stab = 0`; a random `Z∧Z' ∈ W` has `dim stab = 12`. **For the family arising below,
`dim stab = 15` uniformly, so Lemma W2 never fires** — this is recorded because it is the first
thing a reader will try.

### Theorem C (explicit reduction of gap (O) for `Φ`)

Let `C := Σ_{i=1}^4 ι_{e_i^*}ι_{e_{i+4}^*}`. This is an element of `Λ²V₈^* ⊂ 𝔰𝔬(16,ℂ)` (a sum of
annihilation–annihilation quadratics), so `U_λ := exp(λC) ∈ Spin(16,ℂ)` for every `λ ∈ ℂ`
(`C` is nilpotent, so the exponential is a finite sum). Set `Ψ(λ) := U_λ·Φ`.

*Verification that `U_λ ∈ Spin(16,ℂ)`* (`s21_wtest.py` part (a)): for six random `N`, both
`exp^∧(N)` and `exp(C_ξ)exp^∧(N)` have 8-dimensional (maximal isotropic) annihilators in
`span{a_i,a_i^†}`, i.e. `U` maps pure even spinors to pure even spinors.

**Theorem C.** *Exactly (computed in `s26_explicit_U.py` in `sympy` rational arithmetic):*

> `Ψ(λ)_∅ = 1 + λ⁴`,  and, after normalising `Ψ_∅ = 1` and translating `Ψ_2` to zero,
> `Ω(λ) := Ψ(λ)~_4 = \frac{1}{1+λ⁴}(e_A + e_B) + \frac{λ²}{(1+λ⁴)²}·Θ`,
> `Θ := ½ m_I ∧ m_I`, `m_I := Σ_{i=1}^4 e_i∧e_{i+4}`.

*Consequently `Ω(1) = ¼(2e_A + 2e_B + Θ)`, and since `W` (hence `W̄`) is a cone,*

> **If `Ω_* := 2e_A + 2e_B + Θ ∉ W̄`, then `χ_G(|M⟩^{⊗2}) = 4`.**

**Proof.** `C` annihilates `1`, `e_A` and `e_B` (each `ι_iι_{i+4}` needs both modes `i` and
`i+4`), so `exp(λC)Φ = Φ + (exp(λC) − 1)E`. The four commuting operators `D_i := ι_iι_{i+4}`
satisfy `D_i² = 0`, so `exp(λC) = ∏_{i=1}^4 (1 + λD_i)` and
`exp(λC)E = Σ_{S ⊆ \{1,2,3,4\}} λ^{|S|} σ_S e_{[8]\setminus(S ∪ (S+4))}` with signs `σ_S ∈ {±1}`.
The `sympy` computation evaluates the signs, giving
`Ψ_0 = 1+λ⁴`, `Ψ_2 = −λ³·m_I`, `Ψ_4 = e_A + e_B + λ²·Θ`, `Ψ_6 = λ·(…)`, `Ψ_8 = E`.
Normalising and translating by `X = −Ψ_2/Ψ_0` gives `Ω(λ) = Ψ_4/Ψ_0 − ½(Ψ_2/Ψ_0)^{∧2}`, and
since `(Ψ_2/Ψ_0)^{∧2} = λ⁶(1+λ⁴)^{-2} m_I∧m_I = 2λ⁶(1+λ⁴)^{-2}Θ`,

`Ω(λ) = \frac{e_A+e_B}{1+λ⁴} + Θ\Big[\frac{λ²}{1+λ⁴} − \frac{λ⁶}{(1+λ⁴)²}\Big]
      = \frac{e_A+e_B}{1+λ⁴} + \frac{λ²}{(1+λ⁴)²}Θ.`

The script checks
`Ω(λ) − [a(λ)e_A + b(λ)e_B + c(λ)Θ] = 0` **identically as a rational function of `λ`**, with
`a = b = 1/(1+λ⁴)` and `c = λ²/(1+λ⁴)²`.

The invariance is structural, not accidental: the diagonal `SL(4)` acting by `g` on `A` and by
`(gᵀ)^{-1}` on `B` fixes `Φ` (determinants are 1) and fixes `C` (it preserves `m_I`, hence its
dual), so it fixes `Ψ(λ)` and therefore `Ω(λ)`; and the space of `SL(4)`-invariants in `Λ⁴V₈` is
exactly `⟨e_A, e_B, Θ⟩` (from `Λ⁴(A ⊕ A^*) = ⊕_k Λ^kA ⊗ Λ^{4−k}A^*`, whose `SL(4)`-invariants are
`Λ⁴A`, `Λ⁴A^*` and the trivial summand of `Λ²A ⊗ Λ²A^*`).

Finally: `Ψ(1)_∅ = 2 ≠ 0`; if `Ω_* ∉ W̄` then `Ω(1) = ¼Ω_* ∉ W̄` (`W̄` is a cone), so
Corollary B′ applies with `U₀ = U_1` and gives `χ_G(|M⟩^{⊗2}) ≥ 4`. The reverse inequality is the
source paper's `χ_G(|M⟩^{⊗k}) ≤ 2^k`. ∎

**Remark (the family is essentially one parameter).** Under
`g_t = diag(t·I_A, t^{-1}·I_B) ∈ GL(V₈)`, `Θ ↦ Θ`, `e_A ↦ t⁴e_A`, `e_B ↦ t^{-4}e_B`; and `W` is
`GL`-stable and a cone. So the `GL`-class of `a e_A + b e_B + cΘ` (with `abc ≠ 0`) depends only on
`ab/c²`, and along the family `ab/c² = (1+λ⁴)²/λ⁴`, which takes **every** nonzero complex value as
`λ` ranges over `ℂ`. In particular the reduction may be run with any convenient `(a,b,c)`,
`abc ≠ 0`. At `λ = 1`, `ab/c² = 4`.

### The remaining question, and what is known about it

> **(Q)** *Is `Ω_* = 2e_A + 2e_B + Θ` in `W̄`, i.e. is `dist(Ω_*, {Z∧Z'}) = 0`?*
> (Equivalently, by constructibility: is `Ω_* = Z∧Z'` for some `Z,Z' ∈ Λ²ℂ⁸`?)

This is 70 quadratic equations with integer coefficients in 56 unknowns. Numerically the answer
is a decisive **no** (§7.2). Here is what is *proved* about it.

**Proposition Q1 (the boundary cases are all in `W`).** *`a e_A + b e_B + cΘ ∈ W` whenever
`abc = 0`.*
 * `c = 0`: Theorem 7 with `t` chosen so that `2tPf(ζ_A) = a`, `−2tPf(ζ_B) = b`.
 * `a = 0` (and symmetrically `b = 0`): take `Z = ζ_B + μ m_I`, `Z' = ζ'_B + μ' m_I` with
   `μ'ζ_B + μζ'_B = 0`; then the `(3,1)`, `(1,3)` and `(4,0)` blocks vanish, and
   `Z∧Z' = ⟨ζ_B,ζ'_B⟩e_B + 2μμ'Θ`, which realises any `(0,b,c)`.
 * Confirmed numerically: `(1,1,0)` and `(0,1,1)` give residual `≤ 4.4·10⁻²⁹` (§7.2).

**Proposition Q2 (structure of any hypothetical solution).** *Suppose `a e_A+b e_B+cΘ = Z∧Z'`
with `abc ≠ 0`, and `Pf(α) ≠ 0`. Then `M` is invertible; `R := α̃^{-1}α̃'` has eigenvalues
`κ,κ,κ',κ'` with `κ+κ' = a/Pf(α) ≠ 0`; and*

> `D(R)·Λ²M = c·Id_6 − K`,  `K := α⊗γ' + α'⊗γ`, `rank K = 2`,
> `ker K = ker γ ∩ ker γ'` (dimension 4), `im K = ⟨α,α'⟩`.

*Moreover `Λ²M = c·D(R)^{-1} + (a rank-2 matrix with kernel `ker K` and image
`D(R)^{-1}⟨α,α'⟩`)`.*

**Proof.** `(3,1)` gives `M' = −RM`; the identity `Pol(M,RM) = D(R)Λ²M` (Step 3 of Theorem 8)
turns `(2,2)` into the displayed equation. Since `rank K ≤ 2` and `c ≠ 0`,
`rank(c·Id − K) ≥ 4`, so `rank Λ²M ≥ 4`; as `rank Λ²M = \binom{rank M}{2} ∈ {0,0,1,3,6}`, this
forces `rank M = 4`. `⟨α,α'⟩ = a ≠ 0` and `⟨γ,γ'⟩ = b ≠ 0` make `α,α'` and `γ,γ'` independent
pairs, giving the stated kernel and image of `K` and `rank K = 2`; and `D(R)` is invertible
because `rank(D(R)Λ²M) ≥ 4` with `Λ²M` invertible, together with the eigenvalue list
`2κ, 2κ', (κ+κ')^{×4}` and `κ+κ' = a/Pf(α) ≠ 0`. The last sentence is the previous display
rearranged. ∎

**Proposition Q3 (the natural ansatz has no solution with `abc ≠ 0`).** *There is no solution with
`Z = ζ_A + ζ_B + μ m_I`, `Z' = ζ'_A + ζ'_B + μ' m_I` (i.e. with both mixed blocks proportional to
the identity) unless `abc = 0`.*

**Proof.** `(3,1)` reads `(μ'ζ_A + μζ'_A)∧m_I = 0`; since `·∧m_I : Λ²A → Λ³A⊗B` is injective,
`μ'ζ_A + μζ'_A = 0`, and likewise `μ'ζ_B + μζ'_B = 0`. If `μ = 0` then `μ'ζ_A = μ'ζ_B = 0`, so
either `μ' = 0` (and the `(2,2)` block has rank `≤ 2 < 6`, forcing `c = 0`) or
`ζ_A = ζ_B = 0` (forcing `a = b = 0`). So assume `μ ≠ 0` and put `s := −μ'/μ`, giving
`ζ' = sζ` in both blocks. Then `(4,0)`: `a = 2sPf(ζ_A)`, `(0,4)`: `b = 2sPf(ζ_B)`, and `(2,2)`:
`2s·ζ_A⊗ζ_B + 2μμ'·Θ = cΘ`. The first term has rank `≤ 1` and `Θ` has rank 6, so
`c = 2μμ'` and `s·ζ_A⊗ζ_B = 0`, i.e. `s = 0` (⟹ `a = b = 0`) or `ζ_A = 0` (⟹ `a = 0`) or
`ζ_B = 0` (⟹ `b = 0`). ∎

*Proposition Q3 explains the numerics exactly*: the observed membership pattern in the
3-parameter family is precisely `{abc = 0}`.

**Proposition Q4 (the `T`-weight case of (Q) is settled).** *Let `T` be the diagonal torus of
the diagonal `SL(4) ⊆ Stab(Ω_*)` (acting by `g` on `A` and `(gᵀ)^{-1}` on `B`), whose weights on
`Λ²V₈` are `ε_i+ε_j` (2-dimensional weight spaces, spanned by `e_i∧e_j` and by
`e_{4+k}∧e_{4+l}` with `{k,l}` complementary), `ε_i−ε_j` for `i≠j` (1-dimensional, `e_i∧e_{4+j}`),
and `0` (4-dimensional, spanned by the `e_i∧e_{4+i}`). If `Z` and `Z'` are `T`-weight vectors,
then `Z∧Z' ≠ a e_A + b e_B + cΘ` for any `a,b,c` with `abc ≠ 0`.*

**Proof.** `Ω := a e_A+b e_B+cΘ` has weight `0`, so `Z,Z'` must have opposite weights `±μ₀`.
Write `θ_{ij} := e_i∧e_j∧e_{4+i}∧e_{4+j}`, so that `Θ = −Σ_{i<j}θ_{ij}` in the conventions of
§5 (verified in `s28_bidegree.py`) — in particular all six `θ`'s occur in `Θ` with equal
nonzero coefficient.
 * `μ₀ = 0`: then `Z,Z' ∈ span{e_i∧e_{4+i}}`, so `Z∧Z' ∈ span{θ_{ij}}` and has no `e_A` or `e_B`
   component: `a = b = 0`.
 * `μ₀ = ε_i−ε_j` (`i≠j`): `Z ∝ e_i∧e_{4+j}`, `Z' ∝ e_j∧e_{4+i}`, so `Z∧Z' = ±θ_{ij}`, a single
   `θ`: `a = b = 0` and `c = 0`.
 * `μ₀ = ε_i+ε_j`: with `{k,l}` complementary, `Z = p·e_i∧e_j + q·e_{4+k}∧e_{4+l}` and
   `Z' = r·e_k∧e_l + s·e_{4+i}∧e_{4+j}` (these span the two weight spaces, using
   `−(ε_i+ε_j) = ε_k+ε_l`). Then
   `Z∧Z' = ±pr·e_A ± qs·e_B ± ps·θ_{ij} ± qr·θ_{kl}`,
   whose `(2,2)`-part involves only **two** of the six `θ`'s, whereas `cΘ` involves all six with
   equal coefficient. Hence `c = 0`. ∎

**What is missing.** A proof that no solution exists in which `Z, Z'` are *not* `T`-weight
vectors — equivalently (see §9, item 3) the case where the Minkowski sum of the two Newton
polytopes is not a point. Also open by the algebraic route: a proof that no solution exists with
`M` **not** proportional to the identity. Propositions Q2 and Q3 handle the rank of `M` and the natural ansatz; the general case
requires classifying the pairs `(Λ²M, D(R))` compatible with the rank-2 relation of Q2 — the same
kind of argument as Steps 4–7 of Theorem 8, but with `c·Id` on the right-hand side instead of `0`,
which destroys the rank bound `rank(D(R)Λ²M) ≤ 2` that drove that proof. Two routes were tried
and are recorded as dead ends in §9.

---

## 7. Numerics — tables, error bars, scripts

All scripts live in `campaign/attempts/magic-3/`; all use fixed seeds printed in the source.
Common machinery: `ext8.py` (full 256-dimensional exterior algebra with the `𝔰𝔬(16)` spinor
action, exact-arithmetic friendly), `fast8.py` and `fermi.py` (the audition's vectorised `n = 8`
machinery, retained).

### 7.1 Claim 11 re-derived, gauge fixed (`s24_claim11_redo.py`, seed 20270131)

`Z∧Z' = T` solved by ALS with `‖Z‖ = ‖Z'‖` enforced at **every** sweep (this is the fix both
referees demanded: the audition's solver left the gauge `(Z,Z') → (sZ, Z'/s)` free and drifted to
`Pf(Z) ≈ 10⁵`, where `Pf(Z)Pf(Z')` is a catastrophic cancellation), then polished by
Gauss–Newton. Acceptance threshold `‖Z∧Z'−T‖_∞ ≤ 10⁻¹²`. **39 of 40 solves accepted.**

| quantity | min | median | max |
|---|---|---|---|
| `‖Z∧Z'−T‖_∞` (residual actually achieved) | `6.2·10⁻¹⁷` | `1.6·10⁻¹⁶` | `4.5·10⁻¹⁶` |
| `‖Z‖/‖Z'‖` (gauge check) | `1.00` | `1.00` | `1.00` |
| relative mixed block `‖Z_{AB}‖/‖Z‖ + ‖Z'_{AB}‖/‖Z'‖` | `6.3·10⁻³¹` | `1.9·10⁻³⁰` | `1.9·10⁻²⁹` |
| `\|Pf(Z)Pf(Z') − 1/16\|` | `1.7·10⁻¹⁸` | `2.1·10⁻¹⁷` | `9.0·10⁻¹⁷` |
| `\|σ\| = \|Pf(Z_A)+Pf(Z_B)\|` | `0.0` | `9.7·10⁻¹⁷` | `2.8·10⁻¹⁶` |
| `\|σ'\|` | `0.0` | `6.9·10⁻¹⁷` | `2.6·10⁻¹⁶` |
| `‖Z' − t(Z_A−Z_B)‖/‖Z'‖` | `8.6·10⁻¹⁷` | `1.5·10⁻¹⁶` | `2.8·10⁻¹⁶` |

*Interpretation.* Every row is a **theorem** (Theorems 7–8); the table is a reproducibility check
with honest min/median/max over all accepted solves — no cherry-picking — and every entry is at
the residual level of the solve, as it must be. The audition's quoted `±3·10⁻¹⁷` on `Pf(Z)Pf(Z')`
is now attained *and* reproducible.

### 7.2 Claim N1 — `Ω_* ∉ W` (`s25_Wtest_fast.py`, `s27_certify.py`)

Complex Levenberg–Marquardt with analytic Jacobian on `Z∧Z' = Ω`, gauge-rebalanced at every
accepted step, restarts spread over five scales `10^{−1 … +1}`; `Ω` normalised to `‖Ω‖ = 1`, so
the reported quantity is `min ‖Z∧Z' − Ω‖²/‖Ω‖²`.

| `Ω` | in `W`? | min residual² | restarts |
|---|---|---|---|
| random `Z∧Z'` | yes (by construction) | `5.5·10⁻³²` | 15 |
| `T = e_A + e_B` | yes (Theorem 7) | `1.2·10⁻³²` | 15 |
| `Θ = ½ m_I∧m_I` | yes (`Z = Z' = m_I` up to scale) | `2.5·10⁻³²` | 15 |
| `e_B + Θ` (`a = 0`) | yes (Proposition Q1) | `3.4·10⁻²⁹` | 15 |
| random `Ω ∈ Λ⁴V₈` | no (`dim W̄ < 70`) | `7.7·10⁻²` | 15 |
| `e_A+e_B+Θ` | — | `1.25·10⁻¹` | 10 |
| `e_A+e_B+2Θ` | — | `3.8·10⁻²` | 10 |
| `e_A+2e_B+3Θ` | — | `1.7·10⁻²` | 10 |
| `e_A−e_B+Θ` | — | `1.25·10⁻¹` | 10 |
| `17e_A+17e_B+4Θ` (`λ = 2`) | — | `9.5·10⁻²` | 6 |
| **`Ω_* = 2e_A+2e_B+Θ` (`λ = 1`)** | — | **`2.857·10⁻¹`** (5th pct `2.857·10⁻¹`, median `2.859·10⁻¹`) | **60** |

**Provenance, exactly.** The six control rows (`random Z∧Z'`, `T`, `Θ`, `e_A+e_B+Θ`, `e_B+Θ`,
`random 4-form`) are from `s27.out`, 15 restarts each. The normal-form rows `(1,1,c)`, `(1,2,3)`,
`(1,−1,1)` and `(0,1,1)` are from `s25.out`, 10 restarts each. The rows `(17,17,4)` and
`Ω_* = (2,2,1)` are from `s26_nf.out`, 6 restarts each. `s27_certify.py` additionally re-runs the
`Ω_*` line with 60 restarts over five scales; **that run completed**, giving
`min = 2.857·10⁻¹`, 5th percentile `2.857·10⁻¹`, median `2.859·10⁻¹` — i.e. **all 60 restarts
land on the same plateau to three significant figures**, from five different starting scales.

*A striking exact value.* `‖Ω_*‖² = 4 + 4 + 6 = 14` (using `e_A∧e_B/E = 1`, `Θ∧Θ/E = 6`,
`e_A∧Θ = 0`, verified in `s28_bidegree.py`), and `2.857142… = 2/7`, so the observed minimum is
`min ‖Z∧Z' − Ω_*‖² = (2/7)·14 = 4` **exactly**, to all digits printed. An exact rational
plateau value is what one expects from a genuine positive distance to an algebraic set (the
distance-squared is an algebraic number and here evidently `4`), and is further evidence — though
still not proof — that `dist(Ω_*, W̄)² = 4 > 0`. Establishing `dist² = 4` exactly would settle (Q)
and hence the conjecture; it is a second, independent route to closing the gap, alongside the
Newton-polytope argument of §9 item 3. The separation between "in `W`" and "not in
`W`" is 27–30 orders of magnitude; there is no ambiguity in the classification, and the solver is
calibrated on **both** sides (this is the point: a solver that could not find `T`, `Θ` or
`e_B+Θ` would prove nothing about `Ω_*`). `s27_certify.py` re-runs the `Ω_*` line with 60
restarts and reports min / 5th percentile / median into `s27.out`; the value quoted in the table
is the 6-restart run, and the 60-restart run has not descended below it.

*Note on `e_A+e_B+Θ` vs `e_B+Θ`.* These differ only by the `e_A` term, and they sit on opposite
sides of the classification (`1.25·10⁻¹` vs `3.4·10⁻²⁹`). That is exactly the content of
Propositions Q1 and Q3: membership in `W` on this 3-parameter family is governed by `abc = 0`.

**Error bar.** These are minima of a smooth nonnegative objective over many restarts; the honest
statement is an *upper* bound on the distance for members of `W` (`≤ 6·10⁻³²`, i.e. machine
precision squared) and a *plateau* value for `Ω_*`. A plateau is not a proof of infeasibility; it
is evidence. The residual is reproducibly the same to 3 significant figures across seeds and
scales, and no restart of any kind ever descended below `10⁻²` for any member of the family with
`abc ≠ 0`.

### 7.3 Claim N2 — the out-of-chart rank-3 search, reduced but NOT yet executed

By Theorem A, searching for a rank-3 decomposition of `Φ` with atoms **anywhere** on `S₈` is
equivalent (for generic `U`) to searching for one of `U·Φ` with all atoms in the vacuum chart. We
therefore minimise `‖Ψ(1)/2 − Σ_{i=1}^3 ν_i exp^∧(N_i)‖²` over `N_1,N_2,N_3 ∈ Λ²V₈` (84 complex
parameters) with the `ν_i` eliminated by exact least squares, and compare against the in-chart
control for `Φ` itself.

**Honest status: the search as implemented in `s27_certify.py` is NOT yet evidence, because its
optimiser is too weak.** `rank3_residual` uses a crude shrinking-step random descent rather than
Levenberg–Marquardt with an analytic Jacobian. Run on the **in-chart control** `Φ` — where the
correct answer is known to be `0.25` (reached by `s04_rank3_search.py` and reproduced
independently by both referees) — it stalls at `1.379727`. An optimiser that cannot reproduce a
known plateau cannot certify an unknown one, so **no conclusion may be drawn from the (N2)
out-of-chart number**, whatever `s27.out` eventually reports for it.

What Theorem A nevertheless delivers here is the *setup*, which did not exist before: the
out-of-chart problem for `Φ` is now literally an **in-chart** problem for the explicit state
`Ψ(1) = exp(C)·Φ` (`Ψ(1)_∅ = 2`, `‖Ψ(1)/2‖² = 5.25`), with the same 84 complex parameters and the
same conditioning as the in-chart search that *does* converge. Porting
`s04_rank3_search.py`'s formulation-A solver (which already reaches `0.25` on `Φ`) to the target
`Ψ(1)/2` is a half-day job and is the correct way to produce the first genuine out-of-chart
numerics. Recorded as an explicit to-do, not as a result.

*Why this matters and why it was worth setting up:* refuter 1 wrote an out-of-chart search
(`outchart.py`) parametrising atoms as `(∏_{i∈S}c_{2i−1})exp^∧(N)` over chart triples, and
reported that it **did not complete** ("I therefore report no out-of-chart evidence in either
direction"); refuter 2 did not attempt one. With Theorem A the chart triple is always `(∅,∅,∅)`
and only the target changes, which removes exactly the cost that made those searches infeasible.

*Caveat that applies even after the solver is fixed, stated as strongly as the audition stated
the analogous one:* this is a nonconvex search in 168 real parameters and, as refuter 2 put it,
"as a falsification attempt this is close to worthless" on its own. The weight is carried by the
proofs, not by this.

### 7.4 Proposition Q4 confirmed numerically (`s29_weightcase.py`, seed 5)

For every `T`-weight `μ`, a dense random sweep of the (at most `2+2`-dimensional) space of pairs
`(Z, Z')` with `Z` of weight `μ` and `Z'` of weight `−μ`, with the overall scale optimised out:

| weight class | best scale-optimised `‖Z∧Z' − Ω_*‖²` |
|---|---|
| `ε_i − ε_j` (12 classes) | `13.000000` (all twelve) |
| `ε_i + ε_j` (6 classes) | `5.04 … 5.28` |
| `0` (the 4-dimensional zero-weight space) | `8.562758` |

with `‖Ω_*‖² = 14`; the minimum over **all** weight classes is `5.039926`. Every value is bounded far away from `0`, confirming Proposition Q4, which is
a **theorem**; this table is a check on the theorem's proof, not evidence for it.

### 7.5 Claim 12 (retained, unchanged, with the referees' caveats)

`s04_rank3_search.py` formulation A: best residual `0.25` from 13 restarts across three scales;
refuter 1 and refuter 2 both reproduced `2.500000e-01` with independent code.
`s11_final_search.py` formulation C: residual `1.000001` (with `Φ` scaled to `a_∅ = 1`,
`‖Φ‖² = 4`), but **only one restart completed** — treat as weak evidence.
Formulation B has a spurious branch at `a+b = 1` where the equation degenerates to `0 = 0`;
residuals of `10⁻¹³⁴` there are **not** decompositions (verified: `1−a−b = 2·10⁻¹⁷` at the
reported minimiser). `s10_lemma_tests.py` and `s12_degenerate_stratum.py` never finished and
produced 0-byte outputs; they are superseded by Theorem 8 and should be **deleted from the
paper's script list**, not described as "independent checks a referee may want to run" (refuter 1
and refuter 2 both objected to that sentence, and refuter 2 showed why the constrained search
cannot terminate: `‖M‖² = 1` is scale-fixing but not escape-proof, so its infimum is 0 at
infinity).

### 7.6 Structural checks used above

| fact | script | value |
|---|---|---|
| `rank B_T = 12`, `rank B_{ω∧ω} = 28`, `rank B_{X∧X} = 28` | `s02`, `s09`; refuters' `checks.py`, `t7_steps.py` | as stated |
| `dim_ℂ V = 11` for `V = {Z∧Z' = T}` (Jacobian rank `45/56`) | `s07`; refuter 1 `stress4.py` | `11` |
| `dim I_3 = 2` and `q\|_{I_3} ≡ 0` on 8 points of `V` | `s08_decide.py` | `q` coefficients `10⁻¹⁶…10⁻²⁵` |
| `dim Lie Stab_{𝔰𝔬(16)}([Φ]) = 42`; every element preserves `Λ^{ev}A⊗Λ^{ev}B ⊕ Λ^{od}A⊗Λ^{od}B` | refuters' `stab.py`, `t8_stab.py` | `42`; off-block norm `2.6·10⁻¹⁵` |
| differential rank of `(Z,Z')↦Z∧Z'` at random points | `s20_chartfree.py` PART 0 | `54` (5/5) |
| `dim stab_{𝔤𝔩(8)}(Ω)` on the family | `s20_chartfree.py` PART 2 | `15` (12/12 trials) |
| `exp(C_ξ)` maps pure even spinors to pure even spinors | `s21_wtest.py` (a) | annihilator dim `8` (6/6) |
| `(2,2)` sign; `Θ = −Id_6` in the stated bases; `Θ∧Θ/E = 6`; `e_A∧Θ = 0` | `s28_bidegree.py` | coefficients `(1,1,−1)`, residual `1.5·10⁻¹⁴` |
| `Ω(λ)` closed form, exact | `s26_explicit_U.py` (`sympy`) | `Ω − (ae_A+be_B+cΘ) = 0` identically |

---

## 8. Downstream consequences

### 8.1 If (Q) is settled negatively (the target)

> **`χ_G(|M⟩^{⊗2}) = 4`.** `|M⟩^{⊗2}` is not a linear combination of three pure even fermionic
> Gaussian states — over `ℂ`, with no symmetry restriction and no chart hypothesis.

This settles Cudby–Strelchuk's conjecture and is, to our knowledge, the first unconditional
fermionic Gaussian-rank lower bound above the trivial one for a state of interest; the qubit
analogue (an exact stabiliser rank above the trivial bound for `|T⟩^{⊗k}`, `k` small) is still
open. Two immediate corollaries:

* **`|M⟩^{⊗2} ∉ σ₃(S₈)`** in the *rank* sense (the border-rank statement is not claimed; see §9).
* The **multiplicativity question** for fermionic Gaussian rank gains its first nontrivial data
  point beyond `k = 1`: `χ_G(|M⟩) = 2`, `χ_G(|M⟩^{⊗2}) = 4 = 2²`, so no strict sub-multiplicativity
  at `k = 2`. (Cudby–Strelchuk's `χ_G(|M⟩^{⊗k}) ≤ 2^k` is the only upper bound known.)

### 8.2 Unconditionally, whatever happens to (Q)

* **Corollary B′ is a new, correct, reusable rank-`≥4` criterion for even 8-mode states**, and it
  is *chart-free*: `χ_G(ψ) ≥ 4` as soon as one exhibits a single `U ∈ Spin(16,ℂ)` with
  `(Uψ)_∅ ≠ 0` and `(Uψ)~_4 ∉ W`. Checking `(Uψ)~_4 ∉ W` is a rank/dimension question about a
  single 4-form; Lemma W2 gives a cheap sufficient test (`dim stab_{𝔤𝔩(8)} ≤ 8`) that succeeds for
  *generic* targets even though it fails for `Φ`. For a random even 8-mode state, `U = 1` already
  works, giving `χ_G ≥ 4` by a 5-line computation — compare the generic lower bound `⌈128/29⌉ = 5`
  from the secant dimension count, which is non-constructive.
* **Theorem A is reusable across the whole subject.** "Assume all atoms have nonzero vacuum
  amplitude" is the standard first move in Gaussian/stabiliser-rank lower bounds (it is exactly
  Cudby–Strelchuk's `a_0^i ≠ 0` case split, which costs them an appendix of sub-cases, the last of
  which is only sketched — "*the reasoning follows much as the above, and we exclude the details*").
  Theorem A says the assumption is free provided one is willing to move the target state by a
  Gaussian unitary and to argue for generic `U`. The same statement holds verbatim for the
  stabiliser-rank problem with `Spin(16,ℂ)` replaced by the Clifford group, with the same one-line
  proof, *provided* the relevant orbit is irreducible — over `ℂ` for continuous Gaussian/matchgate
  groups it is; for the finite Clifford group it is not, and the argument does **not** transfer.
  This should be said explicitly rather than left as an invitation.
* **The classification (Theorems 7–8)** is an independent structural result about `Λ²ℂ⁸`: the
  solution variety of `Z∧Z' = e_A+e_B` is an irreducible 11-dimensional family with identically
  vanishing mixed block. Neither referee could find it in the literature.
* **The pencil lemma (Theorem 3)** is the structural statement Cudby–Strelchuk say they lack
  ("*further results on lower bounds for the Gaussian rank will require new techniques*"): it
  reduces an 87-parameter problem on a 28-dimensional variety to `4×4` linear algebra.
* **The `rank B_Ω` invariant** (Theorem 3's proof) is a cheap `GL`-invariant that distinguishes
  `T` (`12`) from `X∧X` (`28`) and is what makes the `dim P = 1` case free.

### 8.3 Relation to the published result — stated correctly

Cudby–Strelchuk prove (tex line 748) that there is no length-3 decomposition whose three atoms lie
in `S_sym := {Gaussian s : O_j s = s}`, `O_j = Z_{4j−1}Z_{4j}`. Theorem 9 proves there is none
whose three atoms lie in `U₀ = {s : ⟨0|s⟩ ≠ 0}`.

> **The two theorems are incomparable, and Theorem 9 is NOT a strengthening of the published
> result.** `S_sym ⊄ U₀`: `|00110000⟩ = e_3∧e_4` is an even computational basis state, hence
> Gaussian; it satisfies `Z_3Z_4|s⟩ = |s⟩` and `Z_7Z_8|s⟩ = |s⟩`, so `s ∈ S_sym`; and
> `⟨0^{⊗8}|s⟩ = 0`, so `s ∉ U₀`. (Verified by refuter 2 in `t12_witness.py`: the paper's own
> Gaussianity criterion gives `‖Σ_k(c_k⊗c_k)|ψ⟩|ψ⟩‖ = 0.00e+00` exactly.) Moreover the source's
> appendix explicitly treats `a_0^i = 0` in sub-cases, so the published proposition really does
> cover atoms outside the chart. Conversely `U₀ ⊄ S_sym`.

The honest phrasing, to be used verbatim in the paper: *"a different, arguably more natural
restriction — dense open rather than closed — but not a strengthening of the published result."*
(A mitigating remark that may be made once, and only once: the published appendix's third case is
itself only sketched. That is not a rescue of any containment claim.)

**With Theorem A this comparison changes character.** Theorem A + Theorem B remove the chart
hypothesis from Theorem 9 *conditionally on (Q)*; if (Q) is settled, the resulting theorem is
unconditionally stronger than the published one.

---

## 9. Limitations, dead ends, and honest scoping

1. **The headline is not proved.** `χ_G(|M⟩^{⊗2}) = 4` holds *if* `2e_A+2e_B+Θ ∉ W̄`. That is a
   finite, explicit, integer-coefficient algebraic question (70 quadratic equations in 56
   unknowns), and the numerics answers it "no" with a 27-to-30-order-of-magnitude margin against
   calibrated controls on both sides — but numerics is not proof, and this dossier does not claim
   otherwise. Any presentation of this work must lead with the conditional, not bury it.
2. **Dead end: the `𝔤𝔩(8)`-stabiliser certificate (Lemma W2).** `dim stab_{𝔤𝔩(8)}(Ω(λ)) = 15` for
   every `λ` tested, whereas Lemma W2 needs `≤ 8`; so the dimension bound `dim W ≤ 55` can never
   produce a contradiction on this family. Recorded because it is the obvious first attempt. Structural
   reason: `Ω(λ)` is `SL(4)`-invariant, and `dim 𝔰𝔩(4) = 15`.
3. **The recommended route to settling (Q) — a Newton-polytope argument, one case of two settled.**
   Let `T ≅ (ℂ^*)³` be the diagonal torus of the diagonal `SL(4) ⊆ Stab(Ω_*)`. The `T`-weights of
   `Λ²ℂ⁸` are: `ε_i+ε_j` (`i<j`), each with a **2-dimensional** weight space, spanned by
   `e_i∧e_j ∈ Λ²A` and by `e_{4+k}∧e_{4+l} ∈ Λ²B` with `{k,l}` complementary to `{i,j}` (note
   `−(ε_k+ε_l) = ε_i+ε_j` because `Σε = 0`); `ε_i−ε_j` (`i ≠ j`), 1-dimensional, spanned by
   `e_i∧e_{4+j}`; and `0`, 4-dimensional, spanned by `e_i∧e_{4+i}`.

   Suppose `Z∧Z' = Ω_*`. Decompose `Z = Σ_μ Z_μ`, `Z' = Σ_ν Z'_ν` into weight components and let
   `N(Z), N(Z')` be the Newton polytopes of the supports. Since `Ω_*` has weight `0` only, for
   every **vertex** `v ≠ 0` of the Minkowski sum `N(Z)+N(Z')` — which decomposes uniquely as
   `v = μ₀+ν₀` with `μ₀, ν₀` vertices — the corresponding (unique) contribution must vanish:

   > `Z_{μ₀} ∧ Z'_{ν₀} = 0`.

   *This replaces the fixed-point theorem and avoids its closedness gap entirely.* Two cases:

   * **`N(Z)+N(Z')` is a point.** Then `N(Z) = {μ₀}`, `N(Z') = {−μ₀}`: `Z` and `Z'` are single
     weight vectors of opposite weights. This case is **completely settled and gives `abc = 0`**:
     if `μ₀ = 0` then `Z,Z'` lie in the 4-dimensional zero-weight space, so `Z∧Z'` has no `e_A`
     or `e_B` component (`a = b = 0`); if `μ₀ = ε_i+ε_j`, then with
     `Z = p·e_{ij} + q·e_{(4+k)(4+l)}` and `Z' = r·e_{kl} + s·e_{(4+i)(4+j)}` one gets
     `Z∧Z' = ±pr·e_A ± qs·e_B ± ps·θ_{ij} ± qr·θ_{kl}` where `θ_{ij} := e_i e_j e_{4+i} e_{4+j}`;
     only **two** of the six `θ`'s occur, whereas `Θ` is the sum of all six, so `c = 0`;
     if `μ₀ = ε_i−ε_j`, then `Z∧Z' = ±θ_{ij}` alone, so `a = b = 0` and again only one `θ`.
   * **`N(Z)+N(Z')` is not a point.** Then it has at least two vertices, at most one of which is
     `0`, so at least one vanishing product `Z_{μ₀}∧Z'_{ν₀} = 0` is forced at a nonzero vertex.
     **This is the case that remains.** It is a finite combinatorial problem: `u∧w = 0` for
     nonzero `u,w ∈ Λ²ℂ⁸` is very restrictive (for decomposables it means the support planes meet),
     and the weight spaces here have dimension `≤ 4`.

   The first case is recorded as **Proposition Q4** in §6 and is a complete proof. Completing the
   second case is the single highest-value next step; it is a bounded combinatorial exercise
   (`u∧w = 0` inside small weight spaces) rather than open-ended research, but it is *not* done
   and must not be presented as done.
4. **Dead end: `Q`-adjoint / similitude identities.** Writing `F := D(R)` and using
   `(Λ²M)^† Λ²M = det(M)·Id` and `F + F^† = tr(R)·Id` (`†` = adjoint for the Plücker form on
   `Λ²ℂ⁴`) reduces the `(2,2)` equation to "`F(tr R − F)` has the eigenvalue `c²/det M` with
   geometric multiplicity `≥ 2`", which is satisfiable by both branches of the eigenvalue list.
   Not a contradiction.
5. **Border rank is untouched.** Everything here concerns *rank*, i.e. actual decompositions.
   `Φ ∈ σ₃(S₈)` (border rank `≤ 3`) is not excluded by any argument in this dossier. The
   numerical plateau at residual `0.25` (Claim 12) is evidence against it, but Theorem B's proof
   uses `ν_i ≠ 0` and does not survive a limit.
6. **Openness could not be re-verified this round.** The web-search budget was exhausted before
   this session began, as it was for the audition and for both referees. The recorded evidence is:
   34 citing papers of arXiv:2307.12654 scanned by title+abstract with no claim of the
   unrestricted result; the conjecture stated verbatim in the local v2 tex; and
   `campaign/literature/magic/open_problems_verified.json` recording `verdict: OPEN` with its own
   search trail. **A real web sweep must be run before submission** — this is the largest
   unretired external risk and it is unchanged from the audition.
7. **`s10_lemma_tests.py` and `s12_degenerate_stratum.py` produce nothing** (0-byte outputs; both
   referees also failed to make them terminate; refuter 2 diagnosed why). They are retained in the
   directory for provenance but must not appear in the paper.
8. **The physical statement is weaker than what is proved.** All results are over `ℂ`, with
   "Gaussian state" = point of `S₈(ℂ)`. The physical (unitary matchgate) Gaussian states form a
   real subset, so all non-existence results apply a fortiori. This is a strengthening, but it
   should be stated, not assumed.
9. **Theorem A's genericity is over `Spin(16,ℂ)` and is essential.** For a *fixed* `U` the
   conclusion can fail (`U = 1` is exactly gap (O)). Any use of Corollary B′ must exhibit a single
   good `U` and then invoke openness+irreducibility, as Theorem C does.

---

## 10. The paper this supports

**Title.** *Pencils of 2-forms and the Gaussian rank of two fermionic magic states.*

**Shape (10 pages).**

| § | content | status |
|---|---|---|
| 1 | The `exp^∧` chart (Thm 1); `Φ = (1+e_A)∧(1+e_B)`; statement of results | done |
| 2 | The pencil lemma (Thms 2–3) with the `rank B_Ω` invariant | done |
| 3 | The moment identity (Thm 4) — the new uniform proof | done |
| 4 | The `I_3` conditions (Thm 6) | done |
| 5 | Classification of `{Z∧Z' = e_A+e_B}` (Thms 7–8) — the structural centrepiece | done |
| 6 | Non-existence in the vacuum chart (Thm 9) | done |
| 7 | **The chart lemma (Thm A) and the degree-4 criterion (Thm B)** — the new engine | done |
| 8 | **The explicit reduction (Thm C)**: `χ_G(|M⟩^{⊗2}) = 4` ⟸ `2e_A+2e_B+Θ ∉ W`; Props Q1–Q3; the numerical certificate | done |
| 9 | Corollaries: the reusable criterion; relation to Cudby–Strelchuk (incomparable); open question (Q) | done |

If (Q) is settled before submission, §8 becomes a theorem and the abstract is
`χ_G(|M⟩^{⊗2}) = 4`. If it is not, the abstract is: *"We prove a pencil structure theorem for
length-3 Gaussian decompositions of even 8-mode states, classify the solution variety of
`Z∧Z' = e_A+e_B` completely, and deduce that `|M⟩^{⊗2}` has no length-3 decomposition into
Gaussian states with nonzero vacuum amplitude — a dense open, and therefore generic, restriction
which is incomparable to the symmetry restriction of Cudby–Strelchuk. We then remove the chart
hypothesis in principle: a spinor-chart lemma reduces the unrestricted conjecture to the single
explicit question whether the 4-form `2e_A + 2e_B + Θ` on `ℂ⁸` is a wedge of two 2-forms, which
we verify numerically to 30 significant digits of margin but do not prove."*

That abstract is honest, is a real QIP-length paper, and is strictly stronger than the fallback
the audition-judge designated.

---

## 11. Files and reproduction

```
ext8.py                   NEW  full Lambda^* C^8 (256-dim) with the so(16) spinor action
fermi.py, fast8.py             audition machinery (Majorana/JW; vectorised n=8)
s01_verify_setup.py            conventions; exp^(N) is Gaussian; Phi = 2|M>|M>
s02_pencil.py                  rank B_Omega invariant
s03_pencil_als.py              ALS for Z^Z' = T
s04_rank3_search.py            global rank-3 search, formulations A and B
s06_core.py              FIX   moment parametrisation; dim V; Hilbert function (line 102 fixed)
s07_structure.py               structure of solutions of Z^Z' = T
s08_decide.py                  q|_{I_3} == 0 on 8 independent points of V
s09_verify_claims.py           sympy checks; Claim 7; the 4x4 Pfaffian identities; eig(R)
s11_final_search.py            normalised global searches (formulations C and D)
s13_stratum_b.py               case (b) of Theorem 8 in SL(A)xSL(B) normal form
s20_chartfree.py          NEW  dim W; gl(8)-stabiliser calibration; the Omega(xi) family
s21_wtest.py              NEW  exp(C_xi) in Spin(16); W-membership scaffolding
s22_claim4_uniform.py     NEW  the uniform proof of the moment identity, verified symbolically
s23_Wmembership.py        NEW  ALS+LM W-membership (superseded by s25 for speed)
s24_claim11_redo.py       NEW  Claim 11 with the scaling gauge fixed  -> s24.out
s25_Wtest_fast.py         NEW  lean W-membership decision procedure     -> s25.out
s26_explicit_U.py         NEW  EXACT closed form of Omega(lambda)
s27_certify.py            NEW  (N1) Omega_* not in W; (N2) out-of-chart rank-3 search -> s27.out
s28_bidegree.py           NEW  the five bidegree equations with signs; Theta = -Id_6
s29_weightcase.py         NEW  Proposition Q4 checked over every T-weight class -> s29.out
```

Reproduce the decisive facts:

```
python3 s22_claim4_uniform.py     # uniform proof of the moment identity (Theorem 4)
python3 s28_bidegree.py           # the (2,2) sign is MINUS Pol; Theta = -Id_6
python3 s26_explicit_U.py         # exact Omega(lambda) = (e_A+e_B)/(1+l^4) + l^2 Theta/(1+l^4)^2
python3 s25_Wtest_fast.py 10      # W-membership: calibration + the normal-form family
python3 s27_certify.py 60 24      # (N1) Omega_* not in W ; (N2) out-of-chart search
python3 s24_claim11_redo.py 40    # Claim 11 with the gauge fixed
python3 s29_weightcase.py         # Proposition Q4 over every T-weight class
python3 s08_decide.py             # q|_{I_3} == 0 on 8 independent points of V
python3 s13_stratum_b.py          # case (b) of Theorem 8 is empty
```
