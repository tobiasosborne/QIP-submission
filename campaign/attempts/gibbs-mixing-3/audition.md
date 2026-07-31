# `gibbs-mixing-3` — audition report

**Problem.** Sharp constant (conjectured `1/2`) in the coherent quantum Metropolis/Glauber
discriminant bound of Gilyén–Chen–Doriguello–Kastoryano, arXiv:**2405.20322**
(Lemma `lem:ADiscBound`, appendix `apx:DiscNormBound`).

**Verdict: STRONG — the conjecture is proved, with the constant `1/2` shown to be optimal.**
The proof is short, elementary and self-contained (about one page), and it comes with a
second, independent algebraic proof of its one nontrivial ingredient. A secondary finding, an
**exact `2×2` counterexample**: the analogous statement for the *Metropolis* weights, which
GCDK assert holds "by a similar argument", is **false with the constant `1/2`** — so `1/2` is a
genuinely Glauber-specific number.

---

## 0. Openness re-check

* Local tex source is **v2** of 2405.20322 (arXiv API: `2405.20322v2`, updated
  2026-01-23; local `main.tex` mtime 2026-01-23). The conjecture sentence
  ("*We conjecture that Lemma ... holds with the tight bound
  $\|\mathcal S_c[(\mathcal S^-[A])^\dagger\mathcal S^-[A]]\|\le\frac12\|A^\dagger A\|$*")
  is present verbatim in the **latest** version — i.e. the authors themselves had not
  resolved it as of Jan 2026.
* Semantic Scholar `arXiv:2405.20322/citations` (retrieved this session): **50** citing papers,
  identical list to the one recorded in `open_problems_verified.json`; the newest are
  2607.14401 (Jul 2026) and 2606.28750. None of the titles/abstracts concerns the
  discriminant-norm constant.
* Dossier kill criterion (c) — "someone in the citation set silently fixed the constant,
  check `2606.26090` and `2510.03090` first": both cite 2405.20322 **only in the
  bibliography** (`grep` over `main.tex`/`sections/*.tex`/`*.bbl` finds the arXiv number
  only inside `.bib`/`.bbl` entries; no in-text discussion of `ADiscBound`).
* WebSearch was unavailable (session budget exhausted: "200 of 200 WebSearch calls").
  This is the one gap in the openness check. Mitigation: the arXiv-v2 evidence above is
  strong (the authors would have removed the conjecture had it been resolved), and the
  full 50-citation sweep is fresh. **Residual risk: low but nonzero.**

**Conclusion: OPEN.** Proceed.

---

## 1. Kill-test results

Dossier kill criteria and outcomes (scripts in this directory, all seeded):

| criterion | test | outcome |
|---|---|---|
| (a) ratio neither concentrates nor caps; grows with `d` | `kill_test.py`, `kill_test2.py`: random + L-BFGS-B maximisation of the ratio over `(E,A)` for `d = 2…10` | **PASSED (not killed).** The maximiser converges to `0.5000000000…` from below for every dimension tried, approached as the energy spread → ∞, never exceeded. Recorded values (`kill_test2.out`): `d=2: 0.50000000000000`, `d=3: 0.49999999999999`, `d=4: 0.49999999999997`, `d=5: 0.49999999999998`, `d=6: 0.49999999999996`, with optimal energy spreads `73, 88, 178, 403, 601` — i.e. the optimiser pushes the spread to the boundary of its box, exactly as Claim 3 predicts. (Runs for `d = 7,8,10` were still executing when this report was written; they are corroboration only — Claim 2 proves the bound for all `d`.) |
| (b) the Schur symbol is not completely bounded uniformly | superseded — the composite map is shown below to be an exact contraction after rescaling | **PASSED.** |
| (c) already fixed in a follow-up | grep of `2606.26090`, `2510.03090` | **PASSED**, see §0. |

Sanity anchors reproduced numerically (`kill_test.py`):

* `H = 0` (no Bohr frequencies) ⟹ ratio `= 1/8` exactly, for every `d` — matches the
  closed form `‖(1/2)·(1/4)A†A‖`.
* `d = 2`, `E = (0,T)`, `A = |1⟩⟨2|` ⟹ ratio `= ½ (e^{T/2}/(1+e^{T/2}))² → 1/2`. Numerically
  `T=10 → 0.493329546202`, `T=50 → 0.499999999986`, `T=100 → 0.500000000000`.
* Two fully independent implementations of the ratio — (i) entrywise Bohr multipliers,
  (ii) numerical quadrature of `S_c[X] = ∫ X(t)/cosh(2πt) dt` composed with
  `S⁻[A] = e^{-H/4} S_c[A] e^{H/4}` — agree to `≤ 2·10⁻¹²` (`core.py`, `kill_test.py` §0).

No kill criterion fired.

---

## 2. Statement, as re-derived from the source tex

*(Everything in this section is re-derived from `2405.20322/main.tex`; the derivation of the
entrywise form of `S⁻` and `S_c` is mine, and I checked it against four independent places
in the paper — lines 591, 1053, 1060, 2076.)*

Let `H = H† ∈ ℂ^{d×d}` with eigenvalues `E_1,…,E_d` and spectral projectors `Π_i`, and let
`ρ = e^{-H}/Tr(e^{-H})` (the inverse temperature β is absorbed into `H`, as in the paper).
For `A ∈ ℂ^{d×d}` write the Bohr decomposition `A = Σ_{ν∈B(H)} A_ν`, `A_ν := Σ_{E_i-E_j=ν} Π_i A Π_j`,
so that `A(t) := e^{iHt} A e^{-iHt} = Σ_ν e^{iνt} A_ν`.

From `main.tex` line 591 and line 1053:
```
S⁻ : A ↦ A/2 − S[A],      S^{[f_G]} = S⁻,   f_G(ν) = 1/(1+e^{ν/2}) = ½ − ½tanh(ν/4)
```
so `S⁻[A] = Σ_ν f_G(ν) A_ν` and (line 2080) `S⁺ = I − S⁻`, `S⁺[A] = Σ_ν (1+e^{-ν/2})^{-1} A_ν`.
From line 1060 / 2076,
```
S_c[A] := ρ^{-1/4} S⁻[A] ρ^{1/4} = ρ^{1/4} S⁺[A] ρ^{-1/4} = Σ_ν A_ν /(2 cosh(ν/4)) = ∫_ℝ A(t)/cosh(2πt) dt .
```
(Consistency check of the three expressions: `ρ^{-1/4} A_ν ρ^{1/4} = e^{ν/4} A_ν`, and
`e^{ν/4}/(1+e^{ν/2}) = 1/(2cosh(ν/4))` ✓. Fourier check:
`∫ e^{iνt}/cosh(2πt) dt = ½ sech(ν/4)` ✓, verified symbolically in `symbolic_check.py`.)

> **Conjecture (GCDK, `main.tex` line 2170).** For every `A ∈ ℂ^{d×d}`,
> `‖ S_c[(S⁻[A])† S⁻[A]] ‖ ≤ ½ ‖A†A‖`.

The published Lemma `lem:ADiscBound` gives only `O(‖A†A‖)`. Making their proof's constants
explicit (`published_constant.py`): the inner factor is `(1 + e^{1/4}/(1−e^{-1/4}))² = 46.31`
and the outer "affine block-diagonal" sum is `Σ_ℓ e^{-|ℓ|/4} e^{1/4}(1 + ln(|ℓ|+2)/π) = 15.59`,
for a total explicit constant `≈ 722` (`≈ 1244` if one reads their `(ln(|ℓ|+2)+c)` literally
with `c=1`). So the dossier's "≈ 46" is only the inner factor.

**Convenient coordinates.** Work in an orthonormal eigenbasis of `H`, so `H = diag(E_1,…,E_d)`,
and put
```
x_i := e^{E_i/2} > 0 .
```
Then for every matrix `M` (writing `M_{ij}` for entries in this basis)
```
(S⁻[M])_{ij} = x_j/(x_i+x_j) · M_{ij} ,        (S_c[M])_{ij} = √(x_i x_j)/(x_i+x_j) · M_{ij} .
```
Indeed with `ν = E_i − E_j` one has `e^{ν/2} = x_i/x_j`, so
`f_G(ν) = 1/(1+x_i/x_j) = x_j/(x_i+x_j)`; and `e^{E_i/4} = √x_i`, so
`2cosh(ν/4) = √(x_i/x_j) + √(x_j/x_i) = (x_i+x_j)/√(x_i x_j)`.
(These formulas are basis-independent inside degenerate eigenspaces, since they depend on
`i,j` only through `E_i, E_j`; so no genericity assumption on `H` is needed.)

*Remark on conventions.* If one instead uses the opposite Bohr convention
`A_ν := Σ_{E_j−E_i=ν} Π_i A Π_j`, the resulting problem is the present one with `H ↦ −H`
(equivalently `x_i ↦ 1/x_i`). Since the theorem below holds for **every** Hermitian `H`, it
covers both conventions.

---

## 3. Work log (in order, including dead ends)

1. **Read the appendix `apx:DiscNormBound` in full**, re-derived `S⁻`, `S⁺`, `S_c` as Bohr
   multipliers, and reduced the whole question to the explicit `x`-coordinate form above.
   Verified against the paper's own identities at four separate places.
2. **Kill tests.** Built two independent implementations (`core.py`), checked the two analytic
   sanity cases (`H=0 → 1/8`; two-level extremiser `→ 1/2`), then ran random + local
   maximisation for `d = 2…10`. The ratio caps at `0.5` for every `d`. **Not killed**, and the
   numerics say the conjecture is true and sharp.
3. **Observed the trivial bound**: `S_c[D] = ∫ D(t)/cosh(2πt) dt` with `D = (S⁻A)†(S⁻A) ⪰ 0`
   and `∫ dt/cosh(2πt) = 1/2`, so `‖S_c[D]‖ ≤ ½‖S⁻[A]‖²` immediately. So the entire content
   of the conjecture is to replace `‖S⁻[A]‖²` by `‖A‖²`. This is nontrivial: GCDK's own
   Remark (line 1937) exhibits `H`, `A` with `‖S⁻[A]‖/‖A‖ = Ω(log d)`.
4. **Quadratic-form rewriting.** `⟨v, S_c[D] v⟩ = ∫ ‖S⁻[A] e^{-iHt} v‖² dt/cosh(2πt)`: an average,
   over a probability density, of `‖S⁻[A] w‖²` along the unit orbit `w = e^{-iHt}v`. So the
   conjecture says the log-divergent operator `S⁻[A]` is bounded by `‖A‖` *on average along
   Hamiltonian orbits*.
5. **Laplace factorisation (the key move).** Both multipliers are elementary Laplace
   transforms in the `x` coordinates: `x_i/(x_i+x_k) = x_i∫_0^∞ e^{-(x_i+x_k)s}ds` and
   `√(x_ix_j)/(x_i+x_j) = √(x_ix_j)∫_0^∞ e^{-(x_i+x_j)r}dr`. This turned the quadratic form
   into `∫_0^∞ ‖∫_0^∞ P_s A w_{r+s} ds‖² dr` with `P_s = diag(e^{-x_k s})`.
6. **DEAD END.** From step 5 I extracted the crude bound
   `⟨v,S_c[D]v⟩ ≤ ‖A‖² · Φ(c,x)` with
   `Φ = ∫_0^∞ (∫_r^∞ (Σ_i c_i x_i³ e^{-2x_i σ})^{1/2} dσ)² dr`, `c_i = |v_i|²`, `Σc_i = 1`.
   `Φ = 1/2` exactly for a single mode / all `x_i` equal, and `Φ → 1/2` for two widely
   separated modes, so this looked like a one-line proof. **It is false**: `phi_lemma.py`
   finds `Φ = 0.6546` already for `c = (½,½)`, `x = (1,10)`, and `Φ = 0.788` for `d = 5`
   (apparently growing like the number of decades of spread — this is precisely the
   `log` of triangular truncation reappearing). Conclusion: any proof must keep the
   *vector-valued cancellation* between different `s`, not just norms.
7. **Correct move: keep the Gram structure.** Writing the Laplace kernels as inner products
   of *unit* vectors `u_i(s) = √(2x_i) e^{-x_i s}` in `L²(0,∞)` makes `S_c` the Schur multiplier
   by `½·Gram(u)`, and turns the quadratic form into `½ Σ_k ‖Ψ_k‖²`, where `Ψ_k` is obtained
   from `η_k := Σ_i a_{ki} v_i u_i` by the *single* operator `I − T_{x_k}`. Everything then
   reduces to showing that `I − T_λ` is a contraction of `L²(0,∞)` — which it is, by a
   two-line Fourier computation. That is the proof in §4.
8. **Second, independent proof** of that contraction step via a Pick-matrix identity:
   the required inequality is exactly `[(1−m_i m_j)Γ_{ij}] ⪰ 0`, and this matrix factors as
   `Δ (J + λ·Cauchy) Δ` with `Δ` positive diagonal — manifestly PSD. Verified symbolically.
9. **Sharpness and strictness** established analytically (Claim 3).
10. **Metropolis variant** (GCDK's remark at line 2168). The Pick criterion of step 8 *fails*
    for `√γ_M(ν) = min(1, e^{-ν/2})`; a numerical search then found `A`, `H` with ratio
    `> 1/2`, and the optimiser turned out to be a `2×2` *rotation* matrix — which let me
    replace the numerics by an **exact** counterexample with algebraic value
    `49/128 + 3√1649/640` (Claim 6).

---

## 4. Claims

Throughout: `‖·‖` is the operator (spectral) norm; `‖A†A‖ = ‖A‖²`;
`x_i = e^{E_i/2}`; `H = diag(E_1,…,E_d)`; `a_{ij}` are the entries of `A` in that basis.
`𝓗 := L²((0,∞), ds)` with `⟨f,g⟩ = ∫_0^∞ \overline{f(s)} g(s) ds`.

---

### Claim 1 (THEOREM) — the auxiliary contraction

*Let `λ > 0` and define `T_λ : 𝓗 → 𝓗` by*
```
(T_λ g)(s) := λ ∫_0^∞ e^{-λτ} g(s+τ) dτ ,      s > 0 .
```
*Put `u_x(s) := √(2x) e^{-x s}` for `x > 0`. Then*

1. *`‖u_x‖ = 1` and `⟨u_x, u_y⟩ = 2√(xy)/(x+y)`;*
2. *`T_λ u_x = λ/(λ+x) · u_x`, hence `(I − T_λ) u_x = x/(λ+x) · u_x`;*
3. *`‖I − T_λ‖_{𝓗→𝓗} ≤ 1`; moreover `‖(I−T_λ)g‖ < ‖g‖` for every `g ≠ 0`.*

**Proof.**

*(1)* `⟨u_x,u_y⟩ = 2√(xy) ∫_0^∞ e^{-(x+y)s} ds = 2√(xy)/(x+y)`; take `y=x` for `‖u_x‖²=1`.

*(2)* `T_λ u_x(s) = λ√(2x) ∫_0^∞ e^{-λτ} e^{-x(s+τ)} dτ = λ√(2x) e^{-xs} ∫_0^∞ e^{-(λ+x)τ}dτ
= (λ/(λ+x)) u_x(s)`. Since `1 − λ/(λ+x) = x/(λ+x)`, the second statement follows.
(`T_λ` is well defined and bounded on `𝓗`: by Minkowski's integral inequality
`‖T_λ g‖ ≤ λ∫_0^∞ e^{-λτ}‖g(·+τ)‖ dτ ≤ ‖g‖`, since translation `g ↦ g(·+τ)` restricted to
`(0,∞)` is a contraction.)

*(3)* Let `g ∈ 𝓗` and let `g̃ ∈ L²(ℝ)` be its extension by `0` to `(-∞,0]`; then
`‖g̃‖_{L²(ℝ)} = ‖g‖_𝓗`. Put
```
h(τ) := λ e^{λτ} 1_{τ<0} ∈ L¹(ℝ),      ‖h‖_{L¹} = 1 .
```
For `s > 0`,
```
(h * g̃)(s) = ∫_ℝ h(τ) g̃(s−τ) dτ = ∫_{-∞}^0 λ e^{λτ} g̃(s−τ) dτ
           = ∫_0^∞ λ e^{-λτ'} g̃(s+τ') dτ'   (τ = −τ')
           = (T_λ g)(s) ,
```
using `g̃ = g` on `(0,∞)`. Hence `((I − T_λ)g)(s) = (g̃ − h*g̃)(s)` for all `s > 0`, and therefore
```
‖(I − T_λ) g‖_𝓗 ≤ ‖g̃ − h*g̃‖_{L²(ℝ)} ,
```
because restricting an `L²(ℝ)` function to `(0,∞)` does not increase its norm.
With the convention `F̂(ξ) = ∫_ℝ F(τ) e^{-iξτ} dτ` (so that Plancherel reads
`‖F‖²_{L²} = (2π)^{-1}‖F̂‖²_{L²}` and `(h*g̃)^ = ĥ ĝ̃`),
```
ĥ(ξ) = ∫_{-∞}^0 λ e^{(λ−iξ)τ} dτ = λ/(λ − iξ) ,      1 − ĥ(ξ) = −iξ/(λ − iξ) ,
```
so
```
|1 − ĥ(ξ)| = |ξ| / √(λ² + ξ²)  ≤ 1     for all ξ ∈ ℝ,  with strict inequality for every finite ξ.
```
Consequently
```
‖g̃ − h*g̃‖²_{L²(ℝ)} = (2π)^{-1} ∫_ℝ (ξ²/(λ²+ξ²)) |ĝ̃(ξ)|² dξ ≤ (2π)^{-1}∫_ℝ |ĝ̃(ξ)|² dξ = ‖g‖²_𝓗 ,
```
which is (3); and the inequality is strict unless `ĝ̃ = 0` a.e., i.e. unless `g = 0`, because
`ξ²/(λ²+ξ²) < 1` pointwise on `ℝ`. ∎

*Remark.* `T_λ = λ(λ − d/ds)^{-1}` is the resolvent of the generator of the left-translation
semigroup on `L²(0,∞)`; `I − T_λ = ½(I + V)` where `V` is the Sz.-Nagy–Foias cogenerator, a
contraction. The Fourier computation above is an elementary substitute for that machinery.

---

### Claim 2 (THEOREM) — the conjecture of Gilyén–Chen–Doriguello–Kastoryano

*For every Hermitian `H ∈ ℂ^{d×d}` and every `A ∈ ℂ^{d×d}`,*
```
‖ S_c[ (S⁻[A])† S⁻[A] ] ‖  ≤  ½ ‖A†A‖ ,
```
*with strict inequality whenever `A ≠ 0`.*

**Proof.** Work in an eigenbasis of `H`, with `x_i = e^{E_i/2}` and the entrywise formulas of §2:
```
B := S⁻[A],   B_{ki} = x_i/(x_k + x_i) · a_{ki} ;        D := B†B ;        G := S_c[D] .
```
`D` is Hermitian, and the multiplier `√(x_ix_j)/(x_i+x_j)` is real and symmetric in `(i,j)`, so
`G` is Hermitian.

Fix `v ∈ ℂ^d` with `‖v‖ = 1`. Using `⟨v,Gv⟩ = Σ_{i,j} \bar v_i G_{ij} v_j`,
`G_{ij} = (√(x_ix_j)/(x_i+x_j)) Σ_k \overline{B_{ki}} B_{kj}` and, by Claim 1(1),
`√(x_ix_j)/(x_i+x_j) = ½ ⟨u_{x_i}, u_{x_j}⟩`, we get
```
⟨v, G v⟩ = ½ Σ_k Σ_{i,j} \overline{c^{(k)}_i} c^{(k)}_j ⟨u_{x_i}, u_{x_j}⟩ = ½ Σ_k ‖Ψ_k‖²_𝓗 ,   (★)
```
where
```
c^{(k)}_i := (x_i/(x_k+x_i)) a_{ki} v_i ,      Ψ_k := Σ_i c^{(k)}_i u_{x_i} ∈ 𝓗 .
```
(The step is purely bookkeeping: `\overline{c^{(k)}_i} c^{(k)}_j
= \bar v_i v_j \overline{a_{ki}} a_{kj} x_i x_j /((x_k+x_i)(x_k+x_j))
= \bar v_i v_j \overline{B_{ki}} B_{kj}`.)

In particular `⟨v,Gv⟩ ≥ 0` for all `v`, i.e. `G ⪰ 0`, so `‖G‖ = max_{‖v‖=1} ⟨v,Gv⟩`.

Now set
```
η_k := Σ_i a_{ki} v_i u_{x_i} ∈ 𝓗 .
```
By Claim 1(2) applied with `λ = x_k`, `(I − T_{x_k}) u_{x_i} = (x_i/(x_k+x_i)) u_{x_i}`, and by
linearity
```
Ψ_k = (I − T_{x_k}) η_k .
```
Claim 1(3) therefore gives `‖Ψ_k‖ ≤ ‖η_k‖` for every `k`, with strict inequality when `η_k ≠ 0`.

Finally we bound `Σ_k ‖η_k‖²`. Define `ω : (0,∞) → ℂ^d` by `ω(s)_i := v_i u_{x_i}(s)`. Then
```
Σ_k ‖η_k‖²_𝓗 = ∫_0^∞ Σ_k |Σ_i a_{ki} v_i u_{x_i}(s)|² ds = ∫_0^∞ ‖A ω(s)‖²_{ℂ^d} ds
             ≤ ‖A‖² ∫_0^∞ ‖ω(s)‖²_{ℂ^d} ds
             = ‖A‖² Σ_i |v_i|² ‖u_{x_i}‖²_𝓗 = ‖A‖² ‖v‖² = ‖A‖² ,
```
using `‖u_x‖ = 1` (Claim 1(1)). Combining with (★),
```
⟨v, G v⟩ = ½ Σ_k ‖Ψ_k‖² ≤ ½ Σ_k ‖η_k‖² ≤ ½ ‖A‖² = ½‖A†A‖ .
```
Taking the maximum over unit `v` gives `‖G‖ ≤ ½‖A†A‖`.

*Strictness.* Suppose `A ≠ 0` and let `v` be a maximiser, `⟨v,Gv⟩ = ‖G‖`. If `η_k = 0` for all
`k` then `Ψ_k = 0` for all `k` and `‖G‖ = 0 < ½‖A†A‖`. Otherwise some `η_k ≠ 0`, and then
`‖Ψ_k‖ < ‖η_k‖` strictly by Claim 1(3), whence
`‖G‖ = ½Σ_k‖Ψ_k‖² < ½Σ_k‖η_k‖² ≤ ½‖A‖²`. ∎

---

### Claim 1′ (THEOREM) — independent algebraic proof of the step `‖Ψ_k‖ ≤ ‖η_k‖`

*The only place Claim 2 uses functional analysis is `‖I − T_λ‖ ≤ 1`. That step is equivalent to
the following finite-dimensional PSD statement, which has a two-line proof.*

*For every `λ > 0`, every `d ≥ 1` and all `x_1,…,x_d > 0`, the matrix*
```
P_{ij} := (1 − m_i m_j) Γ_{ij} ,    m_i := x_i/(x_i+λ) ,   Γ_{ij} := 2√(x_i x_j)/(x_i+x_j) ,
```
*is positive semidefinite.*

**Proof.** Compute
```
1 − m_i m_j = 1 − x_i x_j /((x_i+λ)(x_j+λ)) = λ (x_i + x_j + λ) / ((x_i+λ)(x_j+λ)) ,
```
hence, with `d_i := √(2λ x_i)/(x_i+λ) > 0`,
```
P_{ij} = (2√(x_i x_j)/(x_i+x_j)) · λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))
       = d_i d_j · (x_i + x_j + λ)/(x_i + x_j)
       = d_i d_j · ( 1 + λ/(x_i+x_j) ) .
```
Thus `P = Δ (J + λ C) Δ` where `Δ = diag(d_1,…,d_d)`, `J` is the all-ones matrix (PSD, rank 1)
and `C_{ij} = 1/(x_i+x_j) = ∫_0^∞ e^{-x_i s} e^{-x_j s} ds` is a Cauchy matrix, PSD as a Gram
matrix. A sum of PSD matrices is PSD, and a congruence `Δ(·)Δ` preserves PSD. ∎

*(Why this is equivalent.* `‖Σ_i c_i m_i u_{x_i}‖² ≤ ‖Σ_i c_i u_{x_i}‖²` for all `c ∈ ℂ^d` reads
`Σ_{ij} \bar c_i c_j (1 − m_i m_j) Γ_{ij} ≥ 0`, i.e. `P ⪰ 0`. This is exactly the Pick-matrix
condition for the existence of a contraction with prescribed eigenvalues `m_i` on the vectors
`u_{x_i}`. Using it, Claim 2 can be proved with no reference to `L²(0,∞)` operators at all —
only the Gram identity `Γ_{ij} = 2√(x_ix_j)/(x_i+x_j)` is needed.)*

*Strictness via this route as well:* if the `x_i` are pairwise distinct then the Cauchy matrix
`C` is positive **definite** (standard), so `P = Δ(J + λC)Δ ≻ 0` and the inequality
`‖Ψ_k‖ ≤ ‖η_k‖` is strict whenever `η_k ≠ 0`. If some `x_i` coincide, merge the corresponding
coordinates first (the vectors `u_{x_i}` are then literally equal), which reduces to the
distinct case. So the strictness in Claim 2 also follows from Claim 1′ alone.

The identity `(1 − m_i m_j)Γ_{ij} = d_i d_j (1 + λ/(x_i+x_j))` was also verified
**symbolically** with sympy (`symbolic_check.py`, output: `simplify(lhs − rhs) = 0`) and
numerically on 2000 random `(x, λ)` samples (`verify_proof.py`, §S3′).

---

### Claim 3 (THEOREM) — `1/2` is the optimal constant, and is not attained

*Define `κ(d) := sup { ‖S_c[(S⁻[A])†S⁻[A]]‖ / ‖A†A‖ : H = H† ∈ ℂ^{d×d}, 0 ≠ A ∈ ℂ^{d×d} }`.
Then `κ(d) = 1/2` for every `d ≥ 2` and the supremum is not attained. (`κ(1) = 1/8`.)*

**Proof.** `κ(d) ≤ 1/2` and non-attainment are Claim 2. For the lower bound take `d = 2`
(embed in larger `d` by padding with zeros and arbitrary extra energies — padding `A` by zeros
changes neither side), `H = diag(0, T)` with `T > 0`, and `A = |1⟩⟨2|`, i.e. `a_{12} = 1` and all
other entries `0`; then `‖A‖ = 1`. With `x_1 = 1`, `x_2 = X := e^{T/2}`:
```
B = S⁻[A] :  B_{12} = x_2/(x_1+x_2) = X/(1+X),   all other entries 0 ;
D = B†B   :  D_{22} = X²/(1+X)²,                  all other entries 0 ;
G = S_c[D]:  G_{22} = (√(x_2x_2)/(x_2+x_2)) D_{22} = ½ · X²/(1+X)² .
```
So the ratio equals `½ X²/(1+X)² → ½` as `T → ∞`. Hence `κ(d) ≥ 1/2`.

For `d = 1` every matrix is `1×1`, `S⁻` multiplies by `1/2` and `S_c` by `1/2`, giving the ratio
`(1/2)·(1/2)² = 1/8`. ∎

*(Numerical confirmation: `kill_test.py` §0c gives `0.493329546202` at `T=10` versus the closed
form `½(e⁵/(1+e⁵))² = 0.4933295462…`.)*

---

### Claim 4 (THEOREM) — rectangular / two-Hamiltonian version

*Let `λ_1,…,λ_m > 0` and `x_1,…,x_n > 0`, let `A ∈ ℂ^{m×n}`, and define*
```
B_{ki} := (x_i/(λ_k + x_i)) a_{ki} ,     D := B†B ∈ ℂ^{n×n} ,
G_{ij} := (√(x_i x_j)/(x_i + x_j)) D_{ij} .
```
*Then `0 ⪯ G` and `‖G‖ ≤ ½‖A‖²`.*

**Proof.** Identical to the proof of Claim 2, verbatim: the index `k` enters only through
`λ_k` (playing the role of `x_k`) in Claim 1(2), and the indices `i,j` only through `x_i, x_j`.
Nothing in (★), in the application of Claim 1, or in the final bound
`Σ_k‖η_k‖² = ∫_0^∞ ‖Aω(s)‖² ds ≤ ‖A‖²` used `m = n` or `λ = x`. ∎

*(This is the statement obtained from Claim 2 by taking `H` block-diagonal on
`ℂ^m ⊕ ℂ^n` and `A` supported on the off-diagonal block; it is the form needed for
non-square dilations.)*

---

### Claim 5 (THEOREM) — explicit constant in the GCDK discriminant corollary

*Let `𝒯[·] = Σ_{a∈𝒜} A^a [·] (A^a)†` be a completely positive map, and let*
```
𝗗 = Σ_a S_c[A^a] ⊗ conj(S_c[A^a]) − S_c[D] ⊗ I − I ⊗ conj(S_c[D]) ,   D = Σ_a (S⁻[A^a])† S⁻[A^a]
```
*be the continuous-time discriminant matrix of `2405.20322` §`sec:coherentDynDisc`. Then*
```
‖𝗗‖  ≤  ¼ ‖𝗧‖ + ‖𝒯†[I]‖ ,
```
*where `𝗧 = Σ_a A^a ⊗ conj(A^a)` is the matrix representation ("vectorisation") of `𝒯`.*

**Proof.** *First term.* Write `U_t := e^{iHt}` and `S_c[M] = ∫_ℝ p(t) U_t M U_t^† dt` with
`p(t) = 1/cosh(2πt) ≥ 0`, `∫p = 1/2`. For any `t, t' ∈ ℝ`,
```
Σ_a U_t A^a U_t^† ⊗ conj(U_{t'} A^a U_{t'}^†) = (U_t ⊗ conj(U_{t'})) 𝗧 (U_t ⊗ conj(U_{t'}))^† ,
```
because the conjugating unitaries factor out of the sum; hence this has norm exactly `‖𝗧‖`.
Therefore
```
‖Σ_a S_c[A^a] ⊗ conj(S_c[A^a])‖ = ‖∫∫ p(t)p(t') (…) dt dt'‖ ≤ (∫p)² ‖𝗧‖ = ¼‖𝗧‖ .
```

*Second term.* Follow the paper's dilation: fix `a_0 ∈ 𝒜` and put
`G := Σ_a |a⟩⟨a_0| ⊗ A^a` on `ℂ^{|𝒜|} ⊗ ℂ^d`, with Hamiltonian `Ĥ := I_𝒜 ⊗ H`. In the
eigenbasis `{|a⟩⊗|ψ_i⟩}` of `Ĥ` the Bohr multipliers of `Ĥ` depend on the index pair only
through `(E_i, E_j)`, so `S⁻_{Ĥ} = I_𝒜 ⊗ S⁻_H` and `S_{c,Ĥ} = I_𝒜 ⊗ S_{c,H}` in the obvious
sense. Consequently
```
G†G = |a_0⟩⟨a_0| ⊗ Σ_a (A^a)†A^a = |a_0⟩⟨a_0| ⊗ 𝒯†[I]  ⟹  ‖G†G‖ = ‖𝒯†[I]‖ ,
(S⁻_{Ĥ}[G])† S⁻_{Ĥ}[G] = |a_0⟩⟨a_0| ⊗ D ,        S_{c,Ĥ}[ … ] = |a_0⟩⟨a_0| ⊗ S_c[D] .
```
Applying Claim 2 on `ℂ^{|𝒜|}⊗ℂ^d` with the Hamiltonian `Ĥ` and the matrix `G`,
```
‖S_c[D]‖ = ‖ |a_0⟩⟨a_0| ⊗ S_c[D] ‖ = ‖ S_{c,Ĥ}[(S⁻_{Ĥ}[G])† S⁻_{Ĥ}[G]] ‖ ≤ ½‖G†G‖ = ½‖𝒯†[I]‖ .
```
Finally `‖S_c[D]⊗I + I⊗conj(S_c[D])‖ ≤ 2‖S_c[D]‖ ≤ ‖𝒯†[I]‖`, and the triangle inequality
applied to the three terms of `𝗗` finishes the proof. ∎

*Comparison.* The published version of this corollary is `‖𝗗‖ = O(‖𝗧‖ + ‖𝒯†[I]‖)` with an
implied constant `≈ 722` on the second term (§2 above). Claim 5 replaces it by `1`, and the
first coefficient `¼` was already optimal in the paper.

---

### Claim 6 (COUNTEREXAMPLE + NUMERICS) — the constant `1/2` is Glauber-specific

GCDK remark (`main.tex` line 2168): "*a similar argument shows the same result for the
Metropolis variant, i.e., when we replace `S⁻` in the above lemma by `S^{[√γ_M]}`*", where
`γ_M(ν) = min(1, e^{-ν})`, so `√γ_M(ν) = min(1, e^{-ν/2})`, i.e. the multiplier
`m^M_{ki} = min(1, x_i/x_k)`.

**(a) The proof of Claim 2 provably does not transfer.** Its Pick criterion (Claim 1′) fails:
for `x = (2, 1/2)` and `λ = 1` one has `m = (1, 1/2)` and
```
P = [(1 − m_i m_j) Γ_{ij}] = [[0, 0.4],[0.4, 0.75]] ,   eigenvalues (−0.17329, 0.92329) .
```
(A PSD matrix with a zero diagonal entry must have that whole row zero; here it does not.)
This is a genuine **COUNTEREXAMPLE** to the transferability, verified exactly:
`Γ_{12} = 2√1/(2.5) = 0.8`, `1 − m_1m_2 = 1/2`, so `P_{12} = 0.4`; `P_{11} = (1−1)·1 = 0`.
More broadly `metropolis.py` finds `P` not PSD in `1207/2000` random samples.

**(b) The constant `1/2` is FALSE for Metropolis weights — exact counterexample.**

> **COUNTEREXAMPLE.** Take `d = 2`, `H = diag(0, ln 16)` (so `x = (1,4)`) and the *unitary*
> ```
> A = (1/√2) [[1, −1], [1, 1]] ,        ‖A†A‖ = ‖I‖ = 1 .
> ```
> With `S^M := S^{[√γ_M]}`, `(S^M[A])_{ki} = min(1, x_i/x_k) a_{ki}`, one computes **exactly**
> ```
> S^M[A] = (√2/2)[[1, −1],[1/4, 1]] ,    D := (S^M[A])† S^M[A] = [[17/32, −3/8], [−3/8, 1]] ,
> S_c[D] = [[17/64, −3/20], [−3/20, 1/2]] ,
> ‖S_c[D]‖ = 49/128 + 3√1649/640 = 0.57316194222731518… > 1/2 .
> ```

The computation is elementary and was verified three independent ways
(`metropolis_witness.py`): exact symbolic arithmetic in sympy (eigenvalues
`49/128 ∓ 3√1649/640`, difference from the closed form exactly `0`), floating-point
multipliers, and quadrature of `S_c[Y] = ∫ Y(t)/cosh(2πt)dt` — all agreeing to `10⁻¹⁶`.

By exhaustive search over `2×2` (grid over `X` and the SVD angles, then Nelder–Mead refinement,
`metropolis_d2.py`), the `d = 2` Metropolis supremum is **`0.5842167…`**, attained at
`X = 3.94451…` (`T = 2.74465…`) with `A` a rotation by `θ = 0.55811…`; an independent
L-BFGS-B run over unconstrained complex `A` (`metropolis2.py`) reproduces `0.58421671…`.
Whether the supremum over all `d` stays bounded is open (see §6).

This **does not** contradict Claim 2 (which is about `S⁻`, i.e. Glauber weights) and it
**does not** contradict GCDK's Lemma (which claims only `O(·)` for the Metropolis variant);
it shows that their conjectured constant `1/2` cannot be extended verbatim to Metropolis
weights, i.e. that `1/2` is a genuinely Glauber-specific number.

**Caveat / open normalisation question.** There are two readings of the Metropolis remark.
The *literal* one keeps `S_c` (kernel `1/(2cosh(ν/4))`); the *self-consistent* one replaces it
by `S_c^{[γ]} := ρ^{-1/4} S^{[√γ]} ρ^{1/4}`, whose multiplier is `e^{ν/4}√γ(ν)`, i.e.
`e^{-|ν|/4}` for Metropolis instead of `1/(2cosh(ν/4))` for Glauber. Since
`√γ_M(0) = 1` while `√γ_G(0) = 1/2`, the Metropolis jump is twice as strong at zero frequency
and the natural comparison constant is `4 × ½ = 2`, not `1/2`. Both variants are reported
numerically. **Only the Glauber statement (Claim 2) is claimed as a theorem.**

---

## 5. Numerics: what the scripts do and do not establish

All scripts live in this directory, use `numpy.random.default_rng` with fixed seeds, and
write their stdout to the matching `.out` file.

| script | what it does | what it establishes |
|---|---|---|
| `core.py` | two independent implementations of the ratio (entrywise Bohr multipliers; quadrature of the `1/cosh(2πt)` integral composed with `S⁻ = e^{-H/4}S_c e^{H/4}`) | agreement to `2·10⁻¹²`; guards against a mis-derived multiplier |
| `kill_test.py` | analytic sanity cases + Nelder–Mead/Powell maximisation, `d ≤ 8` | `H=0 → 1/8`; two-level family `→ 1/2`; sup `= 0.5` |
| `kill_test2.py` | L-BFGS-B maximisation with ordered positive energy gaps, `d = 2…10`, many restarts | no instance with ratio `> 1/2` (completed through `d = 6` at time of writing; see `kill_test2.out`) |
| `phi_lemma.py` | tests the crude bound of work-log step 6 | **refutes** it (`Φ` up to `0.79`); documents the dead end |
| `verify_proof.py` | checks each individual step of the proof of Claim 2 | identity (★) to `9·10⁻¹⁶`; `Ψ_k = (I−T_{x_k})η_k` to `2·10⁻¹⁶`; `‖I−T_λ‖ ≤ 1` on a discretised `L²`; Pick matrix PSD on 2000 samples; `Σ_k‖η_k‖² ≤ ‖A‖²`; `10⁵` random end-to-end instances, max ratio `0.4939` |
| `symbolic_check.py` | sympy: the Pick identity, the eigen-relation `T_λ u_x = λ/(λ+x)u_x`, the Fourier symbol `1−ĥ = −iξ/(λ−iξ)`, `∫dt/cosh(2πt)=1/2`, `∫e^{iνt}/cosh(2πt)dt = ½sech(ν/4)` | exact symbolic verification of every algebraic identity in Claims 1, 1′ |
| `metropolis.py`, `metropolis2.py` | Metropolis variant: Pick criterion + numerical sup, two implementations | Claim 6(a), and the numerical value of the `d=2` sup |
| `metropolis_d2.py` | exhaustive `2×2` grid + refinement for the Metropolis sup | `d=2` sup `= 0.5842167349` |
| `metropolis_witness.py` | exact (sympy) + float + quadrature verification of the counterexample | Claim 6(b): `‖S_c[D]‖ = 49/128 + 3√1649/640 > 1/2` |
| `published_constant.py` | makes the constant of the published proof explicit | `≈ 722` |

**What the numerics do NOT establish.** Nothing in Claims 1–5 depends on them: those are
theorems with complete proofs. Claim 6 likewise does not: the counterexample is an explicit
`2×2` matrix pair whose value is an exact algebraic number. The numerics are (i) a
pre-registered kill test, (ii) an independent check of every algebraic step, and (iii) the
*only* evidence for the two auxiliary numerical statements, which are labelled as such:
the value `0.5842167…` of the `d=2` Metropolis supremum, and the claim that no instance with
ratio `> 1/2` exists for `S⁻` (the latter is anyway superseded by Claim 2).

---

## 6. Obstructions

None remain for the headline result. Two genuinely open sub-questions, both good paper
material rather than blockers:

1. **The sharp Metropolis constant.** Claim 6 shows it exceeds `1/2`; its exact value is
   unknown. Our framework reduces it to a clean extremal problem: the best constant is
   `½ c²` where
   `c² = sup_{λ>0, x∈(0,∞)^n} ‖ Γ^{-1/2} diag(m) Γ diag(m) Γ^{-1/2} ‖`, `Γ_{ij} = 2√(x_ix_j)/(x_i+x_j)`,
   `m_i = min(1, x_i/λ)`. Whether `c` is even finite (uniformly in `n`) is the Metropolis
   analogue of the whole problem, and is *not* settled by GCDK's `O(·)` lemma being true.
2. **Characterisation of the admissible weight functions.** Claim 1′ generalises: for a
   detailed-balance weight `γ` with `√γ(ν) = f̃(e^{ν/2})`, the constant `1/2` holds by our
   argument iff `[(1 − f̃(λ/x_i) f̃(λ/x_j)) · 2√(x_ix_j)/(x_i+x_j)] ⪰ 0` for all `λ`, `x`.
   Determining exactly which `γ` satisfy this (Glauber does, Metropolis does not) is a
   self-contained and rather pretty Nevanlinna–Pick-flavoured question.

---

## 7. Verdict

**STRONG.** The conjecture is proved with the optimal constant, plus strictness, plus
sharpness, plus a rectangular generalisation and the resulting explicit constant in the
discriminant corollary — and a separate, independently verified algebraic proof of the one
nontrivial step. The main risk is not correctness but **openness** (see §0: WebSearch was
unavailable this session).

## 8. Path to 10 pages

| item | status | remaining effort |
|---|---|---|
| §1 Introduction, context (Gibbs samplers, block-encoding subnormalisation, why the constant matters) | to write | 1 day, easy |
| §2 Setup + re-derivation of the multiplier form | done (§2 here) | 0.5 day, easy |
| §3 Main theorem (Claims 1, 2, 3) | **done, complete proofs** | 0.5 day of LaTeX |
| §4 Second proof via the Pick identity (Claim 1′) + the general `γ` criterion | done | 0.5 day |
| §5 Consequences: Claims 4, 5, restated gate-count/subnormalisation improvement for the coherent Gibbs sampler in `2405.20322` §`sec:spectral_gap`/§implementation | Claim 5 done; the downstream algorithmic bookkeeping (which of GCDK's complexity statements actually carry the `≈722`) needs a careful pass over their §5–6 | 1–2 days, moderate — this is the only real remaining work |
| §6 Metropolis: the exact counterexample + the extremal problem | **done** (exact `2×2` witness with value `49/128+3√1649/640`); optional extra: closed form for the exact `d=2` supremum `0.5842167…` (a one-variable calculus problem) and whether `sup_d` is finite | 0.5–1 day, easy–moderate |
| §7 Open problems (sharp Metropolis constant; the `γ`-characterisation) | outlined | 0.5 day |

Total: comfortably 10–12 pages, with roughly 4–5 days of work remaining, of which only the
downstream complexity bookkeeping (§5) and the closed-form Metropolis extremiser (§6) carry
any technical risk.
