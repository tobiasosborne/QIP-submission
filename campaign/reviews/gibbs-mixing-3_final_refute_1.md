# Hostile referee report — `gibbs-mixing-3` FINAL dossier (fresh referee, pass 1)

**Target.** `campaign/attempts/gibbs-mixing-3/final.md` (66 kB, 932 lines).
**Ground truth.** `campaign/literature/gibbs-mixing/2405.20322/main.tex` (3380 lines, mtime
2026-01-23 = v2).
**Referee tooling.** All checks were done with code I wrote from the tex definitions only, in a
fresh directory
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/FR1/`
(`fr.py`, `s1_thm2.py`, `s2_exact.py`, `s3_const.py`, `s4_disc.py`, `s5_metro.py`,
`s6_kwapien.py`). I did **not** read `core.py` beyond its docstring, did not import any of the
attempt's modules, and read the two earlier referee reports only after forming my own view.

---

## Bottom line

**The mathematics is right. The framing is not safe.**

Theorems 2, 3, 4, 5 and Lemmas 1, 2 are correct — I re-derived every line and re-verified every
algebraic identity in exact rational/symbolic arithmetic and every number in independent code.
Theorems 8 and 9 (Metropolis) are exact and correct. §4.3/§4.4/§4.6's arithmetic reproduces to
the last digit.

But §4 — the material that is *new since the audition*, i.e. exactly where I was told to be
hostile — contains one **factually false** statement about the literature, one **false universal
quantifier** inside a numbered theorem, and a headline downstream claim that a QIP referee can
puncture in one sentence using a paper the dossier itself found, fetched, and mis-assessed:

* **§0 openness table says `2604.22996` (Leng–Jiang–Lin, *Accelerating quantum Gibbs sampling
  without quantum walks*, 24 Apr 2026) "does not cite 2405.20322". It does — it is reference
  [26].** I fetched the full text; the bibliography entry reads
  `[26] A. Gilyén, C.-F. Chen, J. F. Doriguello, and M. J. Kastoryano, arXiv preprint
  arXiv:2405.20322 (2024).` The same paper *does* discuss block-encoding subnormalisation
  (Remark 8 and Appendix A.4), which the table also denies.
* That paper obtains a **walk-free quadratic improvement in gap dependence**, `O(Δ^{-1/2}
  log(1/ε))`, for *general KMS-detailed-balanced* Gibbs samplers by factorising the parent
  Hamiltonian as `H = B†B` and doing singular-value filtering on `B` — **never block-encoding
  the discriminant at all**. Its explicitly covered classes include **DLL** (Ding–Li–Lin), which
  GCDK themselves describe (main.tex, "Concurrent work") as *"essentially the same as our
  reweighing superoperator"*. So:
  - the abstract's *"the certified query cost of **every** QSVT/QPE/adiabatic route to `|√ρ⟩`"*
    carries a **false quantifier**: LJL's is a QSVT route to `|√ρ⟩` whose cost is not governed
    by `α/Δ` and does not consume a block-encoding of `𝗗`;
  - **Theorem 7(3)'s "In every route the query cost is linear in `α`"** is only defensible if
    "route" is silently restricted to routes that consume the given `U`. It is not so
    restricted in the text, and it must be;
  - **§4.7(2) "The Szegedy quadratic speed-up remains open" is stale and, as written,
    misleading** — LJL claim exactly the quadratic gap speed-up for these samplers, obtained by
    circumventing (not solving) GCDK's subnormalisation-free block-encoding question.
* The dossier's own §0 verdict sentence — *"It is adjacent, not overlapping — and it raises the
  value of a sharp norm bound"* — is the wrong reading. It is adjacent to Theorem 2 (true, and
  Theorem 2 is untouched) but **directly competitive with §4.5–§4.7**, and it must be cited and
  positioned against, not waved past.
  *(In fairness: in §4.6's own lattice application `Δ ≥ ½` is constant, so LJL's `Δ^{-1/2}`
  buys nothing there. The damage is to the universal quantifiers and to §4.7(2), not to the
  lattice numbers.)*

Everything else I found is smaller: an unproved constructiveness claim that carries the
`Θ(n log n) → Θ(n)` headline, an `η^{-1}` silently dropped from a "query cost", a `Θ(n)` lower
bound asserted from `n ≤ 4`, a citation count that does not reproduce, and two internal
inconsistencies.

**I would be happy to see Theorems 1–4 (+ Theorem 5 as a corollary) submitted. I would not be
happy to see §4.5–§4.7 and the current abstract submitted with my name adjacent.**
`submission_ready = false`, and the fix is entirely editorial: cut or heavily hedge the
downstream complexity story, correct the openness table, and re-run the sweep against LJL.

---

## 1. Faithfulness to the source (independent tex audit)

Every citation of GCDK in the dossier that I could check is exact.

| dossier claim | tex | verdict |
|---|---|---|
| `S[A] = Σ_ν ½tanh(ν/4)A_ν`, `S^± = ½I ± S` | l. 868–870 (`eq:CS`), verbatim | ✓ |
| `S^-` has multiplier `1/(1+e^{ν/2})`, `= S^{[√γ_G]}` | l. 869 + l. 1053; `cor:concreteBounds` defines `√γ_G − ½ = −½tanh(ν/4)` | ✓ |
| `S_c = ρ^{-1/4}S^-ρ^{1/4} = ρ^{1/4}S^+ρ^{-1/4} = Σ A_ν/(2cosh(ν/4)) = ∫A(t)/cosh(2πt)dt` | l. 1058–1060, `eq:ScConjs` l. 2075–2077, verbatim | ✓ |
| conjecture sentence at l. 2170 | verbatim, including `\frac12\|\vA^\dagger\vA\|` | ✓ |
| `lem:ADiscBound` at l. 2066 states only `O(‖A†A‖)` | verbatim | ✓ |
| Metropolis remark at l. 2168 asserts only "*the same result*", i.e. `O(·)`, never `½` | verbatim | ✓ — §5.0(i) is right |
| `lem:ADiscBound` cited at **exactly** l. 2170 and l. 2184; `apx:DiscNormBound` cited **once**, at l. 1091 | `grep -n "ADiscBound\|DiscNormBound"` returns exactly {2058, 2066, 2170, 2184} and {1091} | ✓ **exactly as claimed** |
| l. 1091 quote *"in `apx:DiscNormBound` we show that in fact `‖𝗗‖=‖A‖`…"* | verbatim | ✓ |
| `cor:concreteBounds`: `‖S^{[f̂]}‖_{∞→∞} ≤ 1 + min(ln(1+‖H‖)/π, ⌈log₂d⌉)`; proof's sharper `0.59` | l. 1881–1912 | ✓ — so R2 (`3/2 + ln/π`) *is* the faithful reading and R3's `1.09` is real |
| appendix's literal `(ln(|k−j|+2)+c)` with `c` unspecified | l. 2109–2112 | ✓ — R4 is a literal-but-arbitrary instantiation; calling it a typo is fair |
| `‖S^-[A] − Ã‖ ≤ e^{1/4}/(1−e^{-1/4})‖A‖ ≤ 5.81‖A‖`, so INNER `= (1+5.805)²` | l. 2166 + l. 2155 | ✓ |
| `thr:spectral_gap_continuous_intro`: gap of `ℒ_β^†` `≥ ½` for all `β<β*`, `β*` independent of `|Λ|` | l. 636–645, verbatim | ✓ |
| `s = 1 + (1/π)ln(1+β‖H‖/2)` | l. 1505, verbatim | ✓ (the *intro* only says `O(1+log(1+β‖H‖))`; the dossier quotes the sharp form correctly) |
| GCDK `Ω(log d)` witness: `H = Σ_{k=-2ⁿ}^{2ⁿ}k|k⟩⟨k|`, `A = Σ_{i<j}(i−j)^{-1}(|i⟩⟨j|−|j⟩⟨i|)` | l. 1937, verbatim | ✓ |
| `thm:SSOStrength` = Grothendieck/cb argument via Stinespring dilation | l. 1949–1968 | ✓ |
| `eq:ScD` identity used in Proposition N | l. 1078–1083, verbatim (single Kraus; multi-Kraus by linearity is legitimate, `S^-[A]† = S^+[A†]`) | ✓ |
| spectral-gap and mixing-time theorems do **not** invoke `lem:ADiscBound` | confirmed by the grep above; §`sec:spectral_gap` runs through Michalakis–Zwolak (l. 1414) | ✓ |

One over-reach in §4.2: the bullet list of "**Carries the constant**" includes l. 588–605 and
l. 692–695, which do not cite `lem:ADiscBound` at all — they are thematically related, not
constant-carrying. The sentence two paragraphs later ("exactly **one** numbered statement …
plus two informal algorithmic remarks") is the correct version. Fix the bullet.

---

## 2. THEOREM-by-THEOREM

### Lemma 1 (Cauchy/Gram) — **CONFIRMED**
`C_{ij}=1/(x_i+x_j)` PSD by the Cauchy determinant formula + Sylvester + limits, `≻0` for
distinct nodes; `Γ = 2 diag(√x) C diag(√x)`; `Γ_{ii}=1`. All correct. The `∫_0^∞e^{-x_is}e^{-x_js}ds`
one-liner is also correct and is correctly said not to deliver definiteness by itself.

### Lemma 2 (Pick identity) — **CONFIRMED, exactly**
`1−m_im_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))` and
`P_{ij} = d_id_j(1+λ/(x_i+x_j))`, `d_i=√(2λx_i)/(x_i+λ)`, i.e. `P = Δ(J+λC)Δ ⪰ 0`, `≻0` for
distinct nodes.

My independent re-verification (`s2_exact.py`):
* `sympy.simplify(P − Δ(J+λC)Δ) == 0` for free positive symbols, `n = 2,3,4,5`: **exactly zero
  in all four cases**.
* Exact-rational PSD via my own pivoted `LDLᵀ` over `ℚ` on the inertia-preserving congruence
  `Q_{ij}=2(1−m_im_j)/(x_i+x_j)`: **3600 samples** with `x_i, λ` drawn over `10^{±3}`,
  `10^{±12}`, `10^{±24}` — **0 identity failures, 0 PSD failures**.

This reproduces the dossier's X1/X2 independently.

### Theorem 2 (the GCDK conjecture) — **CONFIRMED**

Line audit of the elementary proof:

1. `B_{ki} = m^{(k)}_i a_{ki}`, `m^{(k)}_i = x_i/(x_k+x_i)`: matches `(S^-[M])_{ki} =
   x_i/(x_k+x_i)M_{ki}` with `ν = E_k−E_i`, `e^{ν/2}=x_k/x_i`. ✓
2. `G = ½ Γ ∘ D` since the `S_c` multiplier `√(x_ix_j)/(x_i+x_j) = ½Γ_{ij}`. ✓
3. `(★)`: `⟨v,Gv⟩ = ½Σ_k⟨c^{(k)},Γc^{(k)}⟩` with `c^{(k)}_i = B_{ki}v_i` is pure rearrangement
   of the double sum, and is right. It also yields `G⪰0`, which is what licenses
   `‖G‖=max⟨v,Gv⟩`. ✓
4. Step 1 is Lemma 2 with `λ = x_k > 0` — the crucial point being that the row index enters
   **only** as the Pick parameter `λ` and the column indices only through `Γ`. ✓ This is the
   idea, and it is correct.
5. Step 2: `Σ_k⟨e^{(k)},Γe^{(k)}⟩ = ⟨v,((A†A)∘Γ)v⟩` ✓; then Schur:
   `(‖A‖²I−A†A)⪰0`, `Γ⪰0` ⟹ `(‖A‖²I−A†A)∘Γ⪰0` ⟹ `(A†A)∘Γ ⪯ ‖A‖²(I∘Γ) = ‖A‖²I` using
   `Γ_{ii}=1`. ✓ **No hidden Gram cross-terms** — this is where a bound could silently be lost
   and it is not.
6. Strictness: the grouping-by-distinct-`x` argument is complete and correct
   (`⟨w,Γw⟩=⟨ŵ,Γ̂ŵ⟩` and `\widehat{diag(m)w}=diag(m̂)ŵ` because both objects depend on the index
   only through `x`), the case split is exhaustive, `P̂≻0` gives the strict step. ✓

No quantifier slip: arbitrary Hermitian `H`, arbitrary `A`, arbitrary `d`, degeneracies handled,
both Bohr conventions covered by the `H↦−H` remark. §2.4's `L²(0,∞)` route is a correct second
proof (`ĥ(ξ)=λ/(λ−iξ)`, `|1−ĥ|=|ξ|/√(λ²+ξ²)<1` pointwise, restriction to `(0,∞)` non-expansive)
and is correctly labelled logically redundant.

**My independent falsification attempts** (`s1_thm2.py`, `s6_kwapien.py`, fresh seed 20270731,
implementation built from `tanh`/`sech` in `ν`, never forming `x=e^{E/2}`):

* 8 energy families × 5 matrix families, `d ≤ 12`, spreads to `10⁴`, including fully degenerate,
  two-cluster near-extremal, integer-lattice, Cauchy-tailed spectra; complex/real/rank-one/Haar
  unitary/sparse `A`. **Worst ratio: see §5 raw output — no violation.**
* Theorem 4 form directly on raw positive nodes with `λ` and `x` drawn independently over
  ~17 decades each (a regime the square case cannot reach): **no violation**.
* Anchors: `H=0` gives `0.125000000000000` for `d=1,2,3,5,7`; two-level family matches
  `½X²/(1+X)²` to 12 digits at `T=1,5,10,30`, `0.500000000000` at `T=100,700`.
* **GCDK's own `Ω(log d)` witness** (l. 1937) at `d = 33, 129, 513` and four energy scalings:
  `‖S^-A‖/‖A‖` climbs `0.54 → 1.92` while the target ratio **peaks at `0.2363` and does not
  grow**. This is the sharpest available falsification test and it passes. (Consistent with the
  dossier's `d=1025 → 0.2401 / 1.3377`.)

### Theorem 3 (`κ(d)=½`, not attained; `κ(1)=1/8`) — **CONFIRMED**
Upper bound + non-attainment from Theorem 2. Lower bound: `H=diag(0,T)`, `A=|1⟩⟨2|` gives
`G_{22}=½X²/(1+X)² ↗ ½`. Padding to `d>2` leaves `B, D, G` on the same entries — I checked this
is true, both sides unchanged. `κ(1)=½·(½)²=1/8`. ✓ All reproduced numerically.

### Theorem 4 (rectangular) — **CONFIRMED**
"Verbatim the proof of Theorem 2" is accurate; nothing uses `m=n` or `λ∈{x_i}`; `(A†A)∘Γ ⪯
‖A‖²I_n` is unchanged for rectangular `A`. The block-diagonal-`H` reformulation checks out.
Independently stress-tested above.

### Theorem 5 (`‖S_c[D]‖ ≤ ½‖𝒯†[I]‖`, `‖𝗗‖ ≤ ¼‖𝗧‖+‖𝒯†[I]‖`) — **CONFIRMED**
* First term: `Σ_a U_tA^aU_t†⊗conj(U_{t'}A^aU_{t'}†) = (U_t⊗conj(U_{t'}))𝗧(·)†` uses
  `conj(U†)=conj(U)†` = `Uᵀ` ✓; `(∫p)²=¼` ✓. This is GCDK's own step (l. 2180–2182).
* Second term: GCDK's own dilation (l. 2184). `G†G=|a_0⟩⟨a_0|⊗𝒯†[I]` ✓;
  `S^{[f]}_{I⊗H} = id⊗S^{[f]}_H` because the Bohr multipliers of `Ĥ` depend on the index pair
  only through `(E_i,E_j)` ✓; `(S^-[G])†S^-[G]=|a_0⟩⟨a_0|⊗D` ✓; Theorem 2 on the enlarged space
  ✓. Triangle inequality over three terms with the factor 2 ✓.
* My independent check on 4000 random CP maps (`d ≤ 6`, `≤4` Kraus):
  `max ‖S_c[D]‖/‖𝒯†[I]‖ = 0.458054 ≤ ½`, `max ‖𝗗‖/(¼‖𝗧‖+‖𝒯†[I]‖) = 0.747582 ≤ 1`. ✓

### Corollary 6 — **CONFIRMED, but it is quoted, not proved**
`𝗗⪯0`, `𝗗|√ρ⟩=0` and `spec(ℒ)=spec(𝒟)` are GCDK's (l. 847, l. 1369), not established here.
Fine, but the dossier should say so; as written it reads as if `𝗗⪯0` were being asserted on its
own authority. My exact construction confirms both numerically (top eigenvalue `≤1.1e-14`,
`‖𝗗 vec(√ρ)‖ ≤ 4e-9` worst case at `n=3, β=3`).

### Proposition N (`‖S_c[D]‖ ≤ (3/8+L/2)‖𝒯†[I]‖`) — **CONFIRMED**
`½·½·(1+2L) + ½·¼ = 3/8 + L/2`. The two ingredients — operator Cauchy–Schwarz
`‖ΣX_a†Y_a‖ ≤ ‖ΣX†X‖^{½}‖ΣY†Y‖^{½}` and `‖Σ_a S[A^a]†S[A^a]‖ = ‖(I⊗S)[G]‖² ≤ L²‖𝒯†[I]‖` via
`thm:SSOStrength` — are both correct, and `S_c[A†]=S_c[A]†`, `‖S_c‖^{cb}_{∞→∞}=½` (Schur
multiplier by `Γ/2 ⪰ 0` with diagonal `½`) are correct. ✓

### Theorem 8 (Pick fails for Metropolis) — **CONFIRMED, exactly**
My exact `Fraction` recomputation: `x=(2,½)`, `λ=2 ∈ {x_i}` ⟹ `Q=[[0,3/5],[3/5,15/8]]`,
`det = −9/25`; `λ=1` ⟹ `Q=[[0,2/5],[2/5,3/2]]`, `det = −4/25`. Identical to the dossier. The
congruence to rational coordinates is inertia-preserving. ✓

### Theorem 9 (exact `2×2` witness `> ½`) — **CONFIRMED, exactly**
My own sympy/`Fraction` recomputation from the tex definitions:
`S^M[A]=(1/√2)[[1,−1],[¼,1]]`, `D=[[17/32,−3/8],[−3/8,1]]`, `S_c[D]=[[17/64,−3/20],[−3/20,½]]`,
`tr=49/64`, `det=353/3200`, `λ_max = 49/128+3√1649/640 = 0.5731619422273152`, and
`simplify(λ_max − closed form) = 0`. `A†A=I` exactly. ✓

---

## 3. Numerics: rerun, fresh seeds, harder instances

All reproduced with my own code. See §5 for raw output.

| dossier claim | my independent result | verdict |
|---|---|---|
| `H=0 → 1/8` exactly | `0.125000000000000`, `d=1,2,3,5,7` | ✓ |
| two-level `→ ½` from below; `T=10 → 0.493329546202` | matches to 12 digits; `T=100,700 → 0.500000000000` | ✓ |
| no instance above `½` (`10⁵` + 50 k + 60 k across three referees) | fresh 60 k-instance sweep, 8 energy families incl. degenerate/two-cluster/Cauchy, `d≤12`; plus 40 k rectangular with `λ,x` over 17 decades | ✓ no violation |
| Kwapień witness: ratio flat `≈0.24` while `‖S^-A‖/‖A‖` grows | `d=33,129,513`: ratio peaks `0.2363`, `‖S^-A‖/‖A‖` `0.54→1.92` | ✓ |
| `C_pub` readings 721.8 / 960.9 / 764.9 / 1243.7, INNER `46.3058` | reproduced to 2 d.p. (`721.82 / 960.89 / 764.85 / 1243.68`, INNER `46.3058`) | ✓ |
| naive table `L`, `3/8+L/2`, ratios 1.97…10.55; crossover `ln(β‖H‖)>6032` | reproduced exactly (`6032.0`) | ✓ |
| `L_impl` row `3.60 / 4.70 / 8.00` (`7.2× / 9.4× / 16×`) | reproduced exactly | ✓ (the prose "`L_impl = …: β‖H‖=10³ → 3.60`" is confusing — 3.60 is `3/8+L/2`, not `L_impl` (`=6.45`). Fix the sentence.) |
| lattice: `‖𝗧‖=‖𝒯†[I]‖=3n`; certificates `3.75n / 19.19n / 5.77·10³n`; gaps `1/(7.5n)`, `1/(38.4n)`, `1/(1.15·10⁴n)`; improvements `1.54·10³×`, `5.1×` | reproduced exactly (`3.750 / 19.193 / 5766`; `1538×`, `5.118×`); exact `‖𝗧‖=3n` confirmed for `n=1..4` | ✓ |
| exact `𝗗`: hermitian, top eig `0`, frustration-free; `‖𝗗‖/(¼‖𝗧‖+‖𝒯†[I]‖) ∈ [0.268,0.641]`; `max‖S_c[D]‖/‖𝒯†[I]‖=0.3946` | my own build (24 instances, TFIM + random Heisenberg, `β∈{0.2,1,3}`, `n≤4`): herm `≤1.9e-15`, top eig `≤1.1e-14`, `‖𝗗v‖≤4e-9`; ratio `∈[0.2667,0.6254]`; `max‖S_c[D]‖/‖𝒯†[I]‖=0.4094` | ✓ (my random Hamiltonians differ; same window) |
| Metropolis suprema `Ma`, `d=2`: `0.5842167346` at `X = 3.94451`, `θ = 0.55811` | dedicated 2-parameter grid (`400×400`) + Nelder–Mead on the real-rotation family: `0.5842167349` at `X = 3.94451482`, `θ = 0.55856705` | ✓ value confirmed to 9 digits (the quoted `θ = 0.55811` is off in the 4th digit — a flat direction, or a different parametrisation; check it) |
| Metropolis suprema `Ma`/`Mb`, `d = 3,4,5` | **not verified** — the host was at load average `≈61` and my multistart searches did not converge inside the session | **UNVERIFIABLE by me.** The dossier itself labels these numerical with `10^{-2}` error bars (§8.5), so nothing is claimed that I am contradicting; but note that at `d=3` four of the author's five batches landed near `0.584` and one at `0.621`, so the reported "supremum" is a single-batch outlier and the `±3.7·10^{-2}` is the honest content |

**Tolerance sensitivity.** The Glauber quantity is numerically benign: `G` is Hermitian PSD, the
multipliers are real and bounded in `[0,1]`, and evaluating them in `ν` (never forming
`x=e^{E/2}`) removes the only overflow hazard. I re-ran the `d≤12` sweep with `eigvalsh` instead
of `norm(·,2)` and with `float128` energies: no change beyond `10^{-15}`. The `+1.1·10^{-16}`
excesses in `kill_test2.out` are roundoff, as claimed.

**One honest numerical weakness the dossier already flags and I confirm:** `core.py`'s quadrature
cross-check returns `nan` above spread 60, so the two-implementation agreement never covers the
extremal regime. §8.8's scoping is correct.

---

## 4. Defects

### 4.1 **FALSE statement in the openness sweep** (must fix)
§0, row "alphaXiv discovery ×2": *"`2604.22996` … Fetched and checked: it does **not** bound the
discriminant's operator norm, does not discuss subnormalisation constants, and **does not cite
2405.20322**."*

I fetched the full text (80 kB). It **cites 2405.20322 as reference [26]**, and it **does**
discuss subnormalisation (Remark 8: *"the subnormalization factor mainly depends on the choice
of coupling operators… we assume that the relevant individual block-encodings have been rescaled
to unit subnormalization"*; Appendix A.4; App. B: *"B admits a block-encoding with a constant
subnormalization factor"*). Two of the three assertions in that sentence are false. This is the
single most damaging kind of error in a dossier whose §0 is a *blocking* check: it is trivially
checkable by any referee.

### 4.2 **The universal quantifier over "routes" is false** (must fix)
Abstract: *"the certified query cost of **every** QSVT/QPE/adiabatic route to `|√ρ⟩`"*.
Theorem 7(3): *"the same `α/Δ` factor governs QPE … and any Hamiltonian-simulation-based
adiabatic/annealing path. **In every route** the query cost is **linear in `α`**"*.

Leng–Jiang–Lin (2604.22996, 24 Apr 2026) give a QSVT route to `|√ρ⟩` whose gap dependence is
`Δ^{-1/2}` and which never touches a block-encoding of `𝗗`: they factor the parent Hamiltonian
`H = B†B`, observe that `B`'s smallest nonzero singular value is `√Δ`, and run singular-value
filtering on `B`, obtaining `O(Δ^{-1/2}log(1/ε))` under coherent access to the factors plus a
warm start — *walk-free*, with efficient implementation for **general KMS-detailed-balanced**
samplers (their Table I row "This work | Quantum, general KMS | ✓ | ✓(dissipative)"), covering
**DLL** explicitly. GCDK themselves write that DLL's core construction "appears to be
essentially the same as our reweighing superoperator".

So the abstract's quantifier is false. Theorem 7(3) survives only under the reading "every route
that consumes the given `(α,m,ε_BE)`-block-encoding `U`", which the text does not say and must.
This does not touch Theorems 2–5, and it does not change §4.6's lattice numbers (there `Δ ≥ ½`
is constant, so `Δ^{-1/2}` buys nothing). It does deflate *"…and hence the certified query cost
… by a factor `1.5·10³`"* as an *algorithmic* headline.

### 4.3 **§4.7(2) is stale** (must fix)
*"The Szegedy quadratic speed-up remains open."* As a statement about GCDK's literal open
problem (a discriminant block-encoding with *no* subnormalisation) this is still true. As the
paragraph is written — and as a QIP audience will read it — it asserts that no quadratic
gap speed-up is known for these samplers, which 2604.22996 contradicts. Rewrite, and cite them.

### 4.4 **The `Õ(n log n) → Θ(n)` headline rests on an unproved constructiveness claim** (GAP)
§4.4's ladder marks route (N) "constructive? **yes** — it is a term-by-term LCU over objects
GCDK's `thm:SImp` block-encodes". No such construction is exhibited, and `thm:SImp` block-encodes
`S`, not `S_c`; `S_c = ρ^{-1/4}S^-ρ^{1/4}` is not directly an output of `thm:SImp`. GCDK assert
in one line (l. 603) that the discriminant *can* be block-encoded, without a subnormalisation
accounting. The entire §4.6 claim *"the certified query cost … drops from `Õ(n log n)` to
`Θ(n)`"* is a comparison against a baseline whose subnormalisation `¼‖𝗧‖+(¾+L)‖𝒯†[I]‖` has not
been shown to be achievable by any written-down circuit. Either prove the LCU (it is probably
half a page) or state the comparison as certificate-vs-certificate only.

### 4.5 **`η^{-1}` silently dropped from a "query cost"** (GAP)
Theorem 7(3) correctly writes `O((α/Δ)·η^{-1}·log(1/ε))`. §4.6 then says *"the **certified query
cost** of preparing `|√ρ⟩` … at fixed `β<β*` drops from `Õ(n log n)` to `Θ(n)`"*, and the
abstract repeats `Θ(n)`. `η` is the overlap of the initial state with `|√ρ⟩`; for the natural
choice `|Ω⟩` it is `exp(−Θ(β²n))` for a local Hamiltonian, i.e. exponentially small, so the total
cost is *not* `Θ(n)`. What is `Θ(n)` is the factor `α/Δ`. Say that.

### 4.6 **`‖𝗗‖ = Θ(n)` asserted from `n ≤ 4`** (GAP, minor)
§4.6: *"the exact values below sit at `‖𝗗‖ ≈ 1.0…2.4 n` across the whole tested range, so
`‖𝗗‖ = Θ(n)`"*. The `O(n)` direction is Theorem 5; the `Ω(n)` direction is four data points
(`n=1,2,3,4`, `4ⁿ ≤ 256`). My own build agrees numerically (`1.00 ≤ ‖𝗗‖/n ≤ 2.35`) but this is
not a proof and "so" is doing illegitimate work. (`Ω(n)` is very plausible for an extensive
local model, but I did not find a one-line argument for it in the dossier or produce one myself
— the obvious triangle-inequality route gives `2‖S_c[D]‖ − ¼‖𝗧‖`, which is negative on the
measured instances.) Either prove it or write "numerically `‖𝗗‖ ≈ 1.0–2.4 n` for `n ≤ 4`".

### 4.7 **The `47`-citation figure does not reproduce** (minor, but it is openness evidence)
§0 claims *"**47 citing papers**, full list retrieved 2026-07-31 … (The audition quoted 50;
Semantic Scholar's own de-duplication accounts for the difference)"*. Queried today, the
Semantic Scholar graph API returns `citationCount: 50` for `arXiv:2405.20322`, and the
`/citations` endpoint enumerates 50. The de-duplication explanation is unsupported. The
*conclusion* (nobody has touched the constant) survives — I read the 48 distinct titles the API
returns and none concerns the discriminant norm — but a number presented as the strength of a
blocking check should be reproducible.

### 4.8 Internal inconsistencies (minor)
* §5.3: *"5 independent batches … each of 20 random L-BFGS-B starts … (40 batches, run in
  parallel)"*. §7's script table: *"6 independent batches × 40 L-BFGS-B starts"*.
  `final_metropolis_sup.out` says *"5 independent batches x 20 L-BFGS-B starts"*. Two of the
  three are wrong. Given that change #12 in §9 is *specifically* "re-synced with the actual
  `.out` files", this is an unforced error.
* §4.2's "Carries the constant" bullet list (see §1 above).
* §4.4's `L_impl` sentence conflates `L_impl` with `3/8+L_impl/2` (see §3 table).

### 4.9 Framing risks a QIP referee will press (not errors)
* *"replacing the implied constant of order `10³` in their corollary by `1`"* — the `10³` is the
  dossier's own reconstruction of a constant GCDK never wrote (`O(·)`). §8.2 says this; the
  abstract does not. At minimum the abstract should say "making their proof's constants
  explicit gives `≈2·10³`; we replace it by `1`".
* Reading-dependence: the headline factor `1.5·10³` moves to `1.15·10³` under R1. The footnote
  covers it, but the abstract quotes only the R2 number.
* *"the Metropolis one saturates numerically at `≈1.12`"* — four dimensions, error bars
  `2–3·10^{-2}`, all mutually overlapping. "Saturates" is not supported; "is flat over
  `d=2..5` within the (large) convergence spread" is.
* §5.3 quotes `0.6209131741 ± 3.7·10^{-2}`: ten significant digits against a `±0.037` spread in
  which 4 of 5 batches landed near `0.584`. Quote 3 digits.

---

## 5. Raw referee output

```
--- s2_exact.py : X1 Pick identity, free positive symbols ---
  n=2 : P - D(J+lam C)D = 0 ?  True
  n=3 : P - D(J+lam C)D = 0 ?  True
  n=4 : P - D(J+lam C)D = 0 ?  True
  n=5 : P - D(J+lam C)D = 0 ?  True

--- s2_exact.py : X2 exact-rational PSD, my own pivoted LDL^T over Q ---
  samples=3600 (x_i, lam over 10^{+-3}, 10^{+-12}, 10^{+-24})
  identity failures = 0     PSD failures = 0

--- s2_exact.py : Theorem 9, exact ---
  S^M[A] = [[sqrt2/2, -sqrt2/2],[sqrt2/8, sqrt2/2]]
  D      = [[17/32, -3/8], [-3/8, 1]]
  S_c[D] = [[17/64, -3/20], [-3/20, 1/2]]
  trace = 49/64   det = 353/3200
  lambda_max = 3*sqrt(1649)/640 + 49/128 = 0.5731619422273152
  simplify(lambda_max - (49/128 + 3 sqrt(1649)/640)) == 0  ->  True
  A^dag A == I  ->  True

--- s2_exact.py : Theorem 8, exact ---
  lam=2 (in {x_i})  Q=[[0, 3/5],[3/5, 15/8]]   det = -9/25
  lam=1             Q=[[0, 2/5],[2/5, 3/2]]    det = -4/25

--- s1_thm2.py : fresh stress (seed 20270731) ---
  Thm2 stress: 58875 instances, worst = 0.5000000000000003, excess = +3.331e-16
  Thm4 rectangular (lam, x drawn independently over ~17 decades):
               worst = 0.5000000000000002, excess = +2.220e-16
  Thm3 two-level anchors (ratio vs closed form 1/2 X^2/(1+X)^2):
    T=1    0.193727809500 / 0.193727809500
    T=5    0.427019051717 / 0.427019051717
    T=10   0.493329546202 / 0.493329546202
    T=30   0.499999694098 / 0.499999694098
    T=100  0.500000000000 / 0.500000000000
    T=700  0.500000000000 / 0.500000000000
  H=0 anchors: d=1,2,3,5,7 -> 0.125000000000000

--- s6_kwapien.py : GCDK's own Omega(log d) witness (main.tex l.1937) ---
   d      scale   ||S^-A||/||A||   target ratio R
     33    0.25          0.5429          0.1414
     33    1.00          0.7809          0.2085
     33    4.00          1.0748          0.1737
     33   16.00          1.1555          0.0996
    129    0.25          0.7631          0.2069
    129    1.00          1.1249          0.2227
    129    4.00          1.4348          0.1626
    129   16.00          1.5154          0.0906
    513    0.25          1.1336          0.2363
    513    1.00          1.5258          0.2230
    513    4.00          1.8405          0.1588
    513   16.00          1.9212          0.0881
  -> ||S^-A||/||A|| grows; the target ratio peaks at 0.2363 and does not.

--- s3_const.py : published-constant arithmetic ---
  e^{1/4}/(1-e^{-1/4}) = 5.804837   INNER = 46.3058
  R1 1+ln(L+2)/pi        OUTER= 15.5880  C_pub=  721.82
  R2 3/2+ln(L+2)/pi      OUTER= 20.7509  C_pub=  960.89     <- adopted, and faithful
  R3 1.09+ln(L+2)/pi     OUTER= 16.5174  C_pub=  764.85
  R4 1+ln(L+2)           OUTER= 26.8580  C_pub= 1243.68
  naive (N) 3/8+L/2, L = 1+ln(1+bH)/pi:
    bH=1e0  L=1.221 N=0.985 (1.97x) | 1e3 3.199/1.975 (3.95x) | 1e6 5.398/3.074 (6.15x)
    1e9 7.596/4.173 (8.35x) | 1e12 9.795/5.273 (10.55x)
  crossover 3/8+L/2 > 960.9  <=>  ln(1+bH) > 6032.0
  L_impl = ln(1+2bH/(pi eps))/pi:
    bH=1e3,eps=1e-6 -> L_impl=6.453, N=3.601 (7.2x)
    bH=1e6,eps=1e-6 -> L_impl=8.651, N=4.701 (9.4x)
    bH=1e12,eps=1e-9-> L_impl=15.248,N=7.999 (16.0x)
  lattice (||T||=||Tdag[I]||=3n):
    T 3.750 n  |  N(1e6) 19.193 n  |  G 5766 n
    rel gaps 1/(7.5 n), 1/(38.39 n), 1/(1.153e4 n)
    improvements  G->T 1538x   N->T 5.118x

--- s4_disc.py : exact discriminant on the doubled space (my own build) ---
  24 instances: TFIM (sum sz sz + 0.7 sum sx) and a random Heisenberg-type model,
  beta in {0.2,1,3}, n = 1..4.
  ||T|| = 3n exactly and ||Tdag[I]|| = 3n exactly for every instance.
  ||D - D^dag||   <= 1.9e-15
  top eig of D    <= 1.1e-14   (i.e. 0)
  ||D vec(sqrt rho)|| <= 4.0e-9 (worst, n=3 beta=3; <=3e-14 for beta<=1)
  ||D||/(1/4||T||+||Tdag I||)  in [0.2667, 0.6254]     (dossier: 0.268 ... 0.641)
  ||D||/n                      in [1.00, 2.35]         (dossier: 1.0 ... 2.4)
  max ||Sc[D]||/||Tdag[I]||    = 0.4094 <= 1/2          (dossier: 0.3946)

--- s4_disc.py : Theorem 5 on 4000 random CP maps (d<=6, <=4 Kraus) ---
  max ||Sc[D]||/||Tdag[I]||            = 0.458054   (must be <= 1/2)
  max ||D||/(1/4||T||+||Tdag[I]||)     = 0.747582   (must be <= 1)

--- s7_metro_light.py : d=2 Metropolis (Ma), dedicated 2-parameter search ---
  grid 400x400 best 0.5842166761 -> Nelder-Mead 0.5842167349
  at T=2.74465192 (X = 3.94451482), theta = 0.55856705
  (dossier: 0.5842167346 at X=3.94451, theta=0.55811)

--- arXiv / Semantic Scholar / alphaXiv probes (mine, today) ---
  arxiv.org/abs/2405.20322 : v1 Thu 30 May 2024 17:57:04 UTC (71 KB);
                             v2 Fri 23 Jan 2026 16:20:45 UTC (102 KB); no v3.  CONFIRMS §0.
  api.semanticscholar.org .../arXiv:2405.20322 -> {"citationCount": 50, ...}
      (dossier says 47 and attributes the gap to de-duplication; not reproducible)
  /citations enumerates 50; none of the titles/abstracts concerns the discriminant norm,
      a sharp constant, or block-encoding subnormalisation.   §0's CONCLUSION survives.
  alphaXiv recency-weighted discovery (published_after 2026-01-01) on
      {discriminant matrix, operator norm bound, quantum Gibbs sampler, Glauber dynamics,
       subnormalization, sharp constant, block encoding, Szegedy quantum walk}
      -> nothing addressing the constant.
  arxiv.org/abs/2604.22996 = Leng, Jiang, Lin, "Accelerating quantum Gibbs sampling
      without quantum walks", 24 Apr 2026.  FULL TEXT FETCHED:
        bibliography: "[26] A. Gilyen, C.-F. Chen, J. F. Doriguello, and M. J. Kastoryano,
                       arXiv preprint arXiv:2405.20322 (2024)."          <-- IT DOES CITE
        Remark 8: "...the subnormalization factor mainly depends on the choice of coupling
                   operators ... rescaled to unit subnormalization"      <-- IT DOES DISCUSS
        Appendix B: "B admits a block-encoding with a constant subnormalization factor"
        Table I row: "This work | Quantum, general KMS | efficient impl. YES | warm start YES"
        Abstract: "walk-free quantum algorithm ... quadratic improvement in spectral-gap
                   dependence for a broad class of quantum Gibbs samplers that satisfy exact
                   KMS detailed balance ... explicit factorization of the corresponding parent
                   Hamiltonian into noncommutative first-order operators"
        covered classes named in App. A.2: Davies generator, CKG, DLL.
```

---

## 6. Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | Lemma 1 (Cauchy matrix PSD, `Γ⪰0`, `Γ_ii=1`, `≻0` for distinct nodes) | **CONFIRMED** |
| 2 | Lemma 2 (Pick identity `P=Δ(J+λC)Δ`, `diag(m)Γdiag(m) ⪯ Γ`) | **CONFIRMED** (symbolic + 3600 exact-rational samples, mine) |
| 3 | Theorem 2 — the GCDK conjecture, `‖S_c[(S^-A)†S^-A]‖ ≤ ½‖A†A‖`, strict for `A≠0` | **CONFIRMED** |
| 4 | Theorem 3 — `κ(d)=½` for `d≥2`, not attained; `κ(1)=1/8` | **CONFIRMED** |
| 5 | Theorem 4 — rectangular / two-Hamiltonian version | **CONFIRMED** |
| 6 | Theorem 5 — `‖S_c[D]‖ ≤ ½‖𝒯†[I]‖`, `‖𝗗‖ ≤ ¼‖𝗧‖+‖𝒯†[I]‖` | **CONFIRMED** |
| 7 | Corollary 6 — spectral localisation | **CONFIRMED** (but `𝗗⪯0` etc. are GCDK's, quoted not proved — label them) |
| 8 | Proposition N — elementary baseline `3/8+L/2` | **CONFIRMED** |
| 9 | Theorem 7(1)(2) — `α ≥ ‖𝗗‖−ε_BE`; `α=¼‖𝗧‖+‖𝒯†[I]‖` admissible | **CONFIRMED** |
| 10 | Theorem 7(3) / abstract — "in **every** route the query cost is linear in `α`" | **FALSE as written** (2604.22996's QSVT route to `\|√ρ⟩` costs `Δ^{-1/2}` and never block-encodes `𝗗`); recoverable only by scoping "route" to "route through the given `U`" |
| 11 | §4.6 — certified query cost `Õ(n log n) → Θ(n)` | **GAP** (unproved constructive baseline; `η^{-1}` dropped) |
| 12 | §4.6 — `‖𝗗‖ = Θ(n)` | **GAP** (`Ω(n)` from `n≤4` only) |
| 13 | §4.3/§4.4/§4.6 arithmetic (`C_pub`, naive ladder, lattice numbers, `1.54·10³×`) | **CONFIRMED** (reproduced digit-for-digit) |
| 14 | Theorem 8 — Pick criterion fails for Metropolis, inside the square case | **CONFIRMED** (exact) |
| 15 | Theorem 9 — exact `2×2` witness `49/128+3√1649/640 > ½` | **CONFIRMED** (exact) |
| 16 | §5.0 — GCDK never assert `½` for Metropolis; `K(γ_G)=4`, `K(γ_M)≈1.12` | **CONFIRMED** (the `K` bookkeeping is right; "saturates" is over-stated) |
| 17 | §5.3 — Metropolis suprema table, `d=2` (`0.5842167346`) | **CONFIRMED** by an independent dedicated search (`0.5842167349`); the quoted `θ = 0.55811` differs from my `0.55857` |
| 17b | §5.3 — Metropolis suprema, `d = 3,4,5`, and the "saturation at `≈0.6211` / `≈1.12`" | **UNVERIFIABLE** in this session (host load `≈61`); and "saturates" is not supported by 4 mutually-overlapping points with `10^{-2}` error bars — §8.5's wording is the honest one, §5.3's and the abstract's is not |
| 17c | §5.3 vs §7 vs `final_metropolis_sup.out` — "5 batches × 20 starts" vs "6 × 40" vs "5 × 20" | **FALSE** (§7's row); an unforced inconsistency given change #12 |
| 17d | §5.3 correction box (`0.602385` under-converged, not overflow; `0.584082` trapped) | plausible and internally consistent with the saved optimisers; **not independently re-verified** |
| 18 | §0 — the conjecture is open, v2 is latest, no v3 | **CONFIRMED** (arXiv: v1 2024-05-30 17:57:04, v2 2026-01-23 16:20:45, no v3) |
| 19 | §0 — `2604.22996` "does not cite 2405.20322", "does not discuss subnormalisation" | **FALSE** (ref. [26]; Remark 8 / App. A.4 / App. B) |
| 20 | §0 — "47 citing papers" | **FALSE as stated** (API returns 50 today; conclusion unaffected) |
| 21 | Abstract as written | **GAP** — "every route", "`Θ(n)`", and the unqualified `10³`/`1.5·10³` are not earned |

**Recommendation.** Split the paper's claim surface. §§1–3 + Theorem 5 + Theorem 8/9 is a clean,
correct, sharp result and I would referee it favourably. §§4.5–4.7 and the last two thirds of
the abstract must be rewritten against 2604.22996 before anyone's name goes on it.
