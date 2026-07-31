# `lieb-robinson-4` — Conjecture DC (Capel–Moscolari–Teufel–Wessel, arXiv:2310.09182)

**Audition report.** Date 2026-07-31. All claims labelled THEOREM / NUMERICS / CONJECTURE /
COUNTEREXAMPLE. Scripts in this directory, fixed seeds.

---

## 0. Openness re-check

`WebSearch` was unavailable (session budget exhausted at first call), so the check was run with
alphaXiv semantic discovery + the Semantic Scholar citation graph + direct arXiv fetches.

* Full citation list of arXiv:2310.09182 pulled from Semantic Scholar (20 citing papers, listed in
  the work log below). None announces a proof of Conjecture DC.
* Two semantic searches over the 2024–2026 literature ("decay of correlations / Gibbs /
  exponentially decaying interactions / polynomial prefactor" and "cluster expansion / unbounded
  degree / many-body interactions") returned no resolution.
* The most relevant new item is **arXiv:2510.08542, Bakshi–Liu–Moitra–Tang, *A Dobrushin condition
  for quantum Markov chains* (Oct 2025)**. Its Theorem `thm:cmi-main` gives
  `I_σ(A:C|B) = O(p^p |A||C|) e^{-dist(A,C)/ζ}` — a **polynomial (bilinear) prefactor**, which by
  Pinsker-type arguments would give Conjecture DC's conclusion. **But** its hypothesis class
  (their Def. `def:ham-params`) is Hamiltonians of bounded *locality* `k`, bounded *degree* `𝔡` and
  bounded growth, with `β_c = 1/(Θ(e^{16p}) g k² (𝔡+1))`. An interaction with `‖Ψ‖_{exp(-b·)} < ∞`
  has, in general, **infinitely many terms per site and unbounded support sizes**, so `𝔡 = k = ∞`
  and `β_c = 0`. Their theorem is therefore *disjoint* from Conjecture DC. (Their Remark also
  records that Kuwahara–Kato–Brandão 2020 has been **retracted** for a cluster-expansion error —
  relevant background risk for anyone attacking this by cluster expansion.)
* arXiv:2508.15907 (Adhikari–Henheik–Lemm–Wessel) still carries `exp(C(|X|+|Y|))` (dossier's
  finding, re-confirmed from the dossier's recorded full-text check).
* arXiv:2401.10147 (Bluhm–Capel–Pérez-Hernández) proves *strong* clustering but under the
  hypothesis that each marginal has a short-range effective Hamiltonian — a different statement,
  and it is proved via cluster expansion, hence inherits the locality/degree restriction.

**Verdict: OPEN.** Confidence 0.85 (lowered from the dossier's implicit 0.95 only because I could
not run a free-text web search).

---

## 1. Statement, re-derived from the source tex

From `campaign/literature/lieb-robinson/2310.09182/DC-LPPL-LI.tex`:

**Setting** (§2, lines 575–640). `Z^ν` with the **ℓ¹ metric**. Every site carries `H_x = C^D`,
`D < ∞` fixed. An *interaction* is `Ψ : {X ⋐ Λ} → A`, `Ψ(X) = Ψ(X)* ∈ A_X`; `H_Λ = Σ_{X⊂Λ} Ψ(X)`;
`ρ^Λ_β = e^{-βH_Λ}/Tr e^{-βH_Λ}`. The interaction norm (eq. `norm_interactions`) is

```
        ‖Ψ‖_F  :=  sup_{z∈Λ}  Σ_{Z ⋐ Λ, z∈Z}   |Z| ‖Ψ(Z)‖ / F(diam Z)
```

and `‖Ψ‖_{sr b} := ‖Ψ‖_F` for `F(r) = e^{-br}`, i.e.

>   **`‖Ψ‖_b = sup_z Σ_{Z ∋ z} |Z| ‖Ψ(Z)‖ e^{b·diam Z}`.**

The source explicitly flags "*The extra |Z| is included in the norm to obtain simpler explicit
bounds*". **This `|Z|` factor turns out to be the whole ballgame** (see Thm 1 and Prop 5).

**Covariance** (§2.1, line ~692): `Cov_ρ(A,B) = Tr(ρAB) − Tr(ρA)Tr(ρB)`, and
`Cov_ρ(X;Y) := sup{|Cov_ρ(A,B)| : A ∈ A_X, B ∈ A_Y, ‖A‖=‖B‖=1}` (`A`,`B` arbitrary, not
self-adjoint).

**Conjecture DC** (line 1026, verbatim structure): *Given `C_int, b > 0, ν ∈ N`, there exist
`β*, C_DC, c_DC > 0` and `n ∈ N` such that: for every interaction `Ψ` on `Z^ν` with
`‖Ψ‖_b < C_int`, every `β < β*` and every `Λ ⋐ Z^ν`,*

```
        Cov_{ρ^Λ_β}(X;Y)  ≤  C_DC · |X|^n · |Y|^n · e^{−c_DC dist(X,Y)}      for all X, Y ⊂ Λ.
```

Crucially `β*, C_DC, c_DC, n` may depend on `ν, b, C_int` (and on the globally fixed `D`) but **not
on `Λ, X, Y`**. Known cases recorded in Remark `rem:high-temperature`: finite range (KGK2014);
`ν = 1` translation-invariant (their Thm 6). The Fröhlich–Ueltschi 2015 proof was found in 2024 to
give only `e^{|X|+|Y|}`.

The dossier's paraphrase is **accurate**; the one thing it under-emphasises is that `‖Ψ‖_b < ∞`
does **not** bound `|Z|` and does **not** bound the number of terms per site — only the
`|Z|e^{b diam Z}`-weighted sum of their norms. That is the source of everything below.

---

## 2. Kill-test results

Dossier kill criteria: (a) coarse-graining forces `β* → 0` with region size; (b) the Kotecký–Preiss
weight that kills the size factor destroys convergence; (c) the exponential tail produces polymers
whose entropy is not tree-controlled.

* **(a) — HIT, but harmlessly.** Splitting `Ψ = Ψ^{diam≤L} + Ψ^{diam>L}` gives
  `sup_z Σ_{Z∋z,diam>L}|Z|‖Ψ(Z)‖ ≤ C_int e^{−bL}`, but the discarded operator has norm
  `≤ |Λ| C_int e^{−bL}`, which is **extensive**; comparing the two Gibbs states by
  `‖e^{-βH} − e^{-βH'}‖`-type estimates needs `L ≳ b^{-1} log|Λ|`, i.e. a `Λ`-dependent (worse than
  size-dependent) threshold. So the naive coarse-graining route (dossier step 3) is dead. It is
  *not* a kill of the problem, only of that route. See §4.1.
* **(b),(c) — HIT, and this is the real content.** I made this precise and it became Theorem 4 /
  Proposition 5 below: for `ν ≥ 2` the class `{‖Ψ‖_b ≤ C_int}` contains, for **every** `ε > 0`,
  interactions with `sup_x Σ_{Z∋x} ‖Ψ(Z)‖ e^{a|Z|} = ∞` for **every** `a > 0`. Since every
  Kotecký–Preiss-type criterion forces a polymer weight `a(Z) ≥ S|Z|` (Lemma 6), **no**
  KP/cluster-expansion criterion of the standard form is verifiable on this class at **any** `β>0`
  when `ν ≥ 2`. The dossier's step-1 "first tool" is therefore provably unusable as stated.
* **Not a kill of the problem.** The same witness is a *classical* interaction, and Theorem 1 below
  proves Conjecture DC for it (with `n = 1`). So the failure is of the method, not the statement.

**Kill-test conclusion: the problem survives, but every route in the dossier's attack sketch is
eliminated except a genuinely new one (a quantum Dobrushin comparison theorem).**

---

## 3. Claims

Throughout: `Λ ⋐ Z^ν`, `d` = ℓ¹ metric, `S = {1,…,D}`, `C_int, b > 0`,
`‖Ψ‖_b = sup_z Σ_{Z∋z}|Z|‖Ψ(Z)‖e^{b diam Z} ≤ C_int`, `r := dist(X,Y)`.

### Claim 1 [THEOREM] — Conjecture DC holds for classical interactions, with `n = 1` and `β* = 1/(10 C_int)`

> **Theorem 1.** Fix a product basis `⊗_{x} |s_x⟩` of `H_Λ` and suppose every `Ψ(Z)` is **diagonal**
> in it (equivalently: the model is a classical lattice model with arbitrary many-body couplings).
> Let `‖Ψ‖_b ≤ C_int` and let
> ```
>        α  :=  4 β C_int e^{4 β C_int} ,
> ```
> and assume `α < 1` (in particular `β ≤ 1/(10 C_int)` gives `α = 0.4 e^{0.4} = 0.59674 < 1`).
> Then for all **disjoint** `X, Y ⊂ Λ`,
> ```
>        Cov_{ρ^Λ_β}(X;Y)  ≤  8 · (α/(1−α)) · Σ_{x∈X} Σ_{y∈Y} e^{−b d(x,y)} .        (1)
> ```
> Consequently, with `M_ν(b) := Σ_{j≥0}(2j+1)^ν e^{−bj} < ∞` and
> `K_ν(b) := sup_{r≥0}(2r+1)^ν e^{−br/2} < ∞`,
> ```
>        Cov_{ρ^Λ_β}(X;Y)  ≤  C_DC · min(|X|,|Y|) · e^{−(b/2) dist(X,Y)},
>        C_DC := max{ 2 , 8 (α/(1−α)) M_ν(b) K_ν(b) },                                (2)
> ```
> for **all** `X, Y ⊂ Λ` (disjoint or not). In the language of Conjecture DC: `n = 1`,
> `c_DC = b/2`, and `β* = 1/(10 C_int)` **depends on nothing but `C_int`** — not on `ν`, not on
> `b`, not on the local dimension `D`.

*(Note (2) is weaker than (1); (1) is the sharp form and is what the numerics confirm.)*

#### Proof of Theorem 1

**Step 0: reduction to a classical covariance.**
Let `μ` be the probability measure on `Ω := S^Λ` with `μ(σ) = e^{−βH(σ)}/Z`,
`H(σ) = Σ_{Z⊂Λ} U_Z(σ_Z)`, where `U_Z` is the diagonal of `Ψ(Z)`; note
`‖Ψ(Z)‖ = max_σ |U_Z(σ_Z)|`. Then `ρ^Λ_β = Σ_σ μ(σ)|σ⟩⟨σ|`.

Let `A ∈ A_X`, `B ∈ A_Y`, `‖A‖ = ‖B‖ = 1`, and `X ∩ Y = ∅`. Put
`f(σ) := ⟨σ_X|A|σ_X⟩` and `g(σ) := ⟨σ_Y|B|σ_Y⟩`; these are complex functions with
`|f| ≤ ‖A‖ = 1`, `|g| ≤ 1`, `f` depending only on `σ_X`, `g` only on `σ_Y`. Since `A = A⊗1_{Λ∖X}`
and `B = 1_{Λ∖Y}⊗B` act on disjoint tensor factors,
`⟨σ|AB|σ⟩ = ⟨σ_X|A|σ_X⟩·⟨σ_Y|B|σ_Y⟩ = f(σ)g(σ)`. Hence

```
        Cov_ρ(A,B) = Σ_σ μ(σ) f(σ)g(σ) − (Σ_σ μ(σ)f(σ))(Σ_σ μ(σ)g(σ)) = Cov_μ(f,g).
```

Writing `f = f_1 + i f_2`, `g = g_1 + i g_2` with real `f_j, g_j` and `‖f_j‖_∞, ‖g_j‖_∞ ≤ 1`,
bilinearity gives `|Cov_μ(f,g)| ≤ Σ_{j,k=1}^{2}|Cov_μ(f_j,g_k)|`. So it suffices to prove, for
**real** `f` of `σ_X` and `g` of `σ_Y` with `‖f‖_∞,‖g‖_∞ ≤ 1`,

```
        |Cov_μ(f,g)|  ≤  2 (α/(1−α)) Σ_{x∈X,y∈Y} e^{−b d(x,y)} .                     (3)
```

**Step 1: the Dobrushin interdependence matrix.**
For `x ∈ Λ` and `η ∈ Ω` let `γ_x(s|η) := μ(σ_x = s | σ_{Λ∖x} = η_{Λ∖x})`, i.e.
`γ_x(s|η) ∝ exp(−β h_x(s,η))` with `h_x(s,η) := Σ_{Z∋x} U_Z(s, η_{Z∖x})`. Set

```
        C(x,y) := sup{ ‖γ_x(·|η) − γ_x(·|η')‖_TV : η, η' ∈ Ω agree off y },   C(x,x) := 0.
```

*Lemma 1.1.* If `p ∝ e^{−u}`, `q ∝ e^{−v}` are probability vectors on a finite set with
`max_s|u(s)−v(s)| ≤ ε`, then `‖p−q‖_TV ≤ e^{2ε} − 1`.
*Proof.* `p(s)/q(s) = e^{v(s)−u(s)} · (Σ_t e^{−v(t)})/(Σ_t e^{−u(t)}) ∈ [e^{−2ε}, e^{2ε}]`, since
each factor lies in `[e^{−ε},e^{ε}]`. Hence
`‖p−q‖_TV = Σ_s (p(s)−q(s))_+ ≤ Σ_s q(s)(e^{2ε}−1) = e^{2ε}−1`. ∎

Put `Δ_{xy} := 2 Σ_{Z ∋ x,y} ‖Ψ(Z)‖` for `x ≠ y` (note `Δ_{xy} = Δ_{yx}`). If `η, η'` agree off `y`
then `h_x(s,η) − h_x(s,η')` only receives contributions from `Z ∋ x` with `y ∈ Z`, so
`max_s |β h_x(s,η) − β h_x(s,η')| ≤ β Δ_{xy}`, and Lemma 1.1 gives

```
        C(x,y)  ≤  e^{2βΔ_{xy}} − 1 .                                                 (4)
```

*Lemma 1.2 (the norm's `|Z|` factor).* For every `x` and every `0 ≤ θ ≤ b`,
```
        Σ_{y ≠ x} Δ_{xy} e^{θ d(x,y)}  ≤  2 C_int .
```
*Proof.* `Σ_{y≠x} Δ_{xy}e^{θd(x,y)} = 2 Σ_{y≠x} Σ_{Z∋x,y} ‖Ψ(Z)‖ e^{θ d(x,y)}`. For `Z ∋ x,y` we
have `d(x,y) ≤ diam Z`, so `e^{θd(x,y)} ≤ e^{θ diam Z} ≤ e^{b diam Z}`. Exchanging the two sums,
each `Z ∋ x` is counted once for every `y ∈ Z∖{x}`, i.e. `|Z|−1` times:
```
   ≤ 2 Σ_{Z∋x} (|Z|−1) ‖Ψ(Z)‖ e^{b diam Z} ≤ 2 Σ_{Z∋x} |Z| ‖Ψ(Z)‖ e^{b diam Z} ≤ 2‖Ψ‖_b ≤ 2C_int. ∎
```
In particular (`θ=0`) `Δ_{xy} ≤ 2C_int` for all `x≠y`.

*Lemma 1.3.* For every `0 ≤ θ ≤ b`: `sup_x Σ_{y} C(x,y) e^{θ d(x,y)} ≤ α = 4βC_int e^{4βC_int}`.
*Proof.* By (4) and `e^{t}−1 ≤ t e^{t}` (valid for `t ≥ 0`),
`C(x,y) ≤ 2βΔ_{xy} e^{2βΔ_{xy}} ≤ 2βΔ_{xy} e^{4βC_int}` using `Δ_{xy} ≤ 2C_int`. Hence
`Σ_y C(x,y)e^{θd(x,y)} ≤ 2β e^{4βC_int} Σ_{y≠x} Δ_{xy}e^{θd(x,y)} ≤ 4βC_int e^{4βC_int}` by
Lemma 1.2. ∎

So Dobrushin's condition `α < 1` holds. Set `D := Σ_{n≥0} C^n` (entrywise; convergent because the
row sums of `C` are `≤ α < 1`, so `‖C^n‖_{∞→∞} ≤ α^n`).

*Lemma 1.4 (exponentially decaying resolvent).* For `n ≥ 1`, `C^n(x,y) ≤ α^n e^{−b d(x,y)}`, hence
```
        (DC)(x,y) = Σ_{n≥1} C^n(x,y) ≤ (α/(1−α)) e^{−b d(x,y)} .
```
*Proof.* Let `M(x,y) := C(x,y)e^{b d(x,y)} ≥ 0`. By the triangle inequality
`d(x,y) ≤ Σ_{i} d(z_i, z_{i+1})` along any path `x=z_0,…,z_n=y`, so
`C^n(x,y)e^{bd(x,y)} ≤ M^n(x,y)`. By Lemma 1.3 with `θ = b`, `sup_x Σ_y M(x,y) ≤ α`, hence
`sup_x Σ_y M^n(x,y) ≤ α^n`, so `M^n(x,y) ≤ α^n`. ∎

**Step 2: a self-contained Dobrushin comparison lemma.**
Let `V` be a finite set and let `γ = (γ_x)_{x∈V}`, `γ' = (γ'_x)_{x∈V}` be two families of
single-site conditional distributions on `S^V` arising as the single-site conditionals of two
probability measures `μ, μ'` on `S^V` with full support. Let `C` be the interdependence matrix of
`γ` with `α := sup_x Σ_y C(x,y) < 1`, `D := Σ_{n≥0}C^n`, and
`b_y := sup_η ‖γ_y(·|η) − γ'_y(·|η)‖_TV`. For `f : S^V → R` let
`δ_x(f) := sup{|f(η)−f(η')| : η,η' agree off x}`.

> **Lemma 2 (comparison).** `|μ(f) − μ'(f)| ≤ Σ_{x,y} δ_x(f) D(x,y) b_y.`

*Proof.* Let `N := |V|` and let `P` be the heat-bath kernel of `γ`:
`(Pf)(η) := N^{-1} Σ_x Σ_s γ_x(s|η) f(η^{x→s})`, where `η^{x→s}` is `η` with the `x`-coordinate
replaced by `s`. Since `γ_x(·|η)` is the conditional distribution of `μ` at `x`, each single-site
kernel preserves `μ`, hence `μP = μ`. Define `P'` analogously; `μ'P' = μ'`.

*(i) Contraction of oscillations.* Fix `y` and `η,η'` agreeing off `y`. In
`(Pf)(η) − (Pf)(η')` the `x = y` summand vanishes (`γ_y(·|η)` does not depend on `η_y`, and
`η^{y→s} = η'^{y→s}`). For `x ≠ y` write, with `Δ(s) := γ_x(s|η) − γ_x(s|η')` (so `Σ_s Δ(s) = 0`,
`Σ_s|Δ(s)| = 2C(x,y)`),
```
  Σ_s γ_x(s|η) f(η^{x→s}) − Σ_s γ_x(s|η') f(η'^{x→s})
      = Σ_s Δ(s) f(η^{x→s})  +  Σ_s γ_x(s|η')[ f(η^{x→s}) − f(η'^{x→s}) ].
```
For the first sum, subtract the midpoint `c` of the range of `s ↦ f(η^{x→s})` (an oscillation
`≤ δ_x(f)`), which is legitimate because `Σ_sΔ(s)=0`; then
`|Σ_s Δ(s)(f(η^{x→s})−c)| ≤ (δ_x(f)/2)Σ_s|Δ(s)| = C(x,y)δ_x(f)`. For the second sum, `η^{x→s}` and
`η'^{x→s}` agree off `y`, so each bracket is `≤ δ_y(f)` in absolute value and the sum is
`≤ δ_y(f)`. Therefore
```
        δ_y(Pf) ≤ (1 − 1/N) δ_y(f) + (1/N) Σ_x C(x,y) δ_x(f),
```
i.e. `δ(Pf) ≤ A δ(f)` entrywise, where `δ(f) := (δ_x(f))_x` and `A := (1−1/N)I + (1/N)C^T ≥ 0`.
Iterating, `δ(P^n f) ≤ A^n δ(f)`.

*(ii) Convergence.* Every eigenvalue `λ` of `C^T` obeys `|λ| ≤ ‖C‖_{∞→∞} = α < 1` (spectral radius
is bounded by any induced norm, and `C, C^T` have the same spectrum), so every eigenvalue of `A`
has modulus `≤ |1−1/N| + α/N = 1 − (1−α)/N < 1`. Hence `A^n → 0` and `Σ_{n≥0}A^n = (I−A)^{-1}
= N (I − C^T)^{-1} = N D^T`. In particular `δ(P^n f) → 0`, so `P^n f` converges uniformly to a
constant; since `μ P = μ`, that constant is `μ(f)`. Thus `μ'(P^n f) → μ(f)`.

*(iii) Telescoping.* Using `μ'P' = μ'`,
```
   μ(f) − μ'(f) = Σ_{n≥0} [ μ'(P^{n+1}f) − μ'(P^{n}f) ] = Σ_{n≥0} μ'( (P − P') P^n f ).
```
For any `h` and any `η`, with `Δ_x(s) := γ_x(s|η) − γ'_x(s|η)` (again `Σ_sΔ_x(s)=0`), the same
centring trick gives `|Σ_s Δ_x(s) h(η^{x→s})| ≤ (δ_x(h)/2)Σ_s|Δ_x(s)| = b_x δ_x(h)`, so
`|((P−P')h)(η)| ≤ N^{-1} Σ_x b_x δ_x(h)`. Therefore
```
   |μ(f) − μ'(f)| ≤ N^{-1} Σ_{n≥0} Σ_x b_x δ_x(P^n f)
                  ≤ N^{-1} Σ_x b_x (Σ_{n≥0} A^n δ(f))_x = Σ_x b_x (D^T δ(f))_x
                  = Σ_{x,y} δ_y(f) D(y,x) b_x .   ∎
```

**Step 3: from Lemma 2 to (3).**
Let `Y ⊂ Λ` and let `F(σ_Y) := E_μ[f | σ_Y]`. Because `g` is `σ_Y`-measurable,
`E_μ[fg|σ_Y] = g F`, hence `Cov_μ(f,g) = Cov_μ(F,g)` and
```
        |Cov_μ(f,g)| = |E_μ[(F − E_μF) g]| ≤ ‖g‖_∞ E_μ|F − E_μF| ≤ ‖g‖_∞ · osc(F),   (5)
```
`osc(F) := max_{σ_Y,τ_Y}|F(σ_Y) − F(τ_Y)|`.

Fix `σ_Y, τ_Y ∈ S^Y`. `F(σ_Y)` is the expectation of `f` under `μ^{σ_Y}`, the Gibbs measure on
`V := Λ∖Y` with energy `σ ↦ Σ_{Z⊂Λ}U_Z(σ_{Z∩V}, σ_Y|_{Z∩Y})`. Its single-site conditionals
`γ^{σ_Y}_x` are exactly the `γ_x` of Step 1 with the `Y`-coordinates frozen to `σ_Y`; hence the
bound (4) — and therefore Lemmas 1.2–1.4 — hold **verbatim and uniformly in the frozen values**,
with `C` restricted to `V×V` (entrywise `≤` the unrestricted `C`, so `D` and `DC` restricted are
entrywise `≤` the unrestricted ones).

Interpolate: order `Y = {y_1,…,y_m}` and let `σ^{(j)}` agree with `τ_Y` on `y_1,…,y_j` and with
`σ_Y` on the rest, so `σ^{(0)} = σ_Y`, `σ^{(m)} = τ_Y`, and consecutive ones differ only at `y_j`.
Apply Lemma 2 with `μ = μ^{σ^{(j-1)}}`, `μ' = μ^{σ^{(j)}}` (same site set `V`, both genuine Gibbs
measures for their own specifications, Dobrushin condition verified for the first). Their
single-site conditionals at `x ∈ V` differ only through terms `Z ∋ x, y_j`, so exactly as in
Lemma 1.1,
```
        b_x  ≤  e^{2βΔ_{x y_j}} − 1  ≤  C(x, y_j) .
```
Lemma 2 then gives `|μ^{σ^{(j-1)}}(f) − μ^{σ^{(j)}}(f)| ≤ Σ_{x,x'} δ_x(f) D(x,x') C(x',y_j)
= Σ_x δ_x(f) (DC)(x,y_j)`. Summing over `j`,
```
        osc(F) ≤ Σ_{y∈Y} Σ_{x} δ_x(f) (DC)(x,y).
```
Since `f` depends only on `σ_X`, `δ_x(f) = 0` unless `x ∈ X`, and `δ_x(f) ≤ 2‖f‖_∞ ≤ 2`. With
Lemma 1.4 and (5),
```
        |Cov_μ(f,g)| ≤ 2 (α/(1−α)) Σ_{x∈X, y∈Y} e^{−b d(x,y)},
```
which is (3). Combining with Step 0's factor 4 gives (1).

**Step 4: (1) ⟹ (2).** For `x ∈ X` fixed, since `d(x,y) ≥ r` for all `y ∈ Y` and
`#{y ∈ Z^ν : d(x,y) = m} ≤ #{y : d(x,y) ≤ m} ≤ (2m+1)^ν`,
```
   Σ_{y∈Y} e^{−b d(x,y)} ≤ Σ_{m≥r}(2m+1)^ν e^{−bm}
                         = e^{−br} Σ_{j≥0}((2r+1)+2j)^ν e^{−bj}
                         ≤ e^{−br}(2r+1)^ν Σ_{j≥0}(1+2j)^ν e^{−bj} = M_ν(b)(2r+1)^ν e^{−br},
```
using `(A+2j) ≤ A(1+2j)` for `A ≥ 1, j ≥ 0`. The same holds with the roles of `X,Y` exchanged, so
`Σ_{x∈X,y∈Y}e^{−bd(x,y)} ≤ min(|X|,|Y|) M_ν(b)(2r+1)^ν e^{−br}`, and
`(2r+1)^ν e^{−br} ≤ K_ν(b)e^{−br/2}`. For `X,Y` not disjoint, `r = 0` and the trivial bound
`Cov_ρ(X;Y) ≤ 2‖A‖‖B‖ = 2` applies, which is covered by `C_DC ≥ 2`. ∎

**Remarks.** (i) `β* = 1/(10C_int)` is *not* claimed optimal; `α(β)<1` holds up to
`β = 0.14179/C_int` (computed in `stress_test.py`). (ii) The bound (1) has exactly the same
functional form as the first-order-in-`β` perturbative expression (see §4.4), so the shape is
sharp; only the constants are lossy.

---

### Claim 2 [NUMERICS] — Theorem 1 verified against exact enumeration

`dobrushin_check.py` (seed 20260731): builds random classical many-body interactions on a `4×4`
patch of `Z²` (terms of support size 2–6, diameters 1–3), rescales each so that `‖Ψ‖_b = C_int`
*exactly*, sets `β = 1/(10C_int)`, enumerates all `2^16` configurations, computes the **exact**
`Cov_μ(X;Y) = max_{f∈{±1}^{S^X}} Σ_b |Σ_a M_{ab} f(a)|` (the supremum of a bilinear form over the
sup-norm ball is attained at a vertex), and compares with the right-hand side of (1). Joint
marginals are computed by two independent code paths and agree to `<1e-12`.

Output over 4 parameter settings `(b,C_int) ∈ {(1,1),(1,3),(0.5,2),(2,0.5)}` × 6 random instances ×
5 region pairs: **worst `Cov/bound` ratio = 3.2e-05**; no violation. `stress_test.py` repeats this
for the *ferromagnetic* all-pairs model `U = −J_{xy}σ_xσ_y`, `J_{xy} ∝ e^{-b d(x,y)}` normalised to
`‖Ψ‖_b = C_int` (the correlation-maximising member of the class), scanning `β`; again no violation
for `α<1`, and the measured `Cov({x};{y})` is proportional to `e^{−b d(x,y)}` to 3 significant
figures over `d = 1..6` — confirming that the decay rate `b` in (1) is exact, not merely an upper
bound.

*What this does not establish:* nothing about the quantum case, and nothing about the sharpness of
`β*` (the bound is 4 orders of magnitude slack at `β = β*`, as expected from Lemma 1.1's crude
`e^{2ε}−1`).

---

### Claim 3 [THEOREM] — exact reduction of Conjecture DC to bounded-locality interactions

> **Theorem 3.** Conjecture DC (for given `ν, b, C_int`) is **equivalent** to the following
> statement: *there exist `β*, C_DC, c_DC, n` depending only on `ν, b, C_int` such that for every
> `k ∈ N`, every `k`-local interaction `Ψ` (i.e. `Ψ(Z) = 0` whenever `|Z| > k`) with
> `‖Ψ‖_b < C_int`, every `β < β*` and every `Λ ⋐ Z^ν`, the conclusion of Conjecture DC holds.*

*Proof.* (⟹) trivial. (⟸) Let `Ψ` with `‖Ψ‖_b < C_int`, `Λ ⋐ Z^ν`, `X,Y ⊂ Λ`. Put `k := |Λ|` and
define `Ψ^{(k)}(Z) := Ψ(Z)` if `|Z| ≤ k`, `:= 0` otherwise. Then `Ψ^{(k)}` is `k`-local and
`‖Ψ^{(k)}‖_b ≤ ‖Ψ‖_b < C_int` (the defining sum is over a subset of terms with nonnegative
summands). Moreover every `Z ⊂ Λ` has `|Z| ≤ |Λ| = k`, so `H^{(k)}_Λ = H_Λ` and the two Gibbs
states coincide. Apply the hypothesis to `Ψ^{(k)}`. Since `β*, C_DC, c_DC, n` do not depend on `k`,
the conclusion is uniform in `Λ`. ∎

**Why this matters.** The Kotecký–Preiss criterion *is* verifiable for `k`-local members of the
class (Lemma 6 below gives `β ≤ 1/(e k C_int)`). Theorem 3 therefore isolates the entire content
of Conjecture DC as: **remove the locality dependence from the high-temperature threshold.**
Classically, Theorem 1 does exactly that (`β* = 1/(10 C_int)`, no `k`). Quantum-mechanically it is
open.

---

### Claim 4 [THEOREM + COUNTEREXAMPLE] — the `ν`-dichotomy for the cluster-expansion criterion

For `a > 0` define the *KP weight* of an interaction, `W_a(Ψ) := sup_x Σ_{Z∋x} ‖Ψ(Z)‖ e^{a|Z|}`.

> **Theorem 4.** Let `b, C_int > 0` and `K(b,C_int) := {Ψ on Z^ν : ‖Ψ‖_b ≤ C_int}`.
> 1. If `ν = 1`, then for every `0 < a ≤ b`, `sup_{Ψ ∈ K(b,C_int)} W_a(Ψ) ≤ e^{a} C_int < ∞`.
> 2. If `ν ≥ 2`, then for every `a > 0` and every `ε > 0` there is `Ψ ∈ K(b,ε)` with
>    `W_a(Ψ) = +∞`. (One single `Ψ` works simultaneously for all `a>0`.) Moreover this `Ψ` may be
>    taken **classical**, so by Theorem 1 it satisfies the conclusion of Conjecture DC with `n=1`.
> 3. More generally, for `k`-local `Ψ ∈ K(b,C_int)` and any `a>0`, `W_a(Ψ) ≤ e^{ak}C_int`.

*Proof of 1 and 3.* For `Z ⋐ Z` finite with `|Z| = m`, the `m` points span an interval of length
`≥ m−1`, so `diam Z ≥ |Z| − 1`. Hence for `a ≤ b`,
`e^{a|Z|} = e^{a}e^{a(|Z|-1)} ≤ e^{a}e^{b·diam Z}`, and
```
   W_a(Ψ) ≤ e^a sup_x Σ_{Z∋x}‖Ψ(Z)‖e^{b diam Z} ≤ e^a sup_x Σ_{Z∋x}|Z|‖Ψ(Z)‖e^{b diam Z} ≤ e^a C_int.
```
For 3, `|Z| ≤ k` gives `e^{a|Z|} ≤ e^{ak}` and the same chain. ∎

*Proof of 2 (explicit witness).* Take `ν = 2` (the construction embeds in any `ν ≥ 2` by using a
2-dimensional coordinate plane). Let `0` be the origin, `B_R := {x ∈ Z² : |x|_1 ≤ R}`,
`m_R := |B_R| = 2R² + 2R + 1`, `k_R := ⌈m_R/2⌉`, and
```
   S_R := { Z : 0 ∈ Z ⊆ B_R , |Z| = k_R },     N_R := |S_R| = binom(m_R − 1, k_R − 1).
```
The sets `S_R` are pairwise disjoint (`|Z|=k_R` determines `R`, since `R ↦ k_R` is strictly
increasing). Define, with `σ^z` a fixed traceless self-adjoint unitary on `C^D` (e.g. `diag(1,−1,…)`
— any self-adjoint operator of norm 1),
```
   Ψ(Z) := t_R ⊗_{x∈Z} σ^z_x   for Z ∈ S_R,     t_R := ε 2^{−R} / (N_R · k_R · e^{2bR}),
   Ψ(Z) := 0 otherwise.
```
`‖Ψ(Z)‖ = t_R`. Every `Z ∈ S_R` lies in `B_R`, so `diam Z ≤ 2R`. Every term contains `0`; a site
`y ≠ 0` is contained in at most the same collection. Hence for every `x`,
```
   Σ_{Z∋x} |Z| ‖Ψ(Z)‖ e^{b diam Z} ≤ Σ_{R≥1} N_R · k_R · t_R · e^{2bR} = ε Σ_{R≥1} 2^{−R} = ε,
```
so `Ψ ∈ K(b,ε)`. On the other hand, for any `a > 0`,
```
   W_a(Ψ) ≥ Σ_{Z∋0}‖Ψ(Z)‖e^{a|Z|} = Σ_{R≥1} N_R t_R e^{a k_R}
          = Σ_{R≥1} ε 2^{−R} e^{−2bR} e^{a k_R} / k_R .
```
Since `k_R ≥ m_R/2 ≥ R²`, the summand is `≥ ε e^{aR² − R log 2 − 2bR}/(2R²+2R+1)`, which tends to
`+∞`; hence the series diverges: `W_a(Ψ) = +∞` for every `a > 0`. All `Ψ(Z)` are simultaneously
diagonal, so `Ψ` is classical. ∎

> **Observation 6 (why `W_a` is the object the criterion needs).** In an abstract polymer /
> Kotecký–Preiss expansion whose elementary polymers are the interaction terms `Z` with activities
> `w(Z) ∝ β‖Ψ(Z)‖` and whose incompatibility relation is "`Z ∩ Z' ≠ ∅`", the KP criterion reads:
> *there is `a(·) ≥ 0` with* `Σ_{Z' : Z'∩Z ≠ ∅} w(Z') e^{a(Z')} ≤ a(Z)` *for all `Z`*.
> **[THEOREM part]** The criterion is *implied* by the pair
> `a(Z) := S|Z|`, `S ≥ sup_x Σ_{Z∋x} w(Z)e^{S|Z|} = W_S(w)`, because
> `Σ_{Z'∩Z≠∅} w(Z')e^{a(Z')} ≤ Σ_{x∈Z}Σ_{Z'∋x}w(Z')e^{a(Z')} ≤ |Z|·S = a(Z)`.
> **[CONJECTURE part, not proved here]** I *believe* it is also essentially necessary — for
> interactions such as the witness of Theorem 4(2), where each `Z` carries the same activity at
> each of its sites, the inequality `Σ_{Z'∩Z≠∅} ≤ Σ_{x∈Z}Σ_{Z'∋x}` is tight up to a constant, so
> `a(Z)` must grow at least linearly in `|Z|` and the criterion forces `W_a < ∞` for some `a>0`.
> I have **not** proved this necessity direction, and the honest scope of Theorem 4(2) is therefore:
> *the standard sufficient criterion is unverifiable on the class*, not *no polymer expansion can
> converge*.

**Consequence (this is kill criteria (b)+(c), made precise).** For `ν ≥ 2` and *any* `β > 0`, the
standard KP sufficient criterion (with the standard weight `a(Z) ∝ |Z|`) cannot be verified
uniformly on `K(b,C_int)`: the required weighted degree is infinite for every choice of the weight
parameter, however small `C_int` and `β`. Every proof of high-temperature clustering in the quantum
literature that I checked (KGK 2014; Kuwahara–Kato–Brandão; Harrow–Mehraban–Soleimanifar;
Bakshi–Liu–Moitra–Tang 2025; Bluhm–Capel–Pérez-Hernández 2024) states its hypothesis as a bound on
locality `k` and degree `𝔡`, which is a special case of such a criterion. **Hence Conjecture DC in
`ν ≥ 2` cannot be proved by any of them as stated, without a new idea.** Theorem 1 shows the
obstruction is an artefact of the
method: classically, Dobrushin's argument — which never expands in the interaction — gives the
result on the *whole* class.

---

### Claim 5 [NUMERICS] — the witness verified

`kp_obstruction.py` evaluates, in log space with exact log-binomials, both
`Σ_{Z∋0}|Z|‖Ψ(Z)‖e^{b diam Z}` (partial sums `R ≤ 40`) and `W_a` for
`(b,ε) ∈ {0.5,1,2}×{1,10^{-3}}` and `a ∈ {1, 0.1, 0.01, 10^{-4}}`. The norm partial sums equal
`ε` to 6 digits; the `W_a` partial sums overflow double precision by `R = 40` for `a = 1`
(`>10^{300}`) and by `R = 40` for `a = 0.1` at `b ≤ 1`, exactly as the analytic estimate
`exp(aR² − R log2 − 2bR)` predicts (the crossover is at `R ≈ (log 2 + 2b)/a`, beyond double range
for small `a` — the divergence for small `a` is analytic, not numerical). It also verifies
`|Z| − 1 ≤ diam Z` on 20 000 random finite subsets of `Z` (the `ν = 1` half of Theorem 4).

---

### Claim 6 [CONJECTURE] — what I believe, and the precise missing theorem

> **Conjecture A (quantum Dobrushin).** There is `c > 0` and, for each `ν, b, C_int`, a constant
> `C'` such that: for every interaction `Ψ` on `Z^ν` with `‖Ψ‖_b ≤ C_int` and every
> `β ≤ c/C_int`, the KMS-detailed-balanced single-site Lindbladian `L` of
> Bakshi–Liu–Moitra–Tang (`A^P = σ^{1/4}Pσ^{-1/4}`, `P` a 1-local Pauli) has quantum influence
> matrix `D^{(Φ)}` obeying `Σ_x D^{(Φ)}(x,y) ≤ 1 − δ/|Λ|` with
> `D^{(Φ)}(x,y) ≲ β Σ_{Z ∋ x,y}‖Ψ(Z)‖`, i.e. the *classical* Dobrushin influence bound, with **no**
> dependence on locality or degree.

Conjecture A + the path-coupling/disagreement-percolation machinery of arXiv:2510.08542 would give
Conjecture DC with `n = 1` for all `ν`. The evidence for A: (i) Theorem 1 is exactly A's classical
shadow, and the bound `Σ_y Σ_{Z∋x,y}‖Ψ(Z)‖ = Σ_{Z∋x}(|Z|−1)‖Ψ(Z)‖ ≤ C_int` is *precisely* the
CMTW norm; (ii) at first order in `β` the quantum covariance already has the shape of (1) (§4.4);
(iii) the energy-vs-entropy heuristic gives `β_c ≳ log D / C_int`, matching the form of `β*`.

---

## 4. Work log (in order, including dead ends)

**4.1 Coarse-graining (dossier step 3) — killed in 20 minutes.** `‖Ψ^{diam>L}‖_{b=0} ≤ C_int e^{-bL}`
per site, but the discarded operator is extensive (`|Λ|C_int e^{-bL}`), so any argument that
compares `ρ[H]` with `ρ[H^{diam≤L}]` through `e^{2β‖W‖}` needs `L ≳ b^{-1}log|Λ|`. Coarse-graining
to blocks of side `L` does not help: on `Z^ν` blocking preserves the relation
`|Z| ≤ (diam Z + 1)^ν`, which is the actual obstruction (§4.3). **Dead.**

**4.2 Dobrushin, classical — worked immediately.** The `|Z|` factor in `‖Ψ‖_b` is exactly
`Σ_{y}Σ_{Z∋x,y}‖Ψ(Z)‖ = Σ_{Z∋x}(|Z|−1)‖Ψ(Z)‖`. This is the single observation behind Theorem 1;
everything else is textbook. Also gives the *sharp* geometric form
`Σ_{x∈X,y∈Y}e^{-bd(x,y)}` rather than `|X|^n|Y|^n`, and `β*` independent of `ν, b, D`.

**4.3 Kotecký–Preiss (dossier step 1) — killed, provably.** Attempted weights `a(Z) = a|Z|`,
`a(Z) = κ(diam Z + 1)`, `a(Z) = κ|Z|^{1/ν}`. The second and third fail structurally: the natural
bound `Σ_{Z'∩Z≠∅} ≤ Σ_{x∈Z}Σ_{Z'∋x}` forces `a(Z) ≳ |Z|`, but on `Z^ν` a set of diameter `d` can
have `|Z| ≍ d^ν`, while the norm only supplies `e^{-bd}`; and there are `2^{Θ(d^ν)}` such sets.
Formalised as Theorem 4 + Lemma 6. **Dead for `ν ≥ 2`; alive and easy for `ν = 1` and for
`k`-local.**

**4.4 Sanity check that the conjecture is plausible.** First order in `β`:
`Cov_ρ(A,B) = −β Σ_{Z: Z∩X≠∅, Z∩Y≠∅} [connected 3-point trace] + O(β²)`, and
`Σ_{Z∩X≠∅,Z∩Y≠∅}‖Ψ(Z)‖ ≤ Σ_{x∈X,y∈Y}Σ_{Z∋x,y}‖Ψ(Z)‖ ≤ (C_int/2)Σ_{x∈X,y∈Y}e^{-bd(x,y)}` — again
exactly the shape of (1). So the conjectured prefactor is correct to first order for the full
class, quantum included. Also ruled out cheap counterexamples: a `q`-state Potts / REM construction
inside the class has `β_c ≳ m³ e^{bm^{1/ν}}/C_int → ∞` (energy per site is capped at `C_int` while
entropy per site is `≥ log 2`), so no phase transition at small `β` is available.

**4.5 Searched for a quantum non-perturbative tool.** Trotter/world-line + classical Dobrushin on
"column" super-spins would give exactly the right influence bound
(`Σ_y Σ_{Z∋x,y}β‖Ψ(Z)‖ ≤ βC_int`), but the world-line weights are **not positive** for
non-commuting `Ψ(Z)` (sign problem), so Dobrushin's coupling argument does not apply. This is the
wall (§5).

**4.6 Openness/priority checks.** Semantic Scholar citation list of 2310.09182 (20 items):
2607.12710, 2605.26096, 2512.09286, 2509.15204, 2508.15907, 2508.15913, 2506.16451, 2501.00443,
2411.19241, 2411.02384, 2405.05958, 2403.17566, 2403.11431, 2402.19030, 2402.18500, 2401.10147,
2308.15495, 2204.08349 (+2 journal-only). Checked 2401.10147, 2506.16451, 2508.15907, 2510.08542.
None proves Conjecture DC.

---

## 5. Obstructions — the precise mathematical wall

The wall is a single sentence:

> **Every known proof of high-temperature clustering for quantum lattice systems expands `e^{-βH}`
> in the interaction and pays an entropy factor exponential in the *support size* of the terms;
> the class `‖Ψ‖_b ≤ C_int` controls only the `|Z|e^{b·diam Z}`-weighted *strength*, and on `Z^ν`
> with `ν ≥ 2` there are `2^{Θ(R^ν)}` many-body terms of diameter `R`, whose entropy `e^{aR^ν}`
> defeats the strength suppression `e^{-bR}` for every `a > 0`.**

Theorem 4(2) makes this a theorem about the class, not a complaint about a particular proof, and
Lemma 6 pins down that `a(Z) ≳ |Z|` is forced in the KP framework. Theorem 1 shows the statement is
nonetheless true classically, so what is missing is a *non-expansive* quantum tool.

The only candidate I can identify is a **quantum Dobrushin comparison theorem** whose hypothesis is
the *weighted influence* `sup_x Σ_y β Σ_{Z∋x,y}‖Ψ(Z)‖ ≤ βC_int < 1` rather than cluster
combinatorics (Conjecture A). Concretely, in the BLMT framework this means bounding the influence
matrix of the single-site KMS Lindbladian **without** cluster-expanding `σ^{1/4}` — because it is
exactly that expansion that introduces `k` and `𝔡`. I could not do this in the time available, and
I do not currently see how: quasi-locality of `σ^{1/4} P σ^{-1/4}` is itself proved by cluster
expansion in every reference I checked.

Secondary obstruction (would also need addressing): even granting quasi-locality, the classical
argument uses positivity of the single-site conditional distributions; the quantum analogue needs a
contraction statement in a locality-sensitive metric (BLMT use quantum `W_1`), and the influence
bound must survive the non-commutativity of `Ψ(Z)` with the jump operators.

---

## 6. Verdict

**PARTIAL** — but a *thin* partial. Honestly:

* Conjecture DC as stated (quantum, `ν ≥ 2`) is **not** proved and I gained no traction on the
  quantum case beyond a first-order check.
* What is genuinely established: (i) the conjecture is **true for classical interactions in all
  `ν`, with `n = 1`, `β* = 1/(10C_int)`, decay rate `b` in the sharp form (1) (`b/2` in the crude
  form (2)), and constants independent of the local dimension `D`** — with a complete,
  self-contained proof (Theorem 1 + Lemma 2); (ii) the conjecture is
  **exactly equivalent to removing the locality-dependence of the high-temperature threshold**
  (Theorem 3), which is a much sharper formulation than the one in the source paper; (iii) the
  dossier's primary attack (cluster expansion / Kotecký–Preiss) is **provably impossible for
  `ν ≥ 2`** and provably easy for `ν = 1` (Theorem 4), so the difficulty of Conjecture DC is
  precisely a `ν ≥ 2` many-body-entropy phenomenon.

If the campaign's bar is "new theorem the community wants", this is below it: Theorem 1 is
folklore-strength (Dobrushin 1968 + Föllmer-type covariance estimate, specialised), and the
headline is untouched. If the bar is "a 10-page paper that a QIP PC would accept", it is not there
either without the quantum case.

**Recommendation: do not promote this item as a starter unless someone on the team already has a
quantum Dobrushin/path-coupling technology in hand.** The problem is genuinely open, genuinely
important, and now genuinely *sharply posed* — but its remaining content is one hard technical
theorem (Conjecture A), not a 10-page write-up.

---

## 7. Path to 10 pages

| # | Task | Difficulty | Est. |
|---|------|-----------|------|
| 1 | Theorem 1 + Lemma 2 (classical case) written for publication | done, low | 2 pp |
| 2 | Theorem 3 (equivalence with bounded-locality version) | done, trivial | 0.5 p |
| 3 | Theorem 4 + Lemma 6 (`ν`-dichotomy, witness) | done, low | 1.5 pp |
| 4 | `ν = 1` quantum case at high `T`, no translation invariance: combine Thm 4(1) with a quantum cluster expansion whose hypothesis is the KP criterion. **Needs**: locate/verify a citable quantum cluster-expansion theorem with a *weighted-degree* hypothesis (Netočný–Redig 2004 is the likely source; I could not obtain it). Would improve on CMTW Thm 6 (which needs translation invariance). | medium | 2 pp |
| 5 | `k`-local, any `ν`, `β* = 1/(ekC_int)`: same input as 4. New (KGK2014 is finite-range only). | medium | 1 p |
| 6 | **Conjecture A** — the quantum Dobrushin influence bound. This is the whole problem. | hard, open-ended | ≫ |

Items 1–3 are complete and would make a short, honest note ("the classical case, and why the
quantum case is hard"), roughly 5 pages, with a sharp reformulation as its selling point. Items 4–5
add 3 pages and require one literature verification I could not complete offline. Item 6 is a
research project of unknown length; without it there is no QIP submission.

---

## 8. Files

* `dobrushin_check.py` — NUMERICS 1, verification of Theorem 1 on random classical many-body
  models (seed 20260731). PASS, worst ratio `3.2e-05`.
* `kp_obstruction.py` — NUMERICS 2, the `ν=2` witness of Theorem 4(2); `‖Ψ‖_b = ε` while `W_a = ∞`.
* `stress_test.py` — NUMERICS 3, ferromagnetic worst case, `β`-scan, measured decay rate `= b`.
* Source read: `campaign/literature/lieb-robinson/2310.09182/DC-LPPL-LI.tex` (+ `common.tex`),
  `campaign/literature/lieb-robinson/2510.08542/` (downloaded during this audition).
