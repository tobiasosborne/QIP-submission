# `qldpc-ft-2` — final result dossier

**How many `|CCZ⟩` magic states does the constant-overhead distillation protocol really need?**

Target of the attack: **Open Question 3** of A. Wills, M.-H. Hsieh, H. Yamasaki,
*Constant-Overhead Magic State Distillation*, arXiv:2408.07764 (Nature Physics, 2025).

Everything below is either a **THEOREM** (complete proof written out here) or **NUMERICS**
(saved, reproducible script named, with the honest scope of the computation stated). Nothing
is a sketch. All scripts and raw outputs are in this directory; all seeds are fixed.

---

## 0. Headline

Let `q = 2^s`, `tr : F_q → F_2` the absolute trace, and

> `U = U_1^{(7)} = Σ_{γ∈F_q} exp[iπ · tr(γ^7)] |γ⟩⟨γ|`

the transversal non-Clifford gate of the protocol (arXiv:2408.07764, Lemma at line 993; valid
for `s ≥ 5`). Fixing a self-dual basis identifies the `2^10`-dimensional qudit with 10 qubits
and turns `U` into a diagonal 10-qubit gate `θ(U)`; the protocol consumes **`C` copies of
`|CCZ⟩` per `|U_10⟩`**, where `C` is the number of `CCZ` factors of `θ(U)`. The paper exhibits
`C = 70` and notes `1 ≤ C ≤ 120`.

**Result 1 (main, THEOREM + certificate).** `|U_10⟩` — the *exact* state the protocol consumes,
in the paper's *own* self-dual basis — can be prepared from **8 `|CCZ⟩` states and Clifford
gates**. Certified end-to-end on the full 1024-dimensional state vector with **max amplitude
error exactly 0** (`step19_certify_chow.py`). Against the published 70 this is a factor
**8.75**, and by the paper's own error analysis it divides the overhead constant by 8.75 and
multiplies its threshold lower bound by 8.75.

**Result 2 (THEOREM, exhaustive).** The literal answer to Open Question 3 for `F_1024`:
over all **6 684 672** self-dual bases of `F_1024/F_2`,
`min_B N_CCZ(B) = 34`, attained by exactly 20 bases; `max = 86`; full histogram below. (The
source itself nominates this exhaustive search as the available route; we say so.)

**Result 3 (THEOREM — the new mathematics).** A rigorous **lower** bound, the ingredient that
was missing everywhere. For every basis `B` of `F_{2^s}/F_2` whatsoever,

> `N_CCZ(B) ≥ s·(s−4)/6`  (`s` even), `≥ s·(s−3)/6` (`s` odd),

so `C_min(s) := min_B N_CCZ(B) = Ω(s²)`; in particular `C_min(10) ≥ 10`, and
`C_min(5) = C_min(6) = 2`, `C_min(7) = 5` **exactly** (matching upper bounds). Consequently
**8 < 10 ≤ C_min(10)**: the 8-`CCZ` circuit of Result 1 is *provably unreachable by any change
of basis*, self-dual or not — i.e. the optimisation Open Question 3 poses is strictly weaker
than the physically relevant one, and this is now a theorem rather than an observation.

**Result 4 (THEOREM).** `N_CCZ(B) ≡ s (mod 2)` for **every** self-dual basis and **every**
`s ≥ 2`. This is the previously-empirical half of the mod-4 congruence, now proved for all `s`,
by an identity that consumes `f = tr(x^7)` and self-duality specifically. The mod-4 refinement
remains a conjecture (exhaustively true for `5 ≤ s ≤ 10`, sampled to `s = 16`).

**Result 5 (THEOREM).** Self-dual *normal* bases — the natural algebraic candidates, and the
family the paper's own example belongs to — are **not** optimal: `10 | N_CCZ` for every one of
them, so none can attain 34.

---

## 1. What changed since the audition

| # | change | why |
|---|---|---|
| 1 | **Headline reframed.** Lead with the basis-free `|CCZ⟩` count for `|U_10⟩`; present `34` as the exact answer to the literal question and state explicitly that the source nominates the exhaustive search itself. The phrase "this is literally the number Open Question 3 asks for" is deleted. | both refuters; judge's marching order |
| 2 | **`16 → 8`.** The audition minimised the number of degree-3 *monomials* over bases. The right object is the number of *products of three linear forms* (the Chow / CP rank of the cubic part), which is what a `CNOT+CCZ` circuit actually realises. New search `step18_chow.c` + certifier `step19_certify_chow.py`: **8**, verified on the full state vector with zero error. | new |
| 3 | **First rigorous lower bounds anywhere in this problem.** Theorem 9 (kernel polynomial) ⇒ Theorem 10 (`C_min(s) ≥ s(s−4)/6`) ⇒ `C_min(10) ≥ 10`, `C_min(5)=C_min(6)=2`, `C_min(7)=5` exactly, `C_min(s)=Ω(s²)`. Theorem 12 (substitution method) ⇒ `R_3(s) ≥ κ(s)`, `κ(10)=4`. Obstruction O3 of the audition is closed. | priority gap (1) |
| 4 | **Claim 6 half-proved for all `s`.** Theorem 6: `N_CCZ ≡ s (mod 2)` for every self-dual basis, all `s ≥ 2`, via `R = Σ_i tr(α_i^5) = ` trace of the `F_2`-linear operator `x ↦ x^4` `= 0`. Uses `tr(x^7)` and self-duality essentially; is *not* a formal fact. | priority gap (2) |
| 5 | **O1's "most promising reformulation" deleted.** Refuter 2 is right that the mod-2 chain collapses to `N ≡ 3N (mod 2)`. Only `3·N_CCZ = Σ_{i<j} wt_B(z_{ij})` (an identity in `Z`) has content; it is retained and used. | refuter 2 |
| 6 | **O3(ii)'s counting bound deleted** as invalid for a named form. | both refuters |
| 7 | **Arithmetic fixed**: `6+32+288+4608+130560+6684672 = 6 820 166` (was 6 820 156). | both refuters |
| 8 | **`s = 11` column relabelled** `≤ 47`; the branch-and-bound never terminated (`bnb_s11.txt` is 0 bytes). | refuter 2 |
| 9 | **Independent-check count corrected** from "six" to **three** (§10). The alternate-polynomial rerun and `step10_bnb` are code checks, not independent confirmations. | refuter 1 |
| 10 | **`step11_gl_search.py` fixed**: different seed (31415926 vs step12's 20260731), tracks the best value inside each anneal rather than the value it ends on, and writes `gl_step11_out.txt`. Refuter 1's different-seed rerun of `step12` is also cited. | refuter 1 |
| 11 | **Threshold claim earned, not asserted** (§9), using refuter 2's single-qudit-error argument plus the explicit dependence `ζ = Cn`, `p_th ≥ liminf 1/(C·2^{…})` in the source. | both refuters |
| 12 | **`polys[14]` replaced** (`x^14+x^5+x^3+1` was reducible) and a **real Rabin irreducibility test** installed as a hard guard in `step10_bnb.c` and `step12_gl_anneal.c`; every polynomial in every table audited (`step17_growth.py`). | refuter 2 |
| 13 | **`|Aut|`, "uniformly-random", `M^T`/`M^{−T}`, "empty"/"different"** wording all corrected. | refuters, minor |
| 14 | **Openness re-swept** including the full Semantic Scholar citation list and a topical literature search; the adjacent literature on Toffoli-count minimisation (arXiv:2602.15285, AlphaTensor-Quantum) is now cited and its bearing stated honestly (§12). | both refuters |

---

## 2. Setup

`q = 2^s`, `F_q = F_2[α]/(p(α))`; for `s = 10` the paper's `p(x) = x^10+x^3+1`.
`tr(x) = Σ_{r=0}^{s-1} x^{2^r}` is the absolute trace, `f(x) := tr(x^7) : F_q → F_2`.
A basis `B = (α_0,…,α_{s−1})` of `F_q/F_2` is **self-dual** if `tr(α_iα_j) = δ_{ij}`.
`B` fixes the isomorphism `|β = Σ_i b_iα_i⟩ ↔ ⊗_i |b_i⟩` and hence the `s`-qubit diagonal
`±1` gate `θ_B(U)`. Write

* `g_B(b) := f(Σ_i b_iα_i)`, a Boolean function on `F_2^s`;
* `a_S(B) ∈ F_2` its algebraic-normal-form (ANF) coefficients,
  `N_k(B) := #{S : |S| = k, a_S = 1}`, `N_Z = N_1`, `N_CZ = N_2`, `N_CCZ = N_3`;
* `|U_s⟩ := θ_B(U)|+⟩^{⊗s}` (main.tex lines 1288, 1394) — the state the protocol distils.

The paper's §"CCZ Conversion" (line 1447 ff.) states that the decomposition of `θ(U)` into
`Z`/`CZ`/`CCZ` is unique and that `C = N_CCZ` copies of `|CCZ⟩` are consumed per `|U_s⟩`.

> **Correction to the problem dossier (retained from the audition, confirmed by both refuters).**
> The relevant tensor is *not* `tr(α_iα_jα_k)` (the polarisation of `tr(x^3)`, whose gate the
> paper proves is Clifford, so its cubic part vanishes identically); it is the polarisation of
> `tr(x^7)`, defined in Theorem 1.

---

## 3. Theorem 1 — the objective, exactly

**Theorem 1.** *For every basis `B` of `F_q/F_2` (self-dual or not):*

1. *`deg g_B ≤ 3`; in particular `θ_B(U)` contains no `C^kZ` gate with `k ≥ 3`.*
2. *`a_{\{i,j,k\}}(B) = D(α_i,α_j,α_k)` where*
   `D(a,b,c) := f(a+b+c)+f(a+b)+f(a+c)+f(b+c)+f(a)+f(b)+f(c)`.
3. *`D` is the symmetric `F_2`-trilinear form* `D(a,b,c) = Σ_{σ∈S_3} tr(σ_1σ_2^2σ_3^4)`,
   *it vanishes whenever two arguments coincide, and*
   `D(a,b,c) = tr(a^4bc(b+c) + b^4ca(c+a) + c^4ab(a+b)) = tr(abc·[ab(a+b)^2+bc(b+c)^2+ca(c+a)^2])`.

**Proof.** (1) `x ↦ x`, `x ↦ x^2`, `x ↦ x^4` are `F_2`-linear on `F_q`, so for `b_i ∈ F_2`
(using `b_i^{2^r} = b_i`)
`(Σ_i b_iα_i)^7 = (Σ b_iα_i)(Σ b_iα_i)^2(Σ b_iα_i)^4 = Σ_{i,j,k} b_ib_jb_k α_iα_j^2α_k^4`.
Applying the `F_2`-linear map `tr`,
`g_B(b) = Σ_{i,j,k} b_ib_jb_k · t_{ijk}`, `t_{ijk} := tr(α_iα_j^2α_k^4)`,   (★)
a polynomial of degree ≤ 3 over `F_2`; reduction modulo `b_i^2 = b_i` to the ANF cannot raise
the degree. A diagonal `s`-qubit `±1` gate equals `Π_S (C^{|S|−1}Z)_S^{a_S}` with `a_S` the ANF
coefficients of its phase function, and this decomposition is unique (the reference the paper
itself cites, Houshmand et al.), so "degree ≤ 3" is exactly "no `C^kZ` with `k ≥ 3`".

(2) Möbius inversion of the ANF: `a_S = Σ_{T⊆S} g_B(1_T)` and `g_B(1_T) = f(Σ_{i∈T}α_i)`; for
`|S| = 3` this is the displayed seven-term expression (`f(0) = 0`).

(3) From (★), the coefficient of the squarefree monomial `b_ib_jb_k` (`i,j,k` distinct) is
`Σ_{σ∈S_3} t_{σ(i)σ(j)σ(k)} = Σ_{σ∈S_3} tr(σ_1σ_2^2σ_3^4)`, which by (2) equals the Möbius
expression; this proves the two descriptions agree. Setting `b = a` in the Möbius form gives
`D(a,a,c) = f(c)+f(0)+f(a+c)+f(a+c)+f(a)+f(a)+f(c) = 0`. Grouping the six terms by which
argument carries the exponent 4 gives `D = tr(a^4bc(b+c)+b^4ca(c+a)+c^4ab(a+b))`; factoring
`abc` out of each summand and using the characteristic-2 identity `a^3b+ab^3 = ab(a+b)^2` gives
the last form. ∎

*Verification.* `step1_verify_paper.py` recomputes the entire `Z`/`CZ`/`CCZ` list of the paper's
Appendix from (2) for the paper's basis: 10 `Z`, 20 `CZ`, 70 `CCZ`, index sets identical, no
degree-≥4 term. Both refuters reproduced this from the TeX with independent code.

**Notation used throughout.** For `a,b ∈ F_q` let `z_{ab} ∈ F_q` be the unique element with
`D(a,b,x) = tr(z_{ab}x)` for all `x` (it exists and is unique because `tr(xy)` is a
nondegenerate pairing). Explicitly
`z_{ab} = (ab(a+b))^{1/4} + (a^4b+ab^4)^{1/2} + (ab(a+b))^2`,   (Z)
where `y^{1/2} := y^{2^{s−1}}`, `y^{1/4} := y^{2^{s−2}}`. Both refuters verified (Z)
numerically; it is re-derived in the proof of Theorem 9 below.

---

## 4. Theorem 2 — the search space

**Theorem 2.** *Let `M(m)` be the number of **ordered** orthonormal bases of an `m`-dimensional
non-alternating nondegenerate symmetric bilinear space over `F_2`. Then `M(1) = 1` and
`M(m) = (2^{m−1} − [m odd])·M(m−1)` for `m ≥ 2`. Hence the number of **unordered** self-dual
bases of `F_{2^s}/F_2` is `M(s)/s!` = 1, 1, 2, 6, 32, 288, 4608, 130560, **6 684 672** for
`s = 2,…,10`. Moreover every self-dual basis satisfies `tr(α_i) = 1` for all `i` and
`Σ_i α_i = 1`.*

**Proof.** `Q(x,y) := tr(xy)` is symmetric and nondegenerate (`tr` is onto, `F_q` a field), and
a self-dual basis is exactly a `Q`-orthonormal basis. `Q(x,x) = tr(x^2) = tr(x)` is
`F_2`-*linear* in `x`, so by nondegeneracy there is a unique `e` with `Q(x,x) = Q(x,e)` for all
`x`; from `tr(x) = tr(x·1)` we get `e = 1 ≠ 0`, so the form is non-alternating.

`tr(α_i) = tr(α_i^2) = tr(α_iα_i) = 1` by self-duality. Writing `x = Σ_i c_iα_i` with
`c_i = tr(xα_i)` gives `tr(x) = Σ_i c_i tr(α_i) = Σ_i c_i`, hence
`Q(x,Σ_jα_j) = Σ_j tr(xα_j) = tr(x) = Q(x,1)` for all `x`, so `Σ_jα_j = 1`.

Recursion. Let `(W,Q)` be `m`-dimensional non-alternating nondegenerate with distinguished
`e_W ≠ 0`. A first basis vector `v` must satisfy `Q(v,v) = 1`, i.e. `Q(v,e_W) = 1`: exactly
`2^{m−1}` such `v`. Since `Q(v,v) = 1`, `W = ⟨v⟩ ⊥ v^⊥` with `dim v^⊥ = m−1` and `Q|_{v^⊥}`
nondegenerate; it is alternating iff `e_W ∈ (v^⊥)^⊥ = ⟨v⟩` iff `v = e_W`. An alternating space
of dimension `m−1 ≥ 1` has no orthonormal basis; two non-alternating nondegenerate spaces of
the same dimension over `F_2` are isometric, so the number of completions depends only on
`m−1`. Hence `M(m) = (2^{m−1} − [Q(e_W,e_W) = 1])·M(m−1)`, and `Q(e_W,e_W) = m mod 2` in any
orthonormal basis. For `m = 1` the complement is 0-dimensional and the exclusion does not
apply. Finally `N_CCZ` depends only on the *set* `B` (it is a sum over unordered triples) and
all `s!` orderings of a self-dual basis are self-dual, so the relevant count is `M(s)/s!`. ∎

*Verification.* `step2_killtest.py` brute-force enumerates unordered self-dual bases for
`s ≤ 7` (1,1,2,6,32,288); the `s = 10` value 6 684 672 is the number the paper itself quotes
(Jungnickel–Menezes–Vanstone) and is exactly the leaf count of the enumerator of Theorem 3.
Both refuters reproduced the whole sequence with independent enumerators.

---

## 5. Theorem 3 — the exact answer for `F_1024` (Open Question 3, literal reading)

**Theorem 3 (computer-assisted, exhaustive).** *Over all 6 684 672 self-dual bases `B` of
`F_1024/F_2`,*

> **`min_B N_CCZ(B) = 34`**, attained by exactly **20** bases; **`max_B N_CCZ(B) = 86`**.

*The full distribution is*

| `N_CCZ` | 34 | 38 | 42 | 46 | 50 | 54 | 58 | 62 | 66 | 70 | 74 | 78 | 82 | 86 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #bases | 20 | 520 | 7 700 | 70 590 | 368 754 | 1 065 540 | 1 790 010 | 1 797 260 | 1 087 790 | 397 288 | 86 770 | 11 430 | 940 | 60 |

*(the entries sum to 6 684 672). Every minimiser has `(N_Z,N_CZ,N_CCZ) ∈ {(6,22,34),(7,21,34)}`
(ten of each), so `N_Z+N_CZ+N_CCZ = 62` for all 20.*

**Proof.** Exhaustive enumeration (`step3_exhaustive.c`). The program performs a depth-first
search over strictly increasing tuples `β_0 < β_1 < … < β_{s−1}` of field elements subject to
`tr(β_i) = 1` and `tr(β_iβ_j) = 0` for `i ≠ j` — i.e. over unordered self-dual bases — and
evaluates `D` by the seven-term Möbius formula of Theorem 1(2). Completeness and
duplicate-freeness: increasing tuples cannot repeat a set, and the only pruning used
(line 78 of `step3_exhaustive.c`: `avail ≥ S−depth−1`, i.e. at least as many surviving candidate
elements as unfilled slots) is a *necessary* condition for completing the prefix, so the search
can only ever under-count leaves, never over-count; since the leaf count is exactly 6 684 672 = `M(10)/10!` (Theorem 2,
independently proved and independently brute-force-verified for `s ≤ 7`, and independently
quoted by the source), the enumeration is complete. The table is the output. ∎

**Explicit optimal basis** (in the paper's field `F_2[α]/(α^{10}+α^3+1)`, integer bitmasks,
bit `r` = coefficient of `α^r`):

```
β0=136  β1=220  β2=242  β3=421  β4=655  β5=705  β6=749  β7=903  β8=920  β9=958
```
i.e. `β_0 = α^3+α^7`, `β_1 = α^2+α^3+α^4+α^6+α^7`, `β_2 = α+α^4+α^5+α^6+α^7`,
`β_3 = 1+α^2+α^5+α^7+α^8`, `β_4 = 1+α+α^2+α^3+α^7+α^9`, `β_5 = 1+α^6+α^7+α^9`,
`β_6 = 1+α^2+α^3+α^5+α^6+α^7+α^9`, `β_7 = 1+α+α^2+α^7+α^8+α^9`,
`β_8 = α^3+α^4+α^7+α^8+α^9`, `β_9 = α+α^2+α^3+α^4+α^5+α^7+α^8+α^9`,
with decomposition (qubit `r+1` ↔ `β_r`)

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

A referee can check `min ≤ 34` by hand from the paper alone. Both refuters verified this
certificate index-for-index with independent code.

**Exhaustive self-dual minima for smaller `s`** (`step3_exhaustive.c`; independently reproduced
by both refuters):

| `s` | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| #self-dual bases | 6 | 32 | 288 | 4 608 | 130 560 | 6 684 672 |
| `min N_CCZ` | 5 | 2 | 7 | 20 | 29 | **34** |
| `max N_CCZ` | 5 | 18 | 23 | 40 | 57 | 86 |
| `C(s,3)` | 10 | 20 | 35 | 56 | 84 | 120 |

For `s = 11` the branch-and-bound (`step10_bnb.c`) **did not terminate**; the best self-dual
basis it found has `N_CCZ = 47`, so the honest statement is `min ≤ 47` for `s = 11`
(certificate in `bnb_s11.err`, verified self-dual with `N_CCZ = 47` by refuter 2).

> **Framing, stated plainly.** Open Question 3 reads: *"How can we **analytically determine**
> the isomorphism … which leads to the decomposition … containing the smallest number of CCZ
> gates? In the case of `F_q` for `q = 2^s` with fixed `s = 10`, **we may be able to try an
> exhaustive search of all the self-dual bases**, but can we efficiently identify the optimal
> solution for general `s`?"* Theorem 3 executes the route the authors themselves nominate, and
> settles the `s = 10` number. The "analytically determine" and "general `s`" halves are **not**
> resolved here; Theorem 5 below is evidence that the analytic half is genuinely hard, and
> §8 gives the first `Ω(s²)` lower bound for general `s`.

---

## 6. Theorem 4 (tensor products) and Theorem 5 (normal bases are not optimal)

**Theorem 4.** *Let `s = s_1s_2` with `gcd(s_1,s_2) = 1`, so `K_1 = F_{2^{s_1}}` and
`K_2 = F_{2^{s_2}}` are subfields of `L = F_{2^s}`. If `(u_i)` is a self-dual basis of `K_1/F_2`
and `(w_j)` is a self-dual basis of `K_2/F_2`, then `(u_iw_j)_{i,j}` is a self-dual basis of
`L/F_2`.*

**Proof.** For `y ∈ K_2`, `Tr_{L/K_1}(y) = Σ_{r=0}^{s_2−1} y^{2^{s_1 r}}`; since `y^{2^{s_2}} = y`
and `gcd(s_1,s_2) = 1`, the exponents `s_1r mod s_2` run over all residues, so
`Tr_{L/K_1}(y) = Tr_{K_2/F_2}(y) ∈ F_2`. Hence for `x ∈ K_1`, `y ∈ K_2`,
`tr_{L/F_2}(xy) = Tr_{K_1/F_2}(Tr_{L/K_1}(xy)) = Tr_{K_1/F_2}(x·Tr_{L/K_1}(y))
= Tr_{K_1/F_2}(x)·Tr_{K_2/F_2}(y)`, using `K_1`-linearity of `Tr_{L/K_1}` and then that
`Tr_{L/K_1}(y) ∈ F_2`. Applying this with `x = u_iu_k`, `y = w_jw_l` gives
`tr((u_iw_j)(u_kw_l)) = δ_{ik}δ_{jl}`; the `s_1s_2` products are orthonormal, hence independent,
hence a basis. ∎

*Numerics.* For `s = 10 = 2·5` there is 1 self-dual basis of `F_4` and 6 of `F_32`, giving 6
tensor-product self-dual bases of `F_1024`: five have `N_CCZ = 62`, one (the one built on the
normal self-dual basis of `F_32`) has 70. So the construction beats the paper's 70 but is far
from 34. (`step9_hypotheses.py`; reproduced by both refuters. Trap: one must use the *subfield's
own* trace — `tr_{F_1024/F_2}` vanishes identically on `F_32`.)

**Theorem 5.** *`F_1024` has exactly 4 self-dual normal bases as sets, namely the Frobenius
orbits of `136, 137, 218, 219`; all four have `N_CCZ = 70`, and the paper's own example basis
is one of them (the orbit of `137`). None of the 20 minimisers of Theorem 3 is normal; they form
two Frobenius orbits of length 10, with trivial stabiliser, and no minimiser is a scalar
multiple of a Frobenius-stable set. Moreover — with no computation — `10 | N_CCZ(B)` for **every**
self-dual normal basis `B` of `F_1024`, so no normal basis can attain 34.*

**Proof.** The divisibility, which is the part that matters: `tr(x^{14}) = tr((x^7)^2) = tr(x^7)`,
so `f∘Frob = f` and hence `D(a^2,b^2,c^2) = D(a,b,c)`. A normal basis is a single Frobenius
orbit `(β^{2^r})_{r=0}^{9}`, so `Frob` acts on the index set as the 10-cycle `r ↦ r+1`, and the
support of `D` in that basis is invariant under the induced action of `Z_10` on 3-subsets of
`Z_10`. A subgroup of order `d | 10` stabilising a 3-subset must satisfy `d | 3`, so `d = 1`:
every orbit has size exactly 10 and `10 | N_CCZ`. Since `34 ∤ 10Z`, no self-dual normal basis is
optimal. The enumeration of the four normal self-dual bases and the statements about the 20
minimisers are the finite computations in `step7_structure.py`, `step9_hypotheses.py`. ∎

*Remark.* `s = 10 ≡ 2 (mod 4)`, so self-dual normal bases do exist (Lempel–Weinberger); this is
therefore a genuine test of the natural conjecture, and it fails. Both refuters independently
reproduced the four orbits, the value 70, and the divisibility argument; refuter 2 calls the
argument "the nicest piece of mathematics in the document".

---

## 7. Congruence invariants

**Theorem 6 (NEW).** *For every self-dual basis `B` of `F_{2^s}/F_2` and every `s ≥ 2`,*

> **`N_CCZ(B) ≡ s (mod 2)`.**

**Proof.** Write `t_{ijl} = tr(α_iα_j^2α_l^4)` as in (★) and split the full sum by coincidence
pattern:
`Σ_{i,j,l∈[s]} t_{ijl} = A + P + Q`, where
`A = Σ_i t_{iii}`, `P = Σ_{i≠j}(t_{iij}+t_{iji}+t_{jii})`, `Q = Σ_{i,j,l pairwise distinct} t_{ijl}`.

*(a) The full sum.* By multilinearity and `Σ_iα_i = 1` (Theorem 2),
`Σ_{i,j,l} t_{ijl} = tr((Σ_iα_i)(Σ_jα_j)^2(Σ_lα_l)^4) = tr(1) = s mod 2`.

*(b) `Q ≡ N_CCZ`.* By Theorem 1(3), `D(α_i,α_j,α_l) = Σ_{σ∈S_3} t_{σ(i)σ(j)σ(l)}`, so
`Q = Σ_{i<j<l} D(α_i,α_j,α_l) ≡ N_3(B) = N_CCZ(B) (mod 2)`.

*(c) `P ≡ A + R` with `R := Σ_i tr(α_i^5)`.* Here self-duality enters. Because
`tr(y) = tr(y^{2^m})` for every `m`, and using `Σ_jα_j = 1`:

* `t_{iij} = tr(α_i^3α_j^4)`. Raise the argument to the power `2^{s−2}` (which leaves `tr`
  unchanged): `(α_i^3α_j^4)^{2^{s−2}} = u_iα_j^{2^s} = u_iα_j` with `u_i := (α_i^3)^{2^{s−2}}`,
  so `tr(α_i^3α_j^4) = tr(u_iα_j)` and `u_i^4 = α_i^3`. Hence
  `Σ_{j≠i} t_{iij} = tr(u_i·1) + tr(u_iα_i) = tr(u_i^4) + tr((u_iα_i)^4) = tr(α_i^3) + tr(α_i^7)`.
* `t_{iji} = tr(α_i^5α_j^2)`. Raising to `2^{s−1}`, `= tr(v_iα_j)` with `v_i^2 = α_i^5`, so
  `Σ_{j≠i} t_{iji} = tr(v_i) + tr(v_iα_i) = tr(α_i^5) + tr(α_i^7)`.
* `t_{jii} = tr(α_i^6α_j)`, so directly `Σ_{j≠i} t_{jii} = tr(α_i^6) + tr(α_i^7)
  = tr(α_i^3) + tr(α_i^7)` (using `tr(y^2) = tr(y)`).

Summing over `i`: `P = 2Σ_i tr(α_i^3) + Σ_i tr(α_i^5) + 3A ≡ A + R (mod 2)`.

*(d) `R = 0` for `s ≥ 2`.* `R = Σ_i tr(α_i^4·α_i)`. By self-duality every `x ∈ F_q` expands as
`x = Σ_j tr(xα_j)α_j`; applying this to `x = α_i^4` shows that the matrix of the `F_2`-linear
operator `Φ : x ↦ x^4` in the basis `B` is `M_{ij} = tr(α_i^4α_j)`. Therefore
`R = Σ_i M_{ii} = Tr(Φ) mod 2`, the *matrix trace* of `Φ`, which is basis-independent. Evaluate
it in a normal basis `(β^{2^r})_{r=0}^{s−1}` of `F_{2^s}/F_2` (one exists for every `s`, by the
normal basis theorem): `Φ(β^{2^r}) = β^{2^{r+2}}`, so `Φ` permutes that basis by `r ↦ r+2 mod s`
and its matrix trace equals `#{r : r ≡ r+2 (mod s)}`, which is `s` if `s | 2` and `0` otherwise.
In both cases `R ≡ 0 (mod 2)` for `s ≥ 2`.

Combining, `s ≡ A + P + Q ≡ A + (A+R) + Q ≡ R + Q ≡ Q ≡ N_CCZ (mod 2)`. ∎

*Why this is not a formal fact.* Step (c) uses the exponent 7 = 1+2+4 three times, in the guise
of `u_i^4α_i^4 = α_i^7`, `v_i^2α_i^2 = α_i^7` and `α_i^6·α_i = α_i^7`; step (d) uses
self-duality twice (once for `Σα_i = 1`, once for the matrix representation). The result is
false for a general symmetric trilinear form and orthonormal basis (see O1 below).

**Theorem 7 (unconditional parity of the total gate count).** *For every self-dual basis,*
`N_Z(B) + N_CZ(B) + N_CCZ(B) ≡ s (mod 2)`.

**Proof.** `Σ_{S⊆[s]} a_S ≡ Σ_S Σ_{T⊆S} g_B(1_T) = Σ_T g_B(1_T)·2^{s−|T|} ≡ g_B(1,…,1) (mod 2)`,
since `2^{s−|T|}` is even unless `T = [s]`. By Theorem 1 there are no terms of degree ≥ 4, and
`a_∅ = g_B(0) = f(0) = 0`, so the left side is `N_Z+N_CZ+N_CCZ`. By Theorem 2, `Σ_iα_i = 1`, so
`g_B(1,…,1) = f(1) = tr(1) = s mod 2`. ∎

**Corollary 7.1 (NEW).** *For every self-dual basis, `N_Z(B) + N_CZ(B) ≡ 0 (mod 2)`.*
(Subtract Theorem 6 from Theorem 7. Data: all 20 minimisers have `6+22 = 28` or `7+21 = 28`;
the paper's basis has `10+20 = 30`.)

**Conjecture 1 (the mod-4 refinement; open).** *For every self-dual basis of `F_{2^s}/F_2` with
`s ≥ 5`, `N_CCZ(B) ≡ s (mod 4)`.*

**Status.** A **theorem for `5 ≤ s ≤ 10`**: the exhaustive histograms of Theorem 3 show that
each of the `6+32+288+4608+130560+6684672 = 6 820 166` self-dual bases satisfies it (e.g.
`s = 10`: every value lies in `{34,38,…,86} ⊂ 2+4Z`). **NUMERICS beyond**: refuter 2 sampled
~8 500 further random self-dual bases at `s = 11,…,16` (two different field polynomials at
`s = 11`) with no violation; `step6_mod4.py` reproduces this at `s = 11,12`. It is **false at
`s = 2` (`N = 0`) and `s = 3` (`N = 1`)** and true at `s = 4` (`N = 4`), so any proof must
genuinely consume `s ≥ 5` and cannot be formal.

By Theorem 6 and the elementary identity `n ≡ (n mod 2) + 2·binom(n,2) (mod 4)`, Conjecture 1 is
**equivalent** to the single statement

> `binom(N_CCZ(B),2) ≡ binom(s,2) (mod 2)` for every self-dual basis, `s ≥ 5`,

i.e. to a statement about *pairs* of support triples. This is the precise remaining gap.

**Obstruction O1 (what a proof may not do).** Under a transvection `T_v(x) = x + ⟨x,v⟩v`
(`v` of even weight, so `T_v ∈ O_s(F_2)`), writing `W = supp_B(v)` and `E_{ab} = D(v,α_a,α_b)`,
trilinearity and `D(v,v,·) = 0` give exactly
`D'_{ijk} = D_{ijk} + Σ_{l∈{i,j,k}∩W} E_{\{i,j,k\}∖\{l\}}`.
For a general alternating symmetric trilinear form this does **not** preserve `N_3 mod 4`: take
`s = 4`, `D` supported on the single triple `{1,2,3}` and `v = α_1+α_2+α_3+α_4`; then `D'` is
supported on `{1,2,4},{1,3,4},{2,3,4}` and `N_3 : 1 → 3`. (Verified by both refuters.) So a
proof must use `f = tr(x^7)` specifically — as Theorem 6 does.

**What is *not* available (deleted from the audition).** The audition's "most promising
reformulation" of Conjecture 1 is vacuous and has been removed: from
`3·N_CCZ = Σ_{i<j} wt_B(z_{ij})` (an identity in `Z`; each support triple is counted three
times, using `D(a,b,a) = 0`) and `wt_B(x) ≡ tr(x) (mod 2)` one gets
`N_CCZ ≡ Σ_{i<j} D(α_i,α_j,1) (mod 2)`; but `1 = Σ_kα_k`, so the right-hand side is
`Σ_{i<j}Σ_k D_{ijk} = 3N_CCZ`, and the "conclusion" is `N ≡ 3N (mod 2)` — true for every
integer. Only the integer identity `3·N_CCZ = Σ_{i<j} wt_B(z_{ij})` has content; it is used
below.

---

## 8. The two optimisation problems, and the upper bound `8`

### 8.1 Which quantity is operationally relevant

**Theorem 8.** *Let `B, B'` be any two bases of `F_{2^s}/F_2`, `M ∈ GL_s(F_2)` the
change-of-basis matrix. Then:*

*(a) `θ_{B'}(U) = V θ_B(U) V^†` for a CNOT circuit `V` (hence a Clifford).*

*(b) `V|+⟩^{⊗s} = |+⟩^{⊗s}`, hence `|U_s⟩_B = V^†|U_s⟩_{B'}`. Consequently the number of
`|CCZ⟩` states needed to prepare the protocol's `|U_s⟩` is at most*
```
C_min(s) := min over ALL bases B' of F_{2^s}/F_2 of N_CCZ(B')
          = min over M ∈ GL_s(F_2) of #{degree-3 ANF monomials of f∘M}.
```

*(c) More is true, and this is the operationally correct object. Suppose the cubic part of
`g_B` equals `Σ_{t=1}^{r} L_{t1}L_{t2}L_{t3}` modulo terms of degree ≤ 2, where each
`(L_{t1},L_{t2},L_{t3})` is a linearly independent triple of `F_2`-linear forms on `F_2^s`. Then*
```
θ_B(U) = (diagonal Clifford) · Π_{t=1}^{r} CCZ(L_{t1},L_{t2},L_{t3}),
```
*each factor being a `CCZ` conjugated by a CNOT circuit, so `r` copies of `|CCZ⟩` and Cliffords
prepare `|U_s⟩` exactly. Writing `R_3(s)` for the least such `r` — the **Chow rank** (equivalently
the `F_2` CP-rank) of the cubic part — we have `R_3(s) ≤ C_min(s) ≤ min_{B self-dual} N_CCZ(B)`.*

**Proof.** (a) With `α'_i = Σ_j M_{ij}α_j`, coordinate vectors satisfy `b = M^{T}b'`, so the two
identifications `ψ_B, ψ_{B'} : C^q → (C^2)^{⊗s}` differ by the permutation of computational
basis states `|b⟩ ↦ |M^{−T}b⟩`. Any invertible `F_2`-linear permutation of computational basis
states is implementable by a CNOT circuit (Gaussian elimination), and CNOT is Clifford;
conjugating the diagonal gate by it gives (a).

(b) A linear permutation `|b⟩ ↦ |Ab⟩` fixes `|+⟩^{⊗s} = 2^{−s/2}Σ_b|b⟩` because `A` permutes
`F_2^s`. Then
`|U_s⟩_B = θ_B(U)|+⟩^{⊗s} = V^†θ_{B'}(U)V|+⟩^{⊗s} = V^†θ_{B'}(U)|+⟩^{⊗s} = V^†|U_s⟩_{B'}`.
So one may prepare `|U_s⟩_{B'}` with `N_CCZ(B')` gate-teleportation gadgets and Cliffords and
then apply the Clifford `V^†`. (Theorem 1 holds for arbitrary bases, so `θ_{B'}(U)` really does
consist of `Z`/`CZ`/`CCZ` only.)

(c) If `L_1,L_2,L_3` are independent, extend them to a basis of `(F_2^s)^*` and let `V_M` be the
CNOT circuit with `V_M|b⟩ = |Mb⟩`, `(Mb)_i = L_i(b)` for `i = 1,2,3`. Then
`V_M^† CCZ_{123} V_M` is diagonal with phase `(−1)^{L_1(b)L_2(b)L_3(b)}`. Multiplying these `r`
diagonal gates and the residual diagonal Clifford (phases `(−1)^{quadratic+linear}`, i.e. a
product of `Z`, `CZ`) reproduces `θ_B(U)` exactly. Each `CCZ` is injected by gate teleportation
from one `|CCZ⟩`. Finally, a monomial `b_ib_jb_k` is itself a product of three independent
linear forms, so any basis-change decomposition is a special case: `R_3 ≤ C_min`. ∎

*(Refuter 2 verified the `s = 10` instance of (a),(b) end-to-end on the full 1024-dimensional
state vector, and (c) is verified the same way in `step19_certify_chow.py`, below.)*

> **Scope note, stated once and honestly.** `R_3(s)` is the CCZ count in the `CNOT+CZ+Z+CCZ`
> circuit model — the model the source itself uses. It is an *upper* bound on the number of
> `|CCZ⟩` states the protocol must consume. We do **not** claim that `R_3` equals the true
> magic-state cost of `|U_s⟩` under arbitrary adaptive Clifford circuits with measurement and
> feed-forward; that would require a magic monotone and is open.

### 8.2 The `s = 10` upper bound: **8**

**Theorem 9 (computer-found, certified upper bound).** *In the paper's own self-dual basis
`α_0,…,α_9` of `F_1024`, the cubic part of `g_B` is a sum of **8** products of three
independent linear forms. Hence*

> **`R_3(10) ≤ 8`: `|U_10⟩` is prepared by 8 `|CCZ⟩` states and Clifford gates.**

**Certificate** (`step19_certify_chow.py`, output reproduced verbatim). Each row is a triple of
`F_2`-linear forms written as 10-bit masks in the coordinates of the paper's basis; bit `i`
(left-to-right, `i = 0,…,9`) is the coefficient of qubit `i+1`:

```
CCZ_1:  L1=0001111001  L2=1100010001  L3=0010101100
CCZ_2:  L1=0001111001  L2=1001001101  L3=0110011010
CCZ_3:  L1=0001111001  L2=1000001111  L3=0011110001
CCZ_4:  L1=0110010101  L2=1000101001  L3=0101101011
CCZ_5:  L1=0110010101  L2=1011011111  L3=0001111100
CCZ_6:  L1=0111000110  L2=1000101110  L3=1101110101
CCZ_7:  L1=0010011100  L2=1100011110  L3=1100111000
CCZ_8:  L1=0110101011  L2=0010001011  L3=1111111001
residual Clifford:  Z on qubits {2,3,5,6,7,9,10};
  CZ on {(1,3),(1,4),(1,5),(1,9),(2,3),(2,4),(2,5),(2,7),(2,10),(3,5),(3,6),(3,9),
         (4,5),(4,6),(4,7),(4,8),(4,10),(5,7),(5,9),(6,7),(6,9),(6,10),(7,8),(7,10),
         (8,9),(8,10)}   (qubit indices 1-based)
```

**Verification (three independent checks, all pass).**
1. **(V2)** each of the 8 triples of linear forms is linearly independent — so each factor is a
   CNOT-conjugated `CCZ` (Theorem 8(c) applies).
2. **(V1)** `g_B − Σ_t L_{t1}L_{t2}L_{t3}` has ANF degree exactly 2 at all `2^10` points
   (7 `Z`, 26 `CZ`), i.e. the residual is a diagonal Clifford.
3. **(V3)** the full 1024-dimensional state vector produced by
   `[Z/CZ Cliffords]·Π_t CCZ(L_{t1},L_{t2},L_{t3})|+⟩^{⊗10}` equals the paper's
   `|U_10⟩ = θ(U)|+⟩^{⊗10}`: **max amplitude error = 0** (exact, `±1` amplitudes).
   The script also re-verifies that the transcribed `α_0,…,α_9` really are self-dual.

**How it was found.** `step18_chow.c`: for a basis `B`, peel variables `s−1, s−2, …, 0`; at step
`d` the terms containing `x_d` are `x_d·Q_d(x_0,…,x_{d−1})` with `Q_d` alternating, and a
symplectic basis writes `Q_d` as a sum of `rank(Q_d)/2` products of two independent linear
forms; the total is `Σ_d rank(Q_d)/2`, which is `≤ N_CCZ(B)` for the same basis. We anneal over
`B ∈ GL_{10}(F_2)` (elementary moves `B_i ← B_i + B_j` and row swaps) to minimise the total.
Seeds 424242 / 20260801 / 31337; the value 8 was reached from several independent restarts of
two separate runs (`chow_s10.txt`, `chow_s10b.txt`), and neither run — nor any other search we
made — ever went below 8.
This "peel + symplectic Gaussian elimination" step is the specialisation to a fixed flag of the
algorithm of Khoruzhii–Gelß–Pokutta (arXiv:2602.15285); see §12.

### 8.3 Upper-bound table

| `s` | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|
| exhaustive self-dual `min N_CCZ` | 5 | 2 | 7 | 20 | 29 | **34** | ≤ 47 |
| `C_min(s)` best upper bound (monomials over `GL_s(F_2)`) | 2 | 2 | 5 | 8 | 12 | **16** | ≤ 26 |
| `R_3(s)` best upper bound (Chow, certified) | 2 | 2 | 4 | 5 | 8 | **8** | ≤ 12 |
| `R_3(s)` lower bound `κ(s)` (Thm 12) | 1 | 2 | 3 | 3 | 3 | **4** | — |
| `C_min(s)` lower bound (Thm 11) | 2 | 2 | 5 | 6 | 9 | **10** | 15 |

Every `R_3` upper bound in the table carries a certificate verified end-to-end at the
state-vector level with **exact zero error** — all seven of them, `s = 5,…,11`, are collected in
`chow_certificates.txt` (`step19_certify_chow.py`).
`C_min(5) = C_min(6) = 2` and `C_min(7) = 5` are **exact** (§8.4 and Theorem 11).

### 8.4 Exact small cases and a proved separation

`step15_glexh.c` is a complete branch-and-bound over *all* unordered bases of `F_2^s` (not just
self-dual ones):

* `s = 5`: `C_min = 2` (10 257 nodes), witness `1 2 4 16 25`;
* `s = 6`: `C_min = 2` (322 045 nodes), witness `3 5 8 17 40 51`;
* `s = 7`: run with the incumbent seeded at 5 terminated after 94 265 191 nodes **with no
  improvement**, so no basis of `F_128` has fewer than 5 cubic monomials; a basis with exactly
  5 exists (`step12`), hence `C_min(7) = 5`. (5 min 21 s wall.)
* `s = 8`: the same run seeded at 8 was launched and **did not terminate** within the session
  (`glexh_s8.txt` is empty); `C_min(8)` therefore remains bracketed as `6 ≤ C_min(8) ≤ 8`. This
  is the cheapest open item in the dossier — a few CPU-hours, not an idea.

**Corollary 11.3 (separation, THEOREM).** *`R_3(s) < C_min(s)` for `s = 7,8,9,10,11`:*

| `s` | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|
| `R_3 ≤` | 4 | 5 | 8 | **8** | 12 |
| `C_min ≥` | 5 | 6 | 9 | **10** | 15 |

*In particular no choice of basis of `F_1024` — self-dual or not — can bring the CCZ count of
`θ(U)` down to 8; the 8-CCZ circuit is strictly outside the family that Open Question 3
optimises over.* (Immediate from the table: upper bounds from §8.2/§8.3, lower bounds from
Corollary 11.1, proved in §9.2 below.) ∎

---

## 9. Lower bounds — the new theorems

Throughout, for `v ∈ F_q` let `D_v(b,c) := D(v,b,c)`, an **alternating** `F_2`-bilinear form on
`F_q` (`D_v(b,b) = 0` by Theorem 1(3)); write `r(v) := rank D_v`, always even, and note
`v ∈ ker D_v`, so `r(v) ≤ s−1`.

### 9.1 Theorem 10 — the kernel polynomial

**Theorem 10 (NEW).** *For every `v ≠ 0` in `F_{2^s}`, `ker D_v` is the root space of the
`F_2`-linearised polynomial*

> `Φ_v(b) = v^2·b + (v + v^8)·b^2 + (v^2 + v^{16})·b^8 + v^8·b^{16}`,

*whose `2`-degree is `2^4`. Consequently `dim ker D_v ≤ 4` and*

> **`rank D_v ≥ s − 4` for all `v ≠ 0`; and `rank D_v ≥ s − 3` when `s` is odd.**

**Proof.** First, the closed form (Z) for `z_{ab}`. Expanding `D(a,b,x) = Σ_{σ∈S_3}tr(σ_1σ_2^2σ_3^4)`
over the six permutations of `(a,b,x)` and grouping by the position of `x`:

* `x` in the third slot: `tr((ab^2+a^2b)x^4) = tr((ab(a+b))^{1/4}·x)` (raise the argument to the
  power `2^{s−2}` inside `tr`, which leaves `tr` unchanged and sends `x^4 ↦ x`);
* `x` in the second slot: `tr((ab^4+a^4b)x^2) = tr((a^4b+ab^4)^{1/2}·x)`;
* `x` in the first slot: `tr(x(a^2b^4+a^4b^2)) = tr((ab(a+b))^2·x)`.

Hence `z_{ab} = (ab(a+b))^{1/4} + (a^4b+ab^4)^{1/2} + (ab(a+b))^2`, which is (Z) — using
`ab(a+b)(a^2+ab+b^2) = a^4b+ab^4` for the middle term. Fourth powers:

> `z_{ab}^4 = ab(a+b) + (a^4b+ab^4)^2 + (ab(a+b))^8
>          = (a^2b + ab^2) + (a^8b^2 + a^2b^8) + (a^{16}b^8 + a^8b^{16})`.

Now `c ∈ ker D_v` iff `D(v,c,x) = 0` for all `x` iff `z_{vc} = 0` iff `z_{vc}^4 = 0`. Setting
`a = v`, `b = c` in the display and collecting powers of `c`:

> `z_{vc}^4 = v^2c + (v+v^8)c^2 + (v^2+v^{16})c^8 + v^8c^{16} = Φ_v(c)`.

Only `2`-power exponents of `c` occur, so `Φ_v` is `F_2`-linearised and its root set is an
`F_2`-subspace. For `v ≠ 0` the leading coefficient `v^8` is nonzero, so `Φ_v` is a nonzero
polynomial of degree `16 = 2^4`; it therefore has at most `16` roots in `F_q`, and the root
space has dimension at most `4`. Hence `dim ker D_v ≤ 4` and `rank D_v = s − dim ker D_v ≥ s−4`.
Being the rank of an alternating form over `F_2`, `rank D_v` is even, so for odd `s` the bound
improves to `s−3`. ∎

*(Sanity check inside the proof: `Φ_v(v) = v^3+v^3+v^{10}+v^{10}+v^{24}+v^{24} = 0`, consistent
with `v ∈ ker D_v`.)*

*Verification.* `step14_kernel_poly.py` checks (i) `z_{ab}^4 = Φ_a(b)` on 300 random pairs for
each `s = 3,…,11` (0 mismatches), (ii) `#roots of Φ_v = 2^{dim ker D_v}` for sampled `v`, and
(iii) the complete rank spectrum of `D_·` over **every** nonzero `v`:

| `s` | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| rank spectrum (value : count) | 2:7 | 0:1, 2:14 | 2:15, 4:16 | 2:14, 4:49 | 4:63, 6:64 | 4:21, 6:234 | 6:315, 8:196 | **6:85, 8:938** | 8:1023, 10:1024 |
| `min rank` | 2 | 0 | 2 | 2 | 4 | 4 | 6 | **6** | 8 |
| bound `s−4` (`s−3` odd `s`) | — | 0 | 2 | 2 | 4 | 4 | 6 | **6** | 8 |

The bound is **attained for every `s ≥ 4`** — Theorem 10 is sharp.

### 9.2 Theorem 11 — the lower bound on `C_min`

**Theorem 11 (NEW).** *Let `B = (α_0,…,α_{s−1})` be **any** basis of `F_{2^s}/F_2`. Then*

> `N_CCZ(B) ≥ (1/6)·Σ_{i=0}^{s−1} rank D_{α_i}`.

**Proof.** Let `H ⊆ binom([s],3)` be the support of `D` in the basis `B`, `N = |H| = N_CCZ(B)`.
Fix `i` and let `A^{(i)}` be the matrix of the bilinear form `D_{α_i}` in the basis `B`, i.e.
`A^{(i)}_{jk} = D(α_i,α_j,α_k)`. Its diagonal vanishes (`D(a,b,b) = 0`) and its `i`-th row
vanishes (`D(a,a,c) = 0`), so `A^{(i)}` is the adjacency matrix of the *link graph*
`G_i := {\{j,k\} : \{i,j,k\} ∈ H\}` on the vertex set `[s]`. Write `m_i := |E(G_i)|` = the
number of triples of `H` containing `i`. Then

* `rank A^{(i)} ≤ #\{\text{nonzero rows}\} = #\{\text{non-isolated vertices of } G_i\} ≤ 2m_i`,
  because each edge makes at most two vertices non-isolated;
* `rank A^{(i)} = rank D_{α_i} = r(α_i)`, since `A^{(i)}` is the Gram matrix of `D_{α_i}` in a basis;
* `Σ_i m_i = 3N`, since every triple of `H` is counted once for each of its three elements.

Hence `3N = Σ_i m_i ≥ (1/2)Σ_i r(α_i)`. ∎

**Corollary 11.1 (NEW; the headline lower bound).** *For every `s`,*

> `C_min(s) ≥ ⌈ s(s−4)/6 ⌉` *(`s` even)*, `C_min(s) ≥ ⌈ s(s−3)/6 ⌉` *(`s` odd)*,

*and a fortiori the same bound holds for `min_{B self-dual} N_CCZ(B)`. In particular*

| `s` | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | general |
|---|---|---|---|---|---|---|---|---|---|---|
| lower bound | 2 | 2 | 5 | 6 | 9 | **10** | 15 | 16 | 22 | `Ω(s²)` |

**Proof.** Combine Theorem 11 with Theorem 10 (`r(v) ≥ s−4`, and `≥ s−3` for odd `s` by
parity of the rank), valid for each of the `s` basis vectors. ∎

*Independent verification of Corollary 11.1.* `step13_rankbound.py` computes, for each `s`, the
full rank spectrum and then the **exact** minimum of `Σ_i r(α_i)` over all bases — this is a
minimum-weight basis of the `F_2`-matroid for the weight function `r(·)`, hence computed exactly
by the matroid greedy algorithm. Result `W(s)` and the induced bound `⌈W(s)/6⌉`:

| `s` | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|
| `W(s)` (exact min of `Σ_i r(α_i)`) | 12 | 12 | 28 | 32 | 54 | **60** | 88 |
| `⌈W(s)/6⌉` | 2 | 2 | 5 | 6 | 9 | **10** | 15 |
| closed form `s·(s−4 or s−3)` | 10 | 12 | 28 | 32 | 54 | 60 | 88 |

The computed `W(s)` agrees with the closed form for every `s ≥ 6` (and exceeds it at `s = 5`),
so the greedy computation and Theorem 10 certify each other. `C_min(10) ≥ 10` is therefore
established twice: once by a two-line consequence of Theorem 10, once by an exact matroid
computation over all `1023` field elements.

**Corollary 11.2 (exact values, THEOREM).** `C_min(5) = C_min(6) = 2` and `C_min(7) = 5`:
the lower bounds `2,2,5` of Corollary 11.1 match the exhaustive upper bounds of §8.4. For
`s = 7` this is confirmed a second, independent way (the complete search of §8.4 with incumbent
5 found nothing better).

### 9.3 Theorem 12 — a lower bound on the Chow rank

Call a subspace `W ≤ F_{2^s}` **totally `D`-isotropic** if `D(a,b,c) = 0` for all `a,b,c ∈ W`
(equivalently `f|_W` has ANF degree ≤ 2), and put `κ(s) := s − max\{dim W : W` totally
`D`-isotropic`\}`.

**Theorem 12 (NEW).** *`R_3(s) ≥ κ(s)`. Moreover `max dim W ≤ (s+4)/2`, so `κ(s) ≥ ⌈(s−4)/2⌉`.*

**Proof.** *Substitution method.* Induct on `κ`. If `κ(D) = 0` then `D ≡ 0` and `R_3 = 0`.
Suppose `D = Σ_{t=1}^{r} L_{t1}L_{t2}L_{t3}` modulo degree ≤ 2 with `r = R_3(D)` minimal, and
let `W_0 = ker L_{11}`, a hyperplane. Restricting to `W_0` annihilates the first summand, so the
cubic part of `f|_{W_0}` is a sum of `r−1` such products and `R_3(D|_{W_0}) ≤ r−1`. By induction
`κ(D|_{W_0}) ≤ R_3(D|_{W_0}) ≤ r−1`. A totally isotropic subspace of `D|_{W_0}` of codimension
`c` in `W_0` has codimension `c+1` in `F_{2^s}`, so `κ(D) ≤ κ(D|_{W_0}) + 1 ≤ r`.

*The dimension bound.* Let `W` be totally isotropic and `a ∈ W` nonzero. For `b,c ∈ W`,
`0 = D(a,b,c) = tr(z_{ab}c)`, so the linear map `b ↦ z_{ab}` sends `W` into `W^⊥`. Its kernel is
`W ∩ ker D_a`, of dimension `≤ 4` by Theorem 10. Hence
`dim W − 4 ≤ dim(image) ≤ dim W^⊥ = s − dim W`, i.e. `dim W ≤ (s+4)/2`. ∎

**Computation of `κ`** (`step16_isotropic.c`, a complete canonical-form DFS over subspaces —
each subspace is visited exactly once, via its lex-least basis, and the search is pruned by the
exact reachability bound `dim (span\{z_{ab} : a,b ∈ W\})^⊥`):

| `s` | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|
| max dim totally `D`-isotropic `W` | 4 | 4 | 4 | 5 | 6 | **6** | ≥ 6 |
| `κ(s)` | 1 | 2 | 3 | 3 | 3 | **4** | ≤ 5 |

(witness for `s = 10`: `W = ⟨1, 8, 36, 66, 130, 258⟩`. Every witness in the table is
re-verified by an independent Python check — correct span dimension and `D(a,b,c) = 0` on **all**
triples of the span — in `step20_verify_witnesses.py` (output `step20_out.txt`). The `s = 11` search had not terminated at the end
of the session, so only the upper bound `κ(11) ≤ 5` is recorded — it is not used anywhere.)

So **`R_3(10) ≥ 4`**: at least 4 `|CCZ⟩` states are needed for `|U_10⟩` in the
`CNOT+CZ+Z+CCZ` circuit model. Together with Theorem 9: `4 ≤ R_3(10) ≤ 8`. Note the `s = 6`
row gives `R_3(6) = 2` **exactly** (`κ = 2` meets the certified upper bound 2).

*(Remark: for even `s` the subfield `F_{2^{s/2}}` is always totally `D`-isotropic, because
`tr_{F_{2^s}/F_2}` restricted to it equals `Tr_{F_{2^{s/2}}/F_2}∘Tr_{F_{2^s}/F_{2^{s/2}}}` and
`Tr_{F_{2^s}/F_{2^{s/2}}}(y) = y + y^{2^{s/2}} = 0` there. The search finds strictly larger
isotropic subspaces than this at `s = 6` (4 > 3), `s = 8` (5 > 4) and `s = 10` (6 > 5).)*

---

## 10. Numerics: scope, error bars, and the honest independent-check count

All searches are **exact integer** computations over `F_2`: there are no floating-point error
bars to report; the relevant "error bars" are the *scope* of each search, stated here.

| quantity | status | scope / how far the computation actually reaches | script |
|---|---|---|---|
| `min_{self-dual} N_CCZ = 34`, `max = 86`, histogram, `s = 5…10` | **exact** | complete enumeration, 6 684 672 leaves at `s = 10` (leaf count matches the independently proved count of Theorem 2) | `step3_exhaustive.c` |
| `s = 11` self-dual minimum | **upper bound `≤ 47`** | branch-and-bound did **not** terminate; `bnb_s11.txt` is 0 bytes; incumbent sequence `71→67→…→47` in `bnb_s11.err` | `step10_bnb.c` |
| `C_min(5) = C_min(6) = 2`, `C_min(7) = 5` | **exact** | complete DFS over all unordered bases with branch and bound; `s=7` run seeded at incumbent 5 exhausted 94 265 191 nodes with no improvement | `step15_glexh.c` |
| `C_min(8..11)` upper bounds `8, 12, 16, 26` | **upper bounds only** | simulated annealing over `GL_s(F_2)`; the `s = 10` value 16 was reached from 3 independent seeds here and independently by both refuters (one with a different move set, ~10⁹ moves, and one with different seeds) and by the repaired `step11_gl_search.py` (seed 31415926, `(N_Z,N_CZ,N_CCZ) = (5,21,16)`); **no run of any implementation ever went below 16** | `step12_gl_anneal.c`, `step11_gl_search.py` |
| `R_3` upper bounds `2,2,4,5,8,8,12` (`s = 5…11`) | **upper bounds, each certified** | flag/peel annealing; every reported value carries an explicit decomposition verified at the state-vector level with **max amplitude error 0** | `step18_chow.c`, `step19_certify_chow.py` |
| rank spectrum of `D_v`, all `v ≠ 0`, `s ≤ 11` | **exact** | every one of the `2^s − 1` nonzero field elements | `step13_rankbound.py`, `step14_kernel_poly.py` |
| `W(s) = min_B Σ_i r(α_i)`, `s ≤ 11` | **exact** | matroid greedy is provably optimal for minimum-weight bases | `step13_rankbound.py` |
| `κ(s)`, `s ≤ 10` | **exact** | complete canonical DFS over all subspaces (6 658 165 nodes at `s = 10`); every witness re-verified independently in Python | `step16_isotropic.c`, `step20_verify_witnesses.py` |
| `N_CCZ ≡ s (mod 2)`, `R = 0` | **theorem** (Thm 6); numerics confirm | 40 random self-dual bases per `s`, `s = 2…12` | `step14_kernel_poly.py` |
| Conjecture 1 (mod 4) | **theorem for `5 ≤ s ≤ 10`**, numerics beyond | exhaustive to `s = 10` (6 820 166 bases); ~8 500 random bases `s = 11…16` (refuter 2), 520 (`step6_mod4.py`); **false at `s = 2,3`** | `step6_mod4.py` |
| irreducibility of every field polynomial used | **verified** | Rabin test on every entry of every table, `s ≤ 24`; `polys[14]` was reducible and is replaced; a hard Rabin guard now aborts the C searchers | `step17_growth.py` |

**Independent confirmations of `34` — the honest count is three, not six.**
1. **Formulation check.** Our formula reproduces the paper's own printed 100-gate decomposition
   for the paper's own basis, all indices (`step1_verify_paper.py`).
2. **Different language, different algorithm.** `step4_crosscheck.py` recomputes
   `(N_Z,N_CZ,N_CCZ)` with the `galois` package and a full `2^10`-point Möbius transform, no code
   shared with the C searcher.
3. **Two from-scratch reimplementations by the hostile referees**, sharing no code with this
   directory: different GF(2^s) arithmetic, different DFS orders (one with a pseudorandomly
   permuted vertex order), objectives evaluated by full `2^s`-point Möbius transforms. Both
   returned **byte-identical histograms**, the same 20 minimiser sets, and verified the printed
   certificate index-for-index.

*Not* independent, and no longer advertised as such: the alternate-field-polynomial rerun (a
guaranteed pass by field isomorphism — it tests the arithmetic, not the mathematics) and
`step10_bnb.c` (which shares the field construction, trace table, `D3` macro and tuple order
with `step3_exhaustive.c`). Both remain useful code checks.

*Timing note.* "108 s single-threaded" for the `s = 10` exhaustive search is this machine;
refuter 1 measured 3 m 56 s CPU on a loaded box, refuter 2 measured 154 s CPU. Machine-dependent.

---

## 11. Downstream consequences

The source's own error analysis (§`errorAnalysis`, main.tex line 2009 ff.) makes the dependence
on `C` explicit, and refuter 2 verified each of these against the TeX:

* the number of physical `|CCZ⟩` inputs per output magic state is `ζ = Cn`;
* the per-`|M⟩` error rate is bounded by `C·p_ph` (union bound);
* the space-time overhead is `ζ/ξ = Cn/k`;
* the threshold lower bound is `p_th ≥ liminf 1/(C·2^{…})`.

Hence a reduction of `C` by a factor `r` **literally** divides the overhead constant by `r` and
multiplies the paper's threshold lower bound by `r`. With `C : 70 → 8`:

> **overhead constant ÷ 8.75, threshold lower bound × 8.75**, with no other change to the
> construction.

(Using only the answer to Open Question 3 as posed — the best *self-dual basis* — the factor is
`70/34 = 2.06`. Using the best basis of any kind it is `70/16 = 4.375`. Using the certified
8-`CCZ` circuit it is `8.75`.)

**Why this can only help the threshold — earned, not asserted** (refuter 1 objected, correctly,
that the audition asserted it). Two ingredients:

1. *The state is exactly right.* Theorem 8(c) and check (V3) show the circuit outputs the
   protocol's `|U_10⟩` **exactly** (zero amplitude error), not an approximation, so nothing
   downstream of the state preparation changes.
2. *The induced errors stay in the right unit.* The extra Clifford layer (`CNOT`s and `CZ`s)
   acts **within the 10 qubits comprising one `F_1024` qudit**. A Pauli error occurring in that
   layer therefore propagates, at worst, to some other Pauli supported on those same 10 qubits
   — i.e. it remains a **single-qudit error**, and single-qudit errors are exactly the unit that
   the qudit code corrects. So the extra Cliffords cannot convert a correctable error into an
   uncorrectable one; and the number of noisy `|CCZ⟩` inputs per output drops from 70 to 8, so
   the union-bounded input error rate `C·p_ph` drops by the same factor.

**Honest scope of the threshold statement.** What is proved is: the protocol's *stated* overhead
constant and *stated* threshold lower bound are functions of `C` in the displayed way, and `C`
can be taken to be 8. A full re-derivation of the threshold with the new circuit's exact error
*distribution* (rather than its weight) is not carried out here; refuter 1's point that the
distribution differs is correct, and item 2 above is what limits the damage.

---

## 12. Openness and relation to the literature

**Openness of the target question: CLEAR.** Open Question 3 is open. Evidence, re-swept for this
round:

* the **complete Semantic Scholar citation list** of arXiv:2408.07764 (49 citing records,
  2024–2026) was pulled fresh and read title-by-title. No citing work addresses self-dual-basis
  selection or CCZ-count minimisation for this gate. The nearest items are
  arXiv:2512.21874 (Cervia–Lamm–Liu–Murairi–Zhu, *Magic State Distillation using Asymptotically
  Good Codes on Qudits*: `q = 64` triorthogonal codes and a Clifford reduction circuit) and
  Wills' own arXiv:2605.18981 (*A Review of Galois Qudits*), whose local TeX we grepped: it
  defines self-dual bases (line 825) and `U_n^β` (line 612) but never revisits Open Question 3.
* a topical literature search over the CCZ / magic-state / Galois-qudit / cubic-form-over-`F_2`
  space returned nothing on this question.

**Adjacent literature that a referee will know, and that must be cited.** The *general* problem
"minimise the number of `CCZ`/Toffoli gates in a phase-polynomial circuit" is an active area:

* **Khoruzhii, Gelß, Pokutta, arXiv:2602.15285**, *Tensor Decomposition for Non-Clifford Gate
  Minimization*. Formalises Toffoli count as the CP rank over `F_2` of the cubic signature
  tensor, and gives Basis Change Optimisation (= our `C_min`, "algebraic thickness"), symplectic
  Gaussian elimination (= our peeling step) and flip-graph search, with a public C++ code
  (`polytof`).
* **AlphaTensor-Quantum** (the DRL predecessor they benchmark against), and the T-count lineage
  (Amy et al.; TODD / Fast-TODD).

Consequences for how this work must be presented, stated plainly:

1. The *framework* of §8 (Chow/CP rank, basis-change optimisation) is **not** new; the reframing
   of Open Question 3 in those terms, and its application to this specific family, is.
2. The upper bound **8** is a search result obtained with a specialisation of a known algorithm.
   We do **not** claim it is optimal, and a state-of-the-art optimiser (e.g. `polytof`'s
   flip-graph search) may well beat it. This is a limitation, and also an invitation.
3. The **lower bounds** (Theorems 10, 11, 12 and Corollaries 11.1, 11.2, 11.3) are, as far as we
   can determine, new — and they are the part of this dossier that is not a computation. Rigorous
   lower bounds on CP rank / algebraic thickness of *explicit* cubic forms over `F_2` are scarce;
   `tr(x^7)` on `F_{2^s}` is a natural infinite family with a matching-to-within-a-constant
   `Θ(s²)`-type lower bound, which may be of independent interest to that community.
4. `min_{self-dual} N_CCZ(F_1024) = 34` is the literal answer to a published open question and is
   not in the literature.

---

## 13. Limitations (read this before writing an abstract)

1. **`R_3(10)` is not determined.** We prove `4 ≤ R_3(10) ≤ 8`. The upper bound is a certified
   search result; the lower bound is weak. `C_min(10)` is likewise open: `10 ≤ C_min(10) ≤ 16`.
2. **The lower bounds bound the wrong-but-adjacent object for the physics.** Theorem 11 bounds
   the *monomial* count `C_min`, which is the quantity Open Question 3 asks about; the number of
   `|CCZ⟩` states actually consumed is `R_3 ≤ C_min`, bounded below only by `κ(s)`. No lower
   bound on the magic-state cost of `|U_s⟩` under fully general adaptive Clifford circuits is
   proved here; that needs a monotone.
3. **General `s` upper bound: open, and the audition's plan for it failed.** We tried the
   route the audition's §8 nominated as most promising — a general-`s` construction from the
   tensor-product self-dual bases of Theorem 4 with an explicit `O(s²)` bound — and it does not
   work: the tensor-product bases give `Θ(s³)` counts, and so do polynomial bases and normal
   bases up to `s = 18` (`step17_growth.py`; e.g. at `s = 18` the polynomial basis gives 281 and
   the normal basis 456, against `C(18,3) = 816`). We therefore know
   `Ω(s²) ≤ C_min(s) ≤ O(s³)` and **no explicit family achieving `O(s²)` is known**. Since the
   lower bound is `s²/6·(1+o(1))`, any `O(s²)` construction would be optimal up to a constant —
   this is now a sharply posed question rather than a vague one.
4. **Conjecture 1 (mod 4) is unproved.** Theorem 6 proves the mod-2 half for all `s`; the mod-4
   half is reduced (equivalently) to `binom(N_CCZ,2) ≡ binom(s,2) (mod 2)` and no further.
5. **The "analytically determine" half of Open Question 3 is untouched**, and Theorem 5 is
   evidence that it is hard: the minimisers are not normal, not scalar multiples of
   Frobenius-stable sets, not tensor products; their stabiliser in `O_{10}(F_2)` is trivial; and
   `|Aut(f,Q)| = 10, 72, 14, 8` for `s = 5,…,8` (`step8_aut.py`; reproduced but not
   independently reimplemented), i.e. beyond Frobenius the symmetry is sporadic.
6. **Complexity of the general problem is not formalised.** For each `s` there is exactly one
   instance, so "is it NP-hard?" has no literal meaning; the honest family version ("given a
   symmetric trilinear form over `F_2` and `k`, is there an orthonormal basis with support
   `≤ k`?") is not settled here — we have no reduction.
7. **Threshold**: see the scope note at the end of §11.

---

## 14. Reproducibility

| file | what |
|---|---|
| `gf.py` | GF(2^s) arithmetic, trace, `f7`, `D`, `N_Z/N_CZ/N_CCZ`, self-duality test (poly table extended to `s = 14`, all entries Rabin-verified) |
| `step1_verify_paper.py` | reproduces the paper's Appendix decomposition exactly (10/20/70) |
| `step2_killtest.py` | basis-dependence; brute-force check of the self-dual basis count |
| `step3_exhaustive.c` | full exhaustive histogram over self-dual bases, `s = 5…10` |
| `step4_crosscheck.py` | independent recomputation (`galois` package + full Möbius transform) |
| `step5_dumpmin.c` | dumps all 20 minimisers → `min34_s10.txt` |
| `step6_mod4.py` | the mod-4 invariant, `s = 5…12` |
| `step7_structure.py` | Frobenius orbits, normal bases, minimiser structure |
| `step8_aut.py` | `|Aut(f,Q)|` for `s = 5…8` |
| `step9_hypotheses.py` | scalar-times-normal and tensor-product hypotheses |
| `step10_bnb.c` | branch-and-bound over self-dual bases (**+ Rabin irreducibility guard**) |
| `step11_gl_search.py` | `GL_s(F_2)` hill-climb (**fixed**: seed 31415926, best-tracking, writes `gl_step11_out.txt`) |
| `step12_gl_anneal.c` | `GL_s(F_2)` annealing for `C_min` (**+ Rabin guard, polys[14] replaced**) |
| **`step13_rankbound.py`** | **NEW** — rank spectrum of `D_v`, exact `W(s)` by matroid greedy, the `C_min` lower bound |
| **`step14_kernel_poly.py`** | **NEW** — verifies the kernel polynomial `Φ_v`, `dim ker ≤ 4`, and Theorem 6 (`R = 0`, `N_CCZ ≡ s mod 2`) |
| **`step15_glexh.c`** | **NEW** — exhaustive `C_min` over all bases (exact for `s ≤ 7`) |
| **`step16_isotropic.c`** | **NEW** — maximum totally `D`-isotropic subspace, `κ(s)` |
| **`step17_growth.py`** | **NEW** — Rabin irreducibility audit of every field polynomial; structured-basis growth data |
| **`step18_chow.c`** | **NEW** — flag/peel + symplectic annealing for the Chow rank (finds 8) |
| **`step19_certify_chow.py`** | **NEW** — extracts and certifies the explicit `r`-CCZ decomposition end-to-end on the full `2^s`-dim state vector |
| **`step20_verify_witnesses.py`** | **NEW** — independent Python re-verification of every C-program witness (isotropic subspaces, `C_min` witnesses, the 20 minimisers) |
| `chow_certificates.txt` | **NEW** — the seven certified `r`-CCZ decompositions, `s = 5…11`, with their three verifications each |
| raw outputs | `min34_s10.txt`, `alt_poly_41b.txt`, `bnb_s11.err`, `gl_s10.txt`, `gl_s11.txt`, `gl_s10_deep.txt`, `chow_s{8,9,10,11}.txt`, `chow_s10b.txt`, `kappa_s11.txt`, `step14_out.txt`, `gl_step11_out.txt` |

Commands used for the headline results:

```
gcc -O3 -march=native -o step18 step18_chow.c -lm && ./step18 10 3000 200000 424242
python3 step19_certify_chow.py 10 254 215 634 900 642 384 943 688 878 14
python3 step13_rankbound.py 11
python3 step14_kernel_poly.py 11 12
gcc -O3 -march=native -o step15 step15_glexh.c && ./step15 7 5
gcc -O3 -march=native -o step16 step16_isotropic.c && ./step16 10
```

---

## 15. The paper this dossier supports

**Title (working).** *Eight CCZ magic states suffice: sharpening the CCZ conversion cost of
constant-overhead magic state distillation.*

**Abstract shape.** Wills–Hsieh–Yamasaki's constant-overhead magic-state-distillation protocol
converts `|CCZ⟩` states into the qudit magic state `|U_s⟩` at a cost `C`, and asks (Open
Question 3) for the self-dual basis of `F_1024` minimising `C`. We (i) answer that question
exactly: the minimum over all 6 684 672 self-dual bases is **34**, attained by 20 bases, versus
the 70 exhibited in the paper; (ii) show that the basis-optimisation the question poses is not
the operationally relevant one, and exhibit a circuit preparing the *same* `|U_10⟩` from **8**
`|CCZ⟩` states and Cliffords — a factor `8.75`, which divides the protocol's overhead constant
and multiplies its threshold lower bound by `8.75`; (iii) prove the first lower bounds in this
problem: for every basis of `F_{2^s}` the CCZ count is at least `s(s−4)/6`, so the
basis-optimisation route provably cannot reach 8 and the general-`s` cost is `Ω(s²)`; the bound
is tight for `s = 5,6,7`, where we determine the optimum exactly; and (iv) prove
`N_CCZ ≡ s (mod 2)` for every self-dual basis and every `s`, leaving a sharply stated mod-4
conjecture. The key technical device is that the third derivative of `tr(x^7)`, contracted in
one argument, has kernel equal to the root space of an explicit `F_2`-linearised polynomial of
degree 16, so its rank is at least `s−4`.

**Ten-page contents.** §1 setup and Theorem 1 (2 pp) · §2 Theorem 2 and the exhaustive answer 34
with the hand-checkable certificate (2 pp) · §3 the reframing, Theorem 8, and the certified
8-CCZ circuit (2 pp) · §4 the lower bounds: Theorems 10, 11, 12 and the separation (2 pp) ·
§5 congruences: Theorems 5, 6, 7 and Conjecture 1 (1 p) · §6 downstream consequences and open
problems (1 p).

**The single most quotable sentence.** *No change of basis whatsoever can prepare `|U_10⟩` with
fewer than 10 `CCZ` gates, and 8 suffice.*
