# Audition: `shannon-entropy-1` — sharp continuity modulus for quantum mutual information

**Auditor:** research-mathematician subagent · **Date:** 2026-07-31
**Verdict: DEAD** (kill criterion (b) hit, with an explicit rigorous counterexample; the
predicted headline is *false*).

Conventions throughout: natural logarithms; `T(ρ,σ) = ½‖ρ−σ‖₁`; `h₂(t) = −t log t − (1−t) log(1−t)`;

```
g_K(δ) = h₂(δ) + δ log(K−1)   for 0 ≤ δ ≤ 1 − 1/K,      g_K(δ) = log K   for δ ≥ 1 − 1/K,
```

i.e. `g_K` is the sharp Audenaert–Fannes modulus of continuity of von Neumann entropy in
dimension `K`. `r := min(d_A, d_B)`.

---

## 1. Openness re-check

* **arXiv full-text/metadata scan** (`export.arxiv.org` API, `ti:continuity AND cat:quant-ph`,
  newest 40; and `all:continuity AND all:"mutual information"`, newest 40, run 2026-07-31):
  the only relevant hit is the source paper **arXiv:2607.24687** itself (submitted 2026-07-27,
  i.e. four days ago). No follow-up.
* **alphaXiv topical discovery** (keywords: continuity bound / quantum mutual information /
  conditional mutual information / Alicki–Fannes–Winter / sharp modulus of continuity,
  recency-prioritised): returns 2607.24687, then Shirokov 1512.09047 (2015), Winter 1507.07775,
  Bluhm–Capel–Gondolf 2208.00922, 2305.10140, Rastegin 1701.02398 — all pre-2026. No follow-up.
* WebSearch budget for the session was exhausted before I could run it; the two independent
  index scans above are the substitute and they agree.

**Conclusion: the problem is still open.** (It also became clear during the audition that the
*intended answer* is wrong, which is a stronger statement than "open".)

**State of the art re-derived from sources (not from the dossier).** The dossier says the
baseline is `2δ log(d_A d_B)`. That is the crude three-term Audenaert–Fannes bound. The actual
state of the art is Shirokov, arXiv:1512.09047 (source tex downloaded to
`campaign/literature/shannon-entropy/1512.09047/src.tex`), Proposition (`CMI-FCB+`), specialised
to a trivial conditioning system `C`:

```
|I(A:B)_ρ − I(A:B)_σ| ≤ 2δ log r + 2g(δ),     g(δ) = (1+δ) h₂(δ/(1+δ)),
```

which rests on the two-sided *almost affinity* of mutual information,
`|p I_ρ + (1−p) I_σ − I_{pρ+(1−p)σ}| ≤ h₂(p)` (Shirokov eq. `F-c-b`). **The dossier's stated
baseline is therefore too weak by a factor ≈ 2 in the leading constant**; this matters, because
the whole value proposition of the problem was "improve `2 log(d_A d_B)` to a sharp
`log(r²−1)`-type constant", and in reality the leading constant `2 log r` was already known and
is already essentially optimal (Claim 2 below).

---

## 2. Statement, re-derived from the source tex

From `campaign/literature/shannon-entropy/2607.24687/theorem_1_1_state_only.tex`:

* **Theorem 1.1 (Berta, Costa Rico, Kossmann, Lami, Zeiss).** For states `ρ_AB, σ_AB` with
  `T(ρ,σ) ≤ δ` and `d = dim A ≥ 2`,
  `|H(A|B)_ρ − H(A|B)_σ| ≤ h₂(δ) + δ log(d²−1)` for `δ ≤ 1−d^{−2}`, `= 2 log d` after;
  optimal for every `δ` when `dim B ≥ d`. In my notation the bound is exactly `g_{d²}(δ)`.
* **Proposition 2.1** upgrades this to `g_{κ_σ}(δ) ≤ g_{d·SN(σ)}(δ) ≤ g_{dr}(δ) ≤ g_{d²}(δ)` and
  shows `sup` over Schmidt number `≤ s` equals `g_{ds}(δ)` exactly.
* **Conclusion, l. 416–422** (verbatim, matches the dossier quote): *"Natural next steps are …
  to seek sharp moduli of continuity for quantum mutual information and quantum conditional
  mutual information."*

So the problem as posed is: determine
```
Ω_{d_A,d_B}(δ) := sup { I(A:B)_ρ − I(A:B)_σ : T(ρ_AB, σ_AB) ≤ δ }.
```
(The sup of the signed difference equals the sup of `|·|` because the constraint set is symmetric
under swapping `ρ ↔ σ`.)

**The predicted headline of the dossier** was: `Ω = g_{r²}(δ) = h₂(δ) + δ log(r²−1)`-type sharp
form (the dossier writes `δ log((d_A²−1)(d_B²−1))^{1/2}`; note that for `d_A = d_B = d` this is
exactly `δ log(d²−1)`) with matching extremal states. This is the target I set out to prove and
it is what Claim 1/2 below refute.

Two things make `g_{r²}` the *forced* guess, and I want to record them because they are correct
and they are why the guess is so seductive:

* **Range matching.** `0 ≤ I(A:B) ≤ 2 log r`, and `g_{r²}` is exactly the Audenaert–Fannes
  modulus whose plateau `log r² = 2 log r` equals the range width. The same "modulus = `g_K`
  with `log K =` range width" pattern is satisfied by *every* previously-known sharp entropic
  modulus: `H` (range `log d`, modulus `g_d`), classical `H(X|Y)` (range `log d_X`, modulus
  `g_{d_X}`, Alhejji–Smith), quantum `H(A|B)` (range `[−log d_B, log d_A]` of width
  `log(d_A r)`, modulus `g_{d_A r}`, Berta et al.).
* **A matching family exists.** With `d_A = d_B = d`, `Φ` maximally entangled and
  `ρ_t = (1−t)Φ + t(𝟙−Φ)/(d²−1)`, `t = min(δ, 1−d^{−2})`, one has `T = t`, equal marginals
  `π_A, π_B`, and `I_Φ − I_{ρ_t} = h₂(t) + t log(d²−1) = g_{d²}(δ)` exactly
  (verified numerically to 12 digits, `verify_headline.py` part (2)).

**Both of these are true and both are misleading.** The lower-bound family is not extremal.

---

## 3. Kill-test results

| Dossier kill criterion | Outcome |
|---|---|
| (c) already scooped | **Not triggered.** Openness confirmed (§1). |
| (b) extremal family not Weyl-covariant / no guessable closed form | **TRIGGERED, decisively.** For `d ≥ 3` the true extremiser is *not* the Weyl-covariant family; it is a highly asymmetric **classical** family with a donor atom of vanishing mass, and the resulting modulus has a small-`δ` expansion `2(1−1/d)·δ log(1/δ)` whose coefficient depends on `d` in a way **no** `g_K` can reproduce. See Claims 1–2. |
| (a) two-term decomposition gap ≥ 2 with no interpolation | Not the operative obstruction; the operative one is sharper and is stated in §6. |

Time to first kill: the decisive classical counterexample was found by numerical search within
the first hour and then reduced to a closed-form family and proved.

---

## 4. Work log (in order, including dead ends)

1. Read all three dossier items; re-derived the statement from `2607.24687` tex (§2).
2. Openness re-check (§1). Downloaded and read Shirokov 1512.09047 tex to fix the real baseline.
3. **Derived the natural conjecture** `Ω_{d,d} = g_{d²}` and verified the matching family
   (`opt_mi_modulus.py::analytic_family`, `verify_headline.py`).
4. **Attempted the "canonical complement" proof.** Wrote the exact identity, for any state
   `X_AB` and any states `ν_A, ν_B`,
   ```
   ΔI = Tr[(ρ−σ) G] + [D(σ_A‖ν_A)+D(σ_B‖ν_B) − D(σ_AB‖X)] + [D(ρ_AB‖X) − D(ρ_A‖ν_A) − D(ρ_B‖ν_B)],
   G = log X − log(ν_A ⊗ ν_B).
   ```
   With `X = τ_α = (1−s)ρ_AB + s π_A⊗ρ_B` (`s = αd_A²/(d_A²−1)`, the Berta et al. canonical
   complement of `ρ`), one has the operator sandwich
   `(d_A²α/(d_A²−1)) π_A⊗ρ_B ≤ τ_α ≤ d_A²(1−α) π_A⊗ρ_B`, so `spread(G) ≤ log[(d_A²−1)(1−α)/α]`
   — exactly the right width. Choosing `ν_A = π_A, ν_B = ρ_B` and using data processing
   `D(σ_AB‖X) ≥ D(σ_B‖X_B) = D(σ_B‖ρ_B)` and `D(ρ‖X) ≤ −log(1−α)` gives, with `α = δ`,
   ```
   ΔI ≤ g_{d_A²}(δ) + [H(A)_ρ − H(A)_σ].
   ```
   This is exactly the triangle-inequality bound `g_{d_A²}(δ) + g_{d_A}(δ)`, i.e. the method
   reproduces the trivial answer. **Dead end, diagnosed:** for `H(A|B)` the "bad" relative
   entropy `−D(ρ‖τ)` enters with a *negative* sign and is killed by one application of data
   processing; for `I(A:B)` it enters *positively* and killing it requires
   `D(σ_A‖ν_A) + D(σ_B‖ν_B) ≤ D(σ_AB‖X)`, i.e. **superadditivity of relative entropy over both
   marginals**, which is false for correlated `X`. One has only one DPI budget and needs two.
   I checked that setting `ν_A = X_A, ν_B = X_B` makes the identity exactly circular
   (`ΔI = ΔI`), which is the algebraic signature of the obstruction. See §6.
5. Given the wall, switched to **step 4 of the dossier attack: settle the classical case first**.
   Wrote `opt_classical_mi.py` (SLSQP multistart over pairs of joint pmfs).
   **At the very first data point (`d_X=d_Y=2`, `δ=0.05`) the classical analogue `g_r(δ)` was
   violated**: `ΔI = 0.222181 > g_2(0.05) = 0.198515`. Verified independently
   (`classical_fast.py::verify_reported`).
6. Extracted the structure of the violating pair, built the two-parameter family
   `P = [[0,q],[1−q,0]]`, `Q = [[a, q−δ],[1−q, b]]`, `a+b=δ` (`classical_fast.py`,
   `families.py`), and computed its `δ→0` asymptotics by hand:
   `ΔI = h₂(δ) + δ log(2(1−q)) + O(δ²)` → beats `h₂(δ) = g_2(δ)` for every `q < 1/2`.
   *(For `d=2` this only shifts the `O(δ)` term, so `g_4` — the quantum guess at `r=2` — was not
   yet contradicted.)*
7. **Generalised the mechanism to `d ≥ 3` and got the kill.** The general first-order calculation
   (§5, proof of Claim 1) shows that moving mass out of a *small* diagonal atom into *all*
   `d(d−1)` off-diagonal cells produces a `δ log(1/δ)` coefficient of `2(1−1/d)`, strictly
   bigger than the coefficient `1` of any `g_K`. Closed-form family, exact identity, verified in
   three independent arithmetics.
8. Optimised the counterexample over the donor mass (`optimize_ce.py`) to locate the largest `δ`
   at which `g_{d²}` fails, and confirmed no violation of Shirokov's bound anywhere.
9. Salvage: isolated the sub-case where the conjecture *is* true and sharp (Claim 3).

Scripts (all with fixed seeds, all in this directory):
`opt_mi_modulus.py`, `opt_classical_mi.py`, `classical_fast.py`, `opt_mi_q2.py`, `families.py`,
`counterexample.py`, `optimize_ce.py`, `verify_headline.py`.
Raw outputs: `classical_out.txt`, `classical_fast_out.txt`, `q_out.txt`, `families_out.txt`.

---

## 5. Claims

### Claim 1 (COUNTEREXAMPLE — explicit, classical, exact)

**Statement.** Let `d ≥ 2` and `0 < δ < 1`. Put `m = d(d−1)`, `a = (1−δ)/(d−1)`, `b = δ/m`, and
define the two *diagonal* (hence classical, hence legitimate quantum) states on `ℂ^d ⊗ ℂ^d`

```
ρ_δ = δ |00⟩⟨00| + Σ_{i=1}^{d−1} a |ii⟩⟨ii|,
σ_δ =            Σ_{i=1}^{d−1} a |ii⟩⟨ii| + Σ_{i≠j} b |ij⟩⟨ij|.
```

Then `T(ρ_δ, σ_δ) = δ` exactly, and

```
ΔI(d,δ) := I(A:B)_{ρ_δ} − I(A:B)_{σ_δ}
        = 2h₂(δ) − (2δ/d) log(1/δ) + δ(1−2/d) log(d/(d−1)) + 2(1−δ/d) log(1−δ/d).   (†)
```

In particular, for `d = 4, δ = 1/1000`:
`ΔI = 0.0120045361264… > g_{16}(δ) = 0.0106153053133…`, an excess of `1.389·10⁻³` (13.1%);
and for `d = 3, δ = 1/1000`: `ΔI = 0.0106779395313… > g_9(δ) = 0.0099866966539…`.
**Hence `Ω_{d,d}(δ) > g_{d²}(δ) = g_{r²}(δ)`: the conjectured sharp modulus is false.**

**Proof.**

*Normalisation and trace distance.* `ρ_δ` has total mass `δ + (d−1)a = δ + (1−δ) = 1`; `σ_δ` has
total mass `(d−1)a + m b = (1−δ) + δ = 1`. The difference `ρ_δ − σ_δ` is diagonal with entry
`+δ` at `(0,0)`, `0` at `(i,i)` for `i ≥ 1`, and `−b` at each of the `m` off-diagonal cells.
Its positive part has total mass `δ` and its negative part `m·b = δ`, so
`T(ρ_δ,σ_δ) = ½(δ + δ) = δ`. ∎(this step)

*`I` of `ρ_δ`.* `ρ_δ` is supported on the diagonal, i.e. as a joint distribution `X = Y` almost
surely. Hence `H(X|Y) = 0` and `I(A:B)_{ρ_δ} = H(X) = H(δ, a, …, a)`. Now
`H(δ,a,…,a) = −δ log δ − (d−1)a log a` and, since `(d−1)a = 1−δ` and `a = (1−δ)/(d−1)`,
`−(d−1)a log a = −(1−δ) log(1−δ) + (1−δ) log(d−1)`. Therefore
```
I_{ρ_δ} = h₂(δ) + (1−δ) log(d−1).                                   (1)
```

*Marginals of `σ_δ`.* `σ_δ` is invariant under transposition of the two indices, so its two
marginals coincide; call the common marginal `w`. Then
`w_0 = Σ_{j≠0} b = (d−1)b = δ/d` and, for `i ≥ 1`, `w_i = a + (d−1)b = a + δ/d`.
Check: `w_0 + (d−1)w_i = δ/d + (1−δ) + (d−1)δ/d = 1`. Since `(d−1)w_i = 1 − δ/d`, we may write
`w_i = (1 − δ/d)/(d−1)`, whence
```
H(w) = −w_0 log w_0 − (d−1) w_1 log w_1
     = (δ/d) log(1/δ) + (δ/d) log d + (1−δ/d) log(d−1) − (1−δ/d) log(1−δ/d).      (2)
```

*Joint entropy of `σ_δ`.* `σ_δ` has `d−1` atoms of mass `a` and `m` atoms of mass `b`, so
```
H(σ_δ) = −(1−δ) log a − δ log b
       = −(1−δ) log(1−δ) + (1−δ) log(d−1) − δ log δ + δ log m
       = h₂(δ) + (1−δ) log(d−1) + δ log(d(d−1)).                     (3)
```

*Assembling.* `I_{σ_δ} = 2H(w) − H(σ_δ)`, so by (1)–(3)
```
ΔI = h₂(δ) + (1−δ)log(d−1) − 2H(w) + h₂(δ) + (1−δ)log(d−1) + δ log(d(d−1))
   = 2h₂(δ) + 2(1−δ)log(d−1) + δ log d + δ log(d−1) − 2H(w).
```
Substituting (2) and collecting: the coefficient of `log(d−1)` is
`2(1−δ) + δ − 2(1−δ/d) = −δ(1 − 2/d)`; the coefficient of `log d` is `δ − 2δ/d = δ(1−2/d)`;
and the remaining terms are `2h₂(δ) − (2δ/d)log(1/δ) + 2(1−δ/d)log(1−δ/d)`. This is exactly (†). ∎

*Numerical instantiation.* `verify_headline.py` builds `ρ_δ, σ_δ` in **exact rational
arithmetic** (`fractions.Fraction`), checks `Σ = 1` and `T = δ` exactly as rationals, and
evaluates the entropies in **80-digit `mpmath`**; `counterexample.py` re-does the whole table in
60-digit `mpmath` *and* independently in `numpy` float64 with a different code path (dense
matrices + `einsum`-free marginal sums). All three agree to the displayed precision. Output:

```
d=4, delta=1/1000:  T = 1/1000 (exact)
   Delta I = 0.012004536126408   g_(d^2) = 0.0106153053133343   excess = 1.3892e-03  VIOLATION
d=3, delta=1/1000:  T = 1/1000 (exact)
   Delta I = 0.0106779395313043  g_(d^2) = 0.00998669665391192  excess = 6.9124e-04  VIOLATION
d=5, delta=1/200:   T = 1/200 (exact)
   Delta I = 0.0510319281486801  g_(d^2) = 0.0473693350989065   excess = 3.6626e-03  VIOLATION
```

---

### Claim 2 (THEOREM — the modulus is not of Audenaert–Fannes type for `d ≥ 3`)

**Statement.** For fixed `d ≥ 2`, with `ΔI(d,δ)` as in (†),

```
ΔI(d,δ) = 2(1 − 1/d)·δ log(1/δ) + [ 2(1−1/d) + (1−2/d) log(d/(d−1)) ]·δ + R(d,δ),
|R(d,δ)| ≤ 4δ²   for 0 < δ ≤ 1/2.
```

Consequently
```
liminf_{δ→0}  Ω_{d,d}(δ) / (δ log(1/δ))  ≥  2 − 2/d,
```
whereas every Audenaert–Fannes-type modulus `g_K(δ) = h₂(δ) + δ log(K−1)` with `K` independent of
`δ` satisfies `g_K(δ)/(δ log(1/δ)) → 1`. **Hence for every `d ≥ 3` there is `δ₀(d) > 0` such that
`Ω_{d,d}(δ) > g_K(δ)` for all `0 < δ < δ₀(d)` and every fixed `K`** — in particular for `K = d²`,
`K = d_A d_B`, and for any `K` at all. No modulus of the form of the sharp conditional-entropy
modulus can be the answer.

**Proof.** Start from the exact identity (†). Use the two elementary expansions, valid for
`0 < x ≤ 1/2`:
`−log(1−x) = Σ_{k≥1} x^k/k`, hence `x ≤ −log(1−x) ≤ x + x²` (because
`Σ_{k≥2} x^k/k ≤ (x²/2)Σ_{k≥0}x^k = x²/(2(1−x)) ≤ x²` for `x ≤ 1/2`). Therefore

* Write `−log(1−δ) = δ + θ₁` with `0 ≤ θ₁ ≤ δ²`. Then
  `2h₂(δ) = 2δ log(1/δ) − 2(1−δ)log(1−δ) = 2δ log(1/δ) + 2(1−δ)(δ+θ₁)
  = 2δ log(1/δ) + 2δ + e₁`, where `e₁ = −2δ² + 2(1−δ)θ₁ ∈ [−2δ², 2δ²]`, so `|e₁| ≤ 2δ²`.
* Write `−log(1−δ/d) = δ/d + θ₂` with `0 ≤ θ₂ ≤ (δ/d)²`. Then
  `2(1−δ/d)log(1−δ/d) = −2(1−δ/d)(δ/d+θ₂) = −2δ/d + e₂`, where
  `e₂ = 2δ²/d² − 2(1−δ/d)θ₂ ∈ [−2δ²/d², 2δ²/d²]`, so `|e₂| ≤ 2δ²`.

Substituting into (†),
```
ΔI = 2δ log(1/δ) + 2δ + e₁ − (2δ/d)log(1/δ) + δ(1−2/d)log(d/(d−1)) − 2δ/d + e₂
   = 2(1−1/d) δ log(1/δ) + δ[2 − 2/d + (1−2/d)log(d/(d−1))] + (e₁+e₂),
```
with `|e₁ + e₂| ≤ 4δ²`. This is the claimed expansion. Since `ρ_δ, σ_δ` are admissible
competitors with `T = δ`, `Ω_{d,d}(δ) ≥ ΔI(d,δ)`, giving the `liminf` bound.

For the last assertion: with `c(d) := 2 − 2/d + (1−2/d)log(d/(d−1))` and any fixed `K > 1`,
```
ΔI(d,δ) − g_K(δ) = (1 − 2/d)·δ log(1/δ) + δ[c(d) − 1 − log(K−1)] + e₃,  |e₃| ≤ 4δ² + δ²,
```
using `h₂(δ) = δ log(1/δ) + δ + e` with `|e| ≤ δ²` (same estimate, halved), so
`|e₃| ≤ |e₁| + |e₂| + |e| ≤ 5δ²`. For `d ≥ 3` the coefficient `1 − 2/d ≥ 1/3 > 0`,
so the right-hand side is `≥ δ[(1−2/d)log(1/δ) − |c(d) − 1 − log(K−1)| − 5δ]`, which is `> 0`
as soon as `log(1/δ) > (|c(d)−1−log(K−1)| + 5)/(1−2/d)`. ∎

*Numerical corroboration of the slope* (`counterexample.py`, 60-digit mpmath, ratio
`ΔI/(δ log(1/δ))`, converging from above to `2−2/d`):

```
  d       1e-3       1e-5       1e-8      1e-12      1e-20    2(1-1/d)
  2    1.14466    1.08686    1.05429    1.03619    1.02171     1.00000
  3    1.54579    1.46088    1.41305    1.38648    1.36522     1.33333
  4    1.73783    1.64278    1.58924    1.55949    1.53570     1.50000
  6    1.92540    1.82199    1.76374    1.73138    1.70550     1.66667
 10    2.07264    1.96367    1.90229    1.86819    1.84092     1.80000
```

**Corollary 2a (the Winter/Shirokov `g(δ)` term is asymptotically optimal).**
Shirokov's bound `Ω_{d,d}(δ) ≤ 2δ log d + 2g(δ)` has `2g(δ) = 2δ log(1/δ) + 2δ + O(δ²)`, i.e.
`δ log(1/δ)`-coefficient exactly `2`. Claim 2 gives the lower bound `2 − 2/d`. Hence

```
2 − 2/d  ≤  liminf_{δ→0} Ω_{d,d}(δ)/(δ log(1/δ))  ≤  limsup ≤ 2,
```

and the two agree in the limit `d → ∞`. The precise analogue of the Berta et al. breakthrough —
replacing Winter's `(1+δ)h₂(δ/(1+δ))` by `h₂(δ)` — is therefore **impossible** for mutual
information: the "`2g`" is not an artefact of the proof, it is (asymptotically) the truth.
This is the sharpest way to say why the conditional-entropy mechanism cannot transfer.

**Remark 2b (`d = 2` is exactly borderline).** For `d = 2`, `1 − 2/d = 0` and the counterexample
family only perturbs the `O(δ)` term, so `g_4` is *not* contradicted at `r = 2`. Numerically
(`classical_fast.py`, `families.py`) the classical `2×2` supremum is `0.109111 / 0.222184 /
0.363334` at `δ = 0.02 / 0.05 / 0.10`, strictly above `g_2 = 0.098039 / 0.198515 / 0.325083`
(so the classical guess `g_r` also fails at `d=2`) but strictly below
`g_4 = 0.120011 / 0.253446 / 0.434944`. Whether `Ω_{2,2} = g_4` remains open; see §8.

---

### Claim 3 (THEOREM — the sharp modulus in the fixed-marginal class)

**Statement.** Let `d_A ≤ d_B`, and let `ρ_AB, σ_AB` be states with `T(ρ,σ) ≤ δ` **and
`ρ_A = σ_A`**. Then
```
|I(A:B)_ρ − I(A:B)_σ| ≤ g_{d_A²}(δ) = g_{r²}(δ),
```
and the bound is attained for every `δ ∈ [0,1]`.

**Proof.** `I(A:B)_ω = H(A)_ω − H(A|B)_ω` for every state `ω_AB`. Since `ρ_A = σ_A`, the terms
`H(A)_ρ` and `H(A)_σ` coincide, so `I(A:B)_ρ − I(A:B)_σ = −(H(A|B)_ρ − H(A|B)_σ)`. By
Theorem 1.1 of arXiv:2607.24687 (equivalently Proposition 2.1 with `r = min(d_A,d_B) = d_A`),
`|H(A|B)_ρ − H(A|B)_σ| ≤ g_{d_A r}(δ) = g_{d_A²}(δ)`. This gives the inequality.

Attainment: take a `d_A`-dimensional subspace `B₀ ⊆ B` (possible since `d_B ≥ d_A`), let `Φ` be
maximally entangled on `A ⊗ B₀`, put `t = min(δ, 1 − d_A^{−2})` and
`ρ_t = (1−t)Φ + t(𝟙_{A⊗B₀} − Φ)/(d_A²−1)`. Then `T(Φ, ρ_t) = t ≤ δ`; both states have `A`- and
`B`-marginals equal to `π_A` and `π_{B₀}` (so the hypothesis `ρ_A = σ_A` holds); `H(Φ) = 0` and
`H(ρ_t) = h₂(t) + t log(d_A²−1)`; hence
`I_Φ − I_{ρ_t} = [2log d_A − 0] − [2 log d_A − h₂(t) − t log(d_A²−1)] = h₂(t) + t log(d_A²−1)`,
which equals `g_{d_A²}(δ)` on the increasing branch and `2 log d_A` on the plateau. ∎

*Verification* (`verify_headline.py` part (2), `d = 3`): for `δ = 0.05, 0.2, 0.5, 0.888` the
computed `T` equals `δ` and `I_Φ − I_ρ` equals `g_9(δ)` to 12 decimal places
(`0.302487320430 / 0.916290731874 / 1.732867951400 / 2.197220586632`).

**Interpretation.** Claim 3 + Claim 1 together locate the difficulty precisely: the conjecture is
*exactly right, and exactly sharp*, inside the fixed-marginal class, and it fails only once the
marginals are allowed to move. The counterexample of Claim 1 works precisely by exploiting the
marginal entropies (both `H(A)` and `H(B)` drop while `H(AB)` rises).

---

### Claim 4 (NUMERICS — global searches)

`opt_classical_mi.py`, `classical_fast.py`, `opt_mi_q2.py`, `families.py`. SLSQP multistart over
pairs of states (softmax simplex parametrisation classically; `MM†/Tr` parametrisation
quantumly), trace-distance inequality constraint, fixed seeds.
**What it establishes:** (i) it independently *found* the classical `2×2` violation of `g_2` that
seeded the whole analysis; (ii) it found no violation of `g_4` for `d_A = d_B = 2`, consistent
with Remark 2b.
**What it does NOT establish:** these searches are local and demonstrably unreliable as global
optimisers — at `δ = 0.1`, `d_X=d_Y=2` the full-space search returned `0.325083` whereas the
structured family attains `0.363334`. **No "no-violation" conclusion from these searches should
be trusted.** Only the closed-form families (Claims 1, 3) carry weight.

---

## 6. Obstruction (the precise mathematical wall)

Two walls, one soft and one hard.

**(i) Soft (proof-technique) wall.** For any positive `X_AB` and states `ν_A, ν_B` one has the
exact identity
```
I_ρ − I_σ = Tr[(ρ−σ)G] + [D(σ_A‖ν_A)+D(σ_B‖ν_B) − D(σ_AB‖X)]
                       + [D(ρ_AB‖X) − D(ρ_A‖ν_A) − D(ρ_B‖ν_B)],     G = log X − log(ν_A⊗ν_B).
```
The Berta et al. machine needs both brackets `≤ small`. The `ρ`-bracket is fine (drop the two
negative terms; `D(ρ‖X) ≤ −log(1−α)` when `X ≥ (1−α)ρ`). The `σ`-bracket needs
`D(σ_A‖ν_A) + D(σ_B‖ν_B) ≤ D(σ_AB‖X) + small`, i.e. **superadditivity of relative entropy over
both marginals simultaneously**. Data processing supplies `D(σ_AB‖X) ≥ D(σ_A‖X_A)` *or*
`≥ D(σ_B‖X_B)` — one of the two, never the sum. Making the identity non-circular requires
`ν_A ≠ X_A` or `ν_B ≠ X_B` (with `ν_A = X_A, ν_B = X_B` it collapses to `ΔI = ΔI`), and any such
mismatch destroys the operator sandwich `c ν_A⊗ν_B ≤ X ≤ C ν_A⊗ν_B` that keeps `spread(G)` at
`log[(d²−1)(1−α)/α]`; the cheapest repairs cost `log(d_A²) + log(d_B²)` instead. This is exactly
why conditional entropy is *concave* (one supergradient, one DPI) while mutual information is
only *almost affine* (Shirokov `F-c-b`), which forces the two-sided argument and the `2g(δ)`.

**(ii) Hard (truth) wall.** Claim 2. The `2g(δ)` in the state of the art is not slack: the
`δ log(1/δ)` coefficient of the true modulus is `≥ 2 − 2/d`, versus `1` for every `g_K`. So the
soft wall is not an artefact — there is *nothing on the other side of it*. Any correct sharp
modulus for `I(A:B)` must have a `δ log(1/δ)` coefficient that is dimension-dependent and
strictly between `1` and `2`; the extremal configuration is a genuine multi-parameter
optimisation (the donor atom mass `ε`, the background spectrum, the split of `δ` over the
`d(d−1)` off-diagonal cells — the optimiser `optimize_ce.py` returns non-algebraic-looking
`ε* = 0.013164, 0.006623, 0.001332, …`), it is manifestly *not* Weyl-covariant, and it does not
even lie in the class of Weyl-covariant states. **This is dossier kill criterion (b), verbatim.**

---

## 7. Verdict

**DEAD.**

* The predicted headline (*"we determine the sharp dimension-dependent uniform continuity modulus
  for quantum mutual information … `δ log((d_A²−1)(d_B²−1))^{1/2}`-type sharp form, with matching
  extremal states"*) is **false**, by an explicit, exactly-verified classical counterexample
  (Claim 1) plus an asymptotic theorem (Claim 2).
* Kill criterion (b) is met in its strongest form: the extremiser is not Weyl-covariant, the
  representation-theoretic identification of the constant fails, and there is no guessable closed
  form. Moreover Claim 2 shows the residual gap to the known upper bound is only a factor
  `d/(d−1) → 1` in the leading term, so even a *correct* refinement of the leading behaviour is
  a small quantitative improvement over Shirokov (2015), not a QIP headline.
* The dossier's premise that the baseline is `2δ log(d_A d_B)` was also wrong: the real baseline
  `2δ log r + 2g(δ)` already has the leading constant the attack was meant to produce.

This is a clean kill and (per the audition protocol) a successful outcome: two hours of work
prevented a campaign from chasing a false theorem.

**What survives and is worth ~2 pages in someone else's paper, not ten:** Claim 3 (sharp,
attained modulus `g_{r²}` in the fixed-marginal class, a one-line corollary of Berta et al.) and
Claims 1–2 as a "no-go" remark explaining why the sharp conditional-entropy modulus does not
propagate to `I(A:B)`.

---

## 8. Path to 10 pages (if the campaign insists on salvaging)

Ranked by (value × probability of success):

1. **Publish the no-go.** Claims 1–3 as written are already a complete, correct, self-contained
   short note (~4 pages) titled something like *"The sharp continuity modulus of quantum mutual
   information is not of Audenaert–Fannes type"*. **Difficulty: done.** Value: low-to-moderate;
   this is a Letter/appendix, not a QIP talk. Risk: a referee will say "so determine the right
   answer then".
2. **Pin the leading coefficient**: prove `lim Ω_{d,d}(δ)/(δ log(1/δ)) = c(d)` and compute `c(d)`.
   Lower bound `2−2/d` is done (Claim 2); the upper bound `2` is Shirokov. Closing the gap needs
   a first-order (in `δ`) variational analysis of `sup[ΔH(A)+ΔH(B)−ΔH(AB)]` at fixed `T = δ`,
   i.e. an asymptotic transportation problem on the simplex. **Difficulty: medium-hard**
   (2–4 weeks). This is the honest remaining mathematics, and it is genuinely interesting
   (the answer is presumably `2−2/d`, matching the family). It is *not* a "sharp modulus" result.
3. **Settle `d_A = d_B = 2`** (`Ω_{2,2} = g_4`?). Remark 2b says this is the one borderline case
   where the beautiful answer might survive. Two qubits: 15+15 real parameters, amenable to a
   rigorous branch-and-bound / SOS certificate. **Difficulty: medium**, value: low (a
   qubit-only sharp constant).
4. **Schmidt-number / separable refinement of Claim 3** in the spirit of Berta et al. Prop. 2.1:
   for `ρ_A = σ_A` and `SN ≤ s`, `|ΔI| ≤ g_{d_A s}(δ)`, sharp. **Difficulty: easy**, value: low.
5. *Do not* pursue conditional mutual information: it contains `I(A:B)` as the `C`-trivial case,
   so Claims 1–2 kill it a fortiori.

**Recommendation: reallocate.** The one thing worth 1–2 days is item 1 packaged as a 4-page note
sent to the Berta–Costa Rico–Kossmann–Lami–Zeiss group as a courtesy, since it directly answers
(negatively) the first question in their Conclusion.
