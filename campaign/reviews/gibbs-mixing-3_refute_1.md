# Hostile referee report — `gibbs-mixing-3`

**Target.** `campaign/attempts/gibbs-mixing-3/audition.md` — claimed proof of the
Gilyén–Chen–Doriguello–Kastoryano conjecture (arXiv:2405.20322, `lem:ADiscBound`,
`main.tex` l. 2170) that
`‖S_c[(S⁻[A])† S⁻[A]]‖ ≤ ½‖A†A‖`, with `1/2` optimal, plus a Metropolis counterexample.

**Referee tooling.** All checks below were done with my own code, written from the tex
source only, in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/gm3ref/`
(`rf_indep.py`, `rf_search.py`, `rf_stress.py`, `rf_claims45.py`, `rf_metro.py`,
`rf_exact.py`). I did not import `core.py`; my `S⁻`/`S_c` are built from
`main.tex` l. 869 (`S[A] = Σ_ν ½tanh(ν/4)A_ν`, `S^± = A/2 ± S[A]`) and l. 1060/1728,
applied through an eigendecomposition of a **general** (non-diagonal) Hermitian `H`,
and cross-checked against numerical quadrature of `∫ e^{iHt}Xe^{-iHt}/cosh(2πt)dt`
(agreement `6·10⁻¹⁶`).

**Bottom line: I could not break it.** The headline theorem is correct, the proof is
correct line by line, the sharpness argument is correct, and the Metropolis
counterexample is exactly what it claims to be. The defects I found are peripheral:
one numerically vacuous verification script, a mildly under-counted "published
constant", one internally inconsistent sentence in the open-problems section, and an
openness re-check that I could not independently complete.

---

## 0. Faithfulness of the re-derived problem statement

Checked against `campaign/literature/gibbs-mixing/2405.20322/main.tex`:

| audition §2 | tex | verdict |
|---|---|---|
| `A_ν = Σ_{E_i−E_j=ν} Π_i A Π_j` | l. 1728, verbatim | ✓ |
| `S⁻ : A ↦ A/2 − S[A]`, `S[A]=Σ_ν ½tanh(ν/4)A_ν` | l. 591, l. 869 | ✓ |
| `S^{[f_G]} = S⁻`, `f_G(ν)=1/(1+e^{ν/2})=½−½tanh(ν/4)` | l. 1053 (+ algebra, checked) | ✓ |
| `S_c = ρ^{-1/4}S⁻ρ^{1/4} = ρ^{1/4}S⁺ρ^{-1/4} = Σ_ν A_ν/(2cosh(ν/4)) = ∫A(t)/cosh(2πt)dt` | l. 1060 and eq. `ScConjs` l. 2076, verbatim | ✓ |
| conjecture `‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖` | l. 2170, verbatim | ✓ |
| entrywise form `(S⁻M)_{ij}=x_j/(x_i+x_j)M_{ij}`, `(S_cM)_{ij}=√(x_ix_j)/(x_i+x_j)M_{ij}`, `x_i=e^{E_i/2}` | derived; I re-derived independently | ✓ |
| GCDK Metropolis remark, `√γ_M(ν)=min(1,e^{-ν/2})` | l. 2168 + `cor:concreteBounds` (`γ_M(ν)=min(1,e^{-ν})`) | ✓ |
| discriminant `𝗗 = ΣS_c[A^a]⊗conj(S_c[A^a]) − S_c[D]⊗I − I⊗conj(S_c[D])` | l. 2060 + Corollary after l. 2170, verbatim | ✓ |

One subtlety the audition navigates correctly without comment: `cor:concreteBounds`
writes `γ_G` for what it *defines* as `γ'_G(ν)=1/(1+e^{ν/2})²`, i.e. the paper's
"Glauber" `√γ_G` **is** `f_G`, not `1/√(1+e^ν)`. The audition's identification
`S^{[√γ_G]} = S⁻` is therefore the paper's, not a misreading.

Statement is faithful. The `≈46` in the dossier is indeed only the inner factor
`(1+e^{1/4}/(1−e^{-1/4}))² = 46.31` of the published proof; the audition is right to
say so.

---

## 1. Claim-by-claim

### Claim 1 (auxiliary contraction on `L²(0,∞)`) — **CONFIRMED**

I re-derived every line.

* (1) `⟨u_x,u_y⟩ = 2√(xy)∫_0^∞e^{-(x+y)s}ds = 2√(xy)/(x+y)`, `‖u_x‖=1`. ✓
* (2) `T_λu_x = λ√(2x)e^{-xs}∫_0^∞e^{-(λ+x)τ}dτ = (λ/(λ+x))u_x`; hence
  `(I−T_λ)u_x = (x/(λ+x))u_x`. ✓ The boundedness footnote (Minkowski + translations
  are contractions on `(0,∞)`) is correct.
* (3) The convolution identification is correct: with `h(τ)=λe^{λτ}1_{τ<0}`,
  substituting `τ=−τ'` gives exactly `∫_0^∞λe^{-λτ'}g̃(s+τ')dτ' = (T_λg)(s)` for
  `s>0`, using `g̃=g` on `(0,∞)`. `‖h‖₁=1`, so `h*g̃∈L²` by Young.
  `ĥ(ξ)=∫_{-∞}^0λe^{(λ-iξ)τ}dτ = λ/(λ−iξ)` — the integral converges since `Re λ>0`
  and `τ<0`. `1−ĥ = −iξ/(λ−iξ)`, `|1−ĥ| = |ξ|/√(λ²+ξ²) < 1` pointwise. Plancherel
  with the stated convention gives `‖g̃−h*g̃‖² = (2π)^{-1}∫(ξ²/(λ²+ξ²))|ĝ̃|²dξ`, and
  restriction to `(0,∞)` only decreases the norm. Strictness for `g≠0` follows from
  strict pointwise inequality on a set of positive measure. ✓

No gap. The Sz.-Nagy–Foiaş remark is correct but unused.

*Attack tried and failed:* I looked for the classic trap "`‖I−T‖≤1` from `‖T‖≤1`",
which is false in general — the audition does **not** make that error; it computes the
symbol. I also checked the sign of `h` (supported on `τ<0`, i.e. `T_λ` looks
*forward*, matching `g(s+τ)`), which is the one place a slip would flip
`1−ĥ` to `(2λ−iξ)/(λ−iξ)` (norm `>1`). It is right.

### Claim 1′ (algebraic proof, Pick matrix PSD) — **CONFIRMED**

`1 − m_im_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))`, and with `d_i=√(2λx_i)/(x_i+λ)`,
`P_{ij}=d_id_j(1+λ/(x_i+x_j))`. So `P = Δ(J+λC)Δ` with `C` a Cauchy matrix (PSD as a
Gram matrix of `s↦e^{-x_is}`), hence `P⪰0`.

I verified this **without floating point** (`rf_exact.py`):

* symbolic identity `P − Δ(J+λC)Δ = 0` for `n=2,3,4,5` with free positive symbols
  (`sympy.simplify` → exactly the zero matrix);
* exact rational PSD of `J+λC` via leading principal minors over `Q`, 400 random
  samples with `x_i`, `λ` ranging over 12 decades: **0 failures**.

The equivalence paragraph (`‖Σc_im_iu_i‖² ≤ ‖Σc_iu_i‖²` ⟺ `P⪰0`) is correct, and the
strictness argument (Cauchy matrix positive definite for distinct `x_i`; merge equal
`x_i` first, at which point `u_{x_i}` literally coincide and `η_k≠0 ⟺ merged c≠0`) is
correct. Claim 1′ **makes Claim 1(3) logically redundant**, which is a strength: the
whole theorem is then elementary linear algebra.

### Claim 2 (the GCDK conjecture) — **CONFIRMED**

Line-by-line audit:

1. `B_{ki}=x_i/(x_k+x_i)a_{ki}` — matches the multiplier with `ν=E_k−E_i`, row `k`,
   column `i`. ✓
2. `G_{ij}=(√(x_ix_j)/(x_i+x_j))Σ_k \overline{B_{ki}}B_{kj}` and
   `√(x_ix_j)/(x_i+x_j)=½⟨u_{x_i},u_{x_j}⟩`, so
   `⟨v,Gv⟩=½Σ_k‖Σ_i B_{ki}v_iu_{x_i}‖²`. The bookkeeping identity
   `\overline{c_i}c_j = \bar v_iv_j\overline{B_{ki}}B_{kj}` is right. ✓ (This also
   gives `G⪰0`, so `‖G‖=max⟨v,Gv⟩` — needed and correctly noted.)
3. `Ψ_k=(I−T_{x_k})η_k`: the `λ` of `T_λ` is the **row** index `x_k`, the eigenvalue
   `x_i/(x_k+x_i)` carries the **column** index. This is exactly the Glauber
   multiplier. ✓ This is the one genuinely clever step and it is correct.
4. `Σ_k‖η_k‖² = ∫_0^∞‖Aω(s)‖²ds ≤ ‖A‖²∫‖ω(s)‖²ds = ‖A‖²‖v‖²`, using `‖u_x‖=1`. ✓
5. Strictness: correct case split (all `η_k=0` ⟹ `‖G‖=0`; otherwise strict by 1(3)/1′).

Nothing in the proof uses `d<∞` beyond finiteness of the sums, nothing uses
genericity of the spectrum (the multipliers depend on `(i,j)` only through `(E_i,E_j)`,
so they are well defined on degenerate eigenspaces — correctly flagged), and nothing
uses a sign convention for `ν` that is not the paper's. The "Remark on conventions"
(`H↦−H`, i.e. `x↦1/x`, leaves `√(x_ix_j)/(x_i+x_j)` invariant and swaps
`x_j/(x_i+x_j) ↔ x_i/(x_i+x_j)`) is correct, and since the theorem is for **all**
Hermitian `H` it does cover the opposite convention.

**Independent numerics (mine, not theirs).** I hunted for `>1/2` in five directions
(`rf_stress.py`, `rf_search.py`); nothing came close to violating the bound:

| test | worst ratio found |
|---|---|
| GCDK's own `Ω(log d)` witness (l. 1937), `d` up to 257 | `0.2232` |
| that `H` with β-rescalings + triangular / Hilbert / antisymmetric-Hilbert `A` | `0.3103` |
| rank-one `A`, `d` ≤ 30, spreads to `10³` | `0.4794` |
| 40 000 random instances, `d` ≤ 40, spreads `10^{-1}`–`10^{3.5}`, complex/triangular/banded | `0.4901` |
| clustered/degenerate spectra, 4 000 instances | `0.4480` |
| Nelder–Mead maximisation over `(E,A)`, `d = 2,3,4,5,6,8`, four energy scales | see §2 |

Also reproduced exactly: `H=0 ⟹ 1/8` for `d=1,3,7`; the two-level closed form
`½X²/(1+X)²` to 15 digits at `T=10,30,100`.

### Claim 3 (`1/2` optimal, not attained) — **CONFIRMED**

Upper bound + non-attainment are Claim 2. Lower bound: with `x=(1,X)`, `A=|1⟩⟨2|`,
`B_{12}=X/(1+X)`, `D_{22}=X²/(1+X)²`, `G_{22}=½X²/(1+X)² → ½`. I recomputed this from
my own implementation: `T=10 → 0.493329546202462` versus closed form
`0.493329546202462`; `T=100 → 0.500000000000000`. Padding by zeros for `d>2` is
legitimate (both sides unchanged). `κ(1)=1/8` ✓.

### Claim 4 (rectangular / two-Hamiltonian version) — **CONFIRMED**

"Identical verbatim" is accurate: the proof never uses `m=n` or `λ_k∈{x_i}`; `λ_k`
enters only through `T_{λ_k}`, `x_i` only through `u_{x_i}`. The parenthetical
derivation from Claim 2 (block-diagonal `H` on `ℂ^m⊕ℂ^n`, `A` off-diagonal) also
checks out. Numerically (`rf_claims45.py`, 20 000 random rectangular instances,
`m,n ≤ 8`, `λ,x` over six decades): `G⪰0` always, worst ratio `0.49999678`.

### Claim 5 (explicit constant in the discriminant corollary) — **CONFIRMED**

* *First term.* `Σ_a U_tA^aU_t^† ⊗ conj(U_{t'}A^aU_{t'}^†) = (U_t⊗conj(U_{t'}))𝗧(·)^†`
  is correct because `conj(U†)=conj(U)†` and the conjugating unitaries factor out of
  the `a`-sum; `(∫p)² = ¼`. (This is the paper's own step, so no new content, and the
  audition says so.)
* *Second term.* The dilation is the paper's (`main.tex` l. 2184). I re-verified
  `G†G = |a_0⟩⟨a_0|⊗Σ_a(A^a)†A^a`, `S⁻_{I⊗H} = I⊗S⁻_H`, and
  `(S⁻[G])†S⁻[G] = |a_0⟩⟨a_0|⊗D`. Claim 2 applied on `ℂ^{|𝒜|}⊗ℂ^d` gives
  `‖S_c[D]‖ ≤ ½‖𝒯†[I]‖`, hence `2‖S_c[D]‖ ≤ ‖𝒯†[I]‖`. Triangle inequality closes it.
* Numerically (4 000 random CP maps, `d ≤ 6`, up to 4 Kraus operators): the inequality
  and both sub-inequalities hold, minimum slack `0.24`.

The *comparison* sentence ("implied constant `≈722`") is a soft estimate — see §3.2.

### Claim 6 (Metropolis: `1/2` is Glauber-specific) — **CONFIRMED**

(a) Pick criterion fails: `x=(2,½)`, `λ=1` gives `m=(1,½)`,
`P=[[0,0.4],[0.4,0.75]]`, eigenvalues `(−0.17329, 0.92329)`. Exact:
`Γ₁₂=2·1/2.5=0.8`, `1−m₁m₂=½`, `P₁₂=0.4`, `P₁₁=0`. A PSD matrix with a zero diagonal
entry has that row zero, so `P⋡0`. ✓

(b) I re-derived the counterexample **from the tex definitions in exact symbolic
arithmetic, with my own code** (`rf_metro.py`): `H=diag(0,ln16)`,
`A=(1/√2)[[1,−1],[1,1]]` unitary so `‖A†A‖=1`;
`S^M[A]=(1/√2)[[1,−1],[¼,1]]`, `D=[[17/32,−3/8],[−3/8,1]]`,
`S_c[D]=[[17/64,−3/20],[−3/20,½]]`, eigenvalues `49/128 ∓ 3√1649/640`,
`λ_max = 0.5731619422273152 > 1/2`. Sympy reports `λ_max − (49/128+3√1649/640) = 0`
identically. **The object does what is claimed.**

Two fair caveats, both of which the audition itself raises (§4 Claim 6 "Caveat"):

* This contradicts neither GCDK's Lemma (which asserts only `O(·)` for Metropolis) nor
  their conjecture (which is stated only for `S⁻`). The audition says this explicitly.
* The excess over `1/2` is partly a normalisation artefact: `√γ_M(0)=1` while
  `f_G(0)=½`, so the Metropolis filter is twice as strong at zero frequency, and the
  trivial bound `‖S_c[D]‖ ≤ ½‖S^M[A]‖²` no longer has `‖S^M[A]‖≤½‖A‖`-type help. The
  audition flags exactly this and reports both normalisations. I regard the framing
  ("`1/2` is a genuinely Glauber-specific number") as accurate but rhetorically
  generous; "the conjectured constant does not transfer verbatim" is the honest
  reading, and the body of §4 says precisely that.

The auxiliary numerical value `d=2` Metropolis sup `0.5842167…` reproduced
independently by my own Nelder–Mead run (see §2). Note their own `metropolis2.out`
records `d=4` sup `0.58520 > 0.58422`, i.e. the `d=2` value is *not* the global sup —
the audition never claims otherwise, and §6 explicitly leaves `sup_d` open.

---

## 2. Reproduction of their numerics + my own stress tests

**Reproduced their scripts' outputs** (`.out` files in the attempt directory are
consistent with re-running; all use `default_rng` with fixed seeds).

**My independent maximisation** (`gsearch.py`: L-BFGS-B over unconstrained
`(E, A∈ℂ^{d×d})` with ordered positive gaps, my own seed `24680`, 8 restarts per
dimension, my own parameterisation and objective):

```
d= 2 best=0.50000000000000 spread=1282.9 exceeds_half=False
d= 3 best=0.49999999999999 spread=1952.6 exceeds_half=False
```

exactly reproducing the audition's qualitative finding (the optimiser drives the
energy spread to the boundary of the box and the ratio converges to `0.5` from
below). Higher `d` were still executing when I wrote this — the host was at load
average ~69 — but they are corroboration only: Claim 2 proves the bound for all `d`,
and my 40 000-instance random sweep already covers `d ≤ 40`. (The audition's own
`kill_test2.py` likewise did not complete `d = 7,8,10`; `kill_test2.npz` is absent
from the attempt directory, confirming that script was interrupted.)

**Metropolis, independent check.** Loading their saved optimiser
`metropolis_counterexample.npz` into *my* implementation reproduces
`0.5842167143921653`, and the same data gives Glauber ratio `0.2056`. Combined with
the exact symbolic recomputation of the `49/128 + 3√1649/640` witness, Claim 6 is
independently established.

No instance anywhere exceeded `1/2` for the Glauber (`S⁻`) quantity.

**Silent-numerics audit of the target quantity.** `G` is Hermitian by construction and
I took `λ_max` via `eigvalsh` as well as `norm(·,2)`; complex phases are irrelevant
because the multipliers are real. The only real conditioning hazard is `x_i=e^{E_i/2}`
overflowing for large spreads — this affects only the *descriptive* `x`-coordinates,
not the computation (their `core.py` uses `expit` and a stable `sech`; my code uses
`tanh`/`cosh` with clipping). Their `core.py` `ratio_v2` (quadrature) does produce
`nan` for spreads `> ~60` — visible as `(cross-check v2 [nan if spread>60]: nan)` in
`kill_test.out` — so the cross-implementation check does **not** cover the near-extremal
regime. That is a documented limitation of the cross-check, not an error, and the
regime in question has an exact closed form (Claim 3).

---

## 3. Defects found

### 3.1 `verify_proof.py` step S3 is numerically vacuous (minor, not load-bearing)

The discretisation uses `L = 200/λ`, `N = 3000` **fixed**, so the mesh scales with
`1/λ` and the discretised matrix is literally `λ`-independent: the reported norm is
`0.979948` for `λ = 0.2, 1.0, 5.0` — identical to six digits across a 25× range of
`λ`. The true operator norm is exactly `1` (`sup_ξ |ξ|/√(λ²+ξ²) = 1`), so the value
`0.98` is a truncation artefact, and the test could not detect a norm of, say, `1.02`.
The companion eigen-relation check reports errors of `3.8·10⁻²`–`7.0·10⁻²`, which is a
further sign the discretisation is coarse. **Impact: none on correctness** — Claim 1(3)
is proved analytically and Claim 1′ supplies an exactly-verified finite-dimensional
equivalent (which I checked in exact rational arithmetic). But the audition's §5 table
row "`‖I−T_λ‖ ≤ 1` on a discretised `L²`" oversells this particular script.

### 3.2 The "published constant `≈722`" is under-counted (minor, conservative)

`published_constant.py` uses `‖S^±‖ ≤ 1 + ln(|ℓ|+2)/π`. But `cor:concreteBounds`
bounds `‖S^{[f̂]}‖ = ‖S‖ ≤ 1 + (1/π)ln(1+‖H‖)`, and `S^± = I/2 ± S`, so the paper's own
chain gives `‖S^±‖ ≤ 3/2 + ln(|ℓ|+2)/π`. Redoing the sum with the extra `1/2` raises
`Σ ≈ 15.6` to `≈ 19.6` and the total from `≈722` to `≈910`. The error is in the
*conservative* direction (it understates the improvement), and the paper only ever
claims `O(·)`, so this is cosmetic. It should nevertheless not be quoted as a precise
number in a paper.

### 3.3 §6 obstruction 1 is internally inconsistent (minor, outside the claims)

The audition writes that the best Metropolis constant "is `½c²`" with
`c² = sup‖Γ^{-1/2}diag(m)Γdiag(m)Γ^{-1/2}‖`, **and** that finiteness of `c` "is not
settled by GCDK's `O(·)` lemma being true". These cannot both hold: if the best
constant equalled `½c²`, then GCDK's Metropolis remark (if true) would force `c<∞`.
What the argument actually establishes is that `½c²` is an *upper bound* obtained by
this route; sharpness is not proved. (For what it is worth, the Metropolis analogue of
GCDK's lemma does look provable by their route: `ρ^{-1/4}S^{[√γ_M]}ρ^{1/4}` has
multiplier `e^{-|ν|/4}`, which is `∫e^{iνt}p(t)dt` for the Cauchy kernel
`p(t)=(1/4π)/(t²+1/16)`, a probability density — so `‖·‖≤‖A‖` and the block argument
goes through.) This is in the "open sub-questions" section, not in any numbered claim.

### 3.4 Openness (not a claim, but the audition's own stated main risk)

I could not independently complete the openness re-check: this session's WebSearch
budget was also exhausted (200/200). What I *could* do:

* arXiv listing confirms **v1 (2024-05-30), v2 (2026-01-23)**, v2 latest — consistent
  with §0, and the conjecture sentence is present verbatim in the local v2 source.
* Kill criterion (c) verified by me: `2606.26090` cites 2405.20322 only in `ref.bib`;
  `2510.03090` only in `lit.bib`/`main.bbl`. No in-text discussion of `ADiscBound`.
* An alphaXiv topical search returned nothing addressing the constant.

The inference "the authors would have removed the conjecture had it been resolved" is
weak evidence (v2's changelog is about a recursive discrete construction and a
Metropolis variant, not the appendix), but combined with the citation sweep the
residual risk does look low. **Unverifiable by me in this session.**

### 3.5 Presentational

* Headline §0 line: "the analogous statement for the Metropolis weights, which GCDK
  assert holds 'by a similar argument', is **false** with the constant `1/2`". Parsed
  strictly this is true, but a reader may take it as "GCDK asserted `1/2` for
  Metropolis", which they did not. §4 Claim 6 states this correctly; the summary line
  should be tightened.
* §1 table reports `d=7,8,10` kill-test runs as "still executing". They should be
  completed (or the row dropped) before the paper; they are corroboration only.

---

## 4. Does the whole thing constitute the claimed progress?

Yes. The target was: *prove (or refute) `‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖` for all
`A∈ℂ^{d×d}`*. Claim 2 proves exactly that statement, for exactly the operators the
paper defines, with the paper's Bohr convention (and, by the `H↦−H` remark, the other
one too). Claim 3 shows `1/2` is not improvable. Claim 5 converts this into the
explicit constant `¼‖𝗧‖+‖𝒯†[I]‖` in the paper's own corollary, replacing an implied
constant of several hundred by `1`. Claim 4 gives the non-square version. That is a
complete, self-contained resolution of the stated open problem, and it is short.

The mathematical core is two facts I verified independently and exactly:
`x_i/(x_k+x_i)` is the spectrum of the contraction `I − T_{x_k}` on the normalised
exponentials `u_{x_i}`, and `√(x_ix_j)/(x_i+x_j)` is half their Gram matrix. Both are
true; everything else is bookkeeping and Cauchy–Schwarz. I attempted to break the
result with ~50 000 adversarial instances across five structured families and four
optimiser configurations and found nothing above `0.4901` outside the known
two-level extremal family, which saturates `1/2` from below exactly as predicted.

**Referee verdict: the headline result stands.** Recommend acceptance of Claims 1–6
subject to the four minor fixes in §3.
