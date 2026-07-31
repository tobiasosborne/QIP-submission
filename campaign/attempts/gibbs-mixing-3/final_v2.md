# `gibbs-mixing-3` — final dossier, **v2** (repairs round)

**The sharp constant ½ in the discriminant bound of coherent quantum Glauber dynamics,
and what it buys — and does not buy — for coherent Gibbs sampling**

QIP 2027 primary submission. This file supersedes `final.md`. Everything needed to
transcribe a paper is here; no other file needs to be consulted. Scripts referenced
live in this directory; the openness artefacts live in `openness_probes/`.

**Repairs round.** Every item of the `pc_risks` list in
`campaign/attempts/final_selection.md` §4 (items 1–4 blocking, 5–12 hygiene) has been
executed against the two final hostile referee reports
(`campaign/reviews/gibbs-mixing-3_final_refute_{1,2}.md`). The mapping from risk item
to fix is in `repairs_log.md`. Changes of substance are listed in §9.

Source: A. Gilyén, C.-F. Chen, J. F. Doriguello, M. J. Kastoryano, *Quantum
generalizations of Glauber and Metropolis dynamics*, arXiv:**2405.20322v2** (v1
30 May 2024; v2 23 Jan 2026) — throughout "GCDK". Line numbers refer to
`campaign/literature/gibbs-mixing/2405.20322/main.tex` (mtime 2026‑01‑23, = v2).
Second source, read in full this round: Y. Leng, J. Jiang, L. Lin, *Accelerating
quantum Gibbs sampling without quantum walks*, arXiv:**2604.22996** (24 Apr 2026) —
throughout "LJL"; source now in `campaign/literature/gibbs-mixing/2604.22996/`
(`main.tex`, `appendix.tex`, `refs.bib`).

---

## 0. Openness — day‑1 blocking check: **CLEAR (open)**

Re-run 2026‑07‑31 (repairs round). **Every probe below now has a saved raw artefact in
`openness_probes/`**; the previous round had none, which both referees weaponised, and
one of its rows was factually false.

| probe | artefact | result |
|---|---|---|
| arXiv API + abstract page for 2405.20322 | `01_…xml`, `02_…html` | **Exactly two versions: v1 (2024‑05‑30 17:57:04 UTC, 71 KB), v2 (2026‑01‑23 16:20:45 UTC, 102 KB). There is no v3.** |
| the conjecture sentence in v2 | source tex | present **verbatim** at `main.tex` l. 2170: *"We conjecture that \Cref{lem:ADiscBound} holds with the tight bound $\norm{\CS_c[(\CS^-[\vA])^\dagger\CS^-[\vA]]}\le\frac12\|\vA^\dagger\vA\|$."* Unresolved by the authors as of the latest version. |
| Semantic Scholar record | `03_s2_paper.json` | `"citationCount": **50**` |
| Semantic Scholar `/citations`, all 50 with titles and dates | `04_s2_citations.json` | 50 enumerated; **0** titles match `{discriminant, sharp/tight constant, subnormalis*, block-encod*, Glauber}`; newest publication date 2026‑07‑15 |
| arXiv author listings, all four authors, 60 newest each | `05_arxiv_author_*.xml`, digest in `00_RUNLOG.txt` | 2026 output: Gilyén `2603.16845`, `2209.12887v3`; Chen `2605.02877`, `2603.16845`, `2510.08533v2`, `2412.00593v3`, `2008.11751v4`; Kastoryano `2607.15916`, `2606.06093`, `2601.00009v2`, `2504.05860v2`; Doriguello `2507.22854v3`, `2304.02262v2`. **None concerns the discriminant norm or the constant.** |
| local-corpus grep, 440 `.tex` files | `07_local_corpus_grep.txt` | `ADiscBound`/`DiscNormBound` occur **only** in the source's own `main.tex`; 18 corpus papers cite 2405.20322, all generically |
| **arXiv:2604.22996 (LJL), full source fetched and read** | `06b_2604.22996_findings.txt` + the tex in `literature/` | **see the correction below, and §4.9** |

**Two corrections to the previous round's §0, both material.**

1. **The citation count `47` is withdrawn.** The correct number today is **50**
   (`03_s2_paper.json`), which is what both referees got. The previous round's
   explanation of the 47‑vs‑50 gap ("Semantic Scholar's own de-duplication") was an
   unsupported post-hoc rationalisation and is deleted. The *conclusion* is unchanged
   and is now auditable from the saved list.
2. **The `2604.22996` row was false in two of its three assertions.** The previous
   round wrote that LJL *"does not bound the discriminant's operator norm, does not
   discuss subnormalisation constants, and does not cite 2405.20322 … it is adjacent,
   not overlapping — and it raises the value of a sharp norm bound"*. In fact:
   * **it cites 2405.20322** — `refs.bib` entry `gilyen2024quantum`, cited in
     `main.tex` at l. 232 and l. 235, both times placing GCDK's sampler inside the
     class the paper is about;
   * **it discusses block-encoding subnormalisation** — `appendix.tex` l. 409, 410,
     611 (*"B admits a block-encoding with a constant subnormalization factor"*);
   * it is true that it does not bound `‖𝗗‖`, but the inference drawn from that was
     **backwards**: precisely because its algorithm never block-encodes `𝗗`, its
     existence *lowers* the algorithmic value of a sharp bound on `‖𝗗‖` for the
     state-preparation application. LJL is **directly relevant prior art that §4.6–§4.9
     must be positioned against**, not an adjacent curiosity.

**Verdict: CLEAR.** The conjecture is open, is stated in the latest version of the
source, and nobody in the 50-paper citation set or in the 2026 output of any of the
four authors has touched it. Residual blind spot: unindexed or very recent work
(`WebSearch` was budget-exhausted in both rounds). Re-run weekly to 5 Oct — see
`campaign/attempts/final_selection.md` §4 item 12.

---

## 1. Statement, re-derived from the source

Let `H = H† ∈ ℂ^{d×d}` with eigenvalues `E_1,…,E_d`, spectral projectors `Π_i`, and
`ρ = e^{-H}/Tr e^{-H}` (β is absorbed into `H`, as in GCDK). For `A ∈ ℂ^{d×d}` write the Bohr
decomposition `A = Σ_{ν∈B(H)} A_ν`, `A_ν := Σ_{E_i−E_j=ν} Π_i A Π_j` (`main.tex` l. 805–809), so
`A(t) := e^{iHt}Ae^{-iHt} = Σ_ν e^{iνt}A_ν`.

From l. 869 (`eq:CS`), l. 591 (`eq:SMDefIntro`) and l. 1053:

```
S[A] = Σ_ν ½tanh(ν/4) A_ν ,   S^± := ½I ± S ,
S^-[A] = Σ_ν f_G(ν) A_ν ,     f_G(ν) = 1/(1+e^{ν/2}) = ½ − ½tanh(ν/4)  (= √γ_G),
```

and from l. 1060 / eq. `ScConjs` l. 2076,

```
S_c[A] := ρ^{-1/4} S^-[A] ρ^{1/4} = ρ^{1/4} S^+[A] ρ^{-1/4}
        = Σ_ν A_ν /(2cosh(ν/4)) = ∫_ℝ A(t)/cosh(2πt) dt .
```

> **Conjecture (GCDK, `main.tex` l. 2170).** For every `A ∈ ℂ^{d×d}`,
> `‖S_c[(S^-[A])† S^-[A]]‖ ≤ ½‖A†A‖`.

The published Lemma `lem:ADiscBound` (l. 2066) gives only `O(‖A†A‖)`.

**Coordinates.** Work in an orthonormal eigenbasis of `H`, `H = diag(E_1,…,E_d)`, and put
`x_i := e^{E_i/2} > 0`. Then entrywise, in this basis,

```
(S^-[M])_{ij} = x_j/(x_i+x_j) · M_{ij} ,     (S_c[M])_{ij} = √(x_i x_j)/(x_i+x_j) · M_{ij} .
```

*(With `ν = E_i − E_j`: `e^{ν/2} = x_i/x_j` gives `f_G(ν) = x_j/(x_i+x_j)`, and
`2cosh(ν/4) = (x_i+x_j)/√(x_i x_j)`. Both depend on `(i,j)` only through `(E_i,E_j)`, so they are
well defined on degenerate eigenspaces and no genericity assumption on `H` is needed.)*

*Remark (conventions).* The opposite Bohr convention `A_ν := Σ_{E_j−E_i=ν} Π_i A Π_j` is the
present problem with `H ↦ −H`, i.e. `x_i ↦ 1/x_i`. Since Theorem 2 below holds for **every**
Hermitian `H`, it covers both.

Both final referees re-derived this dictionary independently from the tex and confirmed
it against l. 591, 805–809, 869, 1053, 1060, 1728, 2076, with agreement of the
multiplier form to adaptive quadrature of the time integral at `4.4·10^{-14}`
(referee 2) and `2.5·10^{-16}` (this dossier). One citation slip inherited from the
previous round is corrected here: `eq:ScD` is at **l. 1076–1079** (label on l. 1079),
not "l. 1078–1083".

---

## 2. Main theorem, with a complete elementary proof

The proof below uses **no `L²(0,∞)` operator theory**: three ingredients only — positivity of the
Cauchy matrix, one algebraic identity, and the Schur product theorem. (The functional-analytic
route is retained as a second, independent proof in §2.4.)

Throughout, `‖·‖` is the operator norm, `‖A†A‖ = ‖A‖²`, `∘` is the Hadamard (entrywise) product,
and

```
Γ_{ij} := 2√(x_i x_j)/(x_i + x_j) ,        C_{ij} := 1/(x_i + x_j) .
```

### Lemma 1 (Gram matrix)

*`Γ = 2·diag(√x) · C · diag(√x) ⪰ 0`, and `Γ_{ii} = 1` for every `i`. If the `x_i` are pairwise
distinct, `Γ ≻ 0`.*

**Proof.** `C` is a Cauchy matrix with positive nodes. By the Cauchy determinant formula,
`det[1/(x_i+x_j)]_{i,j≤m} = Π_{i<j}(x_i−x_j)² / Π_{i,j≤m}(x_i+x_j)`, which is `> 0` whenever
`x_1,…,x_m` are pairwise distinct; the same applies to every leading principal minor, so by
Sylvester's criterion `C ≻ 0` for distinct nodes. For arbitrary positive nodes, `C` is a limit of
such matrices (perturb the nodes), hence `C ⪰ 0`. Congruence by the positive diagonal `diag(√x)`
preserves both. Finally `Γ_{ii} = 2x_i/(2x_i) = 1`. ∎

*(An equivalent one-line proof of `C ⪰ 0`: `C_{ij} = ∫_0^∞ e^{-x_i s}e^{-x_j s} ds` is a Gram
matrix. Either route is elementary; the determinant route is quoted because it also delivers
definiteness, which is what the strictness statement needs.)*

*(Equivalently, and this is the origin of the identity: `Γ_{ij} = ⟨u_{x_i}, u_{x_j}⟩` for the unit
vectors `u_x(s) := √(2x) e^{-xs} ∈ L²(0,∞)`; the algebraic proof above avoids needing this.)*

### Lemma 2 (Pick identity)

*Let `λ > 0` and `m_i := x_i/(x_i+λ) ∈ (0,1)`. Then*

```
P := [ (1 − m_i m_j) Γ_{ij} ]_{i,j}  =  Δ (J + λ C) Δ ,     Δ := diag( √(2λx_i)/(x_i+λ) ) ,
```

*where `J` is the all-ones matrix. Consequently `P ⪰ 0`, i.e.*

```
diag(m) Γ diag(m)  ⪯  Γ ,                                                          (2.1)
```

*and `P ≻ 0` whenever the `x_i` are pairwise distinct.*

**Proof.** `1 − m_i m_j = 1 − x_i x_j/((x_i+λ)(x_j+λ)) = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))`, hence

```
P_{ij} = (2√(x_i x_j)/(x_i+x_j)) · λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))
       = d_i d_j (x_i+x_j+λ)/(x_i+x_j) = d_i d_j (1 + λ/(x_i+x_j)) ,   d_i := √(2λx_i)/(x_i+λ),
```

which is the asserted factorisation. `J ⪰ 0` (rank one) and `C ⪰ 0` (Lemma 1), a sum of PSD
matrices is PSD, and congruence by the positive diagonal `Δ` preserves PSD. If the `x_i` are
distinct then `C ≻ 0`, so `J + λC ≻ 0` and `P ≻ 0`. ∎

*Verified symbolically for free positive symbols `x_1,…,x_n, λ`, `n = 2,3,4,5`
(`final_exact_checks.py` X1: `simplify(P − Δ(J+λC)Δ) = 0` in every case), and in **exact rational
arithmetic** — the congruence `P ↦ diag(x^{-1/2}) P diag(x^{-1/2})` makes every entry
`2(1−m_i m_j)/(x_i+x_j)` rational — on 3 400 samples with `x_i, λ` spanning `10^{±24}`, by exact
`LDLᵀ` over `ℚ`: 0 identity failures, 0 PSD failures (X2). Referee 1 reproduced this with
3 600 samples and his own pivoted `LDLᵀ`; referee 2 with 1 500 samples and an
independent characteristic-polynomial inertia test. Zero failures in all three.*

### Theorem 2 (the GCDK conjecture)

*For every Hermitian `H ∈ ℂ^{d×d}` and every `A ∈ ℂ^{d×d}`,*

```
‖ S_c[ (S^-[A])† S^-[A] ] ‖  ≤  ½ ‖A†A‖ ,
```

*with **strict** inequality whenever `A ≠ 0`.*

**Proof.** Work in an eigenbasis of `H` with `x_i = e^{E_i/2}`, and write `a_{ki}` for the entries
of `A`. Put

```
B := S^-[A] ,   B_{ki} = m^{(k)}_i a_{ki} ,   m^{(k)}_i := x_i/(x_k + x_i) ;
D := B†B ;      G := S_c[D] .
```

Note `m^{(k)}_i` is exactly the `m_i` of Lemma 2 with `λ = x_k`. `D` is Hermitian and the `S_c`
multiplier is real and symmetric in `(i,j)`, so `G` is Hermitian.

Fix `v ∈ ℂ^d`, `‖v‖ = 1`. Using `G_{ij} = ½Γ_{ij}·Σ_k \overline{B_{ki}}B_{kj}` and setting

```
e^{(k)}_i := a_{ki} v_i ,        c^{(k)}_i := B_{ki} v_i = m^{(k)}_i e^{(k)}_i ,
```

we get, purely by rearranging the double sum,

```
⟨v, G v⟩ = ½ Σ_k Σ_{i,j} \overline{c^{(k)}_i} Γ_{ij} c^{(k)}_j = ½ Σ_k ⟨c^{(k)}, Γ c^{(k)}⟩ .   (★)
```

Since `Γ ⪰ 0` (Lemma 1), (★) shows `G ⪰ 0`; hence `‖G‖ = max_{‖v‖=1} ⟨v,Gv⟩`.

*Step 1 (Pick).* `c^{(k)} = diag(m^{(k)}) e^{(k)}`, so by (2.1) with `λ = x_k`,

```
⟨c^{(k)}, Γ c^{(k)}⟩ ≤ ⟨e^{(k)}, Γ e^{(k)}⟩       for every k.                        (2.2)
```

*Step 2 (Schur product).* Summing over `k`,

```
Σ_k ⟨e^{(k)}, Γ e^{(k)}⟩ = Σ_{i,j} \bar v_i (Σ_k \overline{a_{ki}} a_{kj}) Γ_{ij} v_j
                        = ⟨ v , ((A†A) ∘ Γ) v ⟩ .
```

Now `‖A‖²I − A†A ⪰ 0` and `Γ ⪰ 0`, so by the **Schur product theorem**
`(‖A‖²I − A†A) ∘ Γ ⪰ 0`, i.e. `(A†A)∘Γ ⪯ ‖A‖² (I∘Γ) = ‖A‖²·diag(Γ_{11},…,Γ_{dd}) = ‖A‖² I`,
using `Γ_{ii} = 1` (Lemma 1). Hence

```
Σ_k ⟨e^{(k)}, Γ e^{(k)}⟩ ≤ ‖A‖² ‖v‖² = ‖A‖² .                                        (2.3)
```

Combining (★), (2.2), (2.3): `⟨v,Gv⟩ ≤ ½‖A‖² = ½‖A†A‖`; taking the maximum over unit `v` gives
the bound.

*Strictness.* Let `A ≠ 0` and let `v` attain `‖G‖`. Let `x^{(1)} < … < x^{(p)}` be the **distinct**
values among `x_1,…,x_d`, and for `w ∈ ℂ^d` write `ŵ_r := Σ_{i : x_i = x^{(r)}} w_i`. Because
`Γ_{ij}` and `m^{(k)}_i` depend on `i,j` only through `x_i,x_j`, we have
`⟨w,Γw⟩ = ⟨ŵ, Γ̂ ŵ⟩` and `\widehat{diag(m^{(k)})w} = diag(m̂^{(k)}) ŵ`, where `Γ̂, m̂^{(k)}` are the
same objects built from the distinct values. Two cases.

* If `ê^{(k)} = 0` for all `k`, then `ĉ^{(k)} = diag(m̂^{(k)})ê^{(k)} = 0` for all `k`, so by (★)
  `‖G‖ = ⟨v,Gv⟩ = 0 < ½‖A†A‖` (using `A ≠ 0`).
* Otherwise `ê^{(k_0)} ≠ 0` for some `k_0`. By Lemma 2 applied to the *distinct* nodes
  `x^{(1)},…,x^{(p)}` with `λ = x_{k_0}`, `P̂ = Γ̂ − diag(m̂)Γ̂diag(m̂) ≻ 0`, so
  `⟨ĉ^{(k_0)}, Γ̂ ĉ^{(k_0)}⟩ < ⟨ê^{(k_0)}, Γ̂ ê^{(k_0)}⟩` strictly; the other `k` still obey (2.2).
  Hence `‖G‖ < ½Σ_k⟨e^{(k)},Γe^{(k)}⟩ ≤ ½‖A‖²`. ∎

### Theorem 3 (the constant ½ is optimal and is not attained)

*Define `κ(d) := sup{ ‖S_c[(S^-[A])†S^-[A]]‖ / ‖A†A‖ : H = H† ∈ ℂ^{d×d}, 0 ≠ A ∈ ℂ^{d×d} }`.
Then `κ(d) = ½` for every `d ≥ 2`, and the supremum is **not attained**. Moreover `κ(1) = 1/8`.*

**Proof.** `κ(d) ≤ ½` and non-attainment are Theorem 2. For the lower bound take `d = 2`,
`H = diag(0,T)` with `T>0`, `A = |1⟩⟨2|` (so `‖A‖ = 1`); with `x_1 = 1`, `x_2 = X := e^{T/2}`:

```
B = S^-[A]:  B_{12} = X/(1+X) ;    D = B†B:  D_{22} = X²/(1+X)² ;
G = S_c[D]:  G_{22} = ½ · X²/(1+X)² ,   all other entries 0 ,
```

so the ratio is `½X²/(1+X)² → ½` as `T → ∞`. For `d > 2` embed by padding `A` with zeros and
choosing the extra energies arbitrarily: `B, D, G` remain supported on the same entries, so both
sides are unchanged. For `d = 1`, `ν = 0`, `S^-` multiplies by `½` and `S_c` by `½`, giving
`½·(½)² = 1/8`. ∎

*Numerical corroboration.* `kill_test.py` §0c: `T = 10` gives `0.493329546202` versus the closed
form `½(e⁵/(1+e⁵))² = 0.4933295462…`; `T = 100` gives `0.500000000000`. Referee 2's
independent 60-digit `mpmath` recomputation on the extremal family gives
`½ − r = 6.67·10^{-3}, 1.39·10^{-11}, 1.93·10^{-22}, 3.72·10^{-44}` at `T = 10, 50, 100, 200` —
the approach from below is genuine, not rounding.

### Theorem 4 (rectangular / two-Hamiltonian version)

*Let `λ_1,…,λ_m > 0`, `x_1,…,x_n > 0`, `A ∈ ℂ^{m×n}`, and set*

```
B_{ki} := (x_i/(λ_k + x_i)) a_{ki} ,   D := B†B ∈ ℂ^{n×n} ,   G_{ij} := (√(x_i x_j)/(x_i+x_j)) D_{ij} .
```

*Then `G ⪰ 0` and `‖G‖ ≤ ½‖A‖²`.*

**Proof.** Verbatim the proof of Theorem 2: the row index `k` enters only as the parameter `λ_k`
of Lemma 2, the column indices only through `x_i, x_j` in `Γ`; (★), (2.2) and the Schur-product
step (2.3) use neither `m = n` nor `λ = x`. In (2.3), `(A†A)∘Γ ⪯ ‖A‖²I` holds for rectangular
`A` unchanged, since `‖A‖²I_n − A†A ⪰ 0`. ∎

*(Equivalently: take `H` block diagonal on `ℂ^m ⊕ ℂ^n` and `A` supported on the off-diagonal
block. This is the form needed for non-square dilations.)*

### 2.4 Second, independent proof of (2.1) — the `L²(0,∞)` route

Retained because it explains *why* the theorem is true, and because it is the route that was
independently verified line by line by all four referees across the two rounds.

**Lemma 1′.** Let `𝓗 := L²((0,∞),ds)`, `u_x(s) := √(2x)e^{-xs}`, and for `λ>0`
`(T_λ g)(s) := λ∫_0^∞ e^{-λτ}g(s+τ)dτ`. Then (i) `‖u_x‖ = 1` and `⟨u_x,u_y⟩ = 2√(xy)/(x+y)`;
(ii) `T_λ u_x = (λ/(λ+x))u_x`, hence `(I−T_λ)u_x = (x/(λ+x))u_x = m_x u_x`; (iii) `‖I−T_λ‖ ≤ 1`,
with `‖(I−T_λ)g‖ < ‖g‖` for every `g ≠ 0`.

*Proof of (iii).* Extend `g` by zero to `g̃ ∈ L²(ℝ)`; with `h(τ) := λe^{λτ}1_{τ<0} ∈ L¹`,
`‖h‖_1 = 1`, one checks `(h*g̃)(s) = (T_λg)(s)` for `s>0` by the substitution `τ = −τ'`. Since
restriction to `(0,∞)` does not increase the `L²` norm, `‖(I−T_λ)g‖_𝓗 ≤ ‖g̃ − h*g̃‖_{L²(ℝ)}`.
With `F̂(ξ) = ∫F(τ)e^{-iξτ}dτ`, `ĥ(ξ) = λ/(λ−iξ)`, so `1−ĥ(ξ) = −iξ/(λ−iξ)` and
`|1−ĥ(ξ)| = |ξ|/√(λ²+ξ²) < 1` pointwise; Plancherel finishes, and the pointwise strict
inequality gives strictness. ∎

Then (2.1) is immediate: `‖Σ_i c_i m_i u_{x_i}‖² = ‖(I−T_λ)Σ_i c_i u_{x_i}‖² ≤ ‖Σ_i c_i u_{x_i}‖²`.
Conversely (2.1) is *exactly* the Pick-matrix condition for a contraction with prescribed
eigenvalues `m_i` on the `u_{x_i}`, so Lemma 2 and Lemma 1′(iii) are equivalent statements; Lemma
2 makes the `L²` machinery logically redundant.

*Remark.* `T_λ = λ(λ − d/ds)^{-1}` is the resolvent of the generator of left translation on
`L²(0,∞)`, and `I − T_λ = ½(I+V)` with `V` the Sz.-Nagy–Foiaş cogenerator, a contraction. The
Fourier computation is an elementary substitute.

*Symbolic verification* (`final_exact_checks.py` X3): sympy returns `ĥ = λ/(λ−iξ)`,
`1−ĥ = −iξ/(λ−iξ)`, `|1−ĥ|² = ξ²/(λ²+ξ²)`, `T_λu_x/u_x = λ/(λ+x)` — all exact.

---

## 3. Numerical falsification record (nothing depends on it; Theorems 2–4 are proved)

| test | source | worst ratio found | verdict |
|---|---|---|---|
| analytic anchors `H = 0`, `d = 2,4,7` | `kill_test.py` §0b | `0.125000000000000` exactly | matches `κ(1)=1/8` |
| two-level extremal family `E=(0,T)`, `A = e_1e_2^†`, `T = 1,2,5,10,20,50,100` | `kill_test.py` §0c | `T=10 → 0.493329546202` vs closed form `…462`; `T=100 → 0.500000000000` | matches Theorem 3 |
| local maximisation over `(E,A)`, `d = 2,3,4,5,6,8` | `kill_test.py` §1 (**complete**, not truncated) | `0.5000000000` in every dimension | no violation |
| L‑BFGS‑B maximisation, `d = 2,…,8,10`, many restarts | `kill_test2.py` / `.out` | `d=2` `0.50000000000000` … `d=10` `0.49999999999953` | every excess `≤ +1.1·10^{-16}` (one ulp) |
| `10⁵` random instances, `d ≤ 6` | `verify_proof.py` §S5 | `0.4939` | no violation |
| **referee 1**: 8 energy families × 5 matrix families, ~59 000 instances, `d ≤ 12`, degenerate / two-cluster / integer-lattice / Cauchy spectra; plus 40 000 **rectangular** with `λ,x` over 17 decades | independent code from the tex | `0.5000000000000003` (excess `+3.3·10^{-16}`) | no violation |
| **referee 2**: 305 000 instances over four seeds, 7 `A`-families × 6 `E`-families, `d ≤ 8`; fresh-seed L‑BFGS‑B+Nelder–Mead to `d = 12`; 60-digit `mpmath` recheck | independent code from the tex | max ratio `0.500000000000000`, every positive excess `≤ +5.6·10^{-16}` | no violation |
| **the decisive test** — GCDK's own `Ω(log d)` witness (`main.tex` l. 1936–1938): `H = Σ_{k=−2ⁿ}^{2ⁿ}k\|k⟩⟨k\|`, `A` the Kwapień matrix `1/(i−j)`; `d` up to 1025, several energy scalings | referee 2 + `final_v2_checks.py` V2 | `‖S^-A‖/‖A‖` climbs to `2.13` while the target ratio stays flat at `0.09–0.24` | `‖S^-A‖/‖A‖` grows as advertised; **the target ratio does not** |
| two independent implementations of the ratio (entrywise Bohr multipliers vs quadrature of `∫A(t)/cosh(2πt)dt`) | `final_v2_checks.py` V4 | agree to `8.3·10^{-17}` over energy spreads `1 … 800` | **now covers the near-extremal regime** — see §7 |

Exact/symbolic verification of every algebraic step (`final_exact_checks.py`, output
`final_exact_checks.out`):

| id | what | result |
|---|---|---|
| X1 | Pick identity, free positive symbols, `n = 2,3,4,5` | `simplify(P − Δ(J+λC)Δ) = 0` (exact) |
| X2 | exact-rational PSD of the Pick matrix via the rational congruence; `x_i,λ` over `10^{±3}`, `10^{±12}`, `10^{±24}` | 3 400 samples, **0** identity failures, **0** PSD failures; `J+λC` exactly positive **definite** in 500/500 distinct-node samples |
| X3 | Fourier symbol of `I − T_λ` | `ĥ = λ/(λ−iξ)`, `\|1−ĥ\|² = ξ²/(λ²+ξ²)`, `sup = 1` not attained |
| X4 | Nyström study of `‖I−T_λ‖` on a **fixed** domain with refining mesh | properly `λ`-dependent, always `< 1`, increasing to `1` as `h→0` |
| X5 | `∫dt/cosh(2πt) = 1/2` (sympy, exact); `∫e^{iνt}/cosh(2πt)dt = ½sech(ν/4)` at 50-digit precision, `ν = 0,…,60` | worst absolute deviation `1.0·10^{-49}` |
| X6 | identity (★) and `c^{(k)} = diag(m^{(k)})e^{(k)}` in **exact rational arithmetic**, 150 instances | residual exactly `0` |

---

## 4. Downstream: the discriminant corollary and its complexity bookkeeping

This is the section both final referees attacked hardest, and it is where every one of
the four blocking repairs lands. Its conclusions are now stated with the boundary
between **certificate** and **circuit** drawn explicitly in the same paragraph as each
claim, and with all quantifiers scoped.

### 4.1 Theorem 5 — explicit constant in the GCDK discriminant corollary

*Let `𝒯[·] = Σ_{a∈𝒜} A^a[·](A^a)†` be a completely positive map, `𝗧 := Σ_a A^a ⊗ conj(A^a)` its
matrix representation, and let*

```
𝗗 = Σ_a S_c[A^a] ⊗ conj(S_c[A^a]) − S_c[D] ⊗ I − I ⊗ conj(S_c[D]) ,
D = Σ_a (S^-[A^a])† S^-[A^a] ,
```

*be the continuous-time discriminant matrix of `2405.20322` §`sec:coherentDynDisc` (l. 2060–2062,
l. 2178) — equivalently the frustration-free parent Hamiltonian of the purified Gibbs state
`|√ρ⟩` (up to sign). Then*

```
‖S_c[D]‖ ≤ ½‖𝒯†[I]‖   and   ‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖ .
```

**Attribution, said out loud.** *Only the `½` is new.* Both steps of the proof below are
**GCDK's own**:

* the `¼‖𝗧‖` first term is their step at **l. 2180–2182** (*"By the integral representation of
  `eq:ScConjs` and the triangle inequality it follows that
  `‖Σ_a S_c[A^a]⊗conj(S_c[A^a])‖ ≤ ¼‖Σ_a A^a⊗conj(A^a)‖ = ¼‖𝗧‖`"*), reproduced verbatim;
* the reduction of the multi-Kraus case to the single-matrix lemma is **their dilation** at
  **l. 2184**.

What Theorem 5 adds is that the `O(·)` in their conclusion can be replaced by the **optimal**
constant `½`, via Theorem 2.

**Proof.** *First term (GCDK l. 2180–2182).* Write `U_t := e^{iHt}` and
`S_c[M] = ∫_ℝ p(t)U_t M U_t† dt` with `p(t) = 1/cosh(2πt) ≥ 0`, `∫p = ½`. For any `t,t'`,
`Σ_a U_tA^aU_t† ⊗ conj(U_{t'}A^aU_{t'}†) = (U_t⊗conj(U_{t'}))·𝗧·(U_t⊗conj(U_{t'}))†`,
because `conj(U†) = conj(U)†` and the conjugating unitaries factor out of the `a`-sum; this has
norm exactly `‖𝗧‖`. Hence
`‖Σ_a S_c[A^a]⊗conj(S_c[A^a])‖ = ‖∫∫p(t)p(t')(…)dtdt'‖ ≤ (∫p)²‖𝗧‖ = ¼‖𝗧‖`.

*Second term (GCDK's dilation, l. 2184, plus Theorem 2).* Fix `a_0∈𝒜`, put
`G := Σ_a |a⟩⟨a_0| ⊗ A^a` on `ℂ^{|𝒜|}⊗ℂ^d`, with Hamiltonian `Ĥ := I_𝒜 ⊗ H`. In the eigenbasis
`{|a⟩⊗|ψ_i⟩}` of `Ĥ` the Bohr multipliers depend on the index pair only through `(E_i,E_j)`, so
`S^-_{Ĥ} = I_𝒜 ⊗ S^-_H` and `S_{c,Ĥ} = I_𝒜 ⊗ S_{c,H}`. Then

```
G†G = |a_0⟩⟨a_0| ⊗ Σ_a (A^a)†A^a = |a_0⟩⟨a_0| ⊗ 𝒯†[I]   ⟹  ‖G†G‖ = ‖𝒯†[I]‖ ,
(S^-_{Ĥ}[G])† S^-_{Ĥ}[G] = |a_0⟩⟨a_0| ⊗ D ,      S_{c,Ĥ}[·] = |a_0⟩⟨a_0| ⊗ S_c[D] .
```

Applying **Theorem 2** (not Theorem 4: `G` is square) on `ℂ^{|𝒜|}⊗ℂ^d` with Hamiltonian `Ĥ` and
matrix `G`: `‖S_c[D]‖ = ‖S_{c,Ĥ}[(S^-_{Ĥ}[G])†S^-_{Ĥ}[G]]‖ ≤ ½‖G†G‖ = ½‖𝒯†[I]‖`. Finally
`‖S_c[D]⊗I + I⊗conj(S_c[D])‖ ≤ 2‖S_c[D]‖ ≤ ‖𝒯†[I]‖`, and the triangle inequality over the three
terms of `𝗗` finishes. ∎

*Independent numerical corroboration.* Referee 1: 4 000 random CP maps, `d ≤ 6`, `≤4` Kraus —
`max ‖S_c[D]‖/‖𝒯†[I]‖ = 0.4581`, `max ‖𝗗‖/(¼‖𝗧‖+‖𝒯†[I]‖) = 0.7476`. Referee 2: 6 000 random
CP maps, `d ≤ 7`, `≤6` Kraus, Hermitian and non-Hermitian — `0.4547` and `0.7108`, with the
first term saturating its `¼‖𝗧‖` bound exactly (`0.250000`). This dossier: 112 instances of
GCDK's own lattice model (§4.7), `max ‖S_c[D]‖/‖𝒯†[I]‖` reported in §4.7.

**Corollary 6 (spectral localisation).**
*`𝗗 ⪯ 0`, `𝗗|√ρ⟩ = 0`, and `spec(ℒ) = spec(𝒟)`* — **these three facts are GCDK's, not ours;
they are stated at `main.tex` l. 1369** (*"the discriminant `𝒟_β[·]` … has the same spectrum as
`ℒ_β[·]` since they are related by a similarity transformation. Moreover `𝒟_β[·]` is self-adjoint
with respect to the Hilbert–Schmidt inner product (since `ℒ_β[·]` is detailed balanced), and can
thus be interpreted as a Hamiltonian"*), and we cite them there. *Given them, Theorem 5 gives*

```
spec(−𝗗) ⊆ [ 0 , ¼‖𝗧‖ + ‖𝒯†[I]‖ ] ,
```

*so every eigenvalue of `ℒ` is real and lies in `[−(¼‖𝗧‖+‖𝒯†[I]‖), 0]`, and writing `Δ` for the
spectral gap, the **relative gap** of the parent Hamiltonian obeys*

```
Δ / ‖𝗗‖  ≥  Δ / ( ¼‖𝗧‖ + ‖𝒯†[I]‖ ) .
```

### 4.2 Where the constant actually lives in GCDK

Determined by exhaustive grep of `main.tex`, reproduced exactly by both referees:
`grep -n "ADiscBound\|DiscNormBound"` returns `{2058, 2066, 2170, 2184}` and `{1091}`. The lemma
is *defined* at l. 2066 and *cited* at exactly **two** places: l. 2170 (the conjecture sentence)
and l. 2184 (the proof of the corollary `‖𝗗‖ = O(‖𝗧‖+‖𝒯†[I]‖)`). The enclosing appendix label
`apx:DiscNormBound` is defined at l. 2058 and cited once, at l. 1091. That is the complete list.
Therefore:

* **Carries the constant:** exactly **one numbered statement** — the Corollary at l. 2172,
  `‖𝗗‖ = O(‖𝗧‖+‖𝒯†[I]‖)` — **plus one informal remark**, the claim at l. 1091 that *"in
  `apx:DiscNormBound` we show that in fact `‖𝗗‖ = ‖A‖` as the final application of `S_c`
  regularizes the norm"*.
* **Does NOT carry the constant:** `thr:spectral_gap_continuous_intro` and
  `thr:spectral_gap_discrete` (§`sec:spectral_gap`) and the mixing-time Corollary do **not**
  invoke `lem:ADiscBound`; they run through `prop:TruncatedIntegral` and Michalakis–Zwolak
  stability (l. 1409–1420). The discrete-time normalisation `s = 1 + (1/π)ln(1+β‖H‖/2)`
  (l. 1401, verbatim) likewise does **not** improve. Neither does the Lindbladian-simulation cost
  in §`sec:imp`, which is driven by block-encodings of `G'` and the coherent term `C`, not by `𝗗`.

> **Correction to the previous round** (referee 1 §1, referee 2's item 24). The previous
> "carries the constant" bullet list also included l. 588–605 (the algorithmic paragraph
> about block-encoding the discriminant) and l. 692–695 (the Szegedy open problem).
> **Neither cites `lem:ADiscBound` at all.** They are thematically related, not
> constant-carrying, and they have been removed from the bullet. The count is one
> numbered statement plus one informal remark.

So making that one constant explicit, and then writing down the complexity statement GCDK never
wrote, is the content below.

### 4.3 The published constant, made explicit — five readings, and an honest bracket

**Framing, before any number.** GCDK write `O(·)`. **They never claimed a constant.** Everything
in this subsection is *our reconstruction of their `O(·)`*, obtained by following their appendix
proof step by step, and the paper must say so in the abstract, not only in a limitations section.
The reconstruction is **reading-dependent by a factor of about 1.9**, and the honest way to quote
it is *"of order `10³`, reading-dependent"* — never a bare `1.5·10³`.

Following the appendix proof (`final_constants_v2.py`, output `final_constants_v2.out`):

```
‖S_c[D]‖ ≤ C_pub · ‖A†A‖ ,   C_pub = INNER × OUTER ,
INNER = (1 + e^{1/4}/(1−e^{-1/4}))² = 46.3058           [ max_{k,j}‖D_{[k,j]}‖, l. 2155+2166 ]
OUTER = Σ_{ℓ∈ℤ} e^{-|ℓ|/4} e^{1/4} B(|ℓ|)               [ affine block-diagonal sum ]
```

where `B(L)`, `L := |ℓ|`, bounds `‖S^±‖_{∞→∞}` for the modified Hamiltonian
`H'_λ := H_{[k,k]}+H_{[j,j]}−λI` of their proof, which satisfies `‖H'_λ‖ ≤ |ℓ|+1` by design.
**Five** readings:

| reading | `B(L)` | OUTER | `C_pub` | `2C_pub` |
|---|---|---:|---:|---:|
| **R0** — GCDK's **own** direct bound on `‖S^±‖_{∞→∞}`, `prop:TruncatedIntegral` l. 1971, which they themselves use at l. 1407 | `1 + (1/π)ln(1+(L+1)/2)` | 13.992 | **647.90** | 1295.8 |
| R1 `cor:concreteBounds` applied directly to `S^±` (the audition's reading) | `1 + ln(L+2)/π` | 15.588 | 721.82 | 1443.6 |
| R3 faithful to `cor:concreteBounds`, using the `0.59` its own proof gives | `1.09 + ln(L+2)/π` | 16.517 | 764.85 | 1529.7 |
| R2 faithful to `cor:concreteBounds` **as stated** (`S^± = ½I ± S^{[f̂_G]}`) | `3/2 + ln(L+2)/π` | 20.751 | 960.89 | 1921.8 |
| R4 the appendix's literal shorthand `(ln(L+2)+c)`, `c=1` (drops the `1/π`; evidently a typo) | `1 + ln(L+2)` | 26.858 | 1243.68 | 2487.4 |

> **Correction to the previous round — this is blocking risk item 2, and I verified referee 2's
> fifth reading against the tex myself.** The previous round wrote *"R1 is not faithful:
> `cor:concreteBounds` bounds `‖S^{[f̂_G]}‖`, so the extra `½` is mandatory; R2 is the tightest
> faithful reading"*, and quoted the range `722–1244`. **That is wrong about the source.**
> `prop:TruncatedIntegral` (l. 1971, quoted verbatim below) bounds `‖S^±‖_{∞→∞}` **directly**,
> with coefficient `1` and the strictly smaller logarithm, and GCDK use exactly that form at
> l. 1407:
>
> ```
> l. 1971:  ‖S^±‖_{∞→∞} ∈ [ ½ , 1 + (1/π)ln(1 + ‖H‖/2) ]
> l. 1407:  "‖S^+‖ = ‖S^-‖ ≤ 1 + (1/π)ln(1+β‖H‖/2) ≤ s   according to prop:TruncatedIntegral"
> ```
>
> Fed through the appendix chain with `‖H'_λ‖ ≤ |ℓ|+1` this gives `C_pub ≈ 648`, **below the whole
> previously stated range**. Both the "R2 is mandatory" argument and the range `722–1244` are
> withdrawn.

**Decision adopted everywhere in this dossier and in the paper.**

* The reconstructed constant is quoted as a **bracket**: `C_pub ≈ **650 – 1250**`, i.e. **of
  order `10³`, reading-dependent**. No single reading is privileged; R0 is the *smallest* and is
  the one built on GCDK's own bound, so quoting anything larger without the bracket would be
  flattering the result.
* The coefficient of `‖𝒯†[I]‖` in `‖𝗗‖` is `2C_pub ∈ [1.30·10³, 2.49·10³]` — the factor 2 is
  mandatory because `𝗗` contains **two** `S_c[D]` terms.
* Consequently, on GCDK's own lattice model (§4.7) the improvement in the certified relative gap
  is **a factor between `1.04·10³` and `1.99·10³`** — *"of order `10³`"*. The previous round's
  headline `1.54·10³` was the value at reading R2 alone and is withdrawn as a headline.

```
published:   ‖𝗗‖ ≤ ¼‖𝗧‖ + 2C_pub‖𝒯†[I]‖ ,  2C_pub of order 10³ (our reconstruction, 1.30–2.49·10³)
this work:   ‖𝗗‖ ≤ ¼‖𝗧‖ +        1 · ‖𝒯†[I]‖ ,      and the ½ inside is optimal (Thm 3).
```

### 4.4 The three certifiable subnormalisations — and which of them are *constructions*

`‖𝗗‖` is precisely the minimum subnormalisation of any block-encoding of `𝗗`. Three certificates
for the coefficient of `‖𝒯†[I]‖` in `‖S_c[D]‖`:

| route | certificate for `‖S_c[D]‖/‖𝒯†[I]‖` | `β‖H‖`-dependence | constructive? |
|---|---|---|---|
| **(N)** naive: bound GCDK's own `eq:ScD` term by term | `3/8 + L/2`, `L = ‖S‖_{∞→∞}` | `Θ(log β‖H‖)` | **yes — and now proved, Proposition N′** |
| **(G)** GCDK `lem:ADiscBound`, constants reconstructed | `≈ 650–1250` | none | **no** (an upper bound only) |
| **(T)** **this work, Theorem 5** | **`1/2`, optimal by Theorem 3** | none | **no** (an upper bound only) — see §4.5 |

**Proposition N (the elementary baseline, as an inequality).** *With `L := ‖S‖_{∞→∞}`,*
`‖S_c[D]‖ ≤ (3/8 + L/2)·‖𝒯†[I]‖`.

**Proof.** GCDK's identity `eq:ScD` (l. 1076–1079), extended to several Kraus operators by
linearity of its derivation (using `S^-[A]† = S^+[A†]`), reads

```
S_c[D] = ½ S_c[ Σ_a ( A^{a†}A^a + S[A^{a†}]A^a − A^{a†}S[A^a] ) ] − ½ Σ_a S_c[A^{a†}]S_c[A^a] .
```

Use `‖S_c‖_{∞→∞} ≤ ½` (immediate from `S_c[M] = ∫p(t)M(t)dt`, `∫p = ½`); `S[A]† = −S[A†]`
(l. 1069); and, for any families, the operator Cauchy–Schwarz inequality
`‖Σ_a X_a†Y_a‖ ≤ ‖Σ_a X_a†X_a‖^{1/2}‖Σ_a Y_a†Y_a‖^{1/2}`. With `G = Σ_a|a⟩⟨a_0|⊗A^a` the
Stinespring dilation, `‖Σ_a S[A^a]†S[A^a]‖ = ‖(I⊗S)[G]‖² ≤ L²‖G‖² = L²‖𝒯†[I]‖` by GCDK's
`thm:SSOStrength` (l. 1949 ff.; the step actually used —
`‖S^{[f]}‖^{cb}_{∞→∞} = ‖S^{[f]}‖_{∞→∞}` for Schur multipliers — is unconditional, so the
citation survives the fact that `f̂_G ∉ [0,1]`), and likewise
`‖Σ_a S_c[A^a]†S_c[A^a]‖ ≤ ¼‖𝒯†[I]‖`. Hence
`‖S_c[D]‖ ≤ ½·½·(1 + 2L)‖𝒯†[I]‖ + ½·¼‖𝒯†[I]‖ = (3/8 + L/2)‖𝒯†[I]‖`. ∎

*This is exactly the estimate GCDK refer to at l. 1091 — "this suggests that the operator norm
might be as large as `log(‖H‖)‖A‖`" — and the one their Lemma is designed to beat.*

Numbers (`final_constants_v2.out`), with `L = 1 + ln(1+β‖H‖)/π`:

| `β‖H‖` | `L` | (N) `3/8+L/2` | ratio to `½` |
|---|---|---|---|
| `10⁰` | 1.221 | 0.985 | 1.97× |
| `10³` | 3.199 | 1.975 | 3.95× |
| `10⁶` | 5.398 | 3.074 | 6.15× |
| `10⁹` | 7.596 | 4.173 | 8.35× |
| `10¹²` | 9.795 | 5.273 | 10.55× |

With GCDK's *implementable* `L_impl = ln(1+2β‖H‖/(πε))/π` (`thm:SImp`), the certificate the
route yields is `3/8 + L_impl/2` — **the two are different numbers, and the previous round's
sentence conflated them** (referee 1 §3 table):

| `β‖H‖`, `ε` | `L_impl` | certificate `3/8 + L_impl/2` | ratio to `½` |
|---|---|---|---|
| `10³`, `10^{-6}` | 6.453 | 3.601 | 7.20× |
| `10⁶`, `10^{-6}` | 8.651 | 4.701 | 9.40× |
| `10¹²`, `10^{-9}` | 15.248 | 7.999 | 16.0× |

**An observation that must be in the paper, because it reframes the contribution honestly.**
(N) exceeds (G) only when `ln(1+β‖H‖) > 4.07·10³` (reading R0) or `> 6.03·10³` (reading R2). So
under **every** reading, the published constant-free bound is *never* quantitatively better than
the elementary bound it replaces, in any conceivable physical regime; its value is purely
asymptotic. **Theorem 5 is the first bound on `‖𝗗‖` that is both `β‖H‖`-independent and
quantitatively useful**, and it is optimal. That is a sharper and more defensible framing than
"`≈10³ → 1`".

### 4.5 Certificate versus circuit — the LCU was attempted; here is what it gives

This is blocking risk item 3, and the attempt was made in full. The outcome is: **route (N) is
now genuinely constructive, with the LCU and the ancilla/error bookkeeping written out
(Proposition N′); route (T) is not, and Proposition L explains why the natural family of
constructions cannot reach it.** Accordingly every downstream comparison below is stated as
**certificate versus certificate**, in the same paragraph as the claim.

**Input model.** Fix `𝒯[·] = Σ_{a∈𝒜}A^a[·](A^a)†`, `J := |𝒜|`, and the Stinespring dilation
`G = Σ_a|a⟩⟨a_0|⊗A^a`, so `‖G‖² = ‖𝒯†[I]‖`. Assume:
(i) an `(α_G, m_G, 0)`-block-encoding `U_G` of `G`, `α_G ≥ ‖G‖`;
(ii) controlled `e^{iĤt}` for `Ĥ = I_𝒜⊗H` (and `e^{-iH^⊤t}` on the conjugate copy), `|t| ≤ T`;
(iii) GCDK's `thm:SImp` (l. 594–605, restated l. 1517): from a block-encoding of `M` with `‖M‖ ≤ 1` one obtains a
block-encoding of `S̃[M]` with `‖S[M]−S̃[M]‖ ≤ ε` at subnormalisation
`L_ε := (1/π)ln(1+2‖H‖/(πε))`, using **one** use of the input block-encoding and `Õ(1)`
controlled Hamiltonian-simulation time.
*(For GCDK's Pauli-lattice model, PREPARE over the `3n` indices plus SELECT over the `3n` Paulis
gives `α_G = √(3n) = ‖G‖` and `α_𝗧 = 3n = ‖𝗧‖` **exactly**, so the input model is tight there
and adds nothing to the comparison.)*

**Step 0 (the outer `S_c`, as an exact LCU).** `p(t) = 1/cosh(2πt) ≥ 0`, `∫p = ½`. Discretise
`t_k = −T + kh`, `h = 2T/N`, `p_k := p(t_k)h`, `C := Σ_k p_k`. Let `U_p|0^q⟩ = C^{-1/2}Σ_k√(p_k)|k⟩`
(`q = ⌈log₂N⌉` ancillas; preparable to accuracy `ε` with `polylog(1/ε)` gates by QSP) and
`SEL := Σ_k|k⟩⟨k|⊗e^{-iĤt_k}` (so `SEL† = Σ_k|k⟩⟨k|⊗U_{t_k}`, `U_t := e^{iĤt}`). Then, reading
right to left,

```
(U_p†⊗I)·SEL†·(I⊗U_M)·SEL·(U_p⊗I)
```

is a `(C·α_M, q+m_M, ·)`-block-encoding of the Riemann sum `Σ_k p_k U_{t_k}MU_{t_k}† → S_c[M]`,
for any `(α_M,m_M,0)`-block-encoding `U_M` of `M`. *(The `|0^{m_M}⟩`-block of `U_M`'s output is
preserved by `SEL†` and `U_p†`, which act only on the time register, so the two flag registers do
not mix; the projected block is `(Cα_M)^{-1}Σ_k p_k U_{t_k}MU_{t_k}†`.)* Taking `T = O(log(1/ε))` (the kernel decays like
`e^{-2πt}`) and `N = O(‖Ĥ‖log(1/ε) + log²(1/ε))` — LJL's quadrature analysis, `main.tex`
eq. (quadrature), is for exactly this kernel family — the truncation-plus-discretisation error is
`≤ ε‖M‖`. Since `C → ∫p = ½`, the subnormalisation is `(½+O(ε))α_M`.

> **Note this, because it is the whole story:** the `S_c` step contributes the factor
> `∫p = ½` and **nothing else**. It can never deliver a subnormalisation smaller than `½‖M‖`,
> whatever cancellation `S_c` produces inside `M`.

**Proposition N′ (route (N) is constructive).** *Under (i)–(iii), for every `ε ∈ (0,1/3]` there is
a block-encoding of `𝗗` with subnormalisation*

```
α_N = ¼ α_𝗧 + ( ¾ + L_{ε'} ) α_G² ,     ε' := ε / (8(1+L_ε)) ,
```

*error `≤ ε(α_𝗧+α_G²)` in operator norm, and `m_G + m_𝗧 + 2q + O(1)` ancillas, using `O(1)` uses
of `U_G`, `U_𝗧` and `Õ(1)` controlled Hamiltonian-simulation time. With `α_G = ‖G‖` and
`α_𝗧 = ‖𝗧‖` this is exactly the `(N)` row: `α_N = ¼‖𝗧‖ + (¾+L)‖𝒯†[I]‖`.*

**Proof.** Take the three terms of `eq:ScD` (Proposition N) separately.

*(a)* `𝒯†[I]`: `U_G†U_G` block-encodes `G†G` at `α_G²`; Step 0 gives `S_c[𝒯†[I]]` at `Cα_G²`.
Contribution to `S_c[D]`: `½·½α_G² = ¼α_G²`.

*(b)* `X := Σ_a(S[A^a]†A^a − (A^a)†S[A^a])`: by (iii) applied on the dilated Hamiltonian `Ĥ` (the
Bohr multipliers of `I_𝒜⊗H` depend on the index pair only through `(E_i,E_j)`, so
`I_𝒜⊗S_H = S_{Ĥ}`), one use of `U_G` gives a block-encoding of `(I_𝒜⊗S̃)[G]` at `L_{ε'}α_G`.
Multiplying with `U_G` in each order and combining the two with a one-qubit LCU gives `X̃` at
`2L_{ε'}α_G²`. Step 0 then gives `S_c[X̃]` at `2CL_{ε'}α_G²`. Contribution: `½·L_{ε'}α_G²`.

*(c)* `Σ_a S_c[A^a]†S_c[A^a]`: Step 0 applied to `U_G` itself gives `(I_𝒜⊗S_c)[G]` at `Cα_G`;
its `†`-product with itself gives the sum at `C²α_G²`. Contribution: `½·¼α_G² = ⅛α_G²`.

A three-branch LCU over (a),(b),(c) with the weights above yields `S_c[D]` at
`(¼+½L_{ε'}+⅛)α_G² = (3/8+L_{ε'}/2)α_G²`. The two copies `S_c[D]⊗I` and `I⊗conj(S_c[D])` cost
that twice. For the first term of `𝗗`, the same Step 0 with **two** time registers gives
`Σ_a S_c[A^a]⊗conj(S_c[A^a]) = ∫∫p(t)p(t')(U_t⊗conj(U_{t'}))𝗧(…)†dtdt'` at `C²α_𝗧 ≈ ¼α_𝗧`. A
final three-branch LCU assembles `𝗗` at `α_N = ¼α_𝗧 + 2(3/8+L_{ε'}/2)α_G²`. Each `S̃` and each
quadrature contributes at most `ε'` relative error to a term whose subnormalisation is at most
`(1+L_ε)α_G²`, and there are at most 8 such contributions, so the choice of `ε'` gives total
error `≤ ε(α_𝗧+α_G²)`. Ancillas: `m_G` (or `m_𝗧`), one time register per `S_c` (two for the first
term), and `O(1)` LCU branch qubits. ∎

*Sanity.* At `β‖H‖ = 10⁶`, `ε = 10^{-6}`, on the lattice model, `α_N = ¼·3n + (¾+8.651)·3n`
`= 28.96 n` with the implementable `L_impl = 8.651`, or `19.19 n` with the information-theoretic
`L = 5.398`. Theorem 5's certificate is `3.75 n`, and the truth at `β = 0` is `n` (Theorem 6′).

**Proposition L (why this family stops at `Θ(log)`).** *Consider any construction of the form
"block-encode a matrix `M` at subnormalisation `α_M ≥ ‖M‖`, then apply the Step-0 time-average
LCU to obtain `S_c[M]`". Its subnormalisation is `(∫p)α_M = ½α_M ≥ ½‖M‖`. Consequently:*

1. *via `M = D` (the direct route): the subnormalisation is `≥ ½‖D‖`, and on GCDK's own
   `Ω(log d)` family (l. 1936–1938 — `H` the integer ladder, `A` the Kwapień matrix `1/(i−j)`)
   `‖D‖/‖𝒯†[I]‖ = ‖S^-[A]‖²/‖A‖²` grows without bound, so this route is `Ω(log²d)` times
   Theorem 5's value;*
2. *via `M` = the `eq:ScD` bracket (route (N)): the subnormalisation is `Θ(log β‖H‖)`, because
   `‖Σ_a(S[A^a]†A^a − (A^a)†S[A^a])‖/‖𝒯†[I]‖` grows on the same family. This is
   Proposition N′, and it is the better of the two.*

*Hence the gain of Theorem 2 — which is a **cancellation inside** `S_c`, produced by the Pick
contraction of Lemma 2 — is invisible to both, because an LCU can only ever **add**
subnormalisations.*

**Proof.** The first sentence is Step 0 together with the fact that any block-encoding of `M` has
`α_M ≥ ‖M‖` (immediate from `‖(⟨0|⊗I)U(|0⟩⊗I)‖ ≤ 1`). For (1), `D = (S^-_{Ĥ}[G])†S^-_{Ĥ}[G]`, so
`‖D‖ = ‖S^-[G]‖²`, and GCDK's Proposition at l. 1936–1938 exhibits, for each `d`, a Hermitian `H`
and a matrix `A` with `‖S^-[A]‖/‖A‖ = Ω(log d)`. For (2), the same family makes the bracket's
norm grow. ∎

**The numbers behind Proposition L** (`final_v2_checks.py` V2, GCDK's own witness — `H` the
integer ladder `Σ_{k=−m}^{m}k|k⟩⟨k|` scaled, `A` the Kwapień matrix `1/(i−j)`):

| `d` | scale | `‖S^-A‖/‖A‖` | `‖D‖/‖A†A‖` | `‖[S[A],A]‖/‖A†A‖` | **target** `‖S_c[D]‖/‖A†A‖` |
|---:|---:|---:|---:|---:|---:|
| 17 | 0.25 | 0.520 | 0.271 | 0.110 | 0.132 |
| 17 | 4.00 | 0.928 | 0.860 | 0.394 | 0.184 |
| 65 | 4.00 | 1.247 | 1.554 | 0.444 | 0.167 |
| 257 | 1.00 | 1.321 | 1.746 | 0.449 | 0.223 |
| 257 | 4.00 | 1.634 | 2.670 | 0.513 | 0.160 |
| 1025 | 0.25 | **1.338** | 1.789 | 0.451 | **0.240** |
| 1025 | 1.00 | 1.736 | 3.012 | 0.530 | 0.223 |
| 1025 | 4.00 | **2.052** | **4.209** | **0.580** | 0.158 |

Everything an LCU would have to pay for — `‖S^-[A]‖`, `‖D‖`, the `eq:ScD` bracket — grows with
`d`; the quantity Theorem 2 controls does not. (The `d = 1025`, scale `0.25` row reproduces
referee 2's independently computed `1.3377 / 0.2401` to four digits, from code written from the
tex with no shared implementation.)

> **Consequence, stated in the same paragraph as every downstream claim (blocking risk item 3).**
> **Theorem 5 is a certificate, not a circuit.** It upper-bounds `‖𝗗‖`; it does **not** exhibit a
> block-encoding of `𝗗` at subnormalisation `¼‖𝗧‖+‖𝒯†[I]‖`, and Proposition L shows that the
> natural LCU family cannot produce one. Amplification does not rescue it: uniform singular-value
> amplification from subnormalisation `α'` down to `α` costs `Θ(α'/α)` queries, exactly cancelling
> the gain. **Therefore every comparison in §4.6–§4.7 between (N), (G) and (T) is a comparison of
> certificates with certificates, and is labelled as such.** Closing the remaining
> `Θ(log β‖H‖)` gap between the best written-down construction and the now-known optimum is
> Open Problem 3 (§6), and it is now a *sharp* question rather than a vague one, because
> Proposition N′ pins the constructive side and Proposition L identifies exactly what a better
> construction would have to do.

### 4.6 Theorem 7 — the query-cost statement GCDK never wrote, correctly scoped

> **Scope warning, which is part of the theorem.** Item 3 below is about **routes that consume
> the given block-encoding `U` of `𝗗`**. It is **not** a statement about every route to `|√ρ⟩`.
> Leng–Jiang–Lin (arXiv:2604.22996) give a QSVT route to `|√ρ⟩` that never block-encodes `𝗗` and
> whose cost does not contain `‖𝗗‖` at all; see §4.9. The previous round's universal quantifier
> ("in every route", "every QSVT/QPE/adiabatic route") was **false** and is deleted here and from
> the abstract.

*Let `𝒯` be as above, `𝗗` its discriminant, `Δ := gap(𝗗) = gap(ℒ) > 0` (ergodic case), and
suppose we are given an `(α,m,ε_BE)`-block-encoding `U` of `𝗗` together with an initial state
`|ψ₀⟩` with `|⟨√ρ|ψ₀⟩| ≥ η`. Then:*

1. *(**necessity**) `α ≥ ‖𝗗‖ − ε_BE`; no block-encoding can do better.*
2. *(**sufficiency of the certificate**) `α = ¼‖𝗧‖ + ‖𝒯†[I]‖` is admissible — this is Theorem 5.
   The witnessing block-encoding is the unitary dilation of `𝗗/α`; it is **not** constructive
   (§4.5).*
3. *(**cost, for routes through `U`**) QSVT eigenstate filtering [Lin–Tong 2020;
   Gilyén–Su–Low–Wiebe 2019] prepares a state `ε`-close to `|√ρ⟩` using
   `O( (α/Δ)·η^{-1}·log(1/ε) )` uses of `U`, `U†`; the same `α/Δ` factor governs QPE on
   `e^{i𝗗t}` (which needs `t = Ω(1/Δ)` and costs `O(αt)` per run) and any
   Hamiltonian-simulation-based adiabatic/annealing path built on `U`. **For every route that
   consumes `U`,** the query cost is linear in `α`, and the degree `Θ((α/Δ)log(1/ε))` of the
   filtering polynomial is optimal in the polynomial-approximation sense.*

*Consequently, for routes through `U`, the **certified** query cost improves from
`O((¼‖𝗧‖+2C_pub‖𝒯†[I]‖)/Δ · η^{-1}log(1/ε))` to `O((¼‖𝗧‖+‖𝒯†[I]‖)/Δ · η^{-1}log(1/ε))`, a
factor of order `10³` in the `α/Δ` factor (reading-dependent, §4.3). This is an improvement in
what a **certificate** guarantees, not in any circuit we exhibit (§4.5).*

Item 3 is quoted from the literature, not re-proved here; items 1–2 are the new content, and 2
is sharp. **The `η^{-1}` is part of the statement and must never be dropped** — see §4.7.

### 4.7 The GCDK lattice model, concretely, with exact numerics

GCDK's own spectral-gap setting (`main.tex` §`sec:spectral_gap`, l. 1360 ff.): a chain/lattice `Λ`
of `n` qubits, `𝒯[·] = Σ_{a∈Λ}Σ_{α∈[3]} σ^a_α [·] σ^a_α`. Then

* `𝒯†[I] = Σ_{a,α}(σ^a_α)² = 3n·I`, so `‖𝒯†[I]‖ = 3n`;
* `𝗧 = Σ_{a,α}σ^a_α ⊗ conj(σ^a_α) = Σ_a 𝗧_a` with
  `𝗧_a = σ_x⊗σ_x − σ_y⊗σ_y + σ_z⊗σ_z = 4|Ω⟩⟨Ω| − I` on site `a` of the two copies
  (`|Ω⟩ = (|00⟩+|11⟩)/√2`), spectrum `{3,−1,−1,−1}`, `‖𝗧_a‖ = 3`. The site terms act on disjoint
  tensor factors and commute, so `spec(𝗧) = {Σ_a s_a : s_a ∈ {3,−1,−1,−1}}`, giving
  `‖𝗧‖ = 3n` and **`min spec(𝗧) = −n`**.

Both closed forms and the minimum are verified exactly for `n = 1,…,5` in `final_v2_checks.out`
(V1). *(The comment in the old `final_constants.out` §IV describing the site term as
`2·SWAP − I` with spectrum `{1,1,1,−3}` was **wrong** — that is `Σ_α σ_α⊗σ_α`, without the
complex conjugation, and `conj(σ_y) = −σ_y`. The norm `3n` is unaffected; the comment is
corrected in `final_constants_v2.out`.)*

#### Theorem 6′ (`‖𝗗‖ = n` exactly at `β = 0`; hence `‖𝗗‖ = Ω(n)`)

*For the GCDK Pauli-lattice model at `β = 0`,*

```
𝗗 = ¼𝗧 − (3n/4)·I ,        and       ‖𝗗‖ = n     exactly.
```

*Consequently `‖𝗗‖ = Ω(n)`, and combined with Theorem 5 (`‖𝗗‖ ≤ 3.75n`), `‖𝗗‖ = Θ(n)` for the
model at `β = 0` and, by continuity of the spectrum in `β`, for all `β` below an `n`-independent
threshold.*

**Proof.** At `β = 0` every Bohr frequency is `0`, so `S^- = ½·id` and `S_c = ½·id` as
superoperators. Hence `D = Σ_{a,α}(σ^a_α/2)†(σ^a_α/2) = ¼·3n·I`, so `S_c[D] = (3n/8)I` and

```
𝗗 = Σ_{a,α}(σ^a_α/2)⊗conj(σ^a_α/2) − (3n/8)I − (3n/8)I = ¼𝗧 − (3n/4)I .
```

Since `spec(𝗧) ⊆ [−n, 3n]` with both endpoints attained (the site terms commute and each has
spectrum `{3,−1,−1,−1}`), `spec(𝗗) = ¼spec(𝗧) − 3n/4 ⊆ [−n, 0]` with `−n` attained. Hence
`‖𝗗‖ = n`. ∎

*Verified numerically (`final_v2_checks.py` V1, and independently by referee 2 for `n ≤ 4`):*

```
 n    min spec bfT     ||bfT||      ||bfD||    | ||bfD|| - n |
 1  -1.000000000000     3.0000   1.000000000000     0.00e+00
 2  -2.000000000000     6.0000   2.000000000000     4.44e-16
 3  -3.000000000000     9.0000   3.000000000000     4.00e-15
 4  -4.000000000000    12.0000   4.000000000000     8.88e-15
 5  -5.000000000000    15.0000   5.000000000000     3.02e-14
```

> **This replaces the previous round's `Θ(n)` "inferred from `n ≤ 4`"** (blocking risk item 4,
> referee 1 §4.6, referee 2 §4.2). The `Ω(n)` half is now a theorem, not an extrapolation from
> four data points, and `Θ(n)` for the *upper* side is Theorem 5.

#### The certificate ladder on the model — **certificates only**

Using GCDK's `thr:spectral_gap_continuous_intro` (l. 636–645: gap `≥ ½` for all `β < β*`, `β*`
independent of `|Λ|`):

| certificate for `‖𝗗‖` | value | certified relative gap `Δ/‖𝗗‖` |
|---|---|---|
| published (G), reading R2 | `5.77·10³ n` | `1/(1.15·10⁴ n)` |
| published (G), reading R0 | `3.89·10³ n` | `1/(7.78·10³ n)` |
| naive (N), `β‖H‖ = 10⁶`, information-theoretic `L` | `19.19 n` | `1/(38.4 n)` |
| naive (N), `β‖H‖ = 10⁶`, `ε=10^{-6}`, implementable `L_impl` (Proposition N′) — **the only constructive row** | `28.96 n` | `1/(57.9 n)` |
| **this work (T)** | **`3.75 n`** | **`1/(7.5 n)`** |
| *the truth* (exact, `β = 0`, Theorem 6′) | `1.00 n` | `1/(2 n)` |

**Improvement in the certified relative gap over the reconstructed published bound: a factor
between `1.04·10³` (R0) and `1.99·10³` (R4) — of order `10³`, reading-dependent.** Over the
naive certificate at `β‖H‖ = 10⁶`: `5.12×` (information-theoretic `L`) or `7.7×` (implementable).

**What is `Θ(n)`, and what is not — read this before quoting anything.**

* For a `(k,ℓ)`-local Hamiltonian on `Λ`, `‖H‖ = Θ(n)`, so `L = 1 + ln(1+β‖H‖)/π = Θ(log n)`.
  Hence the **certificate** of route (N) is `¼·3n + (¾+Θ(log n))·3n = Θ(n log n)`, while
  Theorem 5's **certificate** is `3.75n = Θ(n)`. **This is a comparison of two certificates**
  (§4.5); it is *not* a statement that any circuit got faster.
* What is `Θ(n)` in Theorem 7(3) is the **factor `α/Δ`**, not the total cost. The total cost is
  `O((α/Δ)·η^{-1}·log(1/ε))`, and `η = |⟨√ρ|ψ₀⟩|` is **not** `Ω(1)` for the natural start: for
  `|ψ₀⟩ = |Ω⟩` (the maximally entangled / infinite-temperature purification) and a local
  Hamiltonian, `η = exp(−Θ(β²n))`, i.e. exponentially small in `n`. **The total certified cost is
  therefore not `Θ(n)`**, and the previous round's abstract sentence `Õ(n log n) → Θ(n)` is
  **deleted** (blocking risk items 1 and 4). The correct sentence is: *the certified value of
  `α/Δ` improves from `Θ(n log n)` to `Θ(n)`, with the warm-start overlap `η^{-1}` a separate and
  unimproved factor.*

**How tight is `3.75n` — on the instances tested?** `final_v2_checks.py` V5/V6 builds the exact
parent Hamiltonian on the doubled space (dimension `4ⁿ`) for **four** Hamiltonian families (TFIM
`Σσ^zσ^z + 0.7Σσ^x`; a random nearest-neighbour Heisenberg-type model; an XXZ chain with field; a
random 1-local model) at `β ∈ {0, 0.2, 0.5, 1, 2, 3, 5}`, `n ≤ 4` — **112 instances**, against the
previous round's 24. Sanity: `max‖𝗗 − 𝗗†‖ = 1.4·10^{-15}`, `max|top eigenvalue of 𝗗| =
1.1·10^{-14}` (i.e. `0`).

| quantity | range over the 112 instances |
|---|---|
| `‖𝗗‖ / (¼‖𝗧‖+‖𝒯†[I]‖)` — **Theorem 5** | **`0.267 … 0.764`**, i.e. the bound is loose by a factor **`1.31 … 3.75`** |
| `‖𝗗‖ / n` | `1.000 … 2.864` (the lower endpoint is attained exactly at `β = 0`, Theorem 6′) |
| `‖S_c[D]‖ / ‖𝒯†[I]‖` — the quantity Theorem 5 bounds by `½` | `0.1250 … 0.4780` ✓ |

**The sentence in the paper is "on the instances tested", never "on physical instances"** (risk
item 8). Referee 2's independent fresh instances gave `1.36` and `‖𝗗‖/n` up to `2.76`; the
previous round's advertised windows (`1.6–3.7` and `1.0–2.4 n`) excluded **both**, which is
exactly the over-generalisation he flagged. The widened windows above contain them, and are
reproducible (`final_v2_determinism.py`).

### 4.8 What this does **not** give — stated plainly

1. **It is a certificate, not a circuit** (§4.5, Propositions N′ and L). This is the single most
   important caveat and it appears in §4.5, §4.6 and §4.7, not in a footnote.
2. **No claim about routes that do not consume a block-encoding of `𝗗`.** See §4.9.
3. **GCDK's literal Szegedy question is still open; the quadratic gap speed-up is not.** GCDK ask
   (l. 690–696) for a discriminant block-encoding with **no** subnormalisation, which is what
   Szegedy-type quantum fast-forwarding needs. Theorem 5 reduces the subnormalisation to its
   optimal value; it does not remove it, so *their literal question is untouched*. But the
   sentence "the Szegedy quadratic speed-up remains open" — as the previous round wrote it — is
   **misleading and is deleted**: Leng–Jiang–Lin obtain a quadratic improvement in gap dependence
   for this family of samplers by **circumventing** the question (§4.9), not by answering it.
4. **The `log` in the discrete-time normalisation is real.** `s = 1 + (1/π)ln(1+β‖H‖/2)`
   (l. 1401) exists to make `‖D^{a,α}‖ = ‖S^-[A]‖²/s² ≤ 1`, and `‖S^-[A]‖/‖A‖ = Ω(log d)` is
   genuine (GCDK's own Proposition at l. 1936, reproduced to `d = 1025`). Theorem 2 bounds
   `S_c[D]`, not `D`, and does not improve `s`, hence does not improve
   `thr:spectral_gap_discrete`'s `1/(6|Λ|s²)`.
5. **No mixing-time improvement.** The gap bounds of §`sec:spectral_gap` do not use
   `lem:ADiscBound` (§4.2); the mixing-time corollary is untouched.

### 4.9 Positioning against Leng–Jiang–Lin, arXiv:2604.22996 — mandatory

Read in full this round (source in `campaign/literature/gibbs-mixing/2604.22996/`).

**What they do.** For KMS-detailed-balanced Lindbladians written in Kossakowski form
`ℒ[·] = −i[G_c,·] + Σ_{ν,ν'}α_{νν'}(A_ν·A_{ν'}† − ½{A_{ν'}†A_ν,·})` with Kossakowski matrix
`(α_{νν'}) ⪰ 0` (their `G_c` is the coherent term, not our Stinespring dilation `G`)
(`appendix.tex` Thm `sum-of-squares-kossa`), the vectorised parent Hamiltonian (their `𝓗̂`, not to be confused with the dilated
Hamiltonian `Ĥ = I_𝒜⊗H` of §4.5) factorises as `𝓗̂ = 𝔅†𝔅` with `𝔅` a noncommutative
first-order (gradient-type) operator built from
`B^♯ = σ^{1/4}Bσ^{-1/4}` and `B^♭ = σ^{-1/4}Bσ^{1/4}`. The smallest nonzero singular value of
`𝔅` is `√Δ`, so QSVT singular-value filtering prepares `|σ^{1/2}⟩`. Their Theorem 1
(`main.tex` l. 412–422, quoted verbatim in `openness_probes/06b_…txt`):

> given a factorisation with `J` jump operators and a warm start `|φ⟩` with
> `|⟨φ|σ^{1/2}⟩|² = Ω(1)`, prepare an `ε`-approximation of `|σ^{1/2}⟩` using
> `O(√(J/Δ)·log(1/ε))` queries to `U_{B^♯}, U_{(B^♭)^⊤}, U_prep`, with maximal Hamiltonian
> evolution time `O(β log(J/Δε))`.

**`‖𝗗‖` does not appear.** That is why Theorem 7(3) must be scoped, and why the previous round's
"every QSVT/QPE/adiabatic route" was false.

**Where GCDK sits in their framework — a fact worth stating, and we verified it.** GCDK's
coherent Glauber sampler with Hermitian jumps is *exactly* a Ding–Li–Lin-template sampler in
LJL's sense, with weighting function

```
q(ν) = ½ sech(ν/4)      (which is precisely the S_c multiplier),
```

giving `B^♯ = S^-[A]` and `B^♭ = S^+[A]` — because `q(ν)e^{-ν/4} = 1/(1+e^{ν/2}) = f_G(ν)`.
Verified on 300 random instances (`d ≤ 6`, several energy scales) in `final_v2_checks.py` V3:
`max |B^♯ − S^-[A]| = 6.9·10^{-16}`, `max |B^♭ − S^+[A]| = 7.4·10^{-16}`. So the *structural*
part of LJL applies to GCDK's sampler directly.

**But their `O(1)` subnormalisation assumption does not transfer for free to this weight, and the
paper should say so precisely rather than either ignoring it or overstating it.** LJL work out the
efficient block-encodings of `B^♯, B^♭` for **Davies, CKG and DLL** (`appendix.tex` l. 85, 409,
514), and their `C_♯ = C_♭ = √J` assumes `‖B^♯_j‖, ‖B^♭_j‖ = O(1)` (l. 525), which for DLL rests
on `‖f‖_1 = O(1)` for the parametrisations of [DLL, Lemma 29]. For GCDK's Glauber weight,
`B^♯ = S^-[A]` and GCDK's own Proposition (l. 1936) gives `‖S^-[A]‖/‖A‖ = Ω(log d)`, while the
time-domain filter is `f_G = ½·δ + (the kernel of S)`, whose `L¹` norm is
`Θ(log β‖H‖)` by GCDK's own `thm:SImp`. So applying LJL's cost formula to GCDK's sampler requires
re-doing that step. **The honest sentence for the paper is:**

> *"Leng–Jiang–Lin's walk-free route prepares `|√ρ⟩` in `O(√(J/Δ)log(1/ε))` queries for
> KMS-detailed-balanced samplers in Kossakowski form, without ever block-encoding the
> discriminant; GCDK's sampler is in that template, with weight `q(ν) = ½sech(ν/4)`. Our results
> therefore say nothing about the cost of that route — they bound `‖𝗗‖`, and `‖𝗗‖` does not
> appear in it. What they do is settle, optimally, the subnormalisation of any route that does
> consume a block-encoding of `𝗗`, including GCDK's own stated algorithmic plan (l. 588–605) and
> their Szegedy question (l. 690–696)."*

*(One note in the result's favour, and it must be stated as a note and not as a defence: in
§4.7's own lattice application `Δ ≥ ½` is constant, so `Δ^{-1/2}` buys nothing there, and `J = 3n`
makes LJL's cost `O(√n)` at constant gap. That does not repair the quantifier; it only means the
lattice numbers themselves are unaffected.)*

---

## 5. Metropolis weights: the constant ½ is Glauber-specific

GCDK remark at l. 2168: *"a similar argument shows the same result for the Metropolis variant,
i.e., when we replace `S^-` in the above lemma by `S^{[√γ_M]}`"*, with `γ_M(ν) = min(1,e^{-ν})`
(`cor:concreteBounds`, l. 1882), so `√γ_M(ν) = min(1,e^{-ν/2})` and the multiplier is
`m^M_{ki} = min(1, x_i/x_k)`.

### 5.0 What is and is not claimed — **Theorem 8 leads**

**(i) GCDK never assert `½` for Metropolis.** Their Lemma asserts `O(·)`; their conjecture
sentence (l. 2170) is explicitly about `S^-`. So *nothing GCDK wrote is contradicted*. The correct
sentence for the abstract and for §1 is

> *"the conjectured constant does not transfer verbatim to Metropolis weights"*

— **not** "the Metropolis statement is false".

**(ii) The load-bearing statement is Theorem 8: the *method* provably does not transfer.** The
Pick criterion that drives the whole proof fails, exactly, and already inside the square case.
This is normalisation-independent, exactly computable, and is what the paper should lead with.
Theorem 9 then exhibits an exact `2×2` witness above `½` for the literal reading. Everything
numerical comes after.

**(iii) Two readings of GCDK's remark.**

* **(Ma) literal** — keep GCDK's `S_c` (multiplier `1/(2cosh(ν/4))`) and replace only the inner
  map by `S^M := S^{[√γ_M]}` (multiplier `min(1,e^{-ν/2})`). This is what their sentence says.
* **(Mb) self-consistent** — replace the outer map too, by `S_c^{[γ]} := ρ^{-1/4}S^{[√γ]}ρ^{1/4}`,
  whose multiplier is `e^{ν/4}√γ(ν)`, i.e. `e^{-|ν|/4}` for Metropolis.

**(iv) A scale-free comparison — a legitimate observation, and nothing more.** The two weights
are not normalised the same way: `√γ_G(0) = ½` but `√γ_M(0) = 1`. Define, for a detailed-balance
weight `γ` (with `γ(−ν) = e^ν γ(ν)`),

```
K(γ) := sup_{H,A≠0}  ‖ S_c^{[γ]}[ (S^{[√γ]}[A])† S^{[√γ]}[A] ] ‖ / ( γ(0)^{3/2} ‖A†A‖ ) ,
```

the normalisation being exactly the `H = 0` value. Then **`K(γ_G) = 4` exactly** (`γ_G(0) = ¼`,
`γ_G(0)^{3/2} = 1/8 = κ(1)`, `κ(d) = ½ = 4·(1/8)`), and **`K(γ_M) ≈ 1.1`** numerically (§5.3).
So in *this* normalisation Metropolis weights are the tamer of the two, by a factor of about
`3.6`. That is a correct and reportable arithmetic observation.

> **Deleted (risk item 5; referee 2 §4.3).** The previous round went on to say that *"the whole
> excess of the literal-reading supremum over `½` is accounted for by `√γ_M(0) = 2√γ_G(0)`"* and
> that *"the failure of `½` to transfer is a normalisation effect"*. **That is wrong, and the
> sentence is deleted from §5, from §10 and from the paper.** The literal reading `Ma` has
> `H = 0` value **exactly `½`** — at `H = 0`, `S^M` multiplies by `min(1,1) = 1` and `S_c` by
> `1/(2cosh 0) = ½`, so the value is `1·1·½ = ½` — which both referees verified exactly and
> which is reconfirmed in `final_metropolis_sup` (the `H = 0` anchors are `G → 0.125`,
> `Ma → 0.500`, `Mb → 1.000`, all exact). Its supremum is `≈ 0.62`, i.e. `≈ 1.24×` **its own**
> `H = 0` value. So the `≈24 %` excess over `½` is **genuine** and is not a normalisation
> artefact. Normalisation explains why `Ma`'s baseline is `½` rather than `1/8`; it explains
> nothing about the excess on top. Under **both** readings the raw Metropolis constant exceeds
> `½`, and downstream — where the relevant quantity is `‖S_c[D]‖/‖𝒯†[I]‖`, with no `γ(0)^{3/2}`
> anywhere — Metropolis is genuinely worse. *(The same superseded sentence is printed inside
> `final_metropolis_sup.out`; that file is marked superseded in §7.)*

The three correct statements, in this order:

1. **the *proof* provably does not transfer** — the Pick criterion genuinely fails for Metropolis
   weights, exactly and inside the square case (**Theorem 8**);
2. **the number `½` does not transfer either** — Theorem 9 exhibits an exact, certified witness
   above `½` for the literal reading, and the `≈24 %` excess it heads is genuine;
3. **whether `K(γ_M) < ∞` uniformly in `d` is open** (§6.1); the numerics are flat over
   `d = 2..5` within their (large) convergence spreads, which is evidence, not a theorem.

### 5.1 Theorem 8 — the Pick criterion fails for Metropolis weights (exact)

*With `m_i = min(1, x_i/λ)`, the matrix `[(1−m_im_j)Γ_{ij}]` is not PSD in general.*

**Proof.** In the rational congruent coordinates `Q_{ij} = 2(1−m_im_j)/(x_i+x_j)` (the congruence
`P ↦ diag(x^{-1/2})Pdiag(x^{-1/2})` preserves inertia): for `x = (2,½)` and `λ = 2` (note
`λ ∈ {x_i}`, i.e. this instance occurs **inside the square case**), `m = (1,¼)` and
`Q = [[0, 3/5],[3/5, 15/8]]`, `det Q = −9/25 < 0`. For `λ = 1`,
`Q = [[0, 2/5],[2/5, 3/2]]`, `det Q = −4/25 < 0`. ∎

*Reproduced digit-for-digit by both final referees in independent exact `Fraction` arithmetic.
Frequency*: not PSD in `1207/2000` random samples (`metropolis.py`); independently
`11792/20000`, and `14209/20000` when `λ` is constrained to `{x_i}` (referee 2).

### 5.2 Theorem 9 — exact `2×2` counterexample to the constant ½ (literal reading)

> Take `d = 2`, `H = diag(0, ln 16)` (so `x = (1,4)`) and the **unitary**
> `A = (1/√2)[[1,−1],[1,1]]`, so `‖A†A‖ = ‖I‖ = 1`. With `(S^M[A])_{ki} = min(1,x_i/x_k)a_{ki}`,
> ```
> S^M[A] = (1/√2)[[1, −1],[1/4, 1]] ,   D := (S^M[A])†S^M[A] = [[17/32, −3/8],[−3/8, 1]] ,
> S_c[D] = [[17/64, −3/20],[−3/20, 1/2]] ,
> tr = 49/64 ,  det = 353/3200 ,  disc/4 = 14841/409600 = 9·1649/640² ,
> ‖S_c[D]‖ = 49/128 + 3√1649/640 = 0.5731619422273152… > 1/2 .
> ```

Verified five independent ways: exact `Fraction` arithmetic in `final_metropolis.py` §1 (all
entries as displayed, `disc/4 == 9·1649/640²` exactly `True`, `simplify(λ_max − closed form) = 0`);
sympy symbolic; the generic float code path (`0.5731619422273151`); and both final referees'
independent `Fraction`/sympy reimplementations from the tex.

### 5.3 Numerical suprema — three significant digits, with error bars

`final_metropolis_sup.py` computes every supremum with an overflow-free implementation (all
multipliers are functions of `ν = E_i − E_j`; the coordinate `x_i = e^{E_i/2}` is never formed),
over **5 independent batches** with different seeds, **each of 20 random L‑BFGS‑B starts**
followed by a Nelder–Mead polish of the batch winner. **The reported error bar is the spread of
the 5 batch maxima** — an honest convergence uncertainty, not a statistical one. Optimisers are
saved to `final_metropolis_sup.npz`.

> *(Protocol correction, risk item 11: "5 batches × 20 starts" is what the script does and what
> `final_metropolis_sup.out` says. The previous round's §7 said "6 × 40" and its §5.3 added a
> stray parenthetical "(40 batches)". Both are wrong; **5 × 20** is correct, and §7 now says so.)*

**Three significant digits only** (risk item 6; referee 1 §4.9). The previous round quoted
`0.6209131741 ± 3.7·10^{-2}` — ten digits against a spread in which 4 of 5 batches landed near
`0.584`. That is deleted.

| `d` | Glauber (`S⁻`) | `Ma` (literal reading) | `Mb` (self-consistent) `= K(γ_M)` |
|---|---|---|---|
| 2 | `½` **exactly** (Theorem 3) | `0.584 ± 0.000` (spread `1.3·10^{-7}`) | `1.090 ± 0.000` (spread `1.2·10^{-7}`) |
| 3 | `½` exactly | `0.62 ± 0.04` | `1.12 ± 0.02` |
| 4 | `½` exactly | `0.621 ± 0.005` | `1.11 ± 0.03` |
| 5 | `½` exactly | `0.62 ± 0.02` | `1.12 ± 0.03` |

Source: `final_metropolis_sup.out` / `.npz`. The Glauber column is a **theorem**, not a search;
`kill_test2.out` provides the matching numerical anchor for `d = 2,…,8,10` (every value `½` to
`10^{-13}`, never above), and referee 2's fresh-seed run reproduces `G = 0.5000000000` for
`d = 2,3,4,5` with spreads `≤ 3·10^{-12}`.

**Reading of the table — and the word "saturates" is deleted** (risk item 6).

* The `Ma` values are **flat over `d = 2..5` within the convergence spread**: `0.584, 0.62, 0.621,
  0.62`, with `d = 3,4,5` mutually overlapping inside their error bars. This is **evidence** that
  the literal reading's supremum is finite and about `24 %` above `½`; it is **not** a proof and
  it is **not** "saturation".
* The exact `2×2` witness of Theorem 9 (`0.573`) is the only *certified* point above `½`;
  everything above it is numerical.
* The `Mb` column **is** `K(γ_M)` (since `γ_M(0)^{3/2} = 1`), flat at `≈ 1.1` within the spreads.
  Against `K(γ_G) = 4` exactly, Metropolis weights are about `3.6×` tamer than Glauber weights
  in that scale-free normalisation — see §5.0(iv) for exactly how much that observation is worth.
* The error bars are large at `d ≥ 3` (`10^{-2}`) because the landscape is genuinely multi-modal.
  Referee 2 independently confirmed the multi-modality from fresh seeds: two of his four batches
  at `d = 3` converge into the `≈0.584` basin and others reach `0.610`, straddling both of the
  audition's contradictory values. They are reported, not hidden.

**Provenance of the `d = 3` value** (retained from the previous round, and independently
corroborated by referee 2 §3.4). The audition reported two inconsistent `d=3` values
(`metropolis.out` `0.602385`, `metropolis2.out` `0.584082`). `final_metropolis_reconcile.py`
establishes: `metropolis.py`'s `0.6024` is a genuine **under-converged** point in the correct
basin (its optimiser has energy spread `4.716`, where `e^{E/2}` reaches only `10.57`; float64
overflow of `e^{E/2}` needs spread `> 1419.6`, and `metropolis.py`'s own code path returns a
finite value there — the overflow that killed it at `d = 4` lives elsewhere in its search box);
`metropolis2.py`'s `0.584082` is a single-seed run trapped in the `d=2`-like basin. My own first
hypothesis this round — that `0.6024` was an overflow artefact — is recorded and retracted.

### 5.4 Quadrature hygiene for the `Mb` cross-check

`Mb`'s outer multiplier `e^{-|ν|/4}` has time kernel `p(t) = (1/π)(¼)/(t²+1/16)`, a Poisson
kernel with `1/t²` tails, so truncating the quadrature at `T` loses `(2/π)(¼)/T` of the mass —
`2.65·10^{-3}` at `T = 60`, matching the `1.5·10^{-3}` cross-check gap referee 2 found in
`metropolis2.out`. **Fix adopted:** the `Mb` multiplier is used in closed form (exact), and the
cross-check uses scipy's dedicated Fourier-weighted quadrature (`weight='cos'`) on `[0,∞)`, with
no truncation.

| quantity | old (`metropolis2.py`, `T = 60`) | now (`final_metropolis.py` §4) |
|---|---|---|
| predicted truncation deficit `(2/π)(¼)/T` | `2.65·10^{-3}` | `0` |
| observed multiplier-vs-quadrature disagreement, `Mb`, three `d=3` instances | `1.5·10^{-3}` | **`4.5·10^{-16}`** (worst relative) |
| `G` and `Ma` variants | `≤10^{-10}` | `≤10^{-16}` |

Every `Mb` error bar in §5.3 is therefore an optimiser-convergence spread, not a quadrature error.

---

## 6. Open problems this framework poses

1. **The sharp Metropolis constant `K(γ_M)`** (notation of §5.0). Theorem 9 shows the literal
   reading exceeds `½`; numerically `K(γ_M)` is flat at `≈ 1.1` over `d = 2,…,5` within the
   convergence spread (§5.3), versus the exact `K(γ_G) = 4`. So the numerics suggest
   `K(γ_M) < ∞`, but its exact value is unknown and finiteness uniformly in `d` is **not proved**.
   Our framework reduces the upper-bound side to a clean finite-dimensional extremal problem: the
   argument of §2 gives the *upper* bound `½c²` where

   ```
   c² = sup_{λ>0, x∈(0,∞)^n} ‖ Γ^{-1/2} diag(m) Γ diag(m) Γ^{-1/2} ‖ ,   m_i = min(1, x_i/λ) .
   ```

   The honest statements are: (a) `½c²` is an upper bound obtained by this route, **not** the
   sharp constant; (b) `c < ∞` uniformly in `n` is open; (c) the Metropolis analogue of GCDK's
   `O(·)` lemma looks provable by their route — their block-decomposition argument appears to go
   through unchanged, since the `γ`-consistent outer map `ρ^{-1/4}S^{[√γ_M]}ρ^{1/4}` has
   multiplier `e^{-|ν|/4} = ∫e^{iνt}p(t)dt` for the probability density
   `p(t) = (1/4π)/(t²+1/16)`.

   > *(Non-sequitur deleted — risk item 9, referee 2 §4.4. The previous round wrote "…**since**
   > the outer map has multiplier `e^{-|ν|/4}` …, giving `‖·‖ ≤ ‖A‖` directly". The Cauchy-kernel
   > identity is correct (`∫p = 1`, FT `= e^{-|ν|/4}`), but the conclusion does not follow:
   > contraction of the outer map composed with `‖S^M[A]‖ = Ω(log d)‖A‖` gives only `Θ(log²)`,
   > which is exactly the estimate GCDK's lemma exists to beat. The same is true of
   > `‖S_c‖ ≤ ½` in the Glauber case — indeed that is the whole content of Proposition L. The
   > "since" clause is replaced by the block-decomposition remark above.)*

2. **Which detailed-balance weights admit the constant ½?** For `√γ(ν) = f̃(e^{ν/2})`, our
   argument gives the constant `½` **iff**
   `[(1 − f̃(λ/x_i)f̃(λ/x_j))·2√(x_ix_j)/(x_i+x_j)] ⪰ 0` for all `λ>0` and all `x`. Glauber
   satisfies this (Lemma 2), Metropolis does not (Theorem 8). Characterising the admissible `γ`
   is a self-contained Nevanlinna–Pick-flavoured question, apparently untouched.

3. **A construction meeting the certificate — now a sharp question.** §4.5: exhibit a
   block-encoding of `𝗗` with subnormalisation `O(¼‖𝗧‖+‖𝒯†[I]‖)` and `Õ(1)` queries, i.e.
   remove the `Θ(log β‖H‖)` overshoot of Proposition N′. Proposition L says what such a
   construction must do that no LCU can: realise the Pick cancellation of Lemma 2 at circuit
   level, rather than adding subnormalisations of intermediates whose norms are themselves
   `Ω(log)`. This is the quantitative form of GCDK's own Szegedy subnormalisation problem
   (l. 690–696), and it is *not* answered by Leng–Jiang–Lin, whose route sidesteps `𝗗` (§4.9).

4. **Closed forms for the Metropolis suprema.** `d = 2` is a one-variable calculus problem (the
   optimiser is a real rotation at `X ≈ 3.9445`, value `0.5842167…`; the previous round's angle
   `θ = 0.55811` disagrees with referee 1's dedicated `400×400` grid plus Nelder–Mead
   (`θ = 0.55857`) in the fourth digit — a flat direction or a different parametrisation, and it
   is quoted with that caveat or not at all). More interesting is the apparent flat value
   `≈ 0.62` of the literal reading at `d ≥ 3` (optimal energies `E ≈ (0, 2.37, 4.54)`, i.e. two
   Bohr gaps of comparable size): a closed form there would settle whether `sup_d` is attained at
   finite `d`.

---

## 7. Scripts and reproducibility — **re-synced with the files actually on disk**

All scripts use `numpy.random.default_rng` with fixed seeds and write stdout to the matching
`.out` file. **New this round:** `final_constants_v2.py`, `final_v2_checks.py`, and the
`openness_probes/` artefact directory, plus `final_v2_determinism.py`.

**Numbering map** (the audition and the referee reports use "Claim n"; some script output still
does): Claim 1 → Lemma 1′ (§2.4); Claim 1′ → **Lemma 2**; Claim 2 → **Theorem 2**;
Claim 3 → **Theorem 3**; Claim 4 → **Theorem 4**; Claim 5 → **Theorem 5**;
Claim 6(a) → **Theorem 8**; Claim 6(b) → **Theorem 9**. New: Lemma 1, Corollary 6,
Theorem 6′, Theorem 7, Propositions N, N′, L.

| script | what it does | status |
|---|---|---|
| `core.py` | two implementations of the ratio (entrywise Bohr multipliers; quadrature composed with `S^- = e^{-H/4}S_ce^{H/4}`) | **the second implementation is superseded** by `final_v2_checks.py` V4: it forms `e^{E/4}` explicitly and fails above energy spread `≈100`, sometimes as `nan` and sometimes *silently*, as a finite but wrong value — see the note below |
| `kill_test.py` | analytic anchors + local maximisation | `kill_test.out` §0b anchors `H=0` at **`d = 2,4,7`**; §0c runs the two-level family at **`T = 1,2,5,10,20,50,100`**; §1 is **complete for `d = 2,3,4,5,6,8`** |
| `kill_test2.py` | L‑BFGS‑B maximisation, ordered positive gaps, many restarts | complete for `d = 2,…,8,10`; no instance above `½` |
| `phi_lemma.py` | tests the crude bound of the audition's step 6 | **refutes** it (`Φ` up to `0.79`); documents a dead end |
| `verify_proof.py` | step-by-step check of the proof | §S1 `(★)` to `9·10^{-16}`; §S2 to `2·10^{-16}`; §S5 `10⁵` instances, max `0.4939`. §S3/§S3′ **superseded** by `final_exact_checks.py` X2/X4 |
| `symbolic_check.py` | sympy: Pick identity, eigen-relation, Fourier symbol, integrals | superseded/extended by `final_exact_checks.py` |
| `final_exact_checks.py` | X1–X6 of §3 | exact rational / symbolic verification of every algebraic step |
| `final_constants.py` | four readings of `C_pub`; the naive constant; the crossover; the lattice numbers | **superseded by `final_constants_v2.py`** (missing reading R0; and its §IV comment describes the site term as `2·SWAP − I`, spectrum `{1,1,1,−3}`, which is the **wrong object** — the correct one is `4\|Ω⟩⟨Ω\| − I`, spectrum `{3,−1,−1,−1}`; the number `3n` is unaffected) |
| **`final_constants_v2.py`** | **five** readings incl. R0 (`prop:TruncatedIntegral`), 60-digit cross-check of both sums, the ladder, both crossovers, the corrected lattice table | §4.3, §4.4, §4.7 — **new** |
| `final_discriminant.py` | builds `𝗗` exactly on the doubled space for the Pauli-lattice model; hermiticity, `𝗗·vec(√ρ)=0`, top eigenvalue `0`; 24 instances | superseded by `final_v2_checks.py` V5/V6 (112 instances, 4 families, `β = 0` included) |
| **`final_v2_checks.py`** | V1 `β=0` exact `‖𝗗‖ = n` for `n = 1..5` (and `min spec 𝗧 = −n`); V2 Kwapień growth to `d = 1025` (Proposition L); V3 the GCDK↔DLL/LJL identification (`6.9·10^{-16}`); V4 the extended cross-implementation check (spreads `1…800`); V5/V6 the widened tightness study (112 instances) | §4.5, §4.7, §4.9, §3 — **new** |
| **`final_v2_determinism.py`** | re-runs the V5/V6 sweep under two different `PYTHONHASHSEED` values and asserts the summary statistics are identical | provenance — **new**; output `final_v2_determinism.out`, verdict **PASS** |
| `final_metropolis.py` | exact-rational `2×2` witness; exact-rational Pick failure (two `λ`, one in `{x_i}`); bias-free `Mb` quadrature cross-check | §5.1, §5.2, §5.4 |
| `final_metropolis_sup.py` | the Metropolis suprema: **5 independent batches × 20 L‑BFGS‑B starts** + Nelder–Mead polish per `(variant,d)`; saves optimisers to `.npz` | §5.3. **The narrative block printed inside `final_metropolis_sup.out` asserting that the excess over `½` "is a normalisation effect" is WRONG and superseded by §5.0.** |
| `metropolis.py` | first Metropolis pass | Pick-failure statistic `1207/2000` is sound; its `d=3` value `0.602385` is a genuine under-converged point in the correct basin; it crashed at `d=4` from a real overflow elsewhere in its search box |
| `final_metropolis_reconcile.py` | reconciliation of the two audition `d = 3` values from the saved optimisers | §5.3 |
| `metropolis2.py`, `metropolis_d2.py`, `metropolis_witness.py` | earlier Metropolis passes | superseded but consistent (`d=2` sup `0.5842167…`) |
| `published_constant.py` | the audition's constant estimate (`≈722`, reading R1 only) | superseded by `final_constants_v2.py` |

**Cross-implementation check — extended past spread 60, and the failure mode is worse than
advertised** (risk item 11). `core.py`'s second implementation forms `e^{-H/4}S_c[A]e^{+H/4}`
explicitly. In `kill_test.py`'s parameterisation it returns `nan` above energy spread `≈60` —
visible in `kill_test.out` §1, where **every** row reads
`cross-check v2 [nan if spread>60]: nan`. But `nan` is not the only failure mode: run at
`T = 40`, `N = 2·10⁴` (`final_v2_checks.py` V4) the *same code path* returns **finite but
catastrophically wrong** values — `2.4·10⁹` in place of `0.3078` at spread 200, and `1.1·10^{49}`
at spread 400. So the previous round's "two independent implementations agree to `2·10^{-12}`"
was not merely unscoped; the second implementation is unusable above spread `≈100` and can fail
*silently*.

`final_v2_checks.py` V4 replaces it with an implementation that never forms `e^{E/4}` (quadrature
of `S_c` composed with the entrywise `S^-`), over energy spreads
**`1, 5, 20, 40, 60, 80, 120, 200, 400, 800`** — i.e. **through and past** the extremal regime:

| spread | 1 | 20 | 60 | 80 | 120 | 200 | 400 | 800 |
|---|---|---|---|---|---|---|---|---|
| `\|multiplier − stable quadrature\|` | `0` | `8·10^{-17}` | `4·10^{-17}` | `0` | `6·10^{-17}` | `6·10^{-17}` | `6·10^{-17}` | `0` |
| `\|multiplier − core.py path\|` | `3·10^{-17}` | `0` | `4·10^{-17}` | `9·10^{-13}` | `5·10^{-7}` | `2·10^{9}` | `1·10^{49}` | `1·10^{12}` |

**Worst disagreement between the two surviving implementations over the whole range:
`8.3·10^{-17}`.** The sentence in the paper is therefore now unrestricted: *"two independent
implementations of the ratio — entrywise Bohr multipliers, and quadrature of `∫A(t)/cosh(2πt)dt`
— agree to `10^{-16}` for energy spreads from `1` to `800`, i.e. through the near-extremal
regime."*

**Widened tightness study** (risk item 8). `final_v2_checks.py` V5/V6, 112 instances (4 Hamiltonian
families × `n = 1..4` × `β ∈ {0, 0.2, 0.5, 1, 2, 3, 5}`); the windows are in §4.7 and in
`final_v2_checks.out`. The paper says **"on the instances tested"**, never "on physical
instances".

**One reproducibility defect found and fixed inside this round's own work.** The first draft of
V5/V6 seeded its random Hamiltonians with `np.random.default_rng(hash((kind, n, …)))`. Python
randomises `hash` per process for tuples containing strings, so **two runs of the same script gave
different instances** (`max ‖𝗗‖/n` of `2.779` and `2.786`). It is now
`seed = 20260731 + 1000·KINDS.index(kind) + 10n + ⌊10β⌋`, which is deterministic, and
`final_v2_determinism.py` re-runs the whole sweep under two different `PYTHONHASHSEED` values and
asserts the summary statistics are identical — verdict **PASS**, all six statistics bit-identical
(`final_v2_determinism.out`). Recorded here rather than quietly corrected, because it is exactly
the class of defect risk item 11 is about, and because a referee who re-runs the script must get
the archived numbers back.

---

## 8. Limitations — the honest list

1. **The downstream gain is a certificate, not a circuit** (§4.5). Proposition N′ pins the
   constructive baseline at `¼‖𝗧‖+(¾+L_ε)‖𝒯†[I]‖`; Proposition L shows the natural LCU family
   cannot reach Theorem 5's value. This caveat is in §4.5, §4.6 and §4.7, not in a footnote.
2. **The `≈10³` improvement factor is against a constant GCDK never claimed.** They write `O(·)`.
   The abstract itself says the constant is *our reconstruction* of their `O(·)`, and quotes it as
   a bracket.
3. **Reading dependence of `C_pub`.** `648 / 722 / 765 / 961 / 1244` across five readings of how
   the appendix chain is instantiated — a factor `1.92` spread. The bracket `≈650–1250` is stated;
   any single number quoted without its reading is unsupported. The smallest reading, R0, is the
   one built on GCDK's own `prop:TruncatedIntegral`.
4. **`‖𝗗‖`'s exact asymptotics are unknown away from `β = 0`.** Theorem 6′ gives `‖𝗗‖ = n`
   exactly at `β = 0`; Theorem 5 gives `≤ 3.75n` everywhere; over the 112 tested instances the
   bound is loose by a factor `1.31 … 3.75` and `‖𝗗‖/n ∈ [1.000, 2.864]` (§4.7). Whether
   `¼‖𝗧‖+‖𝒯†[I]‖` is optimal as a *combined* bound is open (the `½` inside it is optimal, by
   Theorem 3).
5. **Metropolis suprema are numerical, and the landscape is multi-modal.** Only the `2×2` witness
   (Theorem 9, `0.573`) is exact and certified. The suprema carry optimiser-convergence error bars
   up to `4·10^{-2}` at `d = 3`; the flatness over `d = 2..5` is evidence, not a theorem, and
   `sup_d < ∞` is open.
6. **`κ(d) = ½` for all `d ≥ 2` is proved** — but the *rate* of approach and the structure of
   near-extremisers for `d > 2` are only numerical.
7. **Openness is a negative result.** Strong (no v3; 50 citations swept with the raw list saved;
   440-file local corpus grepped; four author listings; the one competitive paper fetched and read
   in full) but `WebSearch` was unavailable in both rounds; unindexed or very recent work could
   exist. **Every probe now has a saved artefact** in `openness_probes/`.
8. **Nothing here speaks to routes that do not block-encode `𝗗`** (§4.9). Leng–Jiang–Lin's
   `O(√(J/Δ)log(1/ε))` route is one such, and it targets this family of samplers.

---

## 9. What changed since `final.md` (the repairs round)

Full risk-item mapping is in `repairs_log.md`. The substantive changes:

| # | change | driver |
|---|---|---|
| 1 | **Theorem 7(3) scoped** to "every route that consumes the given block-encoding `U`"; the `Õ(n log n) → Θ(n)` sentence and "every QSVT/QPE/adiabatic route" **deleted** from §4.7 and the abstract; §4.8(3) rewritten so that GCDK's *literal* Szegedy question is separated from "no quadratic gap speed-up is known", which LJL contradict; new **§4.9** positions §4.5–§4.8 against LJL explicitly | risk 1 (blocking); ref 1 §4.2–4.3, ref 2 §2/§4.1 |
| 2 | **§0's `2604.22996` row corrected** (it *does* cite 2405.20322 as `gilyen2024quantum`; it *does* discuss subnormalisation; the "raises the value" inference was backwards); the source downloaded to `literature/gibbs-mixing/2604.22996/` and read in full | risk 1(iii); both referees |
| 3 | **Reading R0 added and verified against the tex by me** (`prop:TruncatedIntegral` l. 1971, used by GCDK at l. 1407, gives `C_pub ≈ 648`); the "R2 is mandatory" argument and the range `722–1244` **withdrawn**; everything restated as *"our reconstruction, ≈650–1250, of order `10³`, reading-dependent"*; the bare `1.5·10³` deleted everywhere | risk 2 (blocking); ref 2 §3.3 |
| 4 | **The LCU was attempted.** Result: **Proposition N′** (route (N) written out as an explicit LCU with ancilla and error bookkeeping — it reproduces `3/8 + L_ε/2` exactly, so the baseline is no longer an assertion) and **Proposition L** (the Step-0 `S_c` LCU is subnormalisation-neutral, so both natural routes are `Ω(log)`; the direct route is `Ω(log²d)` on GCDK's own Kwapień family). It does **not** close, so every downstream comparison is **demoted to certificate-versus-certificate in the same paragraph as the claim** | risk 3 (blocking); ref 1 §4.4, ref 2 Prop-N GAP |
| 5 | **Theorem 6′**: at `β = 0`, `𝗗 = ¼𝗧 − (3n/4)I` and `min spec 𝗧 = −n`, so `‖𝗗‖ = n` **exactly**, hence `Ω(n)` by continuity — replacing "`Θ(n)` inferred from `n ≤ 4`". Plus: what is `Θ(n)` is the factor `α/Δ`, **not** the total cost, and the `η^{-1} = exp(Θ(β²n))` for the natural start `\|Ω⟩` is now surfaced | risk 4 (blocking); ref 2 §4.2, ref 1 §4.5–4.6 |
| 6 | **The "normalisation effect" sentence deleted** from §5.0, §10 and the paper (the literal reading `Ma` has `H=0` value exactly `½`, so the `≈24 %` excess is genuine); **§5 now leads with Theorem 8**; `K(γ_G)=4` vs `K(γ_M)≈1.1` retained as a legitimate arithmetic observation and nothing more | risk 5; ref 2 §4.3 |
| 7 | **Three significant digits with error bars** everywhere in §5.3; **"saturates" deleted**, replaced by "flat over `d = 2..5` within the convergence spread"; the `d=2` optimiser angle quoted with referee 1's disagreement noted | risk 6; ref 1 §4.9 |
| 8 | **GCDK's own contributions said out loud**: `𝗗 ⪯ 0`, `𝗗\|√ρ⟩ = 0` and `spec(ℒ)=spec(𝒟)` cited to l. 1369; the `¼‖𝗧‖` first term of Theorem 5 attributed to l. 2180–2182 and the dilation to l. 2184; "only the `½` is new" stated in the theorem's own paragraph | risk 7; both referees |
| 9 | **"on the instances tested"** replaces "on physical instances", with the study widened from 24 to **112** instances over 4 Hamiltonian families and 7 `β` values | risk 8; ref 2 §3.2 |
| 10 | **§6.1(c) non-sequitur deleted** (contraction of the outer map composed with `Ω(log d)` gives `Θ(log²)`, which is what the lemma exists to beat) | risk 9; ref 2 §4.4 |
| 11 | **§4.2's "carries the constant" bullet corrected** — l. 588–605 and l. 692–695 removed; the count is one numbered statement plus one informal remark | risk 10; ref 1 §1 |
| 12 | **Provenance hygiene**: the citation count corrected `47 → 50` with the raw list saved; **every openness probe dumped to `openness_probes/`** (8 artefacts + a summary); the five script-vs-prose mismatches re-synced (`kill_test.out` anchors `d=2,4,7` not `1,3,5,7`; `T` range `1…100` not `10…1000`; `kill_test.out` §1 complete for `d=2..6,8` not truncated at `d=3`; **5 batches × 20 starts**, not 6 × 40; the `2·SWAP−I` comment in `final_constants.out` corrected); `core.py`'s cross-check **extended past spread 60** by a new overflow-free implementation covering spreads `1…800` | risk 11; both referees |
| 13 | **`eq:ScD` line number corrected** to l. 1076–1079 | ref 2 §1 |
| 14 | **`L_impl` conflation fixed** — `L_impl` and the certificate `3/8+L_impl/2` are now separate columns | ref 1 §3 |

---

## 10. Target statement for the abstract

> Gilyén, Chen, Doriguello and Kastoryano (arXiv:2405.20322) conjectured that the discriminant
> estimate behind their coherent quantum Glauber sampler holds with constant `½`. We prove it: for
> every Hermitian `H ∈ ℂ^{d×d}` and every `A ∈ ℂ^{d×d}`,
> `‖S_c[(S^-[A])†S^-[A]]‖ ≤ ½‖A†A‖`, strictly for `A ≠ 0`, and the constant `½` is optimal for
> every `d ≥ 2` and is never attained (in dimension one it is `1/8`). The proof is elementary —
> positivity of the Cauchy kernel `1/(x_i+x_j)`, one algebraic identity exhibiting the Pick matrix
> `[(1−m_im_j)Γ_{ij}]` as `Δ(J+λC)Δ`, and the Schur product theorem — and makes the `L²(0,∞)`
> contraction argument that motivates it logically redundant. Consequently the continuous-time
> discriminant `𝗗` of their sampler, equivalently the frustration-free parent Hamiltonian of the
> purified Gibbs state `|√ρ⟩`, satisfies `‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖` with the `½` inside optimal,
> whereas making the constants of their `O(·)` lemma explicit puts a coefficient of order `10³`
> there. That coefficient is **our reconstruction** of a constant they never claimed, and it is
> reading-dependent: following their appendix chain gives `≈650–1250` according to which of their
> own norm bounds is fed into it. On their own lattice model the resulting certificate for `‖𝗗‖`
> narrows from three orders of magnitude to a factor of about four above the truth — which at
> `β = 0` is exactly `n`, by a two-line computation we give — so the certified value of the
> QSVT/QPE cost factor `α/Δ` improves by a factor of order `10³`. These are comparisons of
> certificates: we bound `‖𝗗‖`, we do not exhibit a block-encoding at that subnormalisation, and
> we show that the natural LCU constructions cannot reach it. It is also the first bound on
> `‖𝗗‖` that is simultaneously independent of `β‖H‖` and quantitatively better than the
> elementary `Θ(log β‖H‖)` estimate the lemma was designed to beat. Finally the constant is
> Glauber-specific: for Metropolis weights the Pick criterion that drives the proof fails
> exactly, already at `d = 2`, with the algebraic witness `‖S_c[D]‖ = 49/128 + 3√1649/640 > ½`.

*(Deliberately absent, on referee instruction: "every QSVT/QPE/adiabatic route"; "`Õ(n log n) →
Θ(n)`"; any bare `1.5·10³`; the word "saturates"; and any suggestion that the excess over `½`
for Metropolis is a normalisation effect.)*
