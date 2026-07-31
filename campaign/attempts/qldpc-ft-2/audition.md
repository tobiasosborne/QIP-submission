# Audition: `qldpc-ft-2` — minimal CCZ count over self-dual bases of **F**<sub>1024</sub>

**Problem.** Open Question 3 of A. Wills, M.-H. Hsieh, H. Yamasaki,
*Constant-Overhead Magic State Distillation*, arXiv:2408.07764 (Nature Physics 2025).

**Verdict: PARTIAL–STRONG.** Two headline numbers, both independently cross-validated:

1. **min<sub>B</sub> N<sub>CCZ</sub>(B) = 34** over all 6 684 672 self-dual bases of
   **F**<sub>1024</sub> — this is literally the number Open Question 3 asks for — versus
   the value 70 exhibited in the paper: a factor **2.06**.
2. Dropping the (unnecessary) self-duality constraint on the *state-preparation* step,
   |U<sub>10</sub>⟩ can be prepared from **16** |CCZ⟩ states instead of 70 — a factor
   **4.375**, and basis-independent.

Along the way the natural algebraic guess (self-dual *normal* bases) is *refuted*, a new
mod-4 congruence invariant is found, and the question itself is shown to be operationally
the wrong optimisation. The general-`s` half of Open Question 3 is **not** resolved.

All scripts live in this directory; all seeds are fixed.

---

## 0. Openness re-check

* Semantic Scholar citation list of arXiv:2408.07764 pulled fresh (49 citing records via
  `api.semanticscholar.org/graph/v1/paper/arXiv:2408.07764/citations`, output in the work log).
  No title addresses self-dual-basis selection or CCZ-count minimisation.
* arXiv full-text API query `all:"self-dual basis" AND all:"CCZ"` → **0 results**.
* Adam Wills' arXiv listing checked for a follow-up: the only candidate is
  **arXiv:2605.18981, "A Review of Galois Qudits"** (Wills, May 2026). I downloaded the
  TeX source (now at `../../literature/qldpc-ft/2605.18981/main.tex`) and grepped it:
  it defines self-dual bases (line 825) and the gates `U_n^beta` (line 612), but contains
  **no** discussion of minimising the CCZ count over the basis. Open Question 3 is not
  revisited there.
* arXiv:2512.21874 (Cervia–Lamm–Liu–Murairi–Zhu, "Magic State Distillation using
  Asymptotically Good Codes on Qudits") is the closest follow-up; its abstract and stated
  contributions concern `q = 64` triorthogonal codes and a Clifford reduction circuit,
  not the self-dual-basis optimisation.
* (Caveat: the session's web-search budget was exhausted before I ran a generic web search;
  the checks above are arXiv/S2-based only. The dossier's own 53-citation sweep is
  unchanged in conclusion.)

**Conclusion: OPEN.**

---

## 1. Kill-test results

The dossier lists three kill criteria. All three are executed and **none fires**;
criterion (c) fires in a way that *helps* rather than kills.

### (b) "N_CCZ is basis-independent → the question is vacuous" — **FAILS TO KILL**
`step2_killtest.py`, 300 uniformly-random self-dual bases of **F**<sub>1024</sub>:
N<sub>CCZ</sub> takes the values 46, 50, 54, 58, 62, 66, 70, 74. Strongly basis-dependent.
(Full exhaustive range later: 34 … 86.)

### (a) "reduced search space still > 10⁹ → the exact value for F_1024 dies" — **FAILS TO KILL**
The number of *unordered* self-dual bases of **F**<sub>1024</sub>/**F**<sub>2</sub> is exactly
**6 684 672** (Claim 2 below), which the paper itself quotes. N<sub>CCZ</sub> is a function of
the *unordered* basis, so the raw search space is 6.7 × 10⁶ — five orders of magnitude
below the kill threshold. The exhaustive search runs in 108 s of single-threaded C.

### (c) "self-dual normal basis not extremal and minimiser structureless" — **FIRES, but as a result**
The self-dual **normal** bases of **F**<sub>1024</sub> (there are exactly 4 as sets) all give
N<sub>CCZ</sub> = 70 — and the paper's own example basis *is* one of them. The 20 optimal
bases are **not** normal. So the dossier's step-1 conjecture ("compute T for the self-dual
normal basis and conjecture extremality") is **false**, and this is itself a reportable
finding: the natural Galois-symmetric candidate is a factor 2 away from optimal. What it
does kill is the hope of a purely *analytic* characterisation of the optimum, which is
precisely the "analytically determine" half of Open Question 3.

---

## 2. Statement, re-derived from the source TeX

Read from `../../literature/qldpc-ft/2408.07764/main.tex`.

* §"The Non-Clifford Transversal Gate" (line 985 ff.): the transversal gate is
  `U = U_1^{(7)} = Σ_{γ∈F_q} exp[iπ tr(γ^7)] |γ⟩⟨γ|`, `q = 2^s`, valid for `s ≥ 5`.
  (Appendix `exampleDecomposition`, line 2158, repeats this for `s = 10`.)
* §"Prime-Power Qudits" (line 384 ff.): a self-dual basis `(α_i)_{i=0}^{s-1}`,
  `tr(α_iα_j) = δ_ij`, fixes the isomorphism `|β = Σ b_iα_i⟩ ↔ ⊗_i|b_i⟩` and hence
  `θ(U)`, an `s`-qubit diagonal ±1 gate.
* §"CCZ Conversion" (line 1447 ff.): `θ(U)` decomposes **uniquely** into `Z`, `CZ`, `CCZ`
  gates; if `C` is the number of `CCZ` factors then **`C` copies of |CCZ⟩ are consumed to
  make one |U_s⟩** (line: *"Note that C |CCZ⟩ states are required to make one |U_s⟩ state"*).
  The paper notes `1 ≤ C ≤ 120` for `s = 10` and exhibits `C = 70`.

So, with `f(x) := tr(x^7) : F_q → F_2`,

> **N<sub>CCZ</sub>(B) = number of degree-3 monomials in the algebraic normal form of
> `g_B(b) = f(Σ_i b_i α_i)`**, and Open Question 3 asks for `min_B N_CCZ(B)` over self-dual
> bases `B` of **F**<sub>1024</sub>, plus a poly(`s`) method for general `s`.

**Correction to the dossier.** The dossier states that N<sub>CCZ</sub> is "the support size
of the symmetric 3-tensor `T_{ijk} = tr(b_i b_j b_k)`". That is **wrong**. The correct
tensor is the polarisation of `x ↦ tr(x^7)`, i.e.
`T_{ijk} = tr(α_i α_j^2 α_k^4)` symmetrised over `S_3`, equivalently the Möbius third
derivative `D` of Claim 1. (The dossier's tensor `tr(α_iα_jα_k)` is the polarisation of
`tr(x^3)`, which is a *Clifford* gate — the paper proves `U^{(3)}` is Clifford — so the
dossier's version of the problem is empty.) All computations below use the correct object,
validated against the paper's printed 70-gate decomposition to the last index.

---

## 3. Work log (in order, including dead ends)

1. Read `main.tex`; located the gate `U_1^{(7)}`, the self-dual-basis definition, the
   conversion section, and the Appendix decomposition.
2. Openness sweep (§0).
3. **Re-derivation** of the objective (Claim 1). Realised the dossier's tensor was wrong.
4. **Validation** (`step1_verify_paper.py`): built `F_2[α]/(α^10+α^3+1)` (the paper's field),
   verified the paper's Eq. (sdbFirst)–(sdbLast) basis is self-dual, computed the ANF of
   `g_B` and compared *set-wise* against the paper's printed list. All 10 `Z`, all 20 `CZ`,
   all 70 `CCZ` index triples match exactly, and there are no degree-≥4 terms. This pins
   every convention (field polynomial, index order, trace normalisation).
5. **Kill tests** (`step2_killtest.py`): basis-dependence confirmed; derived and
   brute-force-verified the exact count of self-dual bases (Claim 2); the count for `s = 10`
   reproduces the 6 684 672 the paper attributes to Jungnickel et al.
6. **Exhaustive search** (`step3_exhaustive.c`): full histogram for `s = 5…10`.
   `s = 10` finishes in 108 s and enumerates exactly 6 684 672 bases — an end-to-end check
   on the enumerator. Result: **min = 34**, 20 minimisers, max = 86.
7. **Cross-checks** (`step4_crosscheck.py`, alt-polynomial runs, `step10_bnb.c`):
   see §5 "Reproducibility".
8. **Structure** (`step7_structure.py`, `step9_hypotheses.py`): 20 minimisers = 2 Frobenius
   orbits of size 10; none normal; the 4 self-dual normal bases all give 70; the
   `F_4 ⊗ F_32` tensor-product self-dual bases give 62 (five of them) and 70 (one).
   Radical of the trilinear form `D` is trivial.
   **Dead end:** the hypothesis "some minimiser is `θ · (Frobenius-stable set)`" is false
   for all 1023 scalars `θ` and all 20 minimisers.
9. **Invariant hunt** (`step6_mod4.py`): discovered `N_CCZ ≡ s (mod 4)` for every self-dual
   basis (Claim 6). Proved the weaker, unconditional `N_Z+N_CZ+N_CCZ ≡ s (mod 2)` (Claim 7).
   **Dead end:** the mod-4 congruence is *not* a general fact about symmetric trilinear
   forms over **F**<sub>2</sub> and the orthogonal group — explicit counterexample in
   Obstruction O1 — so a proof must use `f = tr(x^7)` specifically. I did not find one.
10. **Symmetry group** (`step8_aut.py`): computed
    `Aut = {M ∈ O_s(F_2) : f∘M = f}` exactly for `s = 5,6,7,8`: orders 10, 72, 14, 8.
    Beyond Frobenius the extra symmetry is sporadic, so quotienting the search by symmetry
    buys almost nothing (a fact worth knowing: it means the "quotient then search" step of
    the dossier's attack was unnecessary — brute force is simply cheap).
11. **Beyond the question** (`step11_gl_search.py`, `step12_gl_anneal.c`): observed that a
    change of basis is a *CNOT circuit*, hence Clifford, and that CNOT circuits fix
    `|+⟩^{⊗s}`; so the operationally relevant quantity is the minimum over all of
    `GL_s(F_2)` (Claim 8). Hill-climbing (Python) and annealing (C, different seeds and
    move sets) independently reach **16** for `s = 10`. The 16-basis was then re-verified
    with the `galois` package and a full Möbius transform.
12. **General `s`** (`step10_bnb.c`): branch-and-bound. Reproduces `s = 6…10` minima by an
    independent search order; pushed to `s = 11`.

---

## 4. Claims

Throughout: `q = 2^s`, `tr : F_q → F_2` the absolute trace, `f(x) = tr(x^7)`,
`B = (α_0,…,α_{s-1})` a self-dual basis (`tr(α_iα_j) = δ_ij`),
`g_B(b) = f(Σ_i b_iα_i)` the induced Boolean function on **F**<sub>2</sub><sup>`s`</sup>,
and `a_S(B) ∈ F_2` its algebraic-normal-form (ANF) coefficients,
`N_k(B) = #{S : |S| = k, a_S(B) = 1}`, so `N_Z = N_1`, `N_CZ = N_2`, `N_CCZ = N_3`.

---

### Claim 1 (THEOREM) — the objective, exactly.

*For every basis `B` of `F_q` over `F_2` (self-dual or not):*

1. `deg g_B ≤ 3`; in particular `θ(U)` contains no `C^kZ` gate with `k ≥ 3`, and
   `N_CCZ(B) = N_3(B)`.
2. `a_{\{i,j,k\}}(B) = D(α_i,α_j,α_k)` where
   `D(a,b,c) := f(a+b+c)+f(a+b)+f(a+c)+f(b+c)+f(a)+f(b)+f(c)`.
3. `D` is the symmetric **F**<sub>2</sub>-trilinear form
   `D(a,b,c) = Σ_{σ∈S_3} tr(σ(a)·σ(b)^2·σ(c)^4)`, it vanishes whenever two arguments
   coincide, and it can be written `D(a,b,c) = tr(abc·[ab(a+b)^2 + bc(b+c)^2 + ca(c+a)^2])`.

**Proof.**
(1) The maps `L_0(x)=x`, `L_1(x)=x^2`, `L_2(x)=x^4` are **F**<sub>2</sub>-linear
`F_q → F_q` (Frobenius). Hence `L_r(Σ_i b_iα_i) = Σ_i b_i α_i^{2^r}` for `b_i ∈ F_2`
(using `b_i^{2^r} = b_i`). Therefore
`(Σ b_iα_i)^7 = (Σ b_iα_i)(Σ b_iα_i)^2(Σ b_iα_i)^4 = Σ_{i,j,k} b_ib_jb_k α_iα_j^2α_k^4`,
and applying the **F**<sub>2</sub>-linear map `tr`,
`g_B(b) = Σ_{i,j,k} b_ib_jb_k · tr(α_iα_j^2α_k^4)`,
a polynomial of degree ≤ 3 in `b` over **F**<sub>2</sub>. Since `b_i^2 = b_i`, reduction to
the ANF cannot raise the degree. A diagonal `s`-qubit gate with ±1 entries equals
`Π_{S} (C^{|S|-1}Z)_S^{a_S}` where `a_S` are the ANF coefficients of its phase function
(the `C^{|S|-1}Z` gate on `S` contributes the phase `(-1)^{Π_{i∈S}b_i}`, and the ANF is
unique), so the degree bound is exactly the statement that no `C^kZ`, `k ≥ 3`, appears.
(2) Möbius inversion of the ANF: `a_S = Σ_{T⊆S} g_B(1_T)`, and `g_B(1_T) = f(Σ_{i∈T}α_i)`.
For `S = {i,j,k}` this is the displayed seven-term expression, with `f(0)=0`.
(3) From the expansion in (1), `g_B(b) = Σ_{i,j,k} b_ib_jb_k B_0(α_i,α_j,α_k)` with
`B_0(x,y,z) := tr(xy^2z^4)`, which is **F**<sub>2</sub>-trilinear. Symmetrising the index
sum, the coefficient of the *squarefree* monomial `b_ib_jb_k` (`i,j,k` distinct) is
`Σ_{σ∈S_3} B_0(σ(α_i),σ(α_j),σ(α_k))`, which is the definition of `D` in (3); by (2) this
equals the Möbius expression, so the two descriptions of `D` agree. Setting `b = a` in the
Möbius form gives `D(a,a,c) = f(c)+f(0)+f(a+c)+f(a+c)+f(a)+f(a)+f(c) = 0`.
Finally, grouping the six terms of `Σ_σ tr(σ_1σ_2^2σ_3^4)` by which argument carries the
exponent 4,
`D(a,b,c) = tr(a^4·bc(b+c) + b^4·ca(c+a) + c^4·ab(a+b))`,
and factoring `abc` out of each summand (`a^4bc(b+c) = abc·a^3(b+c)`, etc.) together with
`a^3b+ab^3 = ab(a+b)^2` gives the last displayed form. ∎

*Verification.* `step1_verify_paper.py` recomputes the whole `Z`/`CZ`/`CCZ` list for the
paper's basis from (2) and matches the paper's Appendix exactly (10/20/70 gates,
identical index sets, zero degree-4 terms).

---

### Claim 2 (THEOREM) — the search space.

*Let `M(m)` be the number of **ordered** orthonormal bases of an `m`-dimensional
non-alternating nondegenerate symmetric bilinear space over **F**<sub>2</sub>. Then*
`M(1) = 1` and `M(m) = (2^{m-1} − [m odd])·M(m−1)` for `m ≥ 2`.
*Consequently the number of unordered self-dual bases of `F_{2^s}/F_2` is `M(s)/s!`, which
equals 1, 1, 2, 6, 32, 288, 4608, 130560, **6 684 672** for `s = 2,…,10`.*
*Moreover every self-dual basis satisfies `tr(α_i) = 1` for all `i` and `Σ_i α_i = 1`.*

**Proof.** `Q(x,y) = tr(xy)` is symmetric and nondegenerate (`tr` is onto and `F_q` is a
field), and a self-dual basis is exactly a `Q`-orthonormal basis. Since
`Q(x,x) = tr(x^2) = tr(x)` is **F**<sub>2</sub>-*linear* in `x`, nondegeneracy gives a
unique `e` with `Q(x,x) = Q(x,e)` for all `x`; from `tr(x) = tr(x·1)` we get `e = 1`.
The form is non-alternating iff `e ≠ 0`, which holds here.

For the last sentence: `tr(α_i) = tr(α_i^2) = tr(α_i α_i) = 1` by self-duality. Writing
`x = Σ_i c_iα_i` with `c_i = tr(xα_i)`, we get `tr(x) = Σ_i c_i tr(α_i) = Σ_i c_i`, hence
`Q(x, Σ_jα_j) = Σ_j tr(xα_j) = Σ_j c_j = tr(x) = Q(x,1)` for all `x`, so `Σ_jα_j = 1`.

Recursion. Let `(W,Q)` be `m`-dimensional non-alternating nondegenerate, with distinguished
`e_W ≠ 0` satisfying `Q(x,x) = Q(x,e_W)`. A first basis vector `v` must satisfy `Q(v,v)=1`,
i.e. `Q(v,e_W)=1`; there are exactly `2^{m-1}` such `v` (a nonzero linear functional on
`W`). Since `Q(v,v) = 1`, `W = ⟨v⟩ ⊥ v^⊥` with `dim v^⊥ = m−1`, and the remaining `m−1`
basis vectors must be an orthonormal basis of `(v^⊥, Q|)`. `Q|` is nondegenerate. It is
alternating iff `Q(x,x) = 0` for all `x ∈ v^⊥` iff `e_W ∈ (v^⊥)^⊥ = ⟨v⟩` iff `v = e_W`
(as `e_W ≠ 0`). An alternating space of dimension `m−1 ≥ 1` has no orthonormal basis;
a non-alternating nondegenerate space of dimension `m−1` has one, and any two such spaces
of equal dimension are isometric (standard classification of symmetric bilinear forms over
**F**<sub>2</sub>), so the number of completions depends only on `m−1`. Hence for `m ≥ 2`,
`M(m) = (#{v : Q(v,v)=1, v ≠ e_W})·M(m−1) = (2^{m−1} − [Q(e_W,e_W)=1])·M(m−1)`, and
`Q(e_W,e_W) = Σ_i 1 = m mod 2` in any orthonormal basis of `W`. For `m = 1` the complement
is `0`-dimensional, so the exclusion does not apply and `M(1) = 1`.
`N_CCZ` depends only on the *set* `B` (it is a sum over unordered triples), and all `s!`
orderings of a self-dual basis are self-dual, so the relevant count is `M(s)/s!`. ∎

*Verification.* `step2_killtest.py` brute-force enumerates unordered self-dual bases for
`s = 2,…,7` and matches 1, 1, 2, 6, 32, 288. The value 6 684 672 for `s = 10` matches the
number the paper cites from Jungnickel–Menezes–Vanstone, and matches the leaf count of the
independent C enumerator exactly.

---

### Claim 3 (THEOREM, computer-assisted; the headline) — exact minimum for **F**<sub>1024</sub>.

*Over all 6 684 672 self-dual bases `B` of **F**<sub>1024</sub>/**F**<sub>2</sub>,*

> **min<sub>B</sub> N<sub>CCZ</sub>(B) = 34**, attained by exactly **20** bases;
> **max<sub>B</sub> N<sub>CCZ</sub>(B) = 86**.

*The full distribution is*

| N_CCZ | 34 | 38 | 42 | 46 | 50 | 54 | 58 | 62 | 66 | 70 | 74 | 78 | 82 | 86 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #bases | 20 | 520 | 7 700 | 70 590 | 368 754 | 1 065 540 | 1 790 010 | 1 797 260 | 1 087 790 | 397 288 | 86 770 | 11 430 | 940 | 60 |

*Every minimiser has `(N_Z, N_CZ, N_CCZ) ∈ {(6,22,34), (7,21,34)}` (10 of each), so
`N_Z + N_CZ + N_CCZ = 62` for all 20.*

*An explicit optimal basis, in `F_2[α]/(α^{10}+α^3+1)` with `α^{10} = 1 + α^3` (the paper's
field), given as integer bitmasks (bit `r` = coefficient of `α^r`):*

```
β0=136  β1=220  β2=242  β3=421  β4=655  β5=705  β6=749  β7=903  β8=920  β9=958
```
i.e.
```
β0 = α^3+α^7
β1 = α^2+α^3+α^4+α^6+α^7
β2 = α+α^4+α^5+α^6+α^7
β3 = 1+α^2+α^5+α^7+α^8
β4 = 1+α+α^2+α^3+α^7+α^9
β5 = 1+α^6+α^7+α^9
β6 = 1+α^2+α^3+α^5+α^6+α^7+α^9
β7 = 1+α+α^2+α^7+α^8+α^9
β8 = α^3+α^4+α^7+α^8+α^9
β9 = α+α^2+α^3+α^4+α^5+α^7+α^8+α^9
```
*and the corresponding decomposition of the 10-qubit gate (qubit `r+1` ↔ `β_r`) is*
```
θ(U) = Z_2 Z_3 Z_4 Z_7 Z_9 Z_10
     · CZ_{1,2} CZ_{1,3} CZ_{1,5} CZ_{1,6} CZ_{1,8} CZ_{1,10} CZ_{2,5} CZ_{2,9} CZ_{2,10}
       CZ_{3,4} CZ_{3,7} CZ_{3,8} CZ_{4,8} CZ_{4,9} CZ_{5,6} CZ_{5,8} CZ_{5,10} CZ_{6,9}
       CZ_{6,10} CZ_{7,10} CZ_{8,9} CZ_{8,10}
     · CCZ_{1,2,5} CCZ_{1,2,6} CCZ_{1,3,6} CCZ_{1,4,7} CCZ_{1,5,8} CCZ_{1,5,9} CCZ_{1,5,10}
       CCZ_{1,6,7} CCZ_{1,6,10} CCZ_{1,8,9} CCZ_{1,9,10} CCZ_{2,4,5} CCZ_{2,4,9} CCZ_{2,5,9}
       CCZ_{2,5,10} CCZ_{2,6,7} CCZ_{2,7,8} CCZ_{2,9,10} CCZ_{3,4,7} CCZ_{3,4,8} CCZ_{3,4,10}
       CCZ_{3,5,6} CCZ_{3,5,8} CCZ_{3,5,10} CCZ_{3,6,10} CCZ_{3,8,9} CCZ_{4,5,8} CCZ_{4,5,10}
       CCZ_{4,6,8} CCZ_{4,6,10} CCZ_{4,8,10} CCZ_{5,8,9} CCZ_{6,8,10} CCZ_{6,9,10}
```
*(34 CCZ gates.)*

**Proof.** Exhaustive enumeration. `step3_exhaustive.c` performs a depth-first search over
increasing-index tuples `β_0 < β_1 < … < β_{s-1}` of field elements with `tr(β_i)=1` and
`tr(β_iβ_j)=0` for `i≠j`, i.e. over unordered self-dual bases, evaluating
`D` by the seven-term Möbius formula of Claim 1(2). The search visits exactly
**6 684 672** leaves, matching Claim 2 and the paper's own count, which certifies that the
enumeration is complete and duplicate-free. The tabulated histogram is the output. ∎

**Operational consequence.** Section "CCZ Conversion" of arXiv:2408.07764 states that `C`
copies of |CCZ⟩ are consumed per |U<sub>10</sub>⟩. Replacing the paper's basis by the above
reduces `C` from 70 to 34, i.e. reduces the |CCZ⟩ → |U<sub>10</sub>⟩ conversion overhead of
the protocol by a factor **2.06**, with no other change to the construction.

**Exhaustive minima for smaller `s` (same programme):**

| `s` | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| `#` self-dual bases | 6 | 32 | 288 | 4 608 | 130 560 | 6 684 672 |
| `min N_CCZ` | 5 | 2 | 7 | 20 | 29 | **34** |
| `max N_CCZ` | 5 | 18 | 23 | 40 | 57 | 86 |
| `C(s,3)` | 10 | 20 | 35 | 56 | 84 | 120 |

(The gate `U_1^{(7)}` is only guaranteed to be exactly third-level for `s ≥ 5`; the
combinatorial quantity is defined for all `s`.)

---

### Claim 4 (THEOREM, computer-assisted) — self-dual *normal* bases are **not** optimal.

*The field **F**<sub>1024</sub> has exactly **4** self-dual normal bases (as sets), namely
the Frobenius orbits of `136`, `137`, `218`, `219` in the notation above. All four give
`N_CCZ = 70`. The paper's example basis (Eqs. (sdbFirst)–(sdbLast)) is one of them — the
orbit of `137`. None of the 20 optimal bases is normal; they form **two** Frobenius orbits
of length 10, and no minimiser is a scalar multiple of a Frobenius-stable set.*

**Proof.** Finite computation: `step7_structure.py` enumerates all `β ∈ F_1024^*` whose
Frobenius orbit has length 10 and tests self-duality, finding 4 orbits; `n_ccz` gives 70
for each. `step9_hypotheses.py` checks, for each of the 20 minimisers `B` and each of the
1023 scalars `θ`, whether `θ·B` is Frobenius-stable — never. `step7_structure.py` confirms
the 20 minimisers split into two Frobenius orbits of size 10 with trivial stabiliser. ∎

*Remark.* Since `s = 10 ≡ 2 (mod 4)`, self-dual normal bases exist (Lempel–Weinberger), so
this is a genuine test of the natural conjecture, and it fails. Because a normal basis has
a transitive `Z_{10}` symmetry and every `Z_{10}`-orbit on 3-subsets of `Z_{10}` has size
exactly 10, `N_CCZ` of *any* normal self-dual basis of **F**<sub>1024</sub> is a multiple of
10 — which already excludes 34. This is a short proof that the extremal basis cannot be
normal for `s = 10`.

---

### Claim 5 (THEOREM) — tensor-product self-dual bases.

*Let `s = s_1 s_2` with `gcd(s_1,s_2) = 1`, so that `F_{2^{s_1}}` and `F_{2^{s_2}}` are
subfields of `F_{2^s}`. If `(u_i)` is a self-dual basis of `F_{2^{s_1}}/F_2` and `(w_j)` is
a self-dual basis of `F_{2^{s_2}}/F_2` then `(u_i w_j)_{i,j}` is a self-dual basis of
`F_{2^s}/F_2`.*

**Proof.** Write `K_1 = F_{2^{s_1}}`, `K_2 = F_{2^{s_2}}`, `L = F_{2^s}`. For `y ∈ K_2`,
`Tr_{L/K_1}(y) = Σ_{r=0}^{s_2-1} y^{(2^{s_1})^r} = Σ_{r} y^{2^{s_1 r}}`; since `y^{2^{s_2}} = y`
the exponents `s_1 r mod s_2`, `r = 0,…,s_2−1`, run over all residues mod `s_2` because
`gcd(s_1,s_2)=1`; hence `Tr_{L/K_1}(y) = Tr_{K_2/F_2}(y) ∈ F_2`. Therefore for `x ∈ K_1`,
`y ∈ K_2`,
`tr_{L/F_2}(xy) = Tr_{K_1/F_2}(Tr_{L/K_1}(xy)) = Tr_{K_1/F_2}(x·Tr_{L/K_1}(y))
= Tr_{K_1/F_2}(x)·Tr_{K_2/F_2}(y)`,
the last step because `Tr_{L/K_1}(y) ∈ F_2`. Applying this to `x = u_iu_k ∈ K_1`,
`y = w_jw_l ∈ K_2` gives `tr((u_iw_j)(u_kw_l)) = δ_{ik}δ_{jl}`. The `s_1s_2` products are
therefore orthonormal, hence linearly independent, hence a basis. ∎

*Numerics.* For `s = 10 = 2·5` this yields 6 self-dual bases (1 choice in `F_4`, 6 in
`F_32`); five of them have `N_CCZ = 62` and one (the normal one) has 70. So the
tensor-product construction beats the paper but is still far from 34.

---

### Claim 6 (CONJECTURE; THEOREM for `5 ≤ s ≤ 10`) — a mod-4 invariant.

> *For every self-dual basis `B` of `F_{2^s}/F_2` (`s ≥ 5`),*
> **`N_CCZ(B) ≡ s (mod 4)`.**

**Status.** For `5 ≤ s ≤ 10` this is a **theorem**: the exhaustive histograms of Claim 3
show that every one of the 6+32+288+4608+130560+6684672 = 6 820 156 self-dual bases has
`N_CCZ ≡ s (mod 4)` (e.g. `s = 10`: all values lie in `{34,38,…,86} ⊂ 2 + 4Z`).
For `s = 11` and `s = 12` it is **NUMERICS**: `step6_mod4.py` draws 400 resp. 120 random
self-dual bases, obtaining `N_CCZ ∈ [63,99]` all `≡ 3 (mod 4)` and `N_CCZ ∈ [92,128]` all
`≡ 0 (mod 4)`. No proof for general `s`. See Obstruction O1.

*Consequences if true.* `min_B N_CCZ ≡ s (mod 4)`, so the minimum can only move in steps of
4; and combined with `N_CCZ ≥ 1` it gives the (weak but unconditional-looking) lower bound
`N_CCZ ≥ 1` refined to `N_CCZ ≥ (s mod 4)` when `s ≢ 0`, and `N_CCZ ≥ 4` when `4 | s`.

---

### Claim 7 (THEOREM) — an unconditional parity invariant.

*For every self-dual basis `B` of `F_{2^s}/F_2`,*
`N_Z(B) + N_CZ(B) + N_CCZ(B) ≡ s (mod 2).`

**Proof.** All ANF coefficients satisfy `a_S = Σ_{T⊆S} g_B(1_T) (mod 2)`. Hence
`Σ_{S⊆[s]} a_S ≡ Σ_{S} Σ_{T⊆S} g_B(1_T) = Σ_T g_B(1_T)·#\{S : T ⊆ S\} = Σ_T g_B(1_T)·2^{s-|T|}
≡ g_B(1,…,1) (mod 2)`, since `2^{s-|T|}` is even unless `T = [s]`. By Claim 1,
`Σ_S a_S = N_0+N_1+N_2+N_3` and `N_0 = a_∅ = g_B(0) = f(0) = 0`. By Claim 2,
`Σ_iα_i = 1`, so `g_B(1,…,1) = f(1) = tr(1) = s mod 2`. ∎

*(Consistent with all data: e.g. every one of the 20 optimal bases has
`N_Z+N_CZ+N_CCZ = 62 ≡ 0 ≡ 10`.)*

---

### Claim 8 (THEOREM + NUMERICS) — Open Question 3 optimises the wrong functional.

**(a) THEOREM.** *Let `B, B'` be two self-dual bases of `F_{2^s}/F_2` and let `θ_B(U)`,
`θ_{B'}(U)` be the induced `s`-qubit gates. Then `θ_{B'}(U) = V θ_B(U) V^†` for a CNOT
circuit `V` (in particular a Clifford). More generally the same holds for any two bases of
`F_{2^s}/F_2`, self-dual or not.*

**Proof.** Let `M ∈ GL_s(F_2)` be the change-of-basis matrix, `α'_i = Σ_j M_{ij}α_j`.
Then the coordinate vectors satisfy `b' = M^{-T} b`, so the two identifications
`ψ_B, ψ_{B'} : C^q → (C^2)^{⊗ s}` differ by the permutation of computational basis states
`|b⟩ ↦ |M^{T} b⟩`. Any invertible **F**<sub>2</sub>-linear permutation of computational basis
states is implementable by a CNOT circuit (Gaussian elimination), and CNOT is Clifford.
Conjugating the diagonal gate by this permutation gives the claim. ∎

**(b) THEOREM (corollary).** *For any two bases `B, B'` of `F_{2^s}/F_2`,
`|U_s⟩_B = V^† |U_s⟩_{B'}` for a CNOT circuit `V`. Consequently the number of |CCZ⟩ magic
states needed to prepare the |U<sub>s</sub>⟩ state used by the protocol (which is tied to a
fixed self-dual basis `B`) is at most*
```
C_min(s) := min over ALL bases B' of F_{2^s}/F_2 of N_CCZ(B')
          = min over M in GL_s(F_2) of #{degree-3 ANF monomials of f o M}   ( ≤ 34 for s = 10 ).
```

**Proof.** With `V = V_A` from (a), `V|+⟩^{⊗s} = 2^{-s/2}Σ_b |A^Tb⟩ = |+⟩^{⊗s}` because `A^T`
permutes **F**<sub>2</sub><sup>s</sup>. Hence
`|U_s⟩_B = θ_B(U)|+⟩^{⊗s} = V^†θ_{B'}(U)V|+⟩^{⊗s} = V^†θ_{B'}(U)|+⟩^{⊗s} = V^†|U_s⟩_{B'}`.
So: prepare `|U_s⟩_{B'}` from `|+⟩^{⊗s}` by the (Clifford) `Z`/`CZ` gates and `N_CCZ(B')`
CCZ gate-teleportation gadgets of the `B'`-decomposition, then apply the CNOT circuit
`V^†`. This uses `N_CCZ(B')` copies of |CCZ⟩ and Cliffords only, and outputs exactly the
`|U_s⟩` state the protocol needs. ∎

Even `C_min` is only an upper bound on the true CCZ-count of `θ(U)` modulo Clifford, which
is `min{ r : g_B ≡ Σ_{t=1}^{r} L_{t1}L_{t2}L_{t3} mod (deg ≤ 2) }` over **F**<sub>2</sub>-linear
forms `L`. The paper's `C` (and hence Open Question 3) restricts to the *monomial*
decomposition in an *orthonormal* basis, which is strictly more constrained.

**(c) NUMERICS — and this is the biggest number in this audition.**
Simulated annealing over `GL_s(F_2)` (`step12_gl_anneal.c`, seed 20260731, 400 restarts ×
4·10⁵ moves; independently reproduced by the Python hill-climber `step11_gl_search.py`
with a different seed and move set) gives

| `s` | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|
| self-dual minimum (exact) | 2 | 7 | 20 | 29 | **34** | ≤ 47 |
| `C_min(s)` upper bound (GL) | 2 | 5 | 8 | 12 | **16** | ≤ 26 |

An explicit `s = 10` basis achieving **16** (integer bitmasks in
`F_2[α]/(α^{10}+α^3+1)`), independently verified with the `galois` package and a full
2¹⁰-point Möbius transform (`N_Z, N_CZ, N_CCZ) = (4, 21, 16)`, rank 10, *not* self-dual):
```
681, 596, 14, 352, 781, 109, 795, 4, 64, 93
```
So **|U<sub>10</sub>⟩ can be prepared from 16 |CCZ⟩ states**, versus the 70 of the published
protocol — a factor **4.375**. This is a strict improvement on the answer to Open Question
3 itself, is basis-independent, and lowers the input error rate of the |U<sub>10</sub>⟩
states as well (fewer noisy inputs per output), so it can only help the threshold.
No matching lower bound is known (see O3).

---

## 5. Reproducibility / cross-checks

Everything is in this directory.

| file | what |
|---|---|
| `gf.py` | GF(2^s) arithmetic, trace, `f7`, `D`, `N_Z/N_CZ/N_CCZ`, self-duality test |
| `step1_verify_paper.py` | reproduces the paper's Appendix decomposition exactly |
| `step2_killtest.py` | kill tests (a),(b); brute-force check of the basis count |
| `step3_exhaustive.c` | full exhaustive histogram, `s = 5…10` |
| `step4_crosscheck.py` | **independent** recomputation with the `galois` package and a full Möbius transform of the 1024-entry truth table |
| `step5_dumpmin.c` | dumps all minimisers (`min34_s10.txt`) |
| `step6_mod4.py` | mod-4 invariant, `s = 5…12` |
| `step7_structure.py` | Frobenius orbits, normal bases |
| `step8_aut.py` | `|Aut(f,Q)|` for `s = 5…8` |
| `step9_hypotheses.py` | scalar-times-normal and tensor-product hypotheses |
| `step10_bnb.c` | branch-and-bound minimiser (independent search order) |
| `step11_gl_search.py` | `GL_s(F_2)` hill-climb (Python) |
| `step12_gl_anneal.c` | `GL_s(F_2)` simulated annealing (C) — reaches 16 for `s=10` |
| `min34_s10.txt`, `alt_poly_41b.txt`, `bnb_s11.err`, `gl_s10.txt`, `gl_s11.txt` | raw outputs |

Independent confirmations of the headline `34`:

1. **Formulation check.** The paper's own basis reproduces the paper's own printed
   decomposition, all 100 gate indices, from our formula (`step1`).
2. **Enumeration completeness.** Leaf count = 6 684 672 = the independently derived and
   independently brute-force-verified count = the number quoted in the paper.
3. **Field-representation independence.** The whole `s = 10` search rerun with the
   irreducible polynomial `x^10+x^4+x^3+x+1` (0x41b) instead of `x^10+x^3+1`: **identical
   histogram**, same min 34 with 20 minimisers, same max 86 (different explicit bases, as
   expected). Same for `s = 8` with 0x11b vs 0x11d.
4. **Different language + different algorithm.** `step4_crosscheck.py` recomputes
   `N_Z,N_CZ,N_CCZ` for the paper's basis (10/20/70) and for the optimal basis (6/22/34)
   using the `galois` library and a full 2^10-point Möbius transform — no shared code with
   the C searcher.
5. **Different search strategy.** `step10_bnb.c` (branch-and-bound with an incumbent bound,
   which explores a completely different part of the tree) returns MIN = 34 for `s = 10`
   and reproduces 2, 7, 20, 29 for `s = 6,7,8,9`.
6. **Re-verification of the 20 minimisers** in Python (`step7_structure.py`): each is
   self-dual and has `N_CCZ = 34`.

---

## 6. Obstructions (the precise walls)

**O1 — the mod-4 congruence is not a general orthogonal-group fact.**
Under a transvection `T_v(x) = x + ⟨x,v⟩v` (`v` of even weight, so `T_v ∈ O_s(F_2)`),
writing `W = supp_B(v)` and `E_{ab} = D(v,α_a,α_b)`, trilinearity of `D` and `D(v,v,·)=0`
give exactly
```
D'_{ijk} = D_{ijk} + Σ_{l ∈ {i,j,k}∩W} E_{{i,j,k}\{l}} .
```
For a *general* symmetric trilinear alternating `D` this does **not** preserve `N_3 mod 4`:
take `s = 4`, `D` supported on the single triple `{1,2,3}` (so `N_3 = 1`) and
`v = α_1+α_2+α_3+α_4`; then `E_{12}=E_{13}=E_{23}=1`, `E_{14}=E_{24}=E_{34}=0`, and one
computes `D'` supported on `{1,2,4},{1,3,4},{2,3,4}`, so `N_3' = 3 ≢ 1 (mod 4)`.
Hence any proof of Claim 6 must use a property special to `f(x) = tr(x^7)` — and I could
not find the right one. The most promising reformulation I obtained: for each pair `(i,j)`
there is a unique `z_{ij} ∈ F_q` with `D(α_i,α_j,x) = tr(z_{ij}x)`, namely
`z_{ij} = (ab(a+b))^{1/4} + (ab(a+b)(a^2+ab+b^2))^{1/2} + (ab(a+b))^2` with `a=α_i,b=α_j`,
and then `3·N_CCZ(B) = Σ_{i<j} wt_B(z_{ij})` where `wt_B` is the Hamming weight in the
basis `B`. Since `wt_B(x) ≡ tr(x) (mod 2)`, this yields `N_CCZ ≡ Σ_{i<j} D(α_i,α_j,1)
(mod 2)` — but I could not evaluate that sum invariantly, and the mod-4 statement needs
`Σ_{i<j} wt_B(z_{ij})` modulo 12.

**O2 — the general-`s` half of Open Question 3 is untouched.**
The question asks for an efficient method for general `s`. Three sub-obstructions:
(i) *No algebraic structure to exploit.* The minimisers for `s = 10` are not normal, not
scalar multiples of normal, not tensor products; their stabiliser in `O_{10}(F_2)` is
trivial; and `|Aut(f,Q)|` is 10, 72, 14, 8 for `s = 5,6,7,8` — i.e. beyond Frobenius the
symmetry is sporadic and gives no leverage. The minimum sequence 5, 2, 7, 20, 29, 34 for
`s = 5,…,10` is not obviously any nice function of `s`.
(ii) *Ill-posedness of the complexity question.* For each `s` there is exactly **one**
instance, so "is it NP-hard for general `s`?" has no literal meaning; the honest
formalisation is the family problem "given a symmetric trilinear form `D` over
**F**<sub>2</sub> and `k`, is there an orthonormal basis with support ≤ `k`?", whose
hardness I did **not** establish (I have no reduction).
(iii) *Search cost.* `|O_s(F_2)| ≈ 2^{s(s-1)/2}`; the exhaustive method of Claim 3 dies
around `s = 12`. `s = 11` (≈ 6.2·10⁸ unordered bases) is reachable by branch-and-bound;
`s ≥ 13` is not.

**O3 — no lower bound for the `GL` minimum (Claim 8).**
Minimising the CCZ count over all of `GL_s(F_2)` — let alone the true Clifford+CCZ count
— is a cubic-form-rank problem over **F**<sub>2</sub> for which I have only heuristics.
The two lower-bound routes I tried are both too weak:
(i) *Isotropic-subspace bound.* If the cubic part has `r` monomials in some basis, it
involves ≤ `3r` variables, so the coordinate subspace `W` where those vanish (dim ≥ `s−3r`)
satisfies `D|_W ≡ 0`. Hence `r ≥ (s − m)/3` with `m` the largest `D`-isotropic subspace.
But `m ≥ 5` already for `s = 10`: `tr_{F_1024/F_2}` vanishes identically on the subfield
`F_32` (because `[F_1024 : F_32] = 2` is even, so `tr_{F_1024/F_2}|_{F_32} = 2·Tr_{F_32/F_2} = 0`),
so `f|_{F_32} ≡ 0`. This gives only `r ≥ 2` against the observed 16.
(ii) *Counting.* `|GL_{10}(F_2)| ≈ 2^{99}` versus `2^{120}` cubic forms gives `r ≳ 4`.
So a rigorous lower bound on `C_min(10)` — even `C_min(10) ≥ 10` — is the single most
valuable missing piece, and I have no idea how to get it.

---

## 7. Verdict

**PARTIAL** (bordering on STRONG for the `s = 10` half).

* The concrete number Open Question 3 asks for is determined (34), with a factor-2.06
  operational improvement to the published protocol, verified six independent ways.
* A strictly better, basis-free improvement is proved achievable: 16 |CCZ⟩ states instead
  of 70 (factor 4.375), with a complete proof of the reduction (Claim 8) and an explicit
  independently-verified certificate.
* Structural results with complete proofs: Claims 1, 2, 5, 7, 8(a),(b). Claim 4 refutes the
  natural algebraic conjecture that the dossier's attack was built on.
* Against: the headline is a *finite computation*, not an *analytic* determination, which
  is literally what the question asks ("How can we **analytically** determine…"); the
  general-`s` half is untouched; Claim 6 (the one clean would-be theorem) is unproved; and
  there is no lower bound at all for the `GL` minimum.

---

## 8. Path to 10 pages

| piece | status | remaining difficulty |
|---|---|---|
| Setup, Claim 1 (objective = ANF cubic part), Claim 2 (basis count) | done, full proofs | none (≈2 pp) |
| Claim 3: exhaustive `s ≤ 10`, table, explicit optimal basis + decomposition | done | none (≈2 pp); add a machine-checkable certificate |
| Claim 4: normal bases are not extremal, with the `Z_s`-orbit divisibility proof | done | none (≈1 p) |
| Claim 5: tensor-product self-dual bases | done | extend to a general-`s` construction giving an explicit `N_CCZ` upper bound — **medium** (this is the most promising route to a general-`s` theorem) |
| Claim 6: `N_CCZ ≡ s (mod 4)` | conjecture + proof for `s ≤ 10` | **hard**; needs a genuinely new identity for `tr(x^7)` (see O1). Estimated 1–2 weeks of focused work; would be the paper's theoretical centrepiece |
| Claim 8(a),(b): Clifford-equivalence reframing | done, full proofs | none (≈1 p) |
| Claim 8(c): `C_min(10) ≤ 16` with certificate | done, verified | none (≈1 p); worth pushing the annealer harder and trying exact methods for `s ≤ 8` |
| Lower bound on `C_min` | not started | **hard** (O3); the highest-value open piece |
| `s = 11, 12` self-dual values by branch-and-bound | `s = 11` at ≤ 47, running | **easy–medium** (CPU) |
| NP-hardness of the generalised basis-selection problem | not started | **hard**, and possibly not needed if Claim 8 carries the paper |

**Minimum viable 10-page paper (achievable now):** Claims 1–5, 7, 8 + the `s ≤ 11` table +
Claim 6 as a stated conjecture. That is an honest, complete, checkable paper that answers
the `F_1024` half of a Nature-Physics open question, gives a 4.4× constant-factor
improvement to the only constant-overhead distillation protocol, and refutes the obvious
algebraic guess. The weakness for QIP is that the two headline numbers rest on computer
search (exhaustive for 34, heuristic for 16) rather than theory; the programme committee
may read it as "a computer search with a nice reframing". The upgrade paths with the best
theory-to-effort ratio, in order: (1) Claim 6, a clean congruence theorem; (2) any lower
bound on `C_min`; (3) a general-`s` construction from Claim 5 with an explicit
`N_CCZ = O(s^2)` bound.
