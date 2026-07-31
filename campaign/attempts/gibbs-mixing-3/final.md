# `gibbs-mixing-3` — final dossier

**The sharp constant ½ in the discriminant bound of coherent quantum Glauber dynamics,
and what it buys for coherent Gibbs sampling**

Deep-solve lead output, QIP 2027 campaign. Everything needed to transcribe a paper is here;
no other file needs to be consulted. Scripts referenced live in this directory.

Source: A. Gilyén, C.-F. Chen, J. F. Doriguello, M. J. Kastoryano, *Quantum generalizations of
Glauber and Metropolis dynamics*, arXiv:**2405.20322v2** (30 May 2024; v2 of 23 Jan 2026) —
throughout "GCDK". Line numbers refer to
`campaign/literature/gibbs-mixing/2405.20322/main.tex` (mtime 2026‑01‑23, = v2).

---

## 0. Openness — day‑1 blocking check: **CLEAR (open)**

Run 2026‑07‑31. `WebSearch` was again budget-exhausted (200/200), but `WebFetch` and the
alphaXiv MCP were available, so this sweep is **strictly stronger** than the audition's and
than either refuter's (both of whom marked openness UNVERIFIABLE).

| probe | result |
|---|---|
| arXiv abstract page + arXiv API for 2405.20322 | **Exactly two versions: v1 (2024‑05‑30 17:57:04 UTC), v2 (2026‑01‑23 16:20:45 UTC). There is no v3.** Latest = v2. |
| the conjecture sentence in v2 | present **verbatim** at `main.tex` l. 2170: *"We conjecture that \Cref{lem:ADiscBound} holds with the tight bound $\norm{\CS_c[(\CS^-[\vA])^\dagger\CS^-[\vA]]}\le\frac12\\|\vA^\dagger\vA\\|$."* Unresolved by the authors as of the latest version. |
| arXiv API author listing `au:"Gilyen"`, all 2026 | `2603.16845` *Efficient Shadow Tomography of Thermal States*; `2209.12887v3` (TDA). Neither concerns the discriminant norm. |
| `au:"Chi-Fang Chen"`, all 2026 | `2605.02877` *Note on Strong Quantum Markov Properties*; `2603.16845`; `2412.00593v3`; `2008.11751v4`. None concerns the constant. |
| `au:"Kastoryano"`, all 2026 | `2607.15916` *(MPO)²*; `2606.06093` *tensor-train inverse Laplace transform*. Neither is related. |
| `au:"Doriguello"`, all 2026 | `2507.22854v3`, `2304.02262v2` (updates only). Unrelated. |
| Semantic Scholar citation graph of 2405.20322 | **47 citing papers**, full list retrieved 2026‑07‑31, newest `2607.14401` (2026‑07‑15). No title or abstract mentions the discriminant norm, a sharp constant, or block-encoding subnormalisation. (The audition quoted 50; Semantic Scholar's own de-duplication accounts for the difference — the two lists agree on every arXiv id present in both, and the newest entries are identical.) |
| local corpus grep (26 Gibbs-sampling papers, `.tex`) | `ADiscBound`/`DiscNormBound` occur **only** in `2405.20322/main.tex` and in the campaign's own dossier files. Of the 20 papers citing 2405.20322, every in-text citation is a generic "recent Gibbs-sampler constructions" reference (`2411.04300` ×10, `2604.01192` ×3, others ×1–2); **none** discusses `lem:ADiscBound`. |
| arXiv API free-text `abs:"discriminant" AND abs:"Gibbs sampler"` | 4 hits, all irrelevant (two are classical statistics). |
| alphaXiv discovery ×2, recency-weighted, `published_after=2026‑01‑01`, keywords {discriminant matrix, operator norm bound, quantum Metropolis–Hastings, Szegedy quantum walk, subnormalization, tight constant, sharp constant, block encoding subnormalization, Glauber dynamics} | returns 2405.20322 itself, `2311.09207`, `2606.26090`, `2510.08533`, `2604.22996`, `2604.15179`, `2607.22818`, `2607.11596`, `2606.19020`. **Closest call:** `2604.22996` Leng–Jiang–Lin, *Accelerating quantum Gibbs sampling without quantum walks* (2026‑04‑24) — a walk-free quadratic gap speed-up via an explicit factorisation of the parent Hamiltonian into first-order operators. Fetched and checked: it does **not** bound the discriminant's operator norm, does not discuss subnormalisation constants, and does not cite 2405.20322. It is adjacent, not overlapping — and it *raises* the value of a sharp norm bound on the parent Hamiltonian. |

**Verdict: CLEAR.** The conjecture is open, is stated in the latest version of the source, and
nobody in the 47-paper citation set or in the 2026 output of any of the four authors has touched
it. Residual risk is now genuinely low (the only remaining blind spot is unindexed work). No
pivot to the fallback is required (the recorded fallback — pivoting the same machinery to the
sharp Metropolis constant and the Nevanlinna–Pick characterisation of admissible weights — is
retained as §6.1–6.2, now as open problems posed by the paper rather than as a rescue plan).
Recorded here so a later reader can re-run the same probes.

---

## 1. Statement, re-derived from the source

Let `H = H† ∈ ℂ^{d×d}` with eigenvalues `E_1,…,E_d`, spectral projectors `Π_i`, and
`ρ = e^{-H}/Tr e^{-H}` (β is absorbed into `H`, as in GCDK). For `A ∈ ℂ^{d×d}` write the Bohr
decomposition `A = Σ_{ν∈B(H)} A_ν`, `A_ν := Σ_{E_i−E_j=ν} Π_i A Π_j` (`main.tex` l. 805–809), so
`A(t) := e^{iHt}Ae^{-iHt} = Σ_ν e^{iνt}A_ν`.

From l. 869, l. 591 and l. 1053:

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

Two independent referee re-derivations from the tex confirmed this dictionary against l. 591,
869, 1053, 1060, 1728, 2076, with agreement to `2.5·10^{-16}` between the multiplier form and
adaptive quadrature of the time integral.

---

## 2. Main theorem, with a complete elementary proof

The proof below uses **no `L²(0,∞)` operator theory**: three ingredients only — positivity of the
Cauchy matrix, one algebraic identity, and the Schur product theorem. (The functional-analytic
route of the audition is retained as a second, independent proof in §2.4.)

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
`LDLᵀ` over `ℚ`: 0 identity failures, 0 PSD failures (X2).*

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
  `‖G‖ = ⟨v,Gv⟩ = 0 < ½‖A†A‖`.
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
form `½(e⁵/(1+e⁵))² = 0.4933295462…`; `T = 100` gives `0.500000000000`. Independent 60-digit
`mpmath` recomputation at the float optimisers (referee 2) gives `½ − r = 4.7·10^{-12}`,
`7.9·10^{-11}`, `8.6·10^{-10}` for `d = 2,3,4` — approach from below is genuine, not rounding.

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
block. This is the form needed for non-square dilations, and is what §4 uses.)*

### 2.4 Second, independent proof of (2.1) — the `L²(0,∞)` route

Retained because it explains *why* the theorem is true, and because it is the route that was
independently verified line by line by both referees.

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

## 3. Numerical evidence for Theorem 2 (nothing depends on it; it is a falsification record)

Theorems 2–4 are proved; the numerics below are a pre-registered kill test plus independent
verification, and are reported because a referee will ask.

| test | scripts | worst ratio found | verdict |
|---|---|---|---|
| analytic anchors: `H = 0` for `d = 1,3,5,7` | `kill_test.py` | `0.125000000000000` exactly | matches `κ(1)=1/8` |
| two-level extremal family `E=(0,T)`, `A = e_1 e_2^†` (one off-diagonal entry), `T = 10…1000` | `kill_test.py` | `→ 0.5` from below, `T=10 → 0.493329546202` vs closed form `…462` | matches Theorem 3 |
| L‑BFGS‑B maximisation over `(E,A)`, `d = 2,…,8,10`, many restarts | `kill_test2.py` (**now complete**, `kill_test2.out`) | `d=2` `0.50000000000000`; `d=3` `…99999`; `d=4` `…99997`; `d=5` `…99998`; `d=6` `…99996`; `d=7` `…99997`; `d=8` `0.49999999999983`; `d=10` `0.49999999999953` | every excess `≤ +1.1·10^{-16}` (roundoff); optimiser drives the spread to the box boundary exactly as Theorem 3 predicts |
| `10⁵` random instances, `d ≤ 6` | `verify_proof.py` §S5 | `0.4939` | no violation |
| **referee 1**: 5 structured families, ~50 000 adversarial instances, `d ≤ 40`, spreads `10^{-1}`–`10^{3.5}` | independent code from the tex | `0.4901` | no violation |
| **referee 2**: 60 000 random instances, `d ≤ 12`, five structure classes; L‑BFGS‑B, 25 restarts, `d ≤ 10`; 60-digit `mpmath` recheck | independent code from the tex | `0.4998661497665022`; every optimiser excess negative | no violation |
| **the decisive test** — GCDK's own `Ω(log d)` witness (`main.tex` l. 1937): `H` diagonal with entries `k`, `k = −2ⁿ…2ⁿ`, and `A` the Kwapień antisymmetric Hilbert matrix with entries `1/(i−j)`; `d = 17, 65, 257, 1025`, six energy scalings | referee 2, `kwapien.py` | `d=1025`: ratio `0.2401` while `‖S^-A‖/‖A‖ = 1.3377` (up to `2.13`) | `‖S^-A‖/‖A‖` grows as advertised; **the target ratio does not** |
| two independent implementations of the ratio (entrywise multipliers vs quadrature of `∫A(t)/cosh(2πt)dt`) | `core.py` | agree to `2·10^{-12}` | **caveat:** `core.py`'s quadrature path returns `nan` for energy spreads `> 60`, so this cross-check does *not* cover the near-extremal regime; that regime has the exact closed form of Theorem 3 |

Exact/symbolic verification of every algebraic step (`final_exact_checks.py`, output
`final_exact_checks.out`):

| id | what | result |
|---|---|---|
| X1 | Pick identity, free positive symbols, `n = 2,3,4,5` | `simplify(P − Δ(J+λC)Δ) = 0` (exact) |
| X2 | exact-rational PSD of the Pick matrix via the rational congruence; `x_i,λ` over `10^{±3}`, `10^{±12}`, `10^{±24}` | 3 400 samples, **0** identity failures, **0** PSD failures; `J+λC` exactly positive **definite** in 500/500 distinct-node samples |
| X3 | Fourier symbol of `I − T_λ` | `ĥ = λ/(λ−iξ)`, `\|1−ĥ\|² = ξ²/(λ²+ξ²)`, `sup = 1` not attained |
| X4 | Nyström study of `‖I−T_λ‖` on a **fixed** domain with refining mesh | properly `λ`-dependent, always `< 1`, increasing to `1` as `h→0` — see §9 for why this replaces a vacuous test |
| X5 | `∫dt/cosh(2πt) = 1/2` (sympy, exact); `∫e^{iνt}/cosh(2πt)dt = ½sech(ν/4)` at 50-digit `mpmath` precision for `ν = 0, 0.3, 1, 2, 7.5, 20, 60`, plus 25-digit evaluation of sympy's own unevaluated integral at `ν = 1,2,4` | worst absolute deviation `1.0·10^{-49}`; sympy's integral agrees to all 25 digits at `ν = 1,2,4` |
| X6 | identity (★) and `c^{(k)} = diag(m^{(k)})e^{(k)}` in **exact rational arithmetic**, 150 instances | residual exactly `0` |

---

## 4. Downstream: the discriminant corollary and its complexity bookkeeping

This is the section that makes the result an *algorithms* result, and it is the substantial new
work of this round. Its conclusions are stated with the boundary between "certificate" and
"circuit" drawn explicitly, because that boundary is where an honest referee will push.

### 4.1 Theorem 5 — explicit constant in the GCDK discriminant corollary

*Let `𝒯[·] = Σ_{a∈𝒜} A^a[·](A^a)†` be a completely positive map, `𝗧 := Σ_a A^a ⊗ conj(A^a)` its
matrix representation, and let*

```
𝗗 = Σ_a S_c[A^a] ⊗ conj(S_c[A^a]) − S_c[D] ⊗ I − I ⊗ conj(S_c[D]) ,
D = Σ_a (S^-[A^a])† S^-[A^a] ,
```

*be the continuous-time discriminant matrix of `2405.20322` §`sec:coherentDynDisc` — equivalently
the frustration-free parent Hamiltonian of the purified Gibbs state `|√ρ⟩` (up to sign). Then*

```
‖S_c[D]‖ ≤ ½‖𝒯†[I]‖   and   ‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖ .
```

**Proof.** *First term.* Write `U_t := e^{iHt}` and `S_c[M] = ∫_ℝ p(t)U_t M U_t† dt` with
`p(t) = 1/cosh(2πt) ≥ 0`, `∫p = ½`. For any `t,t'`,
`Σ_a U_tA^aU_t† ⊗ conj(U_{t'}A^aU_{t'}†) = (U_t⊗conj(U_{t'}))·𝗧·(U_t⊗conj(U_{t'}))†`,
because `conj(U†) = conj(U)†` and the conjugating unitaries factor out of the `a`-sum; this has
norm exactly `‖𝗧‖`. Hence
`‖Σ_a S_c[A^a]⊗conj(S_c[A^a])‖ = ‖∫∫p(t)p(t')(…)dtdt'‖ ≤ (∫p)²‖𝗧‖ = ¼‖𝗧‖`.

*Second term.* Use GCDK's own dilation (`main.tex` l. 2184): fix `a_0∈𝒜`, put
`G := Σ_a |a⟩⟨a_0| ⊗ A^a` on `ℂ^{|𝒜|}⊗ℂ^d`, with Hamiltonian `Ĥ := I_𝒜 ⊗ H`. In the eigenbasis
`{|a⟩⊗|ψ_i⟩}` of `Ĥ` the Bohr multipliers depend on the index pair only through `(E_i,E_j)`, so
`S^-_{Ĥ} = I_𝒜 ⊗ S^-_H` and `S_{c,Ĥ} = I_𝒜 ⊗ S_{c,H}`. Then

```
G†G = |a_0⟩⟨a_0| ⊗ Σ_a (A^a)†A^a = |a_0⟩⟨a_0| ⊗ 𝒯†[I]   ⟹  ‖G†G‖ = ‖𝒯†[I]‖ ,
(S^-_{Ĥ}[G])† S^-_{Ĥ}[G] = |a_0⟩⟨a_0| ⊗ D ,      S_{c,Ĥ}[·] = |a_0⟩⟨a_0| ⊗ S_c[D] .
```

Applying **Theorem 2** on `ℂ^{|𝒜|}⊗ℂ^d` with Hamiltonian `Ĥ` and matrix `G`:
`‖S_c[D]‖ = ‖S_{c,Ĥ}[(S^-_{Ĥ}[G])†S^-_{Ĥ}[G]]‖ ≤ ½‖G†G‖ = ½‖𝒯†[I]‖`. Finally
`‖S_c[D]⊗I + I⊗conj(S_c[D])‖ ≤ 2‖S_c[D]‖ ≤ ‖𝒯†[I]‖`, and the triangle inequality over the three
terms of `𝗗` finishes. ∎

*Independent numerical corroboration.* Referee 1: 4 000 random CP maps, `d ≤ 6`, up to 4 Kraus
operators — the inequality and both sub-inequalities hold, minimum slack `0.24`. Referee 2: 4 000
random CP maps, `≤4` Kraus operators, `d ≤ 6` — minimum slack `1.056`, and
`max ‖S_c[D]‖/‖𝒯†[I]‖ = 0.4425 ≤ ½`. This dossier adds the same check on the *physical* GCDK
lattice model (§4.6): `max ‖S_c[D]‖/‖𝒯†[I]‖ = 0.3946`.

**Corollary 6 (spectral localisation).** *`𝗗 ⪯ 0`, `𝗗|√ρ⟩ = 0`, and*

```
spec(−𝗗) ⊆ [ 0 , ¼‖𝗧‖ + ‖𝒯†[I]‖ ] .
```

*Since the Lindbladian `ℒ` and the discriminant superoperator `𝒟` are similar, every eigenvalue
of `ℒ` is real and lies in `[−(¼‖𝗧‖+‖𝒯†[I]‖), 0]`. Consequently, writing `Δ` for the spectral gap,
the **relative gap** of the parent Hamiltonian obeys*

```
Δ / ‖𝗗‖  ≥  Δ / ( ¼‖𝗧‖ + ‖𝒯†[I]‖ ) .
```

### 4.2 Where the constant actually lives in GCDK

Determined by exhaustive grep of `main.tex`. The lemma is *defined* at l. 2066 and *cited* at
exactly **two** places: l. 2170 (the conjecture sentence) and l. 2184 (the proof of the corollary
`‖𝗗‖ = O(‖𝗧‖+‖𝒯†[I]‖)`). The enclosing appendix label `apx:DiscNormBound` is defined at l. 2058
and cited once, at l. 1091. That is the complete list. Therefore:

* **Carries the constant:** the Corollary at l. 2172, `‖𝗗‖ = O(‖𝗧‖+‖𝒯†[I]‖)`; the informal
  claim at l. 1091 that *"in `apx:DiscNormBound` we show that in fact `‖𝗗‖ = ‖A‖` as the final
  application of `S_c` regularizes the norm"*; the algorithmic statement at l. 588–605
  (block-encode the discriminant → frustration-free parent Hamiltonian of `√ρ` → prepare `√ρ`
  by an adiabatic/simulated-annealing path); and the open problem at l. 692–695 (Szegedy-type
  quadratic speed-ups need the discriminant block-encoded *without subnormalisation*).
* **Does NOT carry the constant** — stated explicitly because the audition's §8 was vague here:
  `thr:spectral_gap_continuous_intro` and `thr:spectral_gap_discrete` (§`sec:spectral_gap`) and
  the mixing-time Corollary do **not** invoke `lem:ADiscBound`; they run through
  `cor:concreteBounds` and Michalakis–Zwolak stability. The discrete-time normalisation
  `s = 1 + (1/π)ln(1+β‖H‖/2)` likewise does **not** improve (see §4.6). Neither does the
  Lindbladian-simulation cost in §`sec:imp`, which is driven by block-encodings of `G'` and the
  coherent term `C`, not by `𝗗`.

So there is **exactly one** numbered statement in GCDK carrying the constant (the corollary at
l. 2172), plus two informal algorithmic remarks. Making it explicit, and then writing down the
complexity statement GCDK never wrote, is the content below.

### 4.3 The published constant, made explicit — and which reading we adopt

Following their appendix proof step by step (`final_constants.py`, output `final_constants.out`):

```
‖S_c[D]‖ ≤ C_pub · ‖A†A‖ ,   C_pub = INNER × OUTER ,
INNER = (1 + e^{1/4}/(1−e^{-1/4}))² = 46.3058           [ max_{k,j}‖D_{[k,j]}‖ ]
OUTER = Σ_{ℓ∈ℤ} e^{-|ℓ|/4} e^{1/4} B(|ℓ|)               [ affine block-diagonal sum ]
```

where `B(|ℓ|)` bounds `‖S^±‖_{∞→∞}` for the modified Hamiltonian `H'_λ` of their proof, which has
`‖H'_λ‖ ≤ |ℓ|+1`. Four readings of `B`:

| reading | `B(L)`, `L := \|ℓ\|` | OUTER | `C_pub` |
|---|---|---|---|
| R1 `cor:concreteBounds` applied directly to `S^±` (what the audition used) | `1 + ln(\|ℓ\|+2)/π` | 15.588 | **721.8** |
| **R2 (adopted)** — faithful: `S^± = ½I ± S^{[f̂_G]}`, `cor:concreteBounds` **as stated** | `3/2 + ln(\|ℓ\|+2)/π` | 20.751 | **960.9** |
| R3 faithful, but using the `0.59` that `cor:concreteBounds`' own proof gives rather than the `1` in its statement | `1.09 + ln(\|ℓ\|+2)/π` | 16.517 | 764.9 |
| R4 the appendix's literal shorthand `(ln(L+2)+c)`, `c=1`, `L := \|ℓ\|` (drops the `1/π`; evidently a typo) | `1 + ln(L+2)` | 26.858 | 1243.7 |

**Decision (this closes the two constant-comparison defects both referees named).** The paper
quotes **`C_pub ≈ 9.6·10²` (reading R2)**, states the range `7.2·10²–1.2·10³` across readings in a
footnote, and — crucially — applies the **factor 2**, because `𝗗` contains *two* `S_c[D]` terms:

```
published:   ‖𝗗‖ ≤ ¼‖𝗧‖ + 2C_pub‖𝒯†[I]‖  ≈  ¼‖𝗧‖ + 1.92·10³ ‖𝒯†[I]‖
this work:   ‖𝗗‖ ≤ ¼‖𝗧‖ +        1 · ‖𝒯†[I]‖ ,      and the ½ inside is optimal (Thm 3).
```

R1 is *not* faithful: `cor:concreteBounds` bounds `‖S^{[f̂_G]}‖` with `f̂_G = −½tanh(ν/4)`, and
`S^± = ½I ± S^{[f̂_G]}`, so the extra `½` is mandatory. R2 is the tightest *faithful* reading of
the corollary as stated. This is an upper bound on a constant the authors never claimed (they
write only `O(·)`), and the paper must and does say so.

### 4.4 The three certifiable subnormalisations — and the honest ladder

`𝗗`'s norm is precisely the minimum subnormalisation of any block-encoding of `𝗗`. Three
certificates for the coefficient of `‖𝒯†[I]‖` in `‖S_c[D]‖`:

| route | certificate for `‖S_c[D]‖/‖𝒯†[I]‖` | `β‖H‖`-dependence | constructive? |
|---|---|---|---|
| **(N)** naive: bound GCDK's own simplified identity `eq:ScD` term by term (Proposition N below) | `3/8 + L/2`, `L = ‖S‖_{∞→∞} ≤ 1 + ln(1+β‖H‖)/π` | `Θ(log β‖H‖)` | **yes** — it is a term-by-term LCU over objects GCDK's `thm:SImp` block-encodes |
| **(G)** GCDK `lem:ADiscBound`, constants made explicit (R2) | `≈ 961` | none | no (an upper bound only) |
| **(T)** **this work, Theorem 5** | **`1/2`, and optimal by Theorem 3** | none | no (an upper bound only) |

**Proposition N (the elementary baseline).** *With `L := ‖S‖_{∞→∞}`,*
`‖S_c[D]‖ ≤ (3/8 + L/2)·‖𝒯†[I]‖`.

**Proof.** GCDK's identity `eq:ScD` (l. 1078–1083), extended to several Kraus operators by
linearity of its derivation, reads

```
S_c[D] = ½ S_c[ Σ_a ( A^{a†}A^a + S[A^{a†}]A^a − A^{a†}S[A^a] ) ] − ½ Σ_a S_c[A^{a†}]S_c[A^a] .
```

Use `‖S_c‖_{∞→∞} ≤ ½` (immediate from `S_c[M] = ∫p(t)M(t)dt`, `∫p = ½`); `S[A]† = −S[A†]`
(l. 1069); and, for any families, the operator Cauchy–Schwarz inequality
`‖Σ_a X_a†Y_a‖ ≤ ‖Σ_a X_a†X_a‖^{1/2}‖Σ_a Y_a†Y_a‖^{1/2}`. With `G = Σ_a|a⟩⊗A^a` the Stinespring
dilation, `‖Σ_a S[A^a]†S[A^a]‖ = ‖(I⊗S)[G]‖² ≤ L²‖G‖² = L²‖𝒯†[I]‖` by GCDK's `thm:SSOStrength`
(Grothendieck: `‖S^{[f]}‖_{∞→∞} = ‖S^{[f]}‖^{cb}_{∞→∞}`), and likewise
`‖Σ_a S_c[A^a]†S_c[A^a]‖ ≤ ¼‖𝒯†[I]‖`. Hence
`‖S_c[D]‖ ≤ ½·½·(1 + 2L)‖𝒯†[I]‖ + ½·¼‖𝒯†[I]‖ = (3/8 + L/2)‖𝒯†[I]‖`. ∎

*This is exactly the estimate GCDK refer to at l. 1091 — "this suggests that the operator norm
might be as large as `log(‖H‖)‖A‖`" — and the one their Lemma is designed to beat.*

Numbers (`final_constants.out`):

| `β‖H‖` | `L` | (N) `3/8+L/2` | ratio to `½` |
|---|---|---|---|
| `10⁰` | 1.221 | 0.985 | 1.97× |
| `10³` | 3.199 | 1.975 | 3.95× |
| `10⁶` | 5.398 | 3.074 | 6.15× |
| `10⁹` | 7.596 | 4.173 | 8.35× |
| `10¹²` | 9.795 | 5.273 | 10.55× |

With the *implementable* `L` of GCDK's `thm:SImp`, `L_impl = ln(1+2β‖H‖/(πε))/π`:
`β‖H‖=10³, ε=10^{-6} → 3.60` (7.2×); `β‖H‖=10⁶, ε=10^{-6} → 4.70` (9.4×);
`β‖H‖=10¹², ε=10^{-9} → 8.00` (16×).

**An observation that must be in the paper, because it reframes the contribution honestly.**
(N) exceeds (G) only when `ln(β‖H‖) > 6.0·10³`, i.e. `β‖H‖ > e^{6032}`. So the published
constant-free bound, quantitatively, is *never* better than the elementary bound it replaces in
any conceivable physical regime; its value is purely asymptotic. **Theorem 5 is the first bound
on `‖𝗗‖` that is both `β‖H‖`-independent and quantitatively useful**, and it is optimal. That
is a sharper and more defensible framing than "≈722 → 1".

### 4.5 Theorem 7 — the query-cost statement GCDK never wrote

*Let `𝒯` be as above, `𝗗` its discriminant, `Δ := gap(𝗗) = gap(ℒ) > 0` (ergodic case), and
suppose we are given an `(α,m,ε_BE)`-block-encoding `U` of `𝗗` together with an initial state
`|ψ₀⟩` with `|⟨√ρ|ψ₀⟩| ≥ η`. Then:*

1. *(**necessity**) `α ≥ ‖𝗗‖ − ε_BE`; no block-encoding can do better.*
2. *(**sufficiency of the certificate**) `α = ¼‖𝗧‖ + ‖𝒯†[I]‖` is admissible — this is Theorem 5.*
3. *(**cost**) QSVT eigenstate filtering [Lin–Tong 2020; Gilyén–Su–Low–Wiebe 2019] prepares a
   state `ε`-close to `|√ρ⟩` using `O( (α/Δ)·η^{-1}·log(1/ε) )` uses of `U`, `U†`; the same `α/Δ`
   factor governs QPE on `e^{i𝗗t}` (which needs `t = Ω(1/Δ)` and costs `O(αt)` per run) and any
   Hamiltonian-simulation-based adiabatic/annealing path. In every route the query cost is
   **linear in `α`**, and the degree `Θ((α/Δ)log(1/ε))` of the filtering polynomial is optimal in
   the polynomial-approximation sense.*

*Consequently, the certified query cost improves from `Θ((¼‖𝗧‖+2C_pub‖𝒯†[I]‖)/Δ)` to
`Θ((¼‖𝗧‖+‖𝒯†[I]‖)/Δ)`.*

Item 3 is quoted from the literature, not re-proved here; items 1–2 are the new content, and 2
is sharp.

### 4.6 The GCDK lattice model, concretely, with exact numerics

GCDK's own spectral-gap setting (`main.tex` §`sec:spectral_gap`): a chain/lattice `Λ` of `n`
qubits, `𝒯[·] = Σ_{a∈Λ}Σ_{α∈[3]} σ^a_α [·] σ^a_α`. Then

* `𝒯†[I] = Σ_{a,α}(σ^a_α)² = 3n·I`, so `‖𝒯†[I]‖ = 3n`;
* `𝗧 = Σ_{a,α}σ^a_α ⊗ conj(σ^a_α) = Σ_a 𝗧_a` with
  `𝗧_a = σ_x⊗σ_x − σ_y⊗σ_y + σ_z⊗σ_z = 4|Ω⟩⟨Ω| − I` on site `a` of the two copies
  (`|Ω⟩ = (|00⟩+|11⟩)/√2`), spectrum `{3,−1,−1,−1}`, `‖𝗧_a‖ = 3`. The site terms act on disjoint
  tensor factors and commute, so `‖𝗧‖ = 3n`.

Both closed forms verified exactly for `n = 1,2,3,4` in `final_discriminant.out`.

GCDK's Theorem `thr:spectral_gap_continuous_intro` gives `Δ ≥ ½` for all `β < β*`, `β*` a
constant independent of `|Λ|`. Hence:

| certificate for `‖𝗗‖` | value | certified relative gap `Δ/‖𝗗‖` (using `Δ ≥ ½`) |
|---|---|---|
| naive (N), `β‖H‖ = 10⁶` | `19.19 n` | `1/(38.4 n)` |
| published (G) | `5.77·10³ n` | `1/(1.15·10⁴ n)` |
| **this work (T)** | **`3.75 n`** | **`1/(7.5 n)`** |

**Improvement in the certified relative gap over the published bound: `1.54·10³ ×`.** Over the
naive bound at `β‖H‖ = 10⁶`: `5.1×`.

**And the gain over the naive route is asymptotic, not just constant.** For a `(k,ℓ)`-local
Hamiltonian on `Λ`, `‖H‖ = Θ(n)`, so `L = 1 + ln(1+β‖H‖)/π = Θ(log n)`. Therefore

```
naive certificate (N):   ‖𝗗‖ ≲ ¼·3n + (¾ + Θ(log n))·3n = Θ(n log n) ,
Theorem 5      (T):      ‖𝗗‖ ≤  ¼·3n +           1 ·3n  = 3.75 n     = Θ(n) .
```

Combined with Theorem 7, the **certified** query cost of preparing `|√ρ⟩` from the parent
Hamiltonian at fixed `β < β*` drops from `Õ(n log n)` to `Θ(n)` — an asymptotic improvement in the
certificate, and simultaneously a `1.5·10³` constant-factor improvement over the only
`β‖H‖`-independent bound previously available. `Θ(n)` is the best any certificate can do: the
exact values below sit at `‖𝗗‖ ≈ 1.0…2.4 n` across the whole tested range, so `‖𝗗‖ = Θ(n)` and
Theorem 5 has the right *scaling* as well as a small constant — neither previous certificate had
both. **Caveat, repeated from §4.7(1):** this is the cost *given* a block-encoding at the
certified subnormalisation; the concrete LCU construction still pays the `Θ(log n)`, and closing
that gap is open problem 3.

**How tight is `3.75n`?** `final_discriminant.py` builds the exact parent Hamiltonian on the
doubled space (dimension `4ⁿ`) for two Hamiltonian families (TFIM `Σσ^z σ^z + 0.7Σσ^x`, and a
random nearest-neighbour Heisenberg-type model) at `β ∈ {0.2,1,3}`, `n ≤ 4`. Checks passed:
`‖𝗗 − 𝗗†‖ ≤ 9.5·10^{-16}`, top eigenvalue of `𝗗` `≤ 6.6·10^{-15}` (i.e. `0`), and
`‖𝗗·vec(√ρ)‖/‖vec(√ρ)‖ ≤ 1.0·10^{-14}` (frustration-freeness). Results:

| quantity | range over the 24 instances |
|---|---|
| `‖𝗗‖ / (¼‖𝗧‖+‖𝒯†[I]‖)` — **ours** | **0.268 … 0.641** |
| `‖𝗗‖ /` naive bound (N) at `β‖H‖=10⁶` | 0.052 … 0.125 |
| `‖𝗗‖ /` published bound (G) | `1.7·10^{-4} … 4.2·10^{-4}` |
| `‖S_c[D]‖ / ‖𝒯†[I]‖` (the quantity Theorem 5 bounds by `½`) | max `0.3946` ✓ |

So Theorem 5's bound is within a factor `1.6–3.7` of the truth on physical instances, whereas the
published bound is off by a factor `2.4·10³–5.7·10³`. The certified window for `‖𝗗‖` narrows from
three orders of magnitude to a factor of about four.

### 4.7 What this does **not** give — stated plainly

1. **It is a certificate, not a circuit.** Theorem 5 upper-bounds `‖𝗗‖`; it does not exhibit a
   block-encoding whose subnormalisation equals `¼‖𝗧‖+‖𝒯†[I]‖`. The natural LCU construction
   (route (N)) both certifies *and* constructs at `¼‖𝗧‖+(¾+L)‖𝒯†[I]‖`. Amplification does not
   help: uniform singular-value amplification from subnormalisation `α'` down to `α` costs
   `Θ(α'/α)` queries, exactly cancelling the gain. **Closing the remaining `Θ(log β‖H‖)` gap
   between the best construction and the now-known optimum is a concrete, well-posed algorithmic
   question that this theorem creates.** It is the quantitative form of GCDK's own open problem
   at l. 692–695.
2. **The Szegedy quadratic speed-up remains open.** GCDK ask for a discriminant block-encoding
   with *no* subnormalisation. Theorem 5 reduces the subnormalisation to its optimal value; it
   does not remove it.
3. **The `log` in the discrete-time normalisation is real.** `s = 1 + (1/π)ln(1+β‖H‖/2)` exists to
   make `‖D^{a,α}‖ = ‖S^-[A]‖²/s² ≤ 1`, and `‖S^-[A]‖/‖A‖ = Ω(log d)` is genuine (GCDK's own
   Proposition at l. 1936, reproduced by referee 2 out to `d = 1025`). Theorem 2 bounds
   `S_c[D]`, not `D`, and does not improve `s`, hence does not improve
   `thr:spectral_gap_discrete`'s `1/(6|Λ|s²)`.
4. **No mixing-time improvement.** The gap bounds of §`sec:spectral_gap` do not use
   `lem:ADiscBound` (§4.2); the mixing-time corollary is untouched.

---

## 5. Metropolis weights: the constant ½ is Glauber-specific

GCDK remark at l. 2168: *"a similar argument shows the same result for the Metropolis variant,
i.e., when we replace `S^-` in the above lemma by `S^{[√γ_M]}`"*, with `γ_M(ν) = min(1,e^{-ν})`
(`cor:concreteBounds`), so `√γ_M(ν) = min(1,e^{-ν/2})` and the multiplier is
`m^M_{ki} = min(1, x_i/x_k)`.

### 5.0 Normalisation — this **leads**, it is not buried

Two things must be said before any number is quoted, and the audition buried both.

**(i) GCDK never assert `½` for Metropolis.** Their Lemma asserts `O(·)`; their conjecture
sentence (l. 2170) is explicitly about `S^-`. So *nothing GCDK wrote is contradicted*. The correct
sentence for the abstract and for §1 is

> *"the conjectured constant does not transfer verbatim to Metropolis weights"*

— **not** "the Metropolis statement is false". This replaces the audition's §0 sentence, which
both referees flagged as reading like a refutation of a published assertion.

**(ii) Two readings, and a scale-free way to compare them.** The remark can be read as

* **(Ma) literal** — keep GCDK's `S_c` (multiplier `1/(2cosh(ν/4))`) and replace only the inner
  map by `S^M := S^{[√γ_M]}` (multiplier `min(1,e^{-ν/2})`). This is what their sentence says.
* **(Mb) self-consistent** — replace the outer map too, by `S_c^{[γ]} := ρ^{-1/4}S^{[√γ]}ρ^{1/4}`,
  whose multiplier is `e^{ν/4}√γ(ν)`, i.e. `e^{-|ν|/4}` for Metropolis.

The two weights are *not normalised the same way*: `√γ_G(0) = ½` but `√γ_M(0) = 1` (classically:
at zero energy difference Glauber accepts with probability `¼`, Metropolis with probability `1`).
The scale-free comparison is therefore against each family's own `H = 0` value. Define, for a
detailed-balance weight `γ` (with `γ(−ν) = e^ν γ(ν)`),

```
K(γ) := sup_{H,A≠0}  ‖ S_c^{[γ]}[ (S^{[√γ]}[A])† S^{[√γ]}[A] ] ‖ / ( γ(0)^{3/2} ‖A†A‖ ) ,
```

the normalisation being exactly the `H = 0` value (at `H = 0` both maps are multiplication by
`√γ(0)`, giving `√γ(0)·γ(0) = γ(0)^{3/2}`). Then:

* **`K(γ_G) = 4` exactly**, by Theorems 2 and 3 (`γ_G(0) = ¼`, `γ_G(0)^{3/2} = 1/8 = κ(1)`, and
  `κ(d) = ½ = 4·(1/8)`);
* **`K(γ_M) ≈ 1.09–1.12` numerically** (`γ_M(0) = 1`, so `K(γ_M)` is just the raw `Mb` supremum),
  see §5.3.

**Consequence, and it is an honesty correction beyond what either referee asked for.** Metropolis
weights are, in the scale-free sense, *tamer* than Glauber weights, not wilder: the whole excess of
the literal-reading supremum over `½` is accounted for by `√γ_M(0) = 2√γ_G(0)`. The correct
statement of the Metropolis result is therefore threefold and must be made in this order:

1. **the number `½` is Glauber-specific** — it is `4 × γ_G(0)^{3/2}`, and `γ(0)^{3/2}` is
   weight-dependent (Theorem 9 exhibits an exact witness above `½` for the literal reading);
2. **the *proof* provably does not transfer** — the Pick criterion genuinely fails for Metropolis
   weights, exactly and inside the square case (Theorem 8). This is the structural content and it
   is normalisation-independent;
3. **whether `K(γ_M) < ∞` uniformly in `d` is open** (§6.1); the numerics show it creeping up with
   `d`, and this — not the excess over `½` — is the interesting question.

### 5.1 Theorem 8 — the Pick criterion fails for Metropolis weights (exact)

*With `m_i = min(1, x_i/λ)`, the matrix `[(1−m_im_j)Γ_{ij}]` is not PSD in general.*

**Proof.** In the rational congruent coordinates `Q_{ij} = 2(1−m_im_j)/(x_i+x_j)` (same inertia):
for `x = (2,½)` and `λ = 2` (note `λ ∈ {x_i}`, i.e. this instance occurs inside the square case),
`m = (1,¼)` and `Q = [[0, 3/5],[3/5, 15/8]]`, `det Q = −9/25 < 0`. For `λ = 1`,
`Q = [[0, 2/5],[2/5, 3/2]]`, `det Q = −4/25 < 0`. ∎

*Frequency*: not PSD in `1207/2000` random samples (`metropolis.py`); independently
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

Verified four independent ways: exact `Fraction` arithmetic in `final_metropolis.py` §1 (all
entries as displayed, `disc/4 == 9·1649/640²` exactly `True`, `simplify(λ_max − closed form) = 0`);
sympy symbolic; the generic float code path (`0.5731619422273151`); and referee 2's independent
`Fraction` reimplementation from the tex.

### 5.3 Reconciled numerical suprema, with error bars

The audition reported two mutually inconsistent `d = 3` values (`metropolis.out` `0.602385`,
`metropolis2.out` `0.584082`). `final_metropolis_sup.py` recomputes every supremum with an
overflow-free implementation (all multipliers are functions of `ν = E_i − E_j`; the coordinate
`x_i = e^{E_i/2}` is never formed) over **5 independent batches** with different seeds, each of 20
random L‑BFGS‑B starts followed by a Nelder–Mead polish of the batch winner (40 batches, run in
parallel with BLAS pinned to one thread per worker). **The reported error bar is the spread of
the 5 batch maxima** — an honest convergence uncertainty, not a statistical one. Optimisers are
saved to `final_metropolis_sup.npz`.

> **Correction — and this overturns the first diagnosis of this round.** My initial hypothesis,
> written into an earlier draft and printed inside `final_metropolis_sup.out`, was that
> `metropolis.out`'s `0.6024` was a floating-point overflow artefact. **That is wrong**, and
> `final_metropolis_reconcile.py` establishes why:
>
> * the converged value is `sup(d=3, Ma) = 0.620913 ± 3.7·10^{-2}`, i.e. **above both** audition
>   numbers;
> * `metropolis.py`'s printed optimiser has energy spread `4.716`, where `x = e^{E/2}` reaches
>   only `10.57`; overflow of `e^{E/2}` in float64 needs a spread `> 1419.6`. Running
>   `metropolis.py`'s **own** code path at that point returns a finite value. The overflow is
>   real but lives elsewhere in its search box (gaps to `e⁶ = 403`, cumulating to `~1210` at
>   `d = 4`), and is what killed the script at `d = 4` — it did not corrupt the `d = 3` number;
> * restarting a local optimisation from `metropolis.py`'s printed `E` (with random phases, since
>   only `|A|` was printed) stays at the same energy configuration
>   (`‖E_conv − E_metropolis.py‖_∞ = 0.008`) and climbs: `0.602385 → 0.611396 → 0.620913` as the
>   budget grows. One basin, approached from below.
>
> **So the run that was wrong is `metropolis2.py`'s `0.584082`** — a single-seed search trapped in
> the `d = 2`-like basin, *below* the true `d = 3` supremum. The audition was right to flag the
> disagreement and wrong about which run to trust; so was the first draft of this dossier. The
> narrative block inside `final_metropolis_sup.out` is superseded by
> `final_metropolis_reconcile.out`.

| `d` | Glauber (`S⁻`) | `Ma` (literal reading) | `Mb` (self-consistent) `= K(γ_M)` | `Ma` / its `H=0` value `½` |
|---|---|---|---|---|
| 2 | `½` exactly (Theorem 3) | `0.5842167346 ± 1.3·10^{-7}` | `1.0901699436 ± 1.2·10^{-7}` | `1.1684` |
| 3 | `½` exactly | `0.6209131741 ± 3.7·10^{-2}` | `1.1219155509 ± 2.3·10^{-2}` | `1.2418` |
| 4 | `½` exactly | `0.6211110752 ± 4.6·10^{-3}` | `1.1134952257 ± 2.5·10^{-2}` | `1.2422` |
| 5 | `½` exactly | `0.6205534525 ± 1.9·10^{-2}` | `1.1157173341 ± 2.6·10^{-2}` | `1.2411` |

Source: `final_metropolis_sup.out` / `final_metropolis_sup.npz`. The Glauber column is a
**theorem**, not a search; `kill_test2.out` provides the matching numerical anchor for
`d = 2,…,8,10` (every value `½` to `10^{-13}`, never above).

**Reading of the table.**

* The `Ma` supremum **saturates**: `0.5842 → 0.6209 → 0.6211 → 0.6206`, with `d = 4` and `d = 5`
  equal within their error bars. The numerics therefore suggest — but do **not** prove —
  `sup_d ≈ 0.6211` for the literal reading, i.e. **finite**, and about `24%` above `½`.
  The exact `2×2` witness of Theorem 9 (`0.5731619…`) is a *certified* lower bound; everything
  above it is numerical.
* The `Mb` column **is** `K(γ_M)` (since `γ_M(0)^{3/2} = 1`) and also saturates, at `≈ 1.12`.
  Against `K(γ_G) = 4` exactly, **Metropolis weights are about `3.6×` tamer than Glauber weights
  in the scale-free normalisation.**
* The error bars are large at `d ≥ 3` (`10^{-2}`) because the landscape is genuinely multi-modal —
  which is exactly what produced the audition's contradiction. They are reported, not hidden.

What is *not* a normalisation effect, and what the paper should lead with, is **Theorem 8**: the
proof method provably does not transfer. The `Ma` column is nevertheless the honest answer to the
literal reading of GCDK's sentence, in which the outer map is unchanged and no rescaling is
available: there `½` is exceeded, and Theorem 9 exhibits an exactly-computable algebraic witness.

### 5.4 Quadrature hygiene for the `Mb` cross-check

Referee 2 found that `metropolis2.out`'s "two independent implementations" disagreed by
`≈1.5·10^{-3}` for variant `Mb` (`0.9026199631` vs `0.9011490292`) while agreeing to `10^{-10}`
for `G` and `Ma`. The diagnosis is confirmed here: `Mb`'s outer multiplier `e^{-|ν|/4}` has time
kernel `p(t) = (1/π)(¼)/(t²+1/16)`, a Poisson kernel with `1/t²` tails, so truncating the
quadrature at `T` loses `(2/π)(¼)/T` of the mass — `2.65·10^{-3}` at `T = 60`, matching the
observed gap. **Fix adopted:** the `Mb` multiplier `e^{-|ν|/4}` is used in closed form (exact),
and the cross-check now uses scipy's dedicated Fourier-weighted quadrature (`weight='cos'`) on
`[0,∞)`, which has no truncation at all.

| quantity | old (`metropolis2.py`, truncation at `T = 60`) | now (`final_metropolis.py` §4) |
|---|---|---|
| predicted truncation deficit `(2/π)(¼)/T` | `2.65·10^{-3}` | `0` (dedicated Fourier-weighted quadrature `weight='cos'` on `[0,∞)`, no truncation) |
| observed multiplier-vs-quadrature disagreement, `Mb`, three `d=3` instances | `1.5·10^{-3}` (`0.9026199631` vs `0.9011490292`) | **`4.5·10^{-16}`** (worst relative), quad error estimate `1.1·10^{-13}` |
| `G` and `Ma` variants | `≤10^{-10}` | `≤10^{-16}` |

**Error-bar policy adopted for every `Mb` number in this dossier.** The `Mb` outer multiplier is
`e^{-|ν|/4}` in closed form, so the primary implementation is *exact* and the quadrature is only a
cross-check. The uncertainty attached to every `Mb` supremum is therefore the optimiser
convergence spread of §5.3 (the `± spread` column), not a quadrature error. The audition's
blanket "two fully independent implementations agree to `2·10^{-12}`" was scoped to `core.py` and
the Glauber variant, and is now stated with that scope.

---

## 6. Open problems this framework poses

1. **The sharp Metropolis constant `K(γ_M)`** (notation of §5.0). Theorem 9 shows the literal
   reading exceeds `½`; numerically `K(γ_M)` **saturates at `≈ 1.12`** over `d = 2,…,5`
   (§5.3), versus the exact `K(γ_G) = 4`. So the numerics suggest `K(γ_M) < ∞`, but its exact
   value is unknown and finiteness uniformly in `d` is **not proved**.
   Our framework reduces the upper-bound side to a clean finite-dimensional extremal problem: the
   argument of §2 gives the *upper* bound `½c²` where

   ```
   c² = sup_{λ>0, x∈(0,∞)^n} ‖ Γ^{-1/2} diag(m) Γ diag(m) Γ^{-1/2} ‖ ,   m_i = min(1, x_i/λ) .
   ```

   **Correction to the audition (referee 1's §3.3, and it is right):** `½c²` is an *upper bound*
   obtained by this route, not the sharp constant, so "finiteness of `c` is not settled by GCDK's
   `O(·)` lemma being true" and "the best constant is `½c²`" cannot both be asserted. The honest
   statements are: (a) `½c²` is an upper bound; (b) `c < ∞` uniformly in `n` is open; (c) the
   Metropolis analogue of GCDK's `O(·)` lemma does look provable by their route, since the
   `γ`-consistent outer map `ρ^{-1/4}S^{[√γ_M]}ρ^{1/4}` has multiplier `e^{-|ν|/4} = ∫e^{iνt}p(t)dt`
   for the probability density `p(t) = (1/4π)/(t²+1/16)`, giving `‖·‖ ≤ ‖A‖` directly.
2. **Which detailed-balance weights admit the constant ½?** For `√γ(ν) = f̃(e^{ν/2})`, our
   argument gives the constant `½` **iff**
   `[(1 − f̃(λ/x_i)f̃(λ/x_j))·2√(x_ix_j)/(x_i+x_j)] ⪰ 0` for all `λ>0` and all `x`. Glauber
   satisfies this (Lemma 2), Metropolis does not (Theorem 8). Characterising the admissible `γ`
   is a self-contained Nevanlinna–Pick-flavoured question, apparently untouched.
3. **A construction meeting the certificate.** §4.7(1): exhibit a block-encoding of `𝗗` with
   subnormalisation `O(¼‖𝗧‖+‖𝒯†[I]‖)` and `Õ(1)` queries, i.e. remove the `Θ(log β‖H‖)`
   overshoot of the LCU route. This is the quantitative form of GCDK's Szegedy open problem.
4. **Closed forms for the Metropolis suprema.** `d = 2` is a one-variable calculus problem (the
   optimiser is a real rotation by `θ = 0.55811…` at `X = 3.94451…`, value `0.58421673…`). More
   interesting is the apparent saturation value `≈ 0.6211` of the literal reading at `d ≥ 3`
   (optimal energies `E ≈ (0, 2.37, 4.54)`, i.e. two Bohr gaps of comparable size): a closed form
   there would settle whether `sup_d` is attained at finite `d`.

---

## 7. Scripts and reproducibility

All scripts use `numpy.random.default_rng` with fixed seeds and write stdout to the matching
`.out` file. New in this round: `final_constants.py`, `final_exact_checks.py`,
`final_discriminant.py`, `final_metropolis.py`.

**Numbering map** (the audition and the referee reports use "Claim n"; some script output still
does): Claim 1 → Lemma 1′ (§2.4); Claim 1′ → **Lemma 2**; Claim 2 → **Theorem 2**;
Claim 3 → **Theorem 3**; Claim 4 → **Theorem 4**; Claim 5 → **Theorem 5**;
Claim 6(a) → **Theorem 8**; Claim 6(b) → **Theorem 9**. New: Lemma 1, Corollary 6, Theorem 7,
Proposition N.

| script | what it does | what it establishes | status |
|---|---|---|---|
| `core.py` | two implementations of the ratio (entrywise Bohr multipliers; quadrature of `∫A(t)/cosh(2πt)dt` composed with `S^- = e^{-H/4}S_c e^{H/4}`) | agreement to `2·10^{-12}` **for spreads ≤ 60**; `nan` above that | unchanged; caveat now stated |
| `kill_test.py` | analytic anchors + Nelder–Mead/Powell maximisation | `H=0 → 1/8`; two-level family `→ ½` | `kill_test.out` is **truncated at `d = 3`** (the script is quadrature-heavy and was killed); the per-dimension evidence is `kill_test2.out`'s |
| `kill_test2.py` | L‑BFGS‑B maximisation, ordered positive gaps, many restarts | **complete for `d = 2,…,8,10`**; no instance above `½` | complete (`kill_test2.out`, `kill_test2.npz`) |
| `phi_lemma.py` | tests the crude bound of the audition's work-log step 6 | **refutes** it (`Φ` up to `0.79`); documents a dead end | unchanged |
| `verify_proof.py` | step-by-step check of the proof | §S1 `(★)` to `9·10^{-16}`; §S2 to `2·10^{-16}`; §S4; §S5 `10⁵` instances, max `0.4939` | §S3 and §S3′ **superseded** — see §9 |
| `symbolic_check.py` | sympy: Pick identity, eigen-relation, Fourier symbol, the two integrals | exact symbolic verification | superseded/extended by `final_exact_checks.py` |
| **`final_exact_checks.py`** | X1–X6 of §3 | exact rational / symbolic verification of every algebraic step; replaces the two vacuous tests | new |
| **`final_constants.py`** | the four readings of `C_pub`; the naive constant `3/8+L/2`; the crossover; the lattice-model numbers | §4.3, §4.4, §4.6 | new |
| **`final_discriminant.py`** | builds `𝗗` exactly on the doubled space for the GCDK Pauli-lattice model; checks hermiticity, `𝗗·vec(√ρ) = 0`, top eigenvalue `0`; compares the three certificates | §4.6 | new |
| **`final_metropolis.py`** | exact-rational `2×2` witness; exact-rational Pick failure (two `λ`, one of them in `{x_i}`); bias-free `Mb` quadrature cross-check | §5.1, §5.2, §5.4 | new |
| **`final_metropolis_sup.py`** | the Metropolis suprema: 6 independent batches × 40 L‑BFGS‑B starts + Nelder–Mead polish per `(variant,d)`, run in parallel with BLAS pinned to one thread; saves optimisers to `final_metropolis_sup.npz` | §5.3 (the error bars are the batch-max spread) | new |
| `metropolis.py` | first Metropolis pass | Pick-failure statistic `1207/2000` is sound; its `d = 3` supremum `0.602385` is a genuine under-converged point in the correct basin (**not** an artefact — see §5.3); it crashed at `d = 4` from a genuine overflow elsewhere in its search box | superseded by `final_metropolis_sup.py` |
| **`final_metropolis_reconcile.py`** | corrected reconciliation of the two audition `d = 3` values, from the saved optimisers | §5.3 correction box | new |
| `metropolis2.py`, `metropolis_d2.py`, `metropolis_witness.py` | earlier Metropolis passes | `d=2` sup `0.58421673…`, reproduced | superseded but consistent |
| `published_constant.py` | the audition's constant estimate | `≈722` (reading R1 only) | superseded by `final_constants.py` |

---

## 8. Limitations — the honest list

1. **The downstream gain is a certificate, not a circuit** (§4.7(1)). This is the single most
   important caveat and the paper must state it inside §4, not in a footnote.
2. **The `≈10³` improvement factor is against a constant GCDK never claimed.** They write `O(·)`.
   The paper says "making their proof's constants explicit gives `≈9.6·10²`; against the best
   *constructive* bound the improvement is `Θ(log β‖H‖)`, a factor 4–16 in realistic regimes".
   Quoting only the `10³` would be over-selling.
3. **Reading dependence of `C_pub`.** `722`/`765`/`961`/`1244` depending on how
   `cor:concreteBounds` is applied to `S^±`. R2 is adopted and the range is stated. Any single
   number quoted without the reading is unsupported.
4. **`‖𝗗‖`'s exact asymptotics are unknown.** Theorem 5 is tight to within a factor `1.6–3.7` on
   the instances tested (`n ≤ 4`); whether `¼‖𝗧‖+‖𝒯†[I]‖` is itself optimal as a *combined*
   bound is open (the `½` inside it is optimal, by Theorem 3).
5. **Metropolis suprema are numerical, and the landscape is multi-modal.** Only the `2×2`
   witness (Theorem 9, `0.5731619…`) is exact and certified. The suprema in §5.3 carry
   optimiser-convergence error bars of up to `3.7·10^{-2}` at `d = 3`, not proofs; the apparent
   saturation at `≈0.6211` (`Ma`) and `≈1.12` (`Mb`) is evidence, not a theorem, and
   `sup_d < ∞` is open. This multi-modality is precisely what produced the audition's
   contradictory `d = 3` values, and it is why the error bars are quoted.
6. **`κ(d) = ½` for all `d ≥ 2` is proved** — but the *rate* of approach and the structure of
   near-extremisers for `d > 2` are only numerical.
7. **Openness is a negative result.** Strong (no v3, 47 citations swept, 26-paper local corpus
   grepped, four author listings, two alphaXiv sweeps) but `WebSearch` was unavailable; unindexed
   or very recent work could exist.
8. **`core.py`'s cross-implementation check does not cover the extremal regime** (`nan` above
   spread 60). The regime in question has an exact closed form (Theorem 3), so nothing is lost,
   but the audition's blanket sentence "two fully independent implementations agree to
   `2·10^{-12}`" must be scoped.

---

## 9. What changed since the audition

| # | change | why |
|---|---|---|
| 1 | **Openness re-run with real web access** (§0): arXiv API, four author listings, 47-paper Semantic Scholar sweep, local-corpus grep, two alphaXiv sweeps. Verdict **CLEAR**. | Both referees marked openness UNVERIFIABLE; this was the mandatory day-1 blocker. It is now retired. |
| 2 | **The paper is now written off the Pick identity** (Lemma 2), with the **Schur product theorem step made explicit** in (2.3). No `L²(0,∞)` operator theory is needed anywhere in the main line; §2.4 keeps the functional-analytic proof as a second, independent route. | Marching order; referee 2 verified this route closes *provided* the Schur step is added, and flagged that the audition's parenthetical was under-argued. |
| 3 | **Strictness re-proved via Lemma 2 alone**, with the coincident-`x_i` merging argument written out properly (grouping by distinct `x` values, `ĉ = diag(m̂)ê`). | The audition's strictness relied on Lemma 1′(iii); it now follows from the elementary route too. |
| 4 | **§4 is new: the complete downstream bookkeeping.** Identified by grep that `lem:ADiscBound` is used in **exactly one** numbered GCDK statement, and that the spectral-gap and mixing-time theorems do **not** carry the constant. Added Corollary 6 (spectral localisation, relative gap), Theorem 7 (query cost), the three-certificate ladder (§4.4), the lattice-model numbers (§4.6), and the explicit non-claims (§4.7). | §8 row 5 of the audition — "the only real remaining work". This is the Fawzi-facing framing. |
| 5 | **New finding that reframes the headline:** the published constant `C_pub ≈ 961` is so large that GCDK's `β‖H‖`-independent bound never beats the elementary `Θ(log β‖H‖)` bound below `β‖H‖ ≈ e^{6032}`. Theorem 5 is therefore the *first* bound that is both `β‖H‖`-independent and quantitatively useful. | Discovered while doing the bookkeeping. Honest and stronger than "722 → 1". |
| 6 | **New finding:** the certified relative gap of the parent Hamiltonian in GCDK's own lattice model improves from `1/(1.15·10⁴ n)` to `1/(7.5 n)`, a factor `1.54·10³`; and the exact `‖𝗗‖` (computed on the doubled space) shows the new bound is tight to a factor `1.6–3.7`, versus `2.4·10³–5.7·10³` for the published one. | New numerics, `final_discriminant.py`. |
| 7 | **The §0 Metropolis sentence is rewritten** and the normalisation caveat now **leads** §5 (§5.0): "the conjectured constant does not transfer verbatim", never "is false"; `√γ_M(0)=1` vs `√γ_G(0)=½` and the scale-free comparison of §5.0(ii) stated first. | Both referees; referee 2: the summary sentence "reads as though a published assertion had been refuted". |
| 8 | **Constant-comparison slips fixed:** the coefficient of `‖𝒯†[I]‖` in `‖𝗗‖` is `2C_pub` (two `S_c[D]` terms), and the `S^± = ½I ± S^{[f̂_G]}` reading is adopted (R2, `961`), with the full four-reading table and the range `722–1244` recorded. | Referee 1 §3.2; referee 2 Claim-5 slips 1 and 2. |
| 9 | **`verify_proof.py` §S3 and §S3′ replaced** by `final_exact_checks.py` X2/X4. Old §S3 used `L = 200/λ, N = 3000`, so the discretised matrix was literally `λ`-independent and reported `0.979948` for `λ = 0.2,1,5` alike — zero information. Old §S3′ was float-only (`min eig −1.3·10^{-11}`). New: exact-rational `LDLᵀ` PSD over `10^{±24}` (3 400 samples, 0 failures) and a fixed-domain, mesh-refining Nyström that is properly `λ`-dependent. | Both referees named this. |
| 10 | **`d = 3` Metropolis discrepancy resolved — with the opposite conclusion to the one first drawn** (§5.3, `final_metropolis_reconcile.py`). The converged value is `0.620913 ± 3.7·10^{-2}`, **above both** audition numbers. `metropolis.out`'s `0.602385` was a genuine, under-converged point in the correct basin (its `x` reaches only `10.57`; overflow needs a spread `> 1419.6`, and its own code path returns a finite value there). `metropolis2.out`'s `0.584082` is the wrong one: a single-seed run trapped in the `d=2`-like basin. My own first hypothesis in this round — that `0.6024` was an overflow artefact — is recorded and retracted. | Referee 2's §2b audit; the retraction is this round's own finding. |
| 11 | **`Mb` error bars and bias removal** (§5.4): truncation at `T = 60` loses `(2/π)(¼)/60 = 2.65·10^{-3}`, exactly the observed `1.5·10^{-3}` cross-check gap; the `Mb` multiplier is now used in closed form and the cross-check uses infinite-range adaptive quadrature. | Referee 2's diagnosis, adopted verbatim. |
| 12 | **`§1`/`§5` re-synced with the actual `.out` files** (§3, §7): `kill_test.out` is truncated at `d = 3` and is now described as such; `kill_test2.out` is complete for `d = 2,…,8,10` and carries the per-dimension evidence; `metropolis.py` crashed at `d = 4` (overflow), but its `d = 3` value is sound-if-under-converged, not invalid (see row 10). | Referee 2's table of stale prose. |
| 13 | **§6 obstruction 1 corrected**: `½c²` is an upper bound from this route, not the sharp constant; the two previously-contradictory sentences are replaced by (a)(b)(c). Added referee 1's observation that the Metropolis `O(·)` lemma looks provable via the Poisson kernel `(1/4π)/(t²+1/16)`. | Referee 1 §3.3 (internal inconsistency). |
| 14 | **New open problem 3** (a construction meeting the certificate), which is the quantitative form of GCDK's own Szegedy subnormalisation problem. | Falls out of §4.7. |
| 15 | **The Metropolis claim is re-framed with a scale-free invariant** (§5.0(ii)): the weight-independent quantity is `K(γ) := sup ‖·‖/(γ(0)^{3/2}‖A†A‖)`, and `K(γ_G) = 4` **exactly** while `K(γ_M) ≈ 1.12` numerically (saturating over `d = 2,…,5`). So Metropolis is *tamer*, not wilder, and the excess of the literal-reading supremum over `½` is fully accounted for by `√γ_M(0) = 2√γ_G(0)`. The load-bearing Metropolis statement is now Theorem 8 (the Pick criterion provably fails, exactly, inside the square case), which is normalisation-independent. | Neither referee went this far — both accepted "½ is Glauber-specific" with a caveat. Stating it this way removes the last piece of rhetoric a referee could attack, and it is strictly more informative. |
| 16 | **Proposition N added** (§4.4): a proof, from GCDK's own `eq:ScD` plus operator Cauchy–Schwarz and their `thm:SSOStrength`, that the elementary baseline is `(3/8+L/2)‖𝒯†[I]‖`. Needed to make the "what does the constant actually buy" comparison honest rather than rhetorical. | New; required by change 5. |
| 17 | **New finding: the gain over the constructive baseline is asymptotic, not only constant** (§4.6). For a local lattice Hamiltonian `‖H‖ = Θ(n)`, so the naive certificate is `Θ(n log n)` while Theorem 5 gives `Θ(n)`; the certified query cost of preparing the purified Gibbs state at fixed `β<β*` drops from `Õ(n log n)` to `Θ(n)`. | This is the strongest defensible downstream statement and it was not visible before §4.4's Proposition N was written down. |

---

## 10. Target statement for the abstract

> For every Hermitian `H ∈ ℂ^{d×d}` and every `A ∈ ℂ^{d×d}`,
> `‖S_c[(S^-[A])†S^-[A]]‖ ≤ ½‖A†A‖`, with strict inequality for `A ≠ 0`; the constant `½` is
> optimal for every `d ≥ 2` and is not attained (`κ(1) = 1/8`). This proves the conjecture of
> Gilyén, Chen, Doriguello and Kastoryano (arXiv:2405.20322, `lem:ADiscBound`), by an elementary
> argument using only positivity of the Cauchy matrix, one algebraic identity, and the Schur
> product theorem. Consequently the continuous-time discriminant — equivalently the
> frustration-free parent Hamiltonian of the purified Gibbs state — of their coherent quantum
> Glauber sampler satisfies `‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖`, replacing the implied constant of order
> `10³` in their corollary by `1`; in their own lattice model this improves the certified
> relative spectral gap of the parent Hamiltonian, and hence the certified query cost of every
> QSVT/QPE/adiabatic route to `|√ρ⟩`, by a factor `1.5·10³` — and, against the best
> *constructive* estimate, from `Õ(n log n)` to `Θ(n)`. It is also the first bound on
> `‖𝗗‖` that is simultaneously independent of `β‖H‖` and quantitatively better than the
> elementary `Θ(log β‖H‖)` estimate that GCDK's lemma was designed to beat. Finally, the
> constant `½` is Glauber-specific: the conjectured constant does not transfer verbatim to
> Metropolis weights — exact `2×2` witness `‖S_c[D]‖ = 49/128 + 3√1649/640 > ½` — and, more
> structurally, the Pick criterion that drives the proof provably fails there. In the scale-free
> normalisation by each weight's own `H = 0` value, the Glauber constant is exactly `4` while the
> Metropolis one saturates numerically at `≈1.12`, so the failure of `½` to transfer is a
> normalisation effect while the failure of the *method* to transfer is genuine.
