# Hostile referee report — `gibbs-mixing-3` (FINAL dossier, refute pass 2)

**Target.** `campaign/attempts/gibbs-mixing-3/final.md` (931 lines, mtime 2026‑07‑31 05:14),
scripts in the same directory.
**Ground truth.** `campaign/literature/gibbs-mixing/2405.20322/main.tex` (v2, mtime 2026‑01‑23),
plus live arXiv / Semantic Scholar / alphaXiv probes run by me on 2026‑07‑31.
**Prior reviews** (`gibbs-mixing-3_refute_{1,2}.md`) were read **last**, after all of my own
work below was complete, so nothing here is anchored on them.

**Tooling.** Everything is my own code, written from the tex definitions, in
`/tmp/claude-1000/.../scratchpad/ref/` — `indep.py` (the `S`, `S^±`, `S_c` dictionary rebuilt
from `main.tex` l. 805–809 / 869 / 591 / 1060, cross-checked against adaptive quadrature of
`∫A(t)/cosh(2πt)dt`), `attack2.py` (adversarial search), `exact.py` (sympy + exact `Fraction`
/ charpoly-inertia), `consts.py` (published-constant readings), `disc.py` (independent exact
construction of `𝗗` on the doubled space), `cp.py` (random CP maps), `metro.py`
(overflow-free Metropolis suprema, fresh seeds). I did **not** import `core.py` or any of the
author's modules.

---

## Bottom line

**The mathematics is right and the headline theorem stands.** Theorem 2 — the GCDK conjecture
`‖S_c[(S^-[A])†S^-[A]]‖ ≤ ½‖A†A‖`, strict for `A ≠ 0` — is correct, the proof is correct line
by line in its *new* elementary form (Lemma 1 + Lemma 2 + Schur), Theorems 3, 4, 5, 8, 9 and
Corollary 6 are correct, and I could not break any of them with 10⁵ adversarial instances,
fresh-seed optimisation to `d = 12`, exact rational arithmetic, or an independent
doubled-space reconstruction of the discriminant. The conjecture is genuinely still open in
the literature: I re-confirmed independently that arXiv 2405.20322 has exactly two versions
and no v3, that the conjecture sentence is present verbatim, and that no citing paper touches
`lem:ADiscBound`.

**But I would not sign the paper as framed, and I would not sign §0 as written.** Three
findings are load-bearing:

1. **The dossier's own "closest call" paper refutes the dossier's characterisation of it, and
   partially undercuts §4.5/§4.7 and the abstract.** `2604.22996` (Leng–Jiang–Lin, 24 Apr
   2026) *does* cite arXiv:2405.20322 (ref [26], cited twice in the introduction), *does*
   discuss block-encoding subnormalisation (Remark 8, Thm 12), and *lowers* rather than raises
   the value of a sharp norm bound on the parent Hamiltonian — because its algorithm never
   block-encodes `𝗗` at all. It prepares `|√ρ⟩` in `O(√(J/Δ)·log(1/ε))` queries with an
   `O(√J)`-subnormalised block-encoding of a **first-order factor** `B` with `Ĥ = B†B`. All
   three of the dossier's assertions about that paper are false, and its existence makes
   Theorem 7(3) ("in every route the query cost is **linear in `α`**") false as stated and the
   abstract's "the certified query cost of **every** QSVT/QPE/adiabatic route … by a factor
   `1.5·10³`" and "`Õ(n log n) → Θ(n)`" unsafe.
2. **§4.3's constant-reading decision is wrong on the source.** The dossier says the extra `½`
   in reading R2 is "mandatory" because `cor:concreteBounds` bounds `‖S^{[f̂_G]}‖`, not
   `‖S^±‖`. But GCDK bound `‖S^±‖_{∞→∞}` **directly**, with coefficient `1` and the *smaller*
   log, at `prop:TruncatedIntegral` (l. 1971 ff.): `‖S^±‖_{∞→∞} ∈ [½, 1+(1/π)ln(1+‖H‖/2)]`,
   and they use exactly that at l. 1407. Feeding the paper's own bound through the appendix
   chain gives `C_pub ≈ 648`, **below the whole stated range `722–1244`**, and the headline
   relative-gap improvement drops from `1.54·10³` to `1.04·10³`.
3. **The openness sweep is not quite the artefact it claims to be.** Semantic Scholar returns
   **50** citing papers today, not the 47 the dossier reports; the dossier's explanation of the
   47-vs-50 gap ("Semantic Scholar's own de-duplication") is a post-hoc rationalisation of a
   number I cannot reproduce. The *verdict* (open) survives — I verified it four independent
   ways — but the evidence row as written is not reliable, and there is no saved raw artefact
   for any of §0.

Plus a cluster of smaller defects, several of them in exactly the "what changed" rows the
dossier flags as fixed (§9 items 8 and 12 in particular).

---

## 1. Faithfulness of the setup — CONFIRMED, independently

I rebuilt the dictionary from the tex with no reference to the dossier's code
(`indep.py`), then checked every citation.

| dossier claim | tex | verdict |
|---|---|---|
| `A_ν := Σ_{E_i−E_j=ν} Π_i A Π_j` (l. 805–809) | `eq:EnergyDiffDecomposition`, l. 808–809 verbatim | ✓ |
| `S[A]=Σ_ν ½tanh(ν/4)A_ν`, `S^± = A/2 ± S[A]` (l. 869) | `eq:CS`, l. 869 verbatim | ✓ |
| `S^-: A ↦ A/2 − S[A]` (l. 591) | `eq:SMDefIntro`, l. 591 verbatim | ✓ |
| `f_G(ν)=1/(1+e^{ν/2})=½−½tanh(ν/4)`, `S^{[f_G]}=S^-` (l. 1053) | l. 1053 verbatim | ✓ |
| `S_c=ρ^{-1/4}S^-ρ^{1/4}=ρ^{1/4}S^+ρ^{-1/4}=Σ_ν A_ν/(2cosh(ν/4))=∫A(t)/cosh(2πt)dt` (l. 1060, `eq:ScConjs` l. 2076) | l. 1060–1063 and l. 2075–2076 verbatim | ✓ |
| conjecture at l. 2170 | verbatim, including `\frac12` | ✓ |
| `A_ν` glossary at l. 1728 | verbatim | ✓ |
| discriminant `𝗗 = ΣS_c[A^a]⊗conj(S_c[A^a]) − S_c[D]⊗I − I⊗conj(S_c[D])` | l. 2060–2062 and the Corollary proof at l. 2176 | ✓ |
| Metropolis remark "a similar argument … replace `S^-` by `S^{[√γ_M]}`" (l. 2168) | l. 2168 verbatim | ✓ |
| `γ_M(ν)=min(1,e^{-ν})` (`cor:concreteBounds`) | l. 1882 verbatim | ✓ |
| dilation `G=Σ_a|a⟩⟨a_0|⊗A^a`, `Ĥ = I_𝒜⊗H` (l. 2184) | l. 2184 verbatim | ✓ |
| GCDK `Ω(log d)` witness at l. 1937 | l. 1936–1937 verbatim (`H=Σ_{k=-2ⁿ}^{2ⁿ}k|k⟩⟨k|`, `A=Σ_{i<j}(i−j)^{-1}(|i⟩⟨j|−|j⟩⟨i|)`) | ✓ |
| Szegedy open problem at l. 692–695 | l. 690–696 | ✓ |
| `s := 1+(1/π)ln(1+β‖H‖/2)` (§4.7(3)) | l. 1401 **verbatim** — this is a real quotation, not a reconstruction | ✓ |
| `‖𝗗‖ = ‖A‖` informal claim at l. 1091 | l. 1091 verbatim | ✓ |
| `lem:ADiscBound` cited at exactly l. 2170 and l. 2184; `apx:DiscNormBound` cited once at l. 1091 | exhaustive grep reproduces this **exactly** | ✓ |
| spectral-gap theorems do **not** use `lem:ADiscBound` | confirmed: `sec:spectral_gap` runs through `prop:TruncatedIntegral` + Michalakis–Zwolak (l. 1409–1420) | ✓ |

My numerical fidelity checks (`indep.py`):

```
S_c multiplier vs adaptive quadrature of ∫A(t)/cosh(2πt)dt : max |diff| = 4.4e-14
S^- vs ρ^{1/4} S_c ρ^{-1/4}                                : max |diff| = 7.0e-16
S^+ + S^- − I                                              : 2.5e-16
S[A]† + S[A†]                                              : 0.0   (exact)
H = 0, d = 1                                               : ratio = 0.125 exactly
```

One tiny citation slip: `eq:ScD` is at l. 1076–1079 (label on l. 1079), not "l. 1078–1083".
Immaterial.

---

## 2. THEOREMS, line by line

### Lemma 1 (Cauchy/Gram) — **CONFIRMED**

`C_{ij}=1/(x_i+x_j) ⪰ 0` by the Cauchy determinant formula (all leading principal minors
`> 0` for distinct positive nodes, then a limit); congruence by `diag(√x)` gives `Γ ⪰ 0`;
`Γ_{ii}=2x_i/(2x_i)=1`. Correct, and the parenthetical Gram proof
`C_{ij}=∫_0^∞e^{-x_is}e^{-x_js}ds` is correct too. The "strictness needs the determinant
route" remark is right (the Gram route needs linear independence of the exponentials, which is
the same fact).

### Lemma 2 (Pick identity) — **CONFIRMED, exactly**

`1−m_im_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))` ✓, so with `d_i=√(2λx_i)/(x_i+λ)`,
`P_{ij}=d_id_j(1+λ/(x_i+x_j))`, i.e. `P=Δ(J+λC)Δ`. `J ⪰ 0` rank one, `C ⪰ 0`, `C ≻ 0` for
distinct nodes ⟹ `P ≻ 0`. My independent checks:

```
X1  sympy simplify(P − Δ(J+λC)Δ) = 0 for free positive symbols, n = 2,3,4,5   → True (all)
X2  exact-rational inertia (charpoly sign test over ℚ) on Q_ij = 2(1−m_i m_j)/(x_i+x_j),
    1500 samples, n ≤ 6, x_i and λ drawn over 10^{±3}, 10^{±12}, 10^{±24}      → 0 PSD failures
```

Note the congruence `P ↦ diag(x^{-1/2})P diag(x^{-1/2})` really does rationalise every entry;
the dossier's X2 is a sound design and I reproduce its conclusion with a different exact test
(characteristic-polynomial sign alternation rather than `LDLᵀ`).

### Theorem 2 (the GCDK conjecture) — **CONFIRMED**

I audited every step of the *new* elementary proof (this is the material that changed since
the audition, so I was maximally hostile here).

* `B_{ki}=m^{(k)}_i a_{ki}` with `m^{(k)}_i = x_i/(x_k+x_i)`: correct, because
  `(S^-[M])_{ki}=x_i/(x_k+x_i)M_{ki}` with `ν=E_k−E_i` and `e^{ν/2}=x_k/x_i`. ✓
* `G_{ij}=½Γ_{ij}D_{ij}` since the `S_c` multiplier is `√(x_ix_j)/(x_i+x_j)=½Γ_{ij}`. ✓
* **(★)** `⟨v,Gv⟩ = ½Σ_kΣ_{ij}\overline{c^{(k)}_i}Γ_{ij}c^{(k)}_j`: pure re-indexing of the
  double sum, and it is right. It also delivers `G ⪰ 0`, which is *needed* to write
  `‖G‖=max⟨v,Gv⟩`; the dossier states this. ✓
* **Step 1**: `c^{(k)}=diag(m^{(k)})e^{(k)}` with `m^{(k)}` exactly Lemma 2's `m` at `λ=x_k`.
  This is the one clever step: the row index becomes the Pick parameter, the column index the
  node. It is correct. ✓
* **Step 2 (Schur)**: `Σ_k⟨e^{(k)},Γe^{(k)}⟩ = ⟨v,((A†A)∘Γ)v⟩`, and
  `(‖A‖²I−A†A)∘Γ ⪰ 0` by Schur, so `(A†A)∘Γ ⪯ ‖A‖²(I∘Γ) = ‖A‖²I` using `Γ_{ii}=1`. Correct,
  and the `Γ_{ii}=1` normalisation is exactly what makes it work. This is the step referee 2
  flagged as missing at audition; it is now present and it is right. I checked it is also
  *tight*: over 4 000 random `(E,A)` with `‖A‖=1`, `max λ_max((A†A)∘Γ) = 0.999999891`.
* **Strictness**: the merge-by-distinct-`x` argument is complete and correct.
  `⟨w,Γw⟩=⟨ŵ,Γ̂ŵ⟩` because `Γ` depends on `(i,j)` only through `(x_i,x_j)`;
  `\widehat{diag(m^{(k)})w}=diag(m̂^{(k)})ŵ` for the same reason; both cases close.
  In case 1 the conclusion `0 < ½‖A†A‖` uses `A ≠ 0`, which is the hypothesis. ✓
* No genericity, no non-degeneracy, no ordering, no `d < ∞` beyond finiteness of sums. The
  `H ↦ −H` convention remark is correct (`x ↦ 1/x` leaves `Γ` invariant and swaps the two
  `S^∓` multipliers), and since the theorem quantifies over all Hermitian `H` it covers both.

**My independent falsification attempts.** `attack2.py`, seed `0xC0FFEE`, definitions from the
tex, 7 `A`-families × 6 `E`-families (generic complex, Haar unitary, rank one, sparse, Kwapień
`1/(i−j)`, Hermitian, single-entry; Gaussian, degenerate, ladder, huge-spread `10^{3.2}`,
tiny-spread `10^{-8}`, forced-coincidence spectra), `d ≤ 8`:

```
seed 0xC0FFEE  : N = 120 000 evaluated, max ratio = 0.500000000000000, violations = 0
                 (worst instance: d=4, sparse A, spread ~10^3 — i.e. the known extremal family)
seed 0xBADC0DE : N = 100 000 evaluated, max ratio = 0.500000000000000, violations = 0
seed 0xFEED    : N =  60 000 evaluated, max ratio = 0.500000000000000, violations = 0
seed 0xFEEDFACE: N =  25 000 evaluated, max ratio = 0.500000000000000, violations = 0
                                    ---- 305 000 instances, zero violations ----
```

Plus fresh-seed L‑BFGS‑B + Nelder–Mead maximisation over `(E,A)` per dimension
(unconstrained `E ∈ ℝ^d`, unconstrained complex `A`, 4 energy scales, restarts + polish):

```
  d=  2  max ratio = 0.499999999999998   excess = -2.442e-15
  d=  3  max ratio = 0.500000000000000   excess = +3.331e-16
  d=  4  max ratio = 0.499999999999933   excess = -6.650e-14
  d=  5  max ratio = 0.500000000000001   excess = +5.551e-16
  d=  6  max ratio = 0.499999999999370   excess = -6.299e-13
  d=  8  max ratio = 0.499999999999996   excess = -3.608e-15
  d= 10  max ratio = 0.499999999984143   excess = -1.586e-11
  d= 12  max ratio = 0.499999999461841   excess = -5.382e-10
```

(every positive excess is `≤ +5.6·10^{-16}`, i.e. one ulp)

and a 60-digit `mpmath` recheck of the extremal two-level family, which shows the approach is
genuinely from below and not a rounding artefact:

```
  T =  10 : 0.4933295462024624947633197   1/2 − r = 6.67e-3
  T =  50 : 0.4999999999861120561353253   1/2 − r = 1.39e-11
  T = 100 : 0.4999999999999999999998071   1/2 − r = 1.93e-22
  T = 200 : 0.5 to 44 digits              1/2 − r = 3.72e-44
```

Nothing exceeds `½` outside float noise. Combined with the two prior referees' 110 000
instances and my 120 000, the numerical record is as strong as it can usefully get — and, more
to the point, the theorem is *proved*, so the numerics are a formality.

### Theorem 3 (`κ(d)=½`, optimal, not attained; `κ(1)=1/8`) — **CONFIRMED**

`x=(1,X)`, `A=|1⟩⟨2|`: `B_{12}=X/(1+X)`, `D_{22}=X²/(1+X)²`, `G_{22}=½X²/(1+X)²`.
Sympy: `T=10 → 0.493329546202462` (dossier `0.493329546202`, ✓); `lim_{T→∞} = 1/2` exactly.
Zero-padding for `d>2` leaves `B, D, G` on the same support, so both sides are unchanged ✓.
`d=1`: `S^-` and `S_c` are both `×½`, giving `½·(½)²=1/8` ✓ (my numerics: `0.125` exactly).
Non-attainment is Theorem 2's strictness ✓.

### Theorem 4 (rectangular) — **CONFIRMED**

The proof really is verbatim: `k` enters only as `λ_k` in Lemma 2, the column indices only via
`x_i,x_j` in `Γ`, and `‖A‖²I_n − A†A ⪰ 0` holds for rectangular `A`. Nothing uses `m=n` or
`λ ∈ {x_i}`. ✓

### §2.4 Lemma 1′ (the `L²(0,∞)` route) — **CONFIRMED**

`‖u_x‖=1`, `⟨u_x,u_y⟩=2√(xy)/(x+y)`, `T_λu_x=(λ/(λ+x))u_x` ✓. The convolution identification
`(h*g̃)|_{(0,∞)}=T_λg` with `h(τ)=λe^{λτ}1_{τ<0}` is the step where a sign slip would hide, and
it is right; `ĥ=λ/(λ−iξ)`, `|1−ĥ|=|ξ|/√(λ²+ξ²)<1` pointwise, Plancherel + strict pointwise
inequality gives strictness. The Sz.-Nagy–Foiaş remark is correct and unused. It is right that
Lemma 2 makes this logically redundant.

### Theorem 5 (`‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖`) — **CONFIRMED**

* First term: `Σ_a U_tA^aU_t† ⊗ conj(U_{t'}A^aU_{t'}†) = (U_t⊗conj(U_{t'}))𝗧(·)†` ✓, and
  `∫_ℝ sech(2πt)dt = ½` ✓, so `(∫p)² = ¼`. This is **GCDK's own step** (l. 2180–2182), which
  the dossier does not quite say out loud; only the `½` is new.
* Second term: the dilation is GCDK's own (l. 2184); `G†G = |a_0⟩⟨a_0|⊗𝒯†[I]`,
  `S^-_{Ĥ}=I_𝒜⊗S^-_H` because the Bohr multipliers of `I_𝒜⊗H` depend only on `(E_i,E_j)`,
  hence `(S^-_Ĥ[G])†S^-_Ĥ[G]=|a_0⟩⟨a_0|⊗D` and Theorem 2 on `ℂ^{|𝒜|}⊗ℂ^d` gives
  `‖S_c[D]‖ ≤ ½‖𝒯†[I]‖`. ✓ (Theorem 2, not Theorem 4, is the right tool here since `G` is
  square — the dossier gets this right.)
* Triangle inequality closes it ✓.

My numerics (`cp.py`, 6 000 random CP maps, `d ≤ 7`, up to 6 Kraus operators, Hermitian and
non-Hermitian, spreads to `10^{2.2}`):

```
max ‖Σ_a S_c[A^a]⊗conj(S_c[A^a])‖ / ‖𝗧‖   = 0.250000   (bound ¼ — saturated)
max ‖S_c[D]‖ / ‖𝒯†[I]‖                     = 0.454737   (bound ½)
max ‖𝗗‖ / (¼‖𝗧‖ + ‖𝒯†[I]‖)                = 0.710781   (bound 1)
```

### Corollary 6 (spectral localisation) — **CONFIRMED, with one imported fact**

`𝗗 ⪯ 0` and `𝗗|√ρ⟩ = 0` are **asserted without proof or citation** in the dossier. They are
true and standard (GCDK l. 1369: `𝒟_β` is similar to `ℒ_β` and self-adjoint in Hilbert–Schmidt;
`ℒ_β` generates a CPTP semigroup with fixed point `ρ`), and my independent doubled-space
construction confirms them to `10^{-14}` on 24 instances, but the paper must cite l. 1369.
Given them, the localisation and the relative-gap inequality are immediate. ✓

### Proposition N (`3/8 + L/2`) — **CONFIRMED as an inequality; "constructive?  yes" is a GAP**

The derivation is right: GCDK's `eq:ScD` (l. 1076–1079) extended by linearity;
`‖S_c‖_{∞→∞} ≤ ½`; `S[A]† = −S[A†]` (l. 1069); operator Cauchy–Schwarz; and
`‖Σ_a S[A^a]†S[A^a]‖ = ‖(I⊗S)[G]‖² ≤ L²‖𝒯†[I]‖` via the Grothendieck/cb-norm step inside
`thm:SSOStrength` (l. 1949 ff.). One pedantic note in the dossier's favour: `thm:SSOStrength`
as *stated* requires `f: ℝ→[0,1]` and `f̂_G = −½tanh(ν/4)` is not in `[0,1]`, but the step
actually used (`‖S^{[f]}‖^{cb}_{∞→∞} = ‖S^{[f]}‖_{∞→∞}` for Schur multipliers) is
unconditional, so the citation survives. Arithmetic: `½·½(1+2L) + ½·¼ = 3/8 + L/2` ✓, and my
6 000-instance sweep never exceeds it (max ratio to the bound `0.337`).

**GAP.** The §4.4 table's "constructive? **yes** — it is a term-by-term LCU over objects
GCDK's `thm:SImp` block-encodes", and §4.7(1)'s "The natural LCU construction (route (N)) both
certifies *and* constructs at `¼‖𝗧‖+(¾+L)‖𝒯†[I]‖`", are **asserted, never proved**. No LCU is
exhibited, no ancilla/subnormalisation bookkeeping is done for the product terms
`S_c[A^{a†}]S_c[A^a]`, and no error analysis. This matters: route (N) is the *baseline* for
the paper's strongest downstream claim ("`Õ(n log n) → Θ(n)`"). A referee will ask for the
construction or for the claim to be demoted to "the term-by-term bound is over objects that
GCDK block-encode, so a constructive route at that subnormalisation is plausible".

### Theorem 7 (query cost) — items 1–2 **CONFIRMED**, item 3 **FALSE as stated**

1. `α ≥ ‖𝗗‖ − ε_BE`: immediate from `‖(⟨0|⊗I)U(|0⟩⊗I)‖ ≤ 1`. ✓
2. `α = ¼‖𝗧‖+‖𝒯†[I]‖` admissible: any `M` with `‖M‖ ≤ α` has an `(α,·,0)`-block-encoding by
   unitary dilation. ✓ (Non-constructive, and the dossier says so.)
3. > "*the same `α/Δ` factor governs QPE on `e^{i𝗗t}` … and any Hamiltonian-simulation-based
   > adiabatic/annealing path. **In every route the query cost is linear in `α`**.*"

   This is false. Leng–Jiang–Lin, arXiv:**2604.22996** (24 Apr 2026), Theorem 1 / Theorem 12:
   for KMS-detailed-balanced Lindbladians in Kossakowski form — a class they explicitly state
   includes the "efficiently implementable quantum Gibbs samplers" of refs [23,24,**26**,35],
   where **[26] is arXiv:2405.20322 itself** — the vectorised parent Hamiltonian factorises as
   `Ĥ = B†B` with `B` a first-order (noncommutative gradient) operator, and QSVT singular-value
   thresholding on a block-encoding of `B` prepares `|σ^{1/2}⟩⟩` in
   `O(√(J/Δ)·log(1/ε))` queries, where `J` is the number of jump operators and the
   block-encoding of `B` has subnormalisation `2√(JC) = O(√J)`. **`‖𝗗‖` never enters.** For
   GCDK's own lattice model `J = 3n`, so that route costs `O(√n)` at `Δ = Ω(1)` — asymptotically
   better than both the dossier's `Θ(n)` certificate and the `Õ(n log n)` baseline it is
   compared against.

   Consequences the paper must absorb: (i) Theorem 7(3) needs "in every route **that
   block-encodes `𝗗` itself**"; (ii) §4.7(2) "The Szegedy quadratic speed-up remains open" is
   at best contested — Leng–Jiang–Lin say "we answer this question affirmatively" for exactly
   this class, walk-free; (iii) open problem 3 needs repositioning; (iv) the abstract's
   "**every** QSVT/QPE/adiabatic route" and "`Õ(n log n) → Θ(n)`" are unsafe.

### Theorem 8 (Pick criterion fails for Metropolis) — **CONFIRMED, exactly**

My exact `Fraction` recomputation:

```
x = (2, 1/2), λ = 2 ∈ {x_i}:  m = (1, 1/4),  Q = [[0, 3/5], [3/5, 15/8]],  det = −9/25
x = (2, 1/2), λ = 1        :  m = (1, 1/2),  Q = [[0, 2/5], [2/5, 3/2 ]],  det = −4/25
```

Both match the dossier digit for digit. The `λ = 2` instance does live inside the square case,
which is the point referee 2 pressed at audition; it is now handled. ✓

### Theorem 9 (exact `2×2` Metropolis witness) — **CONFIRMED, exactly**

Independent sympy recomputation from `H = diag(0, ln 16)`, `A=(1/√2)[[1,−1],[1,1]]`:

```
A unitary: True
S^M[A] = (1/√2)[[1, −1], [1/4, 1]]
D      = [[17/32, −3/8], [−3/8, 1]]
S_c[D] = [[17/64, −3/20], [−3/20, 1/2]]
tr = 49/64 ; det = 353/3200 ; disc/4 = 14841/409600 == 9·1649/640²  →  True
λ_max  = 49/128 + 3√1649/640 = 0.57316194222731518159 > 1/2
```

Every entry as displayed. ✓

---

## 3. NUMERICS — rerun, fresh seeds, harder instances

### 3.1 Theorem 2 stress (mine)

See §2. No violation anywhere. I additionally note that the dossier's `kill_test2.out`
`d = 2` entry `R−½ = +1.11e-16` is roundoff on a value that Theorem 2 proves is strictly
below `½`; that is fine but the dossier's phrase "every excess `≤ +1.1·10^{-16}` (roundoff)" is
the right hedge.

### 3.2 Independent reconstruction of the discriminant (`disc.py`)

I rebuilt `𝗗` on the doubled space from scratch (Bohr multipliers in the `βH` eigenbasis, then
`Σ_a S_c[A^a]⊗conj(S_c[A^a]) − S_c[D]⊗I − I⊗conj(S_c[D])`), for TFIM and random
nearest-neighbour Heisenberg at `β ∈ {0.2,1,3}`, `n ≤ 4`:

```
𝗗 = 𝗗†                     : max 1.0e-15
top eigenvalue of 𝗗        : ≤ 7.2e-15  (i.e. 0)
‖𝗗·vec(√ρ)‖/‖vec(√ρ)‖      : ≤ 8.2e-16  (frustration-free)
‖𝒯†[I]‖ = 3n, ‖𝗧‖ = 3n     : exact for n = 1,2,3,4
max ‖S_c[D]‖/‖𝒯†[I]‖       : 0.4700   (Theorem 5's ½ holds; the dossier's own max was 0.3946)
range ‖𝗗‖/(¼‖𝗧‖+‖𝒯†[I]‖)  : 0.268 … 0.737
range ‖𝗗‖/n                : 1.005 … 2.764
```

My `n=1` values agree with `final_discriminant.out` to all printed digits (`1.0049`, `1.1131`,
`1.6112`), so the two constructions are the same object. **Caveat for the paper:** my fresh
instances reach `0.737` and `2.76 n`, outside the dossier's advertised "`0.268…0.641`" and
"`1.0…2.4 n`". Those are instance-set-specific numbers, so §4.6's "**Theorem 5's bound is
within a factor `1.6–3.7` of the truth on physical instances**" is an over-generalisation from
24 hand-picked instances — mine give `1.36`. Say "on the instances tested" or widen.

### 3.3 Published-constant readings (`consts.py`) — reproduce, and one **new reading below the range**

I reproduce all four dossier readings to the digit:

| reading | OUTER | `C_pub` |
|---|---|---|
| R1 `1+ln(L+2)/π` | 15.5880 | 721.82 |
| R2 `3/2+ln(L+2)/π` (adopted) | 20.7509 | **960.89** |
| R3 `1.09+ln(L+2)/π` | 16.5174 | 764.85 |
| R4 `1+ln(L+2)` | 26.8580 | 1243.68 |
| **R0 (mine) `1+(1/π)ln(1+(L+1)/2)`** — GCDK's own `prop:TruncatedIntegral` bound on `‖S^±‖` | **13.9920** | **647.90** |

and `INNER = (1+e^{1/4}/(1−e^{-1/4}))² = 46.30581` ✓, crossover `β‖H‖ > e^{6032}` ✓, and the
lattice numbers `19.19n / 5766n / 3.75n` → `1/(38.4n)`, `1/(1.15·10⁴n)`, `1/(7.5n)`,
improvement `1538×` and `5.12×` ✓.

**But R0 breaks the §4.3 decision.** The dossier writes: *"R1 is **not** faithful:
`cor:concreteBounds` bounds `‖S^{[f̂_G]}‖` … so the extra `½` is mandatory. R2 is the tightest
faithful reading."* That is wrong about the source. `prop:TruncatedIntegral` (l. 1971 ff.)
states, in the paper's own words,

```
‖S^±‖_{∞→∞} ∈ [ ½ , 1 + (1/π)ln(1 + ‖H‖/2) ]
```

and GCDK *use* it in that form at l. 1407. So a bound on `‖S^±‖` with coefficient `1` — and
with the strictly smaller `ln(1+‖H‖/2)` — is not merely "faithful", it is the paper's own. Fed
through the appendix chain with `‖H'_λ‖ ≤ |ℓ|+1`, it gives `C_pub ≈ 648`, i.e.

* the stated range "`722 … 1244`" (§4.3, §8 item 3) is **wrong on the low end**;
* the "coefficient of `‖𝒯†[I]‖`" comparison becomes `2·648 = 1296`, not `1922`;
* the headline certified-relative-gap improvement becomes `1.04·10³`, not `1.54·10³`;
* and the abstract's "`1.5·10³`" is the *largest* of five defensible readings, chosen with a
  justification the source contradicts.

This is squarely inside "what changed" item 8, which claims to have *fixed* the
constant-comparison slips. It replaced one slip with another, in the direction that flatters
the result.

### 3.4 Metropolis suprema, fresh seeds (`metro.py`)

Overflow-free implementation (all multipliers as functions of `ν`; `x_i=e^{E_i/2}` never
formed), 5 fresh batches × 40 L‑BFGS‑B starts + Nelder–Mead polish per `(variant,d)`, seed
`20260731`, `d = 2,…,6`:

```
variant  d    batch maxima (4 fresh batches)                   max            spread
     G   2    0.5000000 0.5000000 0.5000000 0.5000000     0.5000000000     7.77e-16
     G   3    0.5000000 0.5000000 0.5000000 0.5000000     0.5000000000     3.39e-13
     G   4    0.5000000 0.5000000 0.5000000 0.5000000     0.5000000000     2.58e-12
     G   5    0.5000000 0.5000000 0.5000000 0.5000000     0.5000000000     1.20e-12
    Ma   2    0.5842167 0.5842158 0.5842166 0.5842167     0.5842167349     8.89e-07
    Ma   3    0.5841111 0.5920436 0.6097347 0.5841740     0.6097346625     2.56e-02
    Mb   2  (separate seed 777001, 3 batches)             1.0901699437     6.38e-06
```

* **`G` is exactly `½` for every `d`** — the independent numerical anchor for Theorem 3. ✓
* **`Ma`, `d=2`: `0.5842167349`** vs the dossier's `0.5842167346 ± 1.3·10^{-7}`; my optimiser
  lands at energy spread `2.745`, the dossier's at `2.74466`. ✓
* **`Mb`, `d=2`: `1.0901699437`** vs the dossier's `1.0901699436 ± 1.2·10^{-7}`, at spread
  `1.925` vs `1.9249`. ✓
* **`Ma`, `d=3` independently confirms the §5.3 correction box.** Two of my four fresh batches
  converge to `0.58411`/`0.58417` — i.e. *exactly* `metropolis2.out`'s `0.584082` basin, the
  `d=2`-like one — while others reach `0.60973`, above `metropolis.out`'s `0.602385`. So the
  landscape really is multi-modal with a low basin at `≈0.5841` and a higher one above
  `0.61`, the dossier's diagnosis (metropolis2 trapped low, metropolis under-converged in the
  correct basin, true value above both) is right, and its `3.7·10^{-2}` error bar is honest.
  My cheaper budget does not reach `0.6209`, which is what one expects. ✓

I also confirm the `H = 0` anchors that the whole §5.0 framing rests on, exactly:
`G → 0.125000000000`, `Ma → 0.500000000000`, `Mb → 1.000000000000`.

---

## 4. FRAMING — what a QIP referee will puncture

### 4.1 The abstract's downstream sentence is not earned

> "*…improves the certified relative spectral gap …, and hence the certified query cost of
> **every** QSVT/QPE/adiabatic route to `|√ρ⟩`, by a factor `1.5·10³` — and, against the best
> **constructive** estimate, from `Õ(n log n)` to `Θ(n)`.*"

Three problems, in increasing severity.

* "`1.5·10³`" is reading-dependent and is the largest of the five readings (§3.3).
* "against the best *constructive* estimate, from `Õ(n log n)` to `Θ(n)`" compares a
  **certificate** the paper cannot instantiate with a **construction**. §4.7(1) and §8 item 1
  both say plainly that no block-encoding at `¼‖𝗧‖+‖𝒯†[I]‖` is exhibited, and §8 item 2 says
  in terms that "Quoting only the `10³` would be over-selling" and prescribes a hedged
  sentence. The §10 abstract then quotes exactly the unhedged version. **The dossier's own
  honesty rule and its own abstract contradict each other.**
* "**every** QSVT/QPE/adiabatic route" is false (§2, Theorem 7(3)): Leng–Jiang–Lin's April
  2026 route costs `O(√(J/Δ))` with `‖𝗗‖` absent, and it is aimed at exactly this class of
  samplers.

The honest headline is available and is still strong: *"we prove the conjectured sharp
constant; the resulting bound `‖𝗗‖ ≤ ¼‖𝗧‖+‖𝒯†[I]‖` is the first `β‖H‖`-independent bound on
the parent Hamiltonian that is also quantitatively useful, and is tight to a small constant on
physical instances."* Everything after "hence the certified query cost of every …" should go.

### 4.2 "`Θ(n)` is the best any certificate can do" — **GAP, but easily closed**

§4.6 infers `‖𝗗‖ = Θ(n)` from 24 instances at `n ≤ 4`. That is not a proof, and `Θ(n)` for an
*upper* bound is an abuse of notation. It is closable in two lines the dossier does not give:
at `β = 0`, `S^-[A]=A/2` and `S_c[D]=(3n/8)I`, so `𝗗 = ¼𝗧 − (3n/4)I` whose spectrum is
`¼spec(𝗧) − 3n/4 ⊆ [−n, 0]` with `min spec(𝗧) = −n`; hence `‖𝗗‖ = n` **exactly** at `β = 0`,
and `Ω(n)` for small `β` by continuity. I checked this numerically on the doubled space:

```
n = 1,2,3,4 at β = 0 :  ‖𝗗‖ = 1.000000000000, 2.000000000000, 3.000000000000, 4.000000000000
                        min spec(𝗧) = −1, −2, −3, −4     (as predicted)
```

Put that in and the `Ω(n)` half of the claim is a theorem instead of an extrapolation.

### 4.3 §5.0's "normalisation effect" sentence is not right as written

> "*Metropolis weights are … tamer than Glauber weights, not wilder: the whole excess of the
> literal-reading supremum over `½` is accounted for by `√γ_M(0) = 2√γ_G(0)`.*"

The **literal reading `Ma` has `H = 0` value exactly `½`** — I verified this exactly (`S^M`
multiplies by `min(1,1)=1`, `S_c` by `1/(2cosh 0)=½`). Its supremum is `0.6211`, i.e. `1.2422×`
its own `H=0` value. So the excess over `½` is *not* "accounted for" by normalisation at all;
normalisation accounts for why the baseline is `½` rather than `1/8`, not for the 24 % on top.
The same wording is baked into `final_metropolis_sup.out` and into the abstract's last
sentence ("*the failure of `½` to transfer is a normalisation effect*"). Under **both** readings
the raw Metropolis constant exceeds `½` (`0.62` and `1.12`), and downstream — where the
quantity that matters is `‖S_c[D]‖/‖𝒯†[I]‖` with no `γ(0)^{3/2}` in sight — Metropolis is
genuinely worse. `K(γ_M)/K(γ_G) = 1.12/4` is correct arithmetic and a legitimate observation;
"the failure of `½` to transfer is a normalisation effect" is spin on top of it.

`K(γ_G) = 4` exactly is correct (`γ_G(0)=¼`, `γ_G(0)^{3/2}=1/8=κ(1)`, `κ(d)=½=4·(1/8)`) ✓.

### 4.4 §6.1(c) contains a non-sequitur

"*the Metropolis analogue of GCDK's `O(·)` lemma does look provable by their route, **since**
the `γ`-consistent outer map … has multiplier `e^{-|ν|/4} = ∫e^{iνt}p(t)dt` … giving
`‖·‖ ≤ ‖A‖` directly.*" The Cauchy-kernel identity is correct (`p(t)=(1/4π)/(t²+1/16)`,
`∫p=1`, FT `= e^{-|ν|/4}`) but the conclusion does not follow: `‖S_c^{[γ_M]}‖_{∞→∞} ≤ 1`
composed with `‖S^M[A]‖ = Ω(log d)‖A‖` gives `Θ(log²)`, which is exactly the estimate GCDK's
lemma exists to beat. The same is true of `‖S_c‖ ≤ ½` in the Glauber case. Delete the "since"
clause or replace it with "their block-decomposition argument appears to go through unchanged".

---

## 5. THE OPENNESS SWEEP — verdict CONFIRMED, evidence row partly FALSE

### 5.1 What I verified myself, today

| probe | my result | dossier |
|---|---|---|
| arXiv API + abs page for 2405.20322 | **v1 2024‑05‑30 17:57:04 UTC, v2 2026‑01‑23 16:20:45 UTC. Exactly two versions. No v3.** | identical ✓ |
| conjecture sentence in v2 | present verbatim at l. 2170 | ✓ |
| Semantic Scholar citation graph | **50 citing papers**, newest `2607.14401` (2026‑07‑15) | dossier says **47**, newest `2607.14401` ✗ on the count |
| any of the 50 titles concerning the discriminant norm / sharp constant / subnormalisation | **none** | ✓ |
| `ADiscBound`/`DiscNormBound` across the whole 26-paper local corpus (and the other topic corpora) | **only** `2405.20322/main.tex` | ✓ |
| in-text citations of 2405.20322 in the corpus | 14 papers cite in text (`2411.04300` ×11, `2604.01192` ×3, `2508.00126` ×3, rest ×1–2); all generic "recent Gibbs-sampler constructions" | dossier says "20 papers", "`2411.04300` ×10" — close enough, qualitatively ✓ |
| Gilyén 2026 submissions (arXiv API) | `2603.16845` only in the window | ✓ |
| `2604.22996` Leng–Jiang–Lin, full text | see below | ✗✗✗ |

**Verdict on the conjecture itself: CONFIRMED OPEN.** Nobody has proved the `½`. I am
satisfied on that point, and more strongly than either earlier referee was.

### 5.2 Where the sweep misreports its own evidence

The dossier's "closest call" row says of `2604.22996`:

> "*Fetched and checked: it does **not** bound the discriminant's operator norm, does not
> discuss subnormalisation constants, and **does not cite 2405.20322**. It is adjacent, not
> overlapping — and it **raises** the value of a sharp norm bound on the parent Hamiltonian.*"

From the actual paper:

* **It cites 2405.20322.** Reference **[26]**: "A. Gilyén, C.-F. Chen, J. F. Doriguello, and
  M. J. Kastoryano, arXiv preprint arXiv:2405.20322 (2024)." Cited twice in the introduction,
  both times placing GCDK's sampler *inside* the target class: "*no comparable quantum walk
  construction is known for other classes of efficiently implementable quantum Gibbs samplers
  satisfying exact KMS detailed balance [23, 24, 26, 35]*" and "*It remains an open problem
  whether one can still obtain a quadratic speedup using efficiently implementable quantum
  Gibbs samplers [23, 24, 26, 35]…*" — followed by "*In this Letter, we answer this question
  affirmatively.*"
* **It discusses subnormalisation constants.** Remark 8 ("*the subnormalization factor mainly
  depends on the choice of coupling operators*"); Thm 12 and eq. (B37)–(B40) construct a
  `(2√(JC), p+1, 0)`-block-encoding of `B`.
* **It lowers, not raises, the value of a sharp norm bound on the parent Hamiltonian** for the
  state-preparation application, because its complexity `O(√(J/Δ)log(1/ε))` contains no
  parent-Hamiltonian norm at all.

Two of those three sentences are checkably false against the paper the dossier says it fetched;
the third is backwards. Whatever produced that row did not read the paper. And since §0 is the
one section with **no saved artefact** — there is no `.out`, no JSON, no fetched-page dump for
any of the fourteen probe rows — a referee has no way to audit the rest of it. The `47` I
cannot reproduce (I get 50) plus a manufactured explanation for the gap ("Semantic Scholar's
own de-duplication accounts for the difference — the two lists agree on every arXiv id present
in both") compounds this: that explanation is unfalsifiable as written and, on today's data,
unnecessary.

**Fix:** dump the raw probe outputs to files; correct the `2604.22996` row; and move
Leng–Jiang–Lin from "adjacent, not overlapping" to "directly relevant prior art that the
downstream section must be positioned against".

---

## 6. Script / prose desynchronisation — "what changed" item 12 is not done

Item 12 of §9 claims "`§1`/`§5` re-synced with the actual `.out` files". Against the files as
they stand on disk right now:

| dossier says | `.out` file actually says |
|---|---|
| §3: "analytic anchors: `H = 0` for `d = 1,3,5,7`" | `kill_test.out` §0b tests `d = 2, 4, 7` |
| §3: "two-level extremal family … `T = 10…1000`" | `kill_test.out` §0c runs `T = 1,2,5,10,20,50,100` — no `T = 1000` |
| §7: "`kill_test.out` is **truncated at `d = 3`**" | `kill_test.out` §1 is complete for `d = 2,3,4,5,6` (file mtime 04:35, i.e. re-run *after* referee 2's report) |
| §7: `final_metropolis_sup.py` — "**6** independent batches × **40** L‑BFGS‑B starts" | §5.3 and `final_metropolis_sup.out` both say **5** batches × **20** starts |
| §4.6 / `final_constants.out` (IV): "per site: `Σ_α σ_α ⊗ σ_α^T = 2 SWAP − I`, eigenvalues `1,1,1,−3`" | the correct object is `4|Ω⟩⟨Ω| − I`, spectrum `{3,−1,−1,−1}` — which is what §4.6 of the dossier itself says. The `.out` comment is wrong (the *number* `3n` is right) |

None of this touches a theorem. All of it is the kind of thing that, in a QIP submission's
supplementary material, makes a referee stop trusting the numbers they cannot check.

---

## 7. Verdict table

| # | claim | verdict |
|---|---|---|
| 1 | Lemma 1 (Cauchy matrix PSD, `Γ_{ii}=1`) | **CONFIRMED** |
| 2 | Lemma 2 (Pick identity `P = Δ(J+λC)Δ`, `P ⪰ 0`, `≻ 0` for distinct nodes) | **CONFIRMED** (symbolic + exact rational, my own) |
| 3 | **Theorem 2** — the GCDK conjecture, `≤ ½‖A†A‖`, strict for `A ≠ 0` | **CONFIRMED** |
| 4 | Theorem 3 — `κ(d)=½` optimal, not attained, `κ(1)=1/8` | **CONFIRMED** |
| 5 | Theorem 4 — rectangular / two-Hamiltonian | **CONFIRMED** |
| 6 | §2.4 Lemma 1′ — `L²(0,∞)` route | **CONFIRMED** |
| 7 | Theorem 5 — `‖𝗗‖ ≤ ¼‖𝗧‖+‖𝒯†[I]‖` | **CONFIRMED** |
| 8 | Corollary 6 — `𝗗 ⪯ 0`, localisation, relative gap | **CONFIRMED** (`𝗗 ⪯ 0` imported without citation; add l. 1369) |
| 9 | Proposition N — `‖S_c[D]‖ ≤ (3/8+L/2)‖𝒯†[I]‖` | **CONFIRMED** as an inequality; **GAP** on "constructive? yes" (§4.4 / §4.7(1): no LCU is exhibited) |
| 10 | Theorem 7(1) necessity, 7(2) sufficiency | **CONFIRMED** |
| 11 | Theorem 7(3) "in **every** route the query cost is linear in `α`" | **FALSE** — Leng–Jiang–Lin arXiv:2604.22996 Thm 1/12: `O(√(J/Δ)log(1/ε))`, `‖𝗗‖` absent, for a class explicitly containing GCDK |
| 12 | §4.3 "R1 is not faithful, the extra `½` is mandatory; range `722–1244`" | **FALSE** — `prop:TruncatedIntegral` (l. 1971, used at l. 1407) gives `‖S^±‖ ≤ 1+(1/π)ln(1+‖H‖/2)`, i.e. `C_pub ≈ 648`, below the stated range; headline `1.54·10³ → 1.04·10³` |
| 13 | §4.6 lattice arithmetic (`3n`, `3.75n`, `1/(7.5n)`, `1538×`, `5.12×`) | **CONFIRMED** (reproduced exactly) |
| 14 | §4.6 "`‖𝗗‖ = Θ(n)`; `Θ(n)` is the best any certificate can do" | **GAP** — inferred from `n ≤ 4`; closable exactly at `β=0` (`‖𝗗‖ = n`), which the dossier does not do |
| 15 | §4.6 "within a factor `1.6–3.7` of the truth on physical instances" | **GAP** — instance-set-specific; my fresh instances give `1.36` and `‖𝗗‖/n` up to `2.76` |
| 16 | Theorem 8 — Pick criterion fails for Metropolis, exactly, inside the square case | **CONFIRMED** |
| 17 | Theorem 9 — `‖S_c[D]‖ = 49/128 + 3√1649/640 > ½` | **CONFIRMED** exactly |
| 18 | §5.0 `K(γ_G)=4` exactly, `K(γ_M) ≈ 1.12` | **CONFIRMED** (arithmetic and anchors) |
| 19 | §5.0(ii)/abstract "the excess over `½` is a normalisation effect" | **GAP / over-claim** — `Ma`'s own `H=0` value **is** `½`; the `24 %` excess is genuine |
| 20 | §5.3 suprema and error bars | **CONFIRMED** (see §3.4) |
| 21 | §6.1(c) "provable by their route **since** `∫p = 1`" | **GAP** — non-sequitur; contraction of the outer map is exactly what is *not* enough |
| 22 | §0 verdict: the conjecture is open | **CONFIRMED**, independently and more strongly than either earlier referee |
| 23 | §0 evidence as described (47 citations; `2604.22996` characterisation) | **FALSE** in four particulars; no saved artefact for any probe |
| 24 | §9 item 12 "re-synced with the actual `.out` files" | **FALSE** — five live mismatches (§6) |
| 25 | §10 abstract as a whole | **GAP** — the theorem sentences are earned; the downstream sentence is not, and it contradicts the dossier's own §8 items 1–2 |

---

## 8. Recommendation

**The theorem should be submitted. This dossier should not be transcribed as it stands.**

Mandatory before submission:

1. Delete "every QSVT/QPE/adiabatic route" and "`Õ(n log n) → Θ(n)`" from the abstract;
   position §4.5–§4.7 explicitly against arXiv:2604.22996 and soften §4.7(2).
2. Correct §4.3: add the `prop:TruncatedIntegral` reading, state the range as `≈650–1250`, and
   quote the improvement as "`≈10³`, reading-dependent" rather than `1.5·10³`.
3. Either exhibit the LCU of route (N) or demote "constructive? yes" to a conjecture.
4. Prove `‖𝗗‖ = Ω(n)` at `β=0` (two lines) instead of asserting `Θ(n)` from `n ≤ 4`.
5. Rewrite the §5.0(ii) "normalisation effect" sentence and the abstract's last clause.
6. Correct the `2604.22996` row of §0, dump the raw probes to files, and fix the citation
   count.
7. Re-sync §3/§7 with the `.out` files that are actually on disk.

Items 1, 2 and 6 are the ones a QIP referee will find. The rest is hygiene.

**submission_ready: false** — not because the mathematics fails (it does not; it is a clean,
correct, elegant resolution of a real open problem), but because the paper as framed contains
at least one statement (Theorem 7(3), and the abstract clause depending on it) that is refuted
by a paper the dossier itself located and mis-summarised, and one source-citation decision
(§4.3) that the source contradicts. Fix those and I would sign it.
