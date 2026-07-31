# Hostile referee report — `gibbs-mixing-3` (refute pass 2)

**Target.** `campaign/attempts/gibbs-mixing-3/audition.md`
**Headline claimed.** The GCDK conjecture (arXiv:2405.20322, `lem:ADiscBound` + the conjecture
sentence at `main.tex` line 2170) is *proved* with the sharp constant `1/2`, plus strictness,
sharpness, a rectangular generalisation, an explicit discriminant corollary, and a `2×2`
counterexample showing `1/2` fails for Metropolis weights.

**Referee's bottom line.** I tried hard to break this and could not. The mathematics is
correct. Claims 1, 1′, 2, 3, 4, 5 are CONFIRMED; Claim 6 is CONFIRMED as an exact object but
its *framing* in §0 overstates what GCDK actually asserted. The remaining weaknesses are
(i) the openness argument (WebSearch was unavailable to the author, and is unavailable to me
too — budget exhausted), (ii) a handful of cosmetic bookkeeping slips in non-theorem remarks,
and (iii) stale prose about which numerical runs had finished. None of these touch the
headline.

---

## 0. What I did

Everything below was re-derived and re-computed with **my own code**, written from the
`main.tex` definitions, not from the author's `core.py`. Scripts live in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/`
(`indep.py`, `stress2.py`, `claim1b.py`, `claim1c.py`, `claim5.py`, `claim6.py`, `hiprec.py`,
`kwapien.py`).

Source of truth consulted directly:
* `campaign/literature/gibbs-mixing/2405.20322/main.tex` lines 798–812 (Bohr decomposition),
  866–872 (definition of `S`, `S^±`), 589–621 (`S^-`, `S_c` identities), 1002 (`S^{[f]}`),
  1044–1091 (`f_G`, discriminant), 1881–1937 (`cor:concreteBounds`, the `Ω(log d)` blow-up),
  2059–2200 (`apx:DiscNormBound`, the lemma, the Metropolis remark, the conjecture sentence,
  the corollary).
* `campaign/literature/gibbs-mixing/open_problems_verified.json`, entry `gibbs-mixing-3`.

---

## 1. Is the re-derived problem statement faithful to the source?

**Yes — and it is *more* faithful than the dossier.**

`main.tex` line 869:
```
S[·] : A ↦ Σ_{ν∈B(H)} ½ tanh(ν/4) A_ν ,      S^± : A ↦ A/2 ± S[A]
```
so `S^-[A] = Σ_ν (½ − ½tanh(ν/4)) A_ν = Σ_ν A_ν/(1+e^{ν/2})`, matching the audition's `f_G`.
Line 805–809 fixes `M_ν := Σ_{E_i−E_j=ν} ⟨ψ_i|M|ψ_j⟩ |ψ_i⟩⟨ψ_j|`, i.e. `ν = E_i − E_j` for
the entry `(i,j)` — exactly the convention the audition uses. Lines 621 / 1060 / 2076 give
`S_c = ρ^{-1/4}S^-ρ^{1/4} = ρ^{1/4}S^+ρ^{-1/4} = Σ_ν A_ν/(2cosh(ν/4)) = ∫ A(t)/cosh(2πt)dt`.

I verified numerically (`indep.py`) that, building `S^-` from the **tanh** formula and `S_c`
from **adaptive quadrature of the time integral**:
```
max| ρ^{-1/4}S^-[A]ρ^{1/4} − S_c[A] | = 2.5e-16
max| S^+[A] + S^-[A] − A |            = 3.1e-16
ratio via 1/(2cosh(ν/4)) vs via ∫cos(νt)/cosh(2πt)dt : identical to 1e-16
```
so the audition's `x`-coordinate form
`(S^-[M])_{ij} = x_j/(x_i+x_j)·M_{ij}`, `(S_c[M])_{ij} = √(x_ix_j)/(x_i+x_j)·M_{ij}`
with `x_i = e^{E_i/2}` is correct, including the degenerate-spectrum case (the multipliers
depend on `(i,j)` only through `(E_i,E_j)`, so they are basis-independent inside eigenspaces).

**Note for the record:** the dossier's `plain_statement` in `open_problems_verified.json` says
"*`S^-[A] = sum_{nu<0} A_nu` the negative-Bohr-frequency part of `A`*". That is **wrong** —
`S^-` is a smooth Fermi-type multiplier, not a sharp truncation (it equals `1/2` at `ν = 0`
and never vanishes). The audition caught this and re-derived from the tex. Good.

The conjecture sentence quoted at line 2170 is verbatim
`‖S_c[(S^-[A])†S^-[A]]‖ ≤ ½‖A†A‖`, for every `A ∈ ℂ^{d×d}`. Faithful.

---

## 2. Claim-by-claim

### Claim 1 (THEOREM, auxiliary contraction) — **CONFIRMED**

*(1)* `⟨u_x,u_y⟩ = 2√(xy)∫_0^∞e^{-(x+y)s}ds = 2√(xy)/(x+y)`; `‖u_x‖²=1`. Trivially correct;
also confirmed symbolically.

*(2)* `T_λ u_x = λ√(2x)e^{-xs}∫_0^∞e^{-(λ+x)τ}dτ = (λ/(λ+x))u_x`. Confirmed symbolically
(sympy: `T_lam u_x / u_x = lam/(lam+x)`).

*(3)* The Fourier argument. I checked each step:
* Extension by zero: `‖g̃‖_{L²(ℝ)} = ‖g‖_𝓗`. ✓
* `h(τ) = λe^{λτ}1_{τ<0}`, `‖h‖_1 = 1`. `(h*g̃)(s) = ∫_{-∞}^0 λe^{λτ}g̃(s−τ)dτ`; substituting
  `τ = −τ'` gives `∫_0^∞ λe^{-λτ'}g̃(s+τ')dτ'`, and for `s>0`, `s+τ'>0` so `g̃ = g` there.
  Hence `(h*g̃)|_{(0,∞)} = T_λ g`. ✓ **This is the step where a sign or a domain slip would
  hide, and it is right.**
* `ĥ(ξ) = ∫_{-∞}^0 λ e^{(λ−iξ)τ}dτ = λ/(λ−iξ)` (converges because `λ>0`), so
  `1−ĥ = −iξ/(λ−iξ)` and `|1−ĥ| = |ξ|/√(λ²+ξ²) < 1` pointwise. ✓
* Restriction to `(0,∞)` does not increase the `L²` norm, so `‖(I−T_λ)g‖_𝓗 ≤ ‖g̃−h*g̃‖_{L²(ℝ)}`,
  and Plancherel finishes. Strictness: `ξ²/(λ²+ξ²) < 1` pointwise, so the inequality is strict
  unless `ĝ̃ = 0` a.e. ✓

The remark identifying `I−T_λ = ½(I+V)` with `V` the Sz.-Nagy–Foiaş cogenerator also checks
out: `T_λ = λ(λ−G)^{-1}` with `G` the generator of the left-translation (contraction)
semigroup on `L²(0,∞)`, so `I−T_λ = −G(λ−G)^{-1}`, and at `λ=1` this is
`G(G−1)^{-1} = ½(I + (G+1)(G−1)^{-1})`.

I re-derived the two symbolic ingredients myself in sympy, independently of
`symbolic_check.py`:
```
hat h(xi)  = lam/(lam - I*xi)        1 - hat h = -I*xi/(lam - I*xi)
T_lam u_x / u_x = lam/(lam + x)
```
Both match.

*Numerics.* A Nyström discretisation of `I − T_λ` on `(0,80)` with `N = 2500` gives
`‖I−T_{0.05}‖ ≈ 0.99958829 < 1`. **I flag a weakness in the author's corresponding test:**
`verify_proof.py` §S3 reports the *identical* value `0.979948` for `λ = 0.2, 1, 5`. A
discretised `‖I−T_λ‖` cannot be independent of `λ` — their discretisation is dominated by the
grid, so that line of `verify_proof.out` is vacuous as evidence. It is a *weak test*, not a
wrong claim; the statement itself is established by the (correct) Fourier proof and,
independently and exactly, by Claim 1′, which I did verify in exact arithmetic (below).

### Claim 1′ (THEOREM, Pick-matrix identity) — **CONFIRMED**

Algebra:
```
1 − m_i m_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ)) ,
P_ij = 2√(x_ix_j)/(x_i+x_j) · λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ)) = d_i d_j (1 + λ/(x_i+x_j))
```
with `d_i = √(2λx_i)/(x_i+λ)`. Verified symbolically by me (`simplify(lhs−rhs) = 0`) and
independently of the author's `symbolic_check.py`.

`P = Δ(J + λC)Δ` with `J` rank-1 PSD and `C_ij = 1/(x_i+x_j)` a Cauchy matrix
`= ∫_0^∞ e^{-x_is}e^{-x_js}ds ⪰ 0`. Congruence preserves PSD. ✓

**Exact-arithmetic stress test (mine, `claim1b.py`).** Because `Δ` can be astronomically
ill-conditioned when the `x_i` span many decades (the author's own float test reports a
minimum eigenvalue of `−1.3e-11`, i.e. it cannot distinguish PSD from slightly-indefinite),
I redid the PSD test in **exact rational arithmetic** via an exact pivoted `LDLᵀ`, using the
inertia-preserving congruence `P ↦ diag(x^{-1/2}) P diag(x^{-1/2})` so that every entry is
rational:
```
exact-rational PSD failures out of 3000 random (x, λ):   0
adversarial (x_i, λ ∈ {10^-12 … 10^12}) failures out of 500:  0
```
So the `−1.3e-11` in the author's output is pure floating point, not a real violation.

The equivalence claim (`P ⪰ 0` ⟺ `‖Σc_im_iu_i‖ ≤ ‖Σc_iu_i‖`) is correct: expand both sides
in the Gram matrix `Γ_ij = ⟨u_i,u_j⟩`, using `m_i` real. The strictness route via
`C ≻ 0` for distinct `x_i` (standard Cauchy-matrix fact) with merging of coincident `x_i` is
also fine.

*Small note, not a defect:* the parenthetical "*Claim 2 can be proved with no reference to
`L²(0,∞)` operators at all — only the Gram identity is needed*" is true but under-argued as
written; the final step `Σ_k‖η_k‖² ≤ ‖A‖²` then needs the **Schur product theorem**
(`(A†A)∘Γ ⪯ ‖A‖²·I` because `‖A‖²I − A†A ⪰ 0`, `Γ ⪰ 0`, `Γ_ii = 1`). I verified that this
does work, so the claim of a second self-contained proof survives; it just needs one more
sentence in the write-up.

### Claim 2 (THEOREM, the conjecture) — **CONFIRMED**

I walked the proof line by line.

* `B_{ki} = x_i/(x_k+x_i)a_{ki}`: correct given `(S^-[M])_{ki} = x_i/(x_k+x_i)M_{ki}`. ✓
* `G` Hermitian (real symmetric multiplier × Hermitian `D`). ✓
* Identity `(★)`: `⟨v,Gv⟩ = Σ_{ij}\bar v_i (√(x_ix_j)/(x_i+x_j)) (Σ_k \bar B_{ki}B_{kj}) v_j
  = ½Σ_kΣ_{ij}\bar c_i^{(k)}c_j^{(k)}⟨u_i,u_j⟩ = ½Σ_k‖Ψ_k‖²`, with
  `c^{(k)}_i = B_{ki}v_i`. Pure bookkeeping, and it is right. ✓ (Also gives `G ⪰ 0`,
  which is needed to write `‖G‖ = max⟨v,Gv⟩` — the proof does state this.)
* `Ψ_k = (I−T_{x_k})η_k` by Claim 1(2) + linearity. ✓
* **The one step where a bound could silently be lost** is
  `Σ_k‖η_k‖² = ∫_0^∞‖Aω(s)‖²ds ≤ ‖A‖²∫_0^∞‖ω(s)‖²ds = ‖A‖²Σ_i|v_i|²‖u_{x_i}‖² = ‖A‖²`.
  This is correct precisely because `‖ω(s)‖²_{ℂ^d} = Σ_i|v_i|²|u_{x_i}(s)|²` is a *diagonal*
  sum — no Gram cross terms appear, so the log-divergence of `S^-` never enters. This is the
  real content of the proof and it is legitimate.
* Strictness: the case split (`all η_k = 0` ⟹ `‖G‖ = 0`; else some `η_k ≠ 0` and Claim 1(3)
  is strict) is complete, and the sum is finite so strictness survives. ✓

No quantifier slip: `H` is an arbitrary Hermitian matrix, `A` arbitrary, `d` arbitrary; no
genericity, no non-degeneracy, no ordering assumption is used anywhere.

**My independent numerics.**
```
60,000 random instances, d = 2…12, energy spreads 10^-2 … 10^3, five structure classes
(generic complex / rank-1 / Haar unitary / Kwapień 1/(i−j) / Hermitian):
        max ratio = 0.4998661497665022                (excess −1.34e-4)
L-BFGS-B maximisation over (E, A) unconstrained, 25 restarts each:
        d=2  0.49999999988707   d=3  0.49999999893512   d=4  0.49999999853076
        d=5  0.49999999823370   d=6  0.49999997411145   d=8  0.49999999795840
        d=10 0.49999985401488        (every excess NEGATIVE)
Two-level family E=(0,T), A=|1⟩⟨2|:  T=10 → 0.493329546202462 (closed form …463),
        T=100…1000 → 0.500000000000000 to double precision, always from below
H = 0 :  ratio = 0.125000000000000 exactly for d = 3,5,7
60-digit mpmath recheck of the float optimisers (hiprec.py):
        d=2  0.4999999999953332931522854   (1/2 − r = 4.67e-12)
        d=3  0.4999999999207474254569615   (1/2 − r = 7.93e-11)
        d=4  0.4999999991416503180844358   (1/2 − r = 8.58e-10)
        -> the approach to 1/2 is genuine and strictly from below, not a rounding artefact.
```
**The decisive stress test.** I ran the theorem against the *exact configuration GCDK use to
show `S^-` is log-divergent* (`main.tex` line 1937: `H = Σ_{k=-2^n}^{2^n} k|k⟩⟨k|`,
`A = Σ_{i<j} (i−j)^{-1}(|i⟩⟨j| − |j⟩⟨i|)`), at dimensions **far beyond anything the author
tried** (`d = 17, 65, 257, 1025`) and six energy scalings:
```
  d=17   scale 2.0 : ratio 0.2069   with ‖S^-A‖/‖A‖ = 0.798
  d=65   scale 1.0 : ratio 0.2192   with ‖S^-A‖/‖A‖ = 0.942
  d=257  scale 0.5 : ratio 0.2318   with ‖S^-A‖/‖A‖ = 1.131
  d=1025 scale 0.25: ratio 0.2401   with ‖S^-A‖/‖A‖ = 1.338   (…up to 2.13 at scale 10)
```
`‖S^-A‖/‖A‖` grows as advertised (`Ω(log d)`) while the target ratio **stops at ≈0.24 and does
not grow**. This is exactly the behaviour Claim 2 predicts and the sharpest available
falsification test. Nothing violates the bound.

### Claim 3 (THEOREM, optimality) — **CONFIRMED**

`κ(d) ≤ ½` and non-attainment are Claim 2. Lower bound: `d=2`, `H = diag(0,T)`,
`A = |1⟩⟨2|` gives `B_{12} = X/(1+X)`, `D_{22} = X²/(1+X)²`, `G_{22} = ½X²/(1+X)² → ½`.
Checked by hand and numerically. Padding with zeros to larger `d` leaves both sides unchanged
(all of `B`, `D`, `G` remain supported on the same entries). `κ(1) = 1/8` is immediate
(`ν = 0`, `f_G(0) = ½`, `S_c` multiplier `= ½`, so `½·(½)² = 1/8`). ✓

### Claim 4 (THEOREM, rectangular) — **CONFIRMED**

The "verbatim" claim is accurate: in the proof of Claim 2 the row index `k` enters only via
`λ_k` in Claim 1(2), the column indices only via `x_i, x_j`, and the last display becomes
`∫‖Aω(s)‖²_{ℂ^m}ds ≤ ‖A‖²∫‖ω(s)‖²_{ℂ^n}ds`. Nothing used `m=n` or `λ = x`.
Numerically (mine, 20 000 random rectangular instances, `m,n ≤ 7`, `λ,x ∈ 10^{±3}`):
`G ⪰ 0` always, `max ratio = 0.4999981295`. ✓

### Claim 5 (THEOREM, explicit constant in the discriminant corollary) — **CONFIRMED**

*First term.* `Σ_a U_tA^aU_t^† ⊗ conj(U_{t'}A^aU_{t'}^†) = (U_t⊗conj(U_{t'}))𝗧(U_t⊗conj(U_{t'}))^†`
uses only that entrywise conjugation is multiplicative in a fixed basis and that
`conj(U^†) = conj(U)^†`; both are true, and the basis in which `conj` is taken (the paper says
computational) is irrelevant. `∫dt/cosh(2πt) = 1/2` (verified symbolically), so `(∫p)² = ¼`. ✓
This reproduces exactly the paper's own `¼‖𝗧‖`.

*Second term.* The dilation `G = Σ_a|a⟩⟨a_0|⊗A^a` with `Ĥ = I_𝒜⊗H` is the paper's own
(`main.tex`, corollary proof). `G†G = |a_0⟩⟨a_0|⊗𝒯†[I]`, so `‖G†G‖ = ‖𝒯†[I]‖`; and because
the Bohr multipliers of `Ĥ` depend on the index pair only through `(E_i,E_j)`,
`S^{[f]}_{Ĥ} = id_𝒜 ⊗ S^{[f]}_H` blockwise, giving
`(S^-_Ĥ[G])†S^-_Ĥ[G] = |a_0⟩⟨a_0|⊗D` and `S_{c,Ĥ}[·] = |a_0⟩⟨a_0|⊗S_c[D]`. Claim 2 on the
enlarged space then gives `‖S_c[D]‖ ≤ ½‖𝒯†[I]‖`. ✓ Triangle inequality finishes. ✓

Numerics (mine, 4000 random CP maps with `≤4` Kraus operators, `d ≤ 6`):
`min slack (rhs − lhs) = 1.056 > 0`; and the core intermediate bound
`max ‖S_c[D]‖/‖𝒯†[I]‖ = 0.4425 ≤ ½`. ✓

*Two cosmetic slips in the surrounding remarks (not in the theorem):*
1. "*The published version ... with an implied constant `≈722` on the second term. Claim 5
   replaces it by `1`.*" The published coefficient of `‖𝒯†[I]‖` in `‖𝗗‖` is `2×722 ≈ 1444`
   (there are two `S_c[D]` terms), not `722`. The factor-2 is applied consistently in
   `published_constant.out` ("improvement factor ≥ 1444×") but not in the Claim 5 remark.
2. The `≈722` itself: I reproduced it exactly (`46.3058 × 15.5880 = 721.82`; literal `c=1`
   reading `→ 1243.7`). But note the outer factor `15.588` uses
   `‖S^±‖ ≤ 1 + ln(|ℓ|+2)/π` read straight off `cor:concreteBounds`, which is literally a
   bound on `‖S^{[f̂_G]}‖` with `f̂_G(ν) = −½tanh(ν/4)`, and `S^- = ½I + S^{[f̂_G]}`; a
   pedant would add `½`, pushing `722 → ~1000`. Since this is an *upper* bound on the
   published constant used only for a "how much better" comparison, it does not matter — but
   the paper should say which reading it takes.

### Claim 6 (COUNTEREXAMPLE + NUMERICS, Metropolis) — **CONFIRMED (object), framing overstated**

**(b) The exact `2×2` witness is real.** With `x = (1,4)`, `A = (1/√2)[[1,−1],[1,1]]` (a
rotation, so `‖A†A‖ = 1`) and `(S^M[A])_{ki} = min(1, x_i/x_k)a_{ki}` (correct reading of
`√γ_M(ν) = min(1,e^{-ν/2})` with `ν = E_k − E_i`):
```
S^M[A] = (1/√2)[[1,−1],[1/4,1]]
D      = [[17/32, −3/8], [−3/8, 1]]
S_c[D] = [[17/64, −3/20], [−3/20, 1/2]]
λ_max  = 49/128 + 3√1649/640 = 0.5731619422273151816 > 1/2
```
I redid this **in exact rational arithmetic**, from the tex definitions, with my own code
(`Fraction`, no sympy, no reuse of `metropolis_witness.py`):
```
D      = [[17/32, -3/8], [-3/8, 1]]           (matches)
S_c[D] = [[17/64, -3/20], [-3/20, 1/2]]       (matches)
trace = 49/64, det = 353/3200
discriminant/4 = 14841/409600 == 9*1649/640^2   -> TRUE  (so √disc/2 = 3√1649/640 exactly)
λ_max = 0.5731619422273152 ,  exceeds 1/2 by 0.0731619422273152
A orthogonal: A2^T A2 = 2I  ->  ||A†A|| = 1
```
The closed form is exactly right and the counterexample **does what it claims**.

**(a) The Pick criterion does fail for Metropolis.** `x = (2,½)`, `λ = 1` gives
`P = [[0,0.4],[0.4,0.75]]`, eigenvalues `−0.17329, 0.92329`. Correct arithmetic. One nitpick:
`λ = 1 ∉ {2, ½}`, whereas in the square application `λ` ranges over the *same* set as the
`x_i`. The example therefore does not literally live in the square case — but taking `λ = 2`
(i.e. `k=1`) gives `m = (1, 1/4)`, `P_{11} = 0`, `P_{12} = 0.6 ≠ 0`, still not PSD, so the
conclusion stands.

**Framing.** §0 says: "*the analogous statement for the Metropolis weights, which GCDK assert
holds 'by a similar argument', is **false** with the constant `1/2`*". What GCDK assert
(line 2168) is the `O(·)` statement, not `1/2`; their conjecture sentence (line 2170) is
explicitly about `S^-`. So nothing GCDK wrote is contradicted. The audition *does* say this
in the body ("This does not contradict GCDK's Lemma"), so the report is internally honest,
but the executive-summary sentence reads as though a published assertion had been refuted.
**Recommend rewording** before this goes into a paper.

**The normalisation caveat is the substantive weakness of Claim 6**, and the author flags it:
the identity `S_c = ρ^{-1/4}S^-ρ^{1/4}` is Glauber-specific; the `γ`-consistent outer map is
`S_c^{[γ]} = ρ^{-1/4}S^{[√γ]}ρ^{1/4}`, with multiplier `e^{-|ν|/4}` for Metropolis, whose
value at `ν=0` is `1` rather than `1/2`. Under that reading the natural comparison constant is
`2`, and the author's own `metropolis2.out` reports `sup ≈ 1.09` for `d=2` — i.e. *below* the
naturally-normalised threshold. So the slogan "`1/2` is a genuinely Glauber-specific number"
is supported only for the literal reading of the remark. That is the reading GCDK's sentence
actually licenses, so I let the claim stand, but a referee of the eventual paper will press on
this and the paper must lead with the caveat, not bury it.

**A numerical-hygiene point I found in the author's own output.** In `metropolis2.out` the
"two independent implementations" cross-check *disagrees* for variant `Mb`:
`0.9026199631` vs `0.9011490292` (≈`1.5e-3`), whereas variants `G` and `Ma` agree to `1e-10`.
The cause is benign and I confirmed it: variant `Mb`'s outer multiplier `e^{-|ν|/4}` has
time-domain kernel `(1/π)(¼)/(t²+1/16)`, a Poisson kernel with `1/t²` tails, so truncating the
quadrature at `T = 60` loses `≈ (1/(4π))·(2/60) ≈ 2.7e-3` of mass — exactly the observed
discrepancy. Not an error, but it means every `Mb` number in that file carries a `~10^{-3}`
systematic bias. The audition's blanket sentence "*two fully independent implementations …
agree to ≤ 2·10⁻¹²*" is scoped to `core.py`/Glauber and is therefore fine as written; the `Mb`
numbers (which are only reported, not claimed) should carry an error bar.

---

## 2b. Audit of the author's own scripts and `.out` files

I re-ran the scripts. Several of the recorded outputs are **incomplete or inconsistent**, and
the report's §5 table describes them as if they had all completed. None of this touches
Claims 1–5 (which are theorems), but it needs cleaning up before the report is used as
evidence for anything.

| finding | detail | consequence |
|---|---|---|
| `kill_test.out` is **truncated** | only 30 lines; the per-dimension search stops after `d = 3`. Re-running `kill_test.py` myself, it is simply very slow (quadrature-heavy) and was evidently killed. | The §5 table claims this script establishes "`d ≤ 8` … sup `= 0.5`". The recorded evidence covers `d = 2, 3` only. `kill_test2.out` does cover `d = 2…7`. Fix the table. |
| the "independent implementation" cross-check does **not** cover the extremal regime | `kill_test.out` §1 prints `cross-check v2 [nan if spread>60]: nan` at the maximisers (spreads `24 282` and `280`). | The audition's §1 bullet "two fully independent implementations … agree to `≤2·10⁻¹²`" is true only for moderate spreads. Stated accurately in §5, loosely in §1. |
| `metropolis.py` **crashed** | it ends with `numpy.linalg.LinAlgError: SVD did not converge` at `d = 4`, after ~70 LAPACK `DLASCL` errors and overflow warnings. It never reached `d = 4`. | The §5 table lists it without caveat. The `d ≤ 3` numbers it printed are still usable; nothing in Claim 6 depends on it. |
| **inconsistent `d = 3` Metropolis suprema** | `metropolis.out` reports `0.602384702909`; `metropolis2.out` reports `0.5840819346` for the same quantity (variant `Ma`). | Neither number is claimed in the report (only `d = 2` is), so no claim is affected — but two of the author's own runs disagree by `0.018`, which means at least one search is under-converged. Should be resolved before the "is `sup_d` finite?" discussion in §6 is written up. |
| variant `Mb` quadrature carries a `~10⁻³` bias | `metropolis2.out` cross-check: `0.9026199631` vs `0.9011490292`. | Benign and explained: `Mb`'s outer multiplier `e^{-|ν|/4}` has time kernel `(1/π)(¼)/(t²+1/16)`, a Poisson kernel with `1/t²` tails; truncating at `T = 60` loses `≈(1/4π)(2/60) ≈ 2.7e-3`, exactly the gap. I verified this diagnosis. `Mb` numbers need an error bar. |
| `verify_proof.py` §S3 is vacuous | `‖I−T_λ‖` reported as `0.979948` for all three `λ`. | See Claim 1 above. |
| `verify_proof.py` §S3′ float PSD test is inconclusive | reports min normalised eigenvalue `−1.265e-11`. | I replaced it with an exact rational test: 0 failures in 3500 samples including `10^{±12}` dynamic range. |
| §1 prose is stale | "Runs for `d = 7,8,10` were still executing"; `kill_test2.out` now shows `d=7 → 0.49999999999997`. | Cosmetic. |

I independently reproduced the Metropolis Pick-failure statistic with my own seed:
not-PSD in `11792/20000` random `(x,λ)`, and in `14209/20000` when `λ` is constrained to lie in
`{x_i}` (the situation that actually arises in the square case) — so the author's `1207/2000`
is of the right order and the criterion genuinely fails in-range.

---

## 3. Overall logic: does this constitute the claimed progress?

Yes, conditional on Claims 1–3, which I have checked.

* The conjecture as stated in the source tex is `‖S_c[(S^-[A])†S^-[A]]‖ ≤ ½‖A†A‖` for every
  `A ∈ ℂ^{d×d}`. Claim 2 proves exactly this, for every Hermitian `H` and every `d`.
* Claim 3 shows `½` cannot be improved, so "sharp constant" is justified.
* The improvement over the published bound is real: the published proof yields an explicit
  constant of order `10³` (I reproduced `721.8`), and the dossier's "`≈46`" is only the inner
  factor `(1 + e^{1/4}/(1−e^{-1/4}))² = 46.31` — the audition is right to correct the dossier
  here.
* Claim 5 converts the constant into the downstream statement (`‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖`),
  which is the form the paper actually needs.
* The one piece of the "path to 10 pages" that is genuinely unfinished (§8 row 5: which of
  GCDK's complexity statements carry the constant) is correctly labelled as unfinished.

The proof is short and I found no gap. It is also, in my judgement, the *right* proof: the
Laplace/Gram factorisation isolates precisely why the log-divergence of `S^-` (GCDK's own
`Ω(log d)` example at line 1937) does not obstruct the `1/2` — the `‖ω(s)‖²` step is diagonal.

## 4. Residual risks / what I could NOT verify

1. **Openness.** WebSearch is exhausted in my session too ("200 of 200"). I ran an alphaXiv
   discovery query (`2405.20322`, "discriminant matrix", "sharp constant", "triangular
   truncation", recency-weighted) and it returned only the source paper itself. So I can
   corroborate the author's negative result but not strengthen it. The strongest available
   evidence remains that the conjecture sentence is present verbatim in the local v2 tex
   (mtime 2026-01-23). **Residual risk: low but real.** UNVERIFIABLE by me.
2. **Stale prose.** §1 says runs for `d = 7,8,10` "were still executing"; `kill_test2.out` now
   contains `d=7 → 0.49999999999997`. Harmless, but the report should be re-synced with its
   own outputs before submission.
3. **`d = 2` Metropolis supremum `0.5842167…`.** Two of the author's runs give
   `0.584216734920` (`metropolis_d2`) and `0.5842167144` (`metropolis2`); they agree to 8
   digits, which is all the report claims. My own independent Nelder–Mead + L-BFGS-B search
   over `(T, θ, phases)` and over unconstrained complex `2×2` reproduces the same value. It is
   correctly labelled "numerical", not a theorem. Whether `sup_d` is finite remains open, as
   stated.

---

## 5. Raw referee output

```
--- indep.py (setup fidelity) ---
Sc multiplier vs adaptive quadrature ratio: 0.27884719911313033 0.27884719911313033 diff 0.0
max|rho^{-1/4}S^-rho^{1/4} - S_c| = 2.482534153247273e-16
max|S^+ + S^- - A| = 3.1401849173675503e-16

--- claim1b.py (exact rational Pick PSD) ---
exact-rational PSD failures out of 3000: 0
adversarial exact PSD failures out of 500: 0

--- claim1d.py (symbolic ingredients of Claim 1, independent of symbolic_check.py) ---
Pick closed form  simplify(lhs-rhs) = 0
hat h = lam/(lam - I*xi)   ;  1 - hat h = -I*xi/(lam - I*xi)
T_lam u_x / u_x = lam/(lam + x)
||I-T_lam|| (Nystrom, S=80, N=2500):
   lam=0.05 -> 0.99958829 ;  lam=0.2 -> 0.99830520 ;  lam=1.0 -> 0.99090143
   (all < 1, and properly lam-dependent; contrast: verify_proof.out reports the identical
    0.979948 for lam = 0.2, 1, 5 alike, which cannot be a faithful discretisation)

--- stress2.py (60k random + L-BFGS-B, my seeds) ---
random sweep (60k) max ratio: 0.4998661497665022  excess: -1.34e-4
  d=2  0.49999999988707    d=3  0.49999999893512    d=4  0.49999999853076
  d=5  0.49999999823370    d=6  0.49999997411145    d=8  0.49999999795840
  d=10 0.49999985401488
  T=10: 0.493329546202462 (closed form 0.493329546202463) ; T=100..1000: 0.5 from below
  H=0, d=3,5,7: 0.125000000000000

--- hiprec.py (60-digit mpmath recheck at the float optimisers) ---
d=2: 0.4999999999953332931522854   1/2 - r = 4.666706848e-12
d=3: 0.4999999999207474254569615   1/2 - r = 7.925257454e-11
d=4: 0.4999999991416503180844358   1/2 - r = 8.583496819e-10

--- kwapien.py (GCDK's own log-divergent configuration, d up to 1025) ---
  d=17   scale 2.0 : ratio 0.206853   ||S^-A||/||A|| = 0.7976
  d=65   scale 1.0 : ratio 0.219189   ||S^-A||/||A|| = 0.9417
  d=257  scale 0.5 : ratio 0.231806   ||S^-A||/||A|| = 1.1310
  d=1025 scale 0.25: ratio 0.240145   ||S^-A||/||A|| = 1.3377
  d=1025 scale 10.0: ratio 0.100822   ||S^-A||/||A|| = 2.1285
  -> ||S^-A||/||A|| grows with d; the target ratio does not.

--- exact rational verification of the Metropolis counterexample (mine) ---
D = [[17/32, -3/8], [-3/8, 1]] ; S_c[D] = [[17/64, -3/20], [-3/20, 1/2]]
trace 49/64  det 353/3200  ;  disc/4 = 14841/409600 == 9*1649/640^2  -> True
lambda_max = 0.5731619422273152 ; exceeds 1/2 by 0.0731619422273152

--- Metropolis Pick-failure rate, my seed ---
NOT PSD in 11792/20000 random (x, lam)
NOT PSD in 14209/20000 with lam constrained to {x_i}  (the square-case situation)

--- claim5.py (Claims 4 and 5) ---
Claim 5: min slack (rhs-lhs) over 4000 random CP maps: 1.055971570525824
Claim 5 core: max ||S_c[D]||/||T^dag[I]|| (must be <= 1/2): 0.44248996906168486
Claim 4: max ratio over 20000 random rectangular instances: 0.4999981295145494

--- published constant, recomputed by me ---
e^{1/4}/(1-e^{-1/4}) = 5.80483708087554 ; inner (1+.)^2 = 46.30580769725874
outer sum (1+ln(|l|+2)/pi reading)  = 15.588045921639207  -> total 721.8170568234635
outer sum (literal (ln(|l|+2)+1))   = 26.85795705526576   -> total 1243.6793945423701
```

---

## 6. Summary table

| # | claim | verdict |
|---|---|---|
| 1 | auxiliary contraction `‖I − T_λ‖ ≤ 1` on `L²(0,∞)`, strict on nonzero vectors | **CONFIRMED** |
| 1′ | Pick-matrix identity `(1−m_im_j)Γ_ij = d_id_j(1+λ/(x_i+x_j))`, `P ⪰ 0` | **CONFIRMED** (also in exact rational arithmetic) |
| 2 | `‖S_c[(S^-[A])†S^-[A]]‖ ≤ ½‖A†A‖`, strict for `A ≠ 0` — **the GCDK conjecture** | **CONFIRMED** |
| 3 | `κ(d) = 1/2` for `d ≥ 2`, not attained; `κ(1) = 1/8` | **CONFIRMED** |
| 4 | rectangular / two-Hamiltonian version | **CONFIRMED** |
| 5 | `‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖` | **CONFIRMED** (two cosmetic slips in the surrounding comparison remark) |
| 6 | exact `2×2` Metropolis counterexample, value `49/128 + 3√1649/640 > 1/2` | **CONFIRMED** as an object; §0's framing ("GCDK assert … is false") overstates what GCDK wrote, and the normalisation caveat must be led with, not buried |
| — | openness (no one has resolved the conjecture) | **UNVERIFIABLE** by me — WebSearch budget exhausted; alphaXiv discovery returns only the source paper; the v2 tex still contains the conjecture |

**Recommendation.** The headline stands. Fix: (i) the §0 Metropolis sentence, (ii) the stale
§1/§5 descriptions of which scripts completed, (iii) the two constant-comparison slips in
Claim 5's remark, (iv) replace the `verify_proof.py` §S3/§S3′ tests with the exact
(rational / symbolic) versions, since as recorded they carry no information. Add the sentence
about the Schur product theorem to make Claim 1′'s "no `L²` needed" route airtight.
