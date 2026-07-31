# Hostile referee report — `magic-1` audition (`campaign/attempts/magic-1/audition.md`)

**Reviewer:** adversarial referee #2. **Date:** 2026-07-31.
**Mandate:** break it. Every numbered claim checked line by line against the source `.tex`
of arXiv:2410.24202 and arXiv:2503.04101, and re-verified with *independently written*
code (my own stabilizer-state enumerator, my own exhaustive searches, my own rigidity
checks), not by re-running the author's scripts alone.

**Bottom line.** The mathematics is, to my considerable surprise, *sound*. I could not
break any of the nine theorem-claims. Claims 1, 2, 4, 5, 6, 7, 8, 9 are CONFIRMED; Claim 3
is CONFIRMED as stated but its surrounding prose over-reaches in a way that matters for the
verdict. The damage I did find is in the **numerics-and-bookkeeping layer**: two statements
about the author's own scripts are false as committed (§3 item 9, §5's `k3_exact2.py`
bullet), and the Claim 10 table misreports the author's own best `k = 7` value. None of
this changes a theorem, but it is exactly the class of sloppiness that gets a paper
rejected, and one of the two script defects (`k3_exact2.py`) means the headline number of
the `λ*_3` analysis is *not* produced by the script that is cited for it.

I also **strengthened** several of the author's checks: Claims 7 and 8, which the audition
verified only by random sampling at `n = 3, 4`, I verified **exhaustively** (up to Clifford
equivalence) at both `n = 3` and `n = 4` — zero violations; and the `k = 4` search value,
which the audition could only certify exhaustively at `n = 2`, I certified exhaustively at
`n = 3` as well.

---

## 0. What I did

Independent artefacts (all re-runnable), in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/`:

| file | what it does |
|---|---|
| `ind_stab.py` | enumerates `Stab_n` as the **Clifford orbit of `\|0^n⟩`** under `H,S,CNOT` — completely independent of the author's Dehaene–De Moor normal-form code `stab.py`. Reproduces 6/60/1080 and the overlap spectrum `{0, 2^{-j}}`. |
| `exhaust.py` | exhaustive minimisation of `λ_min(G)` using Clifford transitivity **twice**: `s_1 = \|0^n⟩`, and `s_2` restricted to orbit representatives of `H = ⟨S_i, CZ_ij, CNOT_ij⟩` (every element of which fixes `\|0^n⟩` exactly, so the reduction is sound). This makes `n = 3, k = 4` exhaustive feasible. |
| `mindet.py` | exhaustive minimisation of `det G` (for Claim 3). |
| `rigidity.py`, `rigidity4.py` | **exhaustive** (not sampled) verification of Claims 7 and 8 at `n = 3` and `n = 4`, using Clifford invariance to pin one state of each triple. |
| `claims248.py` | symbolic (sympy) verification of Claim 2 for `m ≤ 5`; independent recomputation of the Claim 4 table; `det G_R = (det G)²` on random PSD matrices. |
| `claims69.py` | ~12 000 random configurations at `n = 2,3,4` testing Claim 6 and Claim 9. |
| `bwmin.py` | sanity check of the *linchpin* fact (`min ‖v‖ = 1` on `BW_n`) that both Kalra–Sinha and Claim 4 depend on. |
| `k3_parity.py` | the `k = 3` pattern relaxation **with Claim 8 actually enforced** (the author's script does not enforce it). |
| `search_ind.py`, `fidgap_ind.py` | independent stochastic searches / fidelity minimisation, different algorithm and different seeds from `SEED = 20260731`. |

---

## 1. Is the re-derived problem statement faithful to the source? — **YES**

Checked against `campaign/literature/magic/2410.24202/main.tex`:

* l. 256–257 `th:main2`, l. 259 (`δ_k ≥ 2^{-k}/C`), l. 309 (`δ_k > 2^{-k}/C`) — all three quoted
  verbatim and correctly located.
* `F(φ) = max_{s∈Stab_n} |⟨s|φ⟩|²` — l. 458, matches.
* `G_k` and `λ*_k` — l. 707–714, match the audition's transcription exactly.
* `lm:lambda-min` (`λ*_k > 0`, compactness) — l. 716–718, matches.

**The erratum (MT′) is real.** MT's displayed chain (l. 742) ends
`F(φ) ≥ |⟨s_i|φ⟩| ≥ sqrt(λ*_r/k)`, and since `F` is defined with a *square* and
`|⟨s_i|φ⟩| ≤ 1`, the step `F(φ) ≥ |⟨s_i|φ⟩|` is unjustified; the correct consequence of
their own `‖A†φ‖_∞ ≥ ‖A†φ‖_2/√k ≥ sqrt(λ*_r)/√k` is `F(φ) ≥ λ*_r/k`, i.e.
`δ_k ≥ λ*_k/k` (using `λ*_r ≥ λ*_k` for `r ≤ k`, which holds by eigenvalue interlacing).
MT's stated `δ = min_i sqrt(λ_i/k)` is therefore *too large*. The audition's reading and
its remark that Kalra–Sinha's `‖c‖_1` formulation is unaffected are both correct
(`2503.04101/Lin_lower_bound.tex` never uses the `F ≥ |·|` step).

**Verdict: CONFIRMED** (both the statement re-derivation and the erratum).

---

## 2. Claim-by-claim

### Claim 1 (overlap normal form) — **CONFIRMED**

Proof checked line by line and it is correct:
`tr(ρρ') = 2^{-n}Σ_{P∈S∩S'} ε(P)`; the sign-conflict case gives `tr(ρρ')= -tr(ρρ') = 0`;
otherwise `|S∩S'| = 2^{j}` so `|⟨s|s'⟩|² = 2^{j-n}`. The `Z[i]` step (`N(z)=2^t ⟹ z =
i^u(1+i)^t`, `(1+i)` the unique prime above 2) is right, and
`2^{-(a+a')/2}(1+i)^{a+a'-ν} = ζ_8^{a+a'-ν}2^{-ν/2}` checks out.

Independently verified with my own state enumerator: `|⟨s|s'⟩|² ∈ {0, 2^{-1}, 2^{-2}, 2^{-3}}`
for **all** pairs at `n ≤ 3`, `ν` integral for all pairs at `n = 4`, and (random-Clifford
states at `n = 5, 6, 7`) `ν` integral to `4·10^{-15}` with `max ν = n`, and every non-zero
overlap phase in `(π/4)Z` to `4.4·10^{-16}`. No conditioning or residual-phase artefact.

*Attack that failed:* I looked for a quantifier slip in "`ν = 0` iff `s = s'` up to phase" —
it is fine (`ν=0 ⟹ |S∩S'| = 2^n ⟹ S = S'`).

*Novelty note (not a defect, but relevant to §7/§8):* this is folklore; it is the standard
"stabilizer overlaps live in `ζ_8^m 2^{-ν/2}`" statement.

### Claim 2 (Barnes–Wall tensor basis) — **CONFIRMED**, but see the novelty warning

`det G^{(m)} = 2^{-m2^{m-1}} = k^{-k/2}` and `λ_min = (1-1/√2)^m = k^{-1.771553…}` verified
**symbolically in sympy** (exact rationals `1/2, 1/16, 1/4096, 1/2^32, 1/2^80`) for `m ≤ 5`,
and `ν(x̃,ỹ) = h(x,y)` verified exactly. `|1̃⟩ = ζ_8^{-1}|+⟩` is a unit vector, so each
`|x̃⟩` is a stabilizer state. Every step of the proof is correct.

**Two novelty warnings the author must act on** (the note flags literature risk only for
Claims 7 and 8):

1. The family `{|x̃⟩}` is *not* new: it is verbatim the **definition of `BW_n`** in
   Kalra–Sinha's own preliminaries (`2503.04101/prelims.tex`: "*Define the state
   `|+̃⟩ = 1/(1+i)(|0⟩+|1⟩)`. For each `x ∈ {0,1}^n` define `|x̃⟩ = ⊗ |x̃_i⟩` …
   `BW_n = {Σ a_x |x̃⟩ : a_x ∈ Z[i]}`*"). So the "construction" in Claim 2 is the
   generating set of the very lattice the audition is reasoning about, and the only content
   is the one-line Gram determinant.
2. Worse: `|1̃⟩ = ζ_8^{-1}|+⟩`, so `G^{(m)}` is, up to a diagonal phase gauge (which changes
   neither `det` nor `spec`), the Gram matrix of **all `2^m` tensor products of `|0⟩` and
   `|+⟩`** — exactly the family whose Gram matrix Bravyi–Browne–Calpin–Campbell–Gosset–Howard
   analysed with **ultrametric-matrix machinery**. Mehraban's own survey of the area says so
   explicitly (`2305.10277/main.tex` l. 382: "*The authors of [Bravyi 2019] established an
   exponential lower bound in a restricted setting in which we only consider stabilizer
   states that are tensor products of `|0⟩` and `|+⟩`. They used ultra-metric matrices
   machinery to characterize the Gram matrix of such stabilizer states*"; see also
   `2311.17384` l. 79). Before this is written up, the author **must** check whether
   `det = k^{-k/2}` and `λ_min = k^{-1.7716}` for this family are already in
   `bravyi2019simulation`. If they are, Claim 3 collapses to a remark.

§7's phrasing ("complete proofs of six statements that were not in the literature", "the
Barnes–Wall tensor basis … That settles it") oversells the discovery component of Claim 3.

### Claim 3 (determinant barrier) — **CONFIRMED as stated; the prose around it over-reaches**

(3.1), (3.2) are Claim 2 plus `D_k ≤ det G^{(m)}` — correct.
(3a) is correct and near-tautological: any valid uniform lower bound `B_k` on `det G`
satisfies `B_k ≤ D_k ≤ k^{-k/2}`, so `B_k/e` is `2^{-ω(k)}`.
(3b) is correct.

Independent corroboration: exhaustive minimisation of `det G` at `n ≤ 3` gives
`D_2 = 1/2`, `D_3 = 1/4`, `D_4 = 1/16 = 4^{-2} = k^{-k/2}` — the `k = 4` case attains the
Claim-3 bound exactly, and `k=3` (not a power of 2, so outside the claim) does not.

**Where it over-reaches.** The sentence in "Why this matters" —
*"Proving the Mehraban–Tahmasbi conjecture therefore requires an argument that never
passes through `det G`"* — **does not follow** from (3a)+(3b), and (3b) actually says the
opposite. Work it out: if `λ_min(G) ≥ Φ(det G)` with `Φ` non-decreasing, the bound one
obtains is `Φ(D_k)`, and the constraint from `G^{(m)}` is only `Φ(k^{-k/2}) ≤ k^{-1.7716}`.
Since `D_k ≤ k^{-k/2}`, all one learns is `Φ(D_k) ≤ k^{-1.7716}` — which is *polynomially*
small, i.e. **enormously larger than `2^{-k}`**. A `Φ` of the shape `Φ(t) = (log_2 1/t)^{-c}`
with `c ≳ 3.5` is consistent with every data point in the note and would *prove* the
conjecture. So the "determinant route" is capped at `2^{-0.5 k log_2 k}` only for the
**linear** `Φ(t) = t/e`, i.e. only for the AM–GM step actually used by Kalra–Sinha. The
gap is closed only by (3c), which is explicitly labelled *NUMERICS, not proved*.

Same over-reach is repeated verbatim in §6 obstruction 1 ("the whole determinant strategy
is capped … regardless of how good the determinant lower bound gets. This is the wall, and
it is a theorem, not a difficulty") and, more mildly, in §7. §7's narrower phrasing ("a
theorem explaining why the published method cannot be pushed further") *is* supported.
The author should demote "determinant strategy" to "the `λ_min ≥ det G/e` step" everywhere.

### Claim 4 (improvement by `k^k·8.5^k`) — **CONFIRMED**

This is the one substantive quantitative claim and it survives a hard look.

*Premise.* `L ⊆ BW_n` with `min‖v‖ = 1`: correctly invoked. `2503.04101/prelims.tex` states
exactly this (Fact "Minimal vectors", citing Kliuchnikov–Schönnenbeck, with the scaling
explicitly chosen so that stabilizer states have norm 1), and I sanity-checked it directly:
the `Z[i]`-span of the `|x̃⟩` has `min ‖v‖² = 1` for `n = 1, 2`. Note the implicit phase
gauge (only *some* phase representative of each stabilizer state lies in `BW_n`) is
harmless because `det G` and `spec G` are invariant under `G ↦ D†GD` with `D` diagonal
unitary — I checked that the naive un-gauged span is *not* even discrete (`|0⟩ - |+⟩` has
norm `0.765`), so this point is not vacuous, but the audition's use is correct.

*(I) the AM–GM step on the complex Gram.* Kalra–Sinha do exactly what the audition says:
`Lin_lower_bound.tex` builds "*the Gram matrix for these `2k` vectors*", applies Minkowski
to get `det(G) ≥ (2k)^{-2k}`, and then applies AM–GM to the **same `2k × 2k` matrix**
(`Σ_{j=1}^{2k} λ_j = 2k`). I verified `G_R = [[A,-B],[B,A]]`, `det G_R = (det G)²`,
`λ_min(G_R) = λ_min(G)` numerically. Hence their Minkowski input is *equivalent* to
`det G_C ≥ (2k)^{-k}`, and running AM–GM on the `k × k` complex `G` (trace `k`) gives
`λ_min ≥ det G_C/e ≥ e^{-1}(2k)^{-k}` — the square root of the published bound. The
step `det G = λ_min ∏_{j≥2}λ_j ≤ λ_min ((k-λ_min)/(k-1))^{k-1} ≤ eλ_min` is valid.
**This is a genuine improvement, and it is a correction of Kalra–Sinha's argument.**

*(II) Minkowski II.* `λ_i ≥ λ_1 ≥ 1` and `λ_1⋯λ_{2k}vol(B_{2k}) ≤ 2^{2k}det L` give
`det L ≥ π^k/(4^k k!)`. Correct. (It is also just the packing bound — disjoint balls of
radius 1/2 — so "Minkowski's second theorem" is a grander name than the argument needs,
but nothing is wrong.) I confirmed the claimed `4.27^k/√(2πk)` gain over `(2k)^{-k}`
numerically for `k = 2 … 32`.

*Arithmetic.* I recomputed the whole exponent table from scratch and got
`−25.44 / −13.44 / −7.42`, `−65.44 / −33.44 / −19.53`, `−161.44 / −81.44 / −51.27`,
`−385.44 / −193.44 / −130.26`, `−897.44 / −449.44 / −319.74` — **exactly** the audition's
table. The improvement factor `π^k k^{2k}·2/k! = k^k·8.539^k/√(2πk)` and the extent gain
`k^{k/2}·2.922^k` both check out, as does
`π^k/(4^k k!) = 2^{-k log_2 k + 1.0937k - O(log k)}` and
`‖c‖_1 ≤ √(ek)k^{k/2}2^{-0.547k+o(k)}`.

*What it does **not** do (correctly acknowledged by the author):* the order `2^{-Θ(k log k)}`
is untouched, so the open problem is exactly as open as before.

### Claim 5 (denominator structure) — **CONFIRMED**

The gauge `|s_j⟩ ↦ ζ_8^{-a_j}|s_j⟩` gives `G'_{ij} = ζ_8^{a_i-a_j}G_{ij} = i^{u_{ij}+a_i}(1+i)^{-ν_{ij}}`,
which is in `Z[i,1/2]` with `v = -ν_{ij}`; diagonal entries `1` with `v = 0`. Correct.
`|⟨0^n|+^n⟩|² = 2^{-n}` shows `ν` is `n`-unbounded. Correct.

### Claim 6 (sharp valuation determinant bound `det G ≥ 2^{-T/2}`) — **CONFIRMED**

Proof is right and I could not dent it: `v(det G) ≥ -T` by the ultrametric inequality on
the Leibniz expansion; `det G ∈ Z[i,1/2] ∩ R_{>0} = Z[1/2]_{>0}`, so `det G = 2^{-e}·(odd)`
with `v = -2e`, hence `e ≤ T/2` and `det G ≥ 2^{-e} ≥ 2^{-T/2}` (using `odd ≥ 1`).
Tightness on `G^{(m)}` (via `x ↦ x̄`, `T = km`) is right.

Independent stress test: ~12 000 random non-singular configurations at `n = 2, 3, 4`,
`k ∈ [2,8]`, with `T` from `linear_sum_assignment`: **minimum of `det G / 2^{-T/2}` is
exactly `1.000000`** in all three regimes (i.e. the bound holds and is attained). `det G`
was a dyadic rational in every case, as the proof requires. Pushed further (`bign.py`,
random Clifford circuits, 400 states each at `n = 5, 6, 7`, 2 000 random `k`-subsets each):
**0 violations, `min det G/2^{-T/2} = 1.000000`** at every `n`.

### Claim 7 (ν-triangle inequality) — **CONFIRMED, and verified far more strongly than claimed**

Proof correct (Clifford the *middle* state to `|0^n⟩`, then `ν(s,s') = a`, `ν(s',s'') = a''`,
and `|z| ≥ 1` for `0 ≠ z ∈ Z[i]`). The necessity of the hypothesis `⟨s|s''⟩ ≠ 0` is real.

The audition verifies this by sampling at `n = 3, 4`. Because the statement is Clifford
invariant in all three arguments, one can pin the **middle** state to `|0^n⟩` and get a
genuinely exhaustive check. I did:

* `n = 3`: all `1 080² = 1 166 400` triples with middle `= |0^3⟩` → **0 violations**
  (and 168 252 triples where the right side is finite but `⟨s|s''⟩ = 0`, i.e. the exception
  is not vacuous).
* `n = 4`: all `9 × 36 720 = 183 600` Clifford-class representatives → **0 violations**.
* Beyond exhaustive range (`bign.py`, 400 random-Clifford-circuit states each):
  `n = 5, 6, 7`, all `400³ = 64 000 000` ordered triples per `n` → **0 violations** at every
  `n`. (Max `ν` observed `= n`, as Claim 1 predicts.)

Reporting nit in the other direction: the audition describes `nu_metric.py`'s `n = 3` run as
"800 000 sampled + all triples through the fixed reference". Reading the script, its
`for j in range(M)` loop with the outer-sum `np.add.outer(nu[:,j], nu[j,:])` is in fact
**fully exhaustive over all `1080³` ordered triples**. The note *understates* its own
evidence here — harmless, but symptomatic of the imprecision documented under Claim 10.

### Claim 8 (Bargmann-phase parity) — **CONFIRMED, likewise strengthened**

Proof correct: with `s_1 = |0^n⟩` and the amplitudes at `x=0` gauged real positive,
`Δ = 2^{-(a_2+a_3)}w`, `w = i^u(1+i)^t`, `t = ν_{12}+ν_{13}-ν_{23}`, so
`p ≡ ν_{12}+ν_{13}+ν_{23} (mod 2)`.

Exhaustive check (pinning `s_1 = |0^n⟩` by Clifford invariance):
* `n = 3`: 416 973 triples with all overlaps non-zero — modulus mismatches 0, phase outside
  `(π/4)Z` 0, **parity violations 0**.
* `n = 4`: 98 811 Clifford-class triples — 0, 0, **0**.
* `n = 5, 6, 7` (400 random-Clifford-circuit states each): 19 789 066 / 19 493 806 /
  19 048 708 triples with all overlaps non-zero — **0 parity violations**, and the phases
  were in `(π/4)Z` to `4.4·10^{-16}`. Claim 1's `ν`-integrality also holds to `4·10^{-15}`
  on the same samples, i.e. no silent conditioning/phase problem lurking at larger `n`.

### Claim 9 (distance reformulation) — **CONFIRMED**

`(G^{-1})_{jj} = 1/d_j²`, `max_j (G^{-1})_{jj} ≤ λ_max(G^{-1}) ≤ tr(G^{-1})` gives
`min_j d_j²/k ≤ λ_min(G) ≤ min_j d_j²`; the passage to infima is legitimate (for the lower
direction because every `(s_1,…,ŝ_j,…,s_k,s_j)` is admissible in the definition of `μ_k`).
Verified numerically on 12 000 random configurations: `λ_min/(m/k) ∈ [1.17, ∞)`,
`λ_min/m ≤ 1.000000` throughout. This is textbook linear algebra, correctly applied.

### Claim 10 (numerics for small `k`) — **GAP** (the table is not what the author's own scripts produce)

The *mathematics* is fine — these are rigorous **upper** bounds on `λ*_k` and I reproduced
or improved on the certification of several of them:

* `k = 2, 3`: exhaustive at `n = 2` **and** `n = 3` (my `exhaust.py`) → `0.2928932188`,
  `0.1339745962` — matches.
* `k = 4`: the audition can only say "exhaustive `n = 2`". I ran it exhaustively at
  **`n = 3`** too (6 Clifford orbit reps × `C(1078,2)` = 3.5 M tuples): minimum is
  `0.0340741737109`. **The audition's `k = 4` entry is now exhaustively certified at
  `n ≤ 3`, not just `n = 2`.**
* `k = 5, 6`: my independent search (different algorithm — full-candidate best-improvement
  with random kicks — different seed 777, 1424 / 734 restarts, 700 s each) reproduces
  `0.01746913155` and `0.004648472380715` **exactly** (agreement to `5·10^{-15}`) and could
  not beat either. `k = 7, 8` were still running when this report was written (the host was
  at load ≈ 80 from concurrent jobs); note however that the author's *own* two scripts
  already disagree at `k = 7` and `k = 8` (see defect 1 below), so those two rows should be
  regarded as unsettled in either case.
* Claim 3(3c)'s band `λ_min/det G ∈ [0.53, 0.66]` reproduces (`0.5359 … 0.6573`), and the
  `det G = 2^{-5},2^{-7},2^{-9},2^{-12}` values for `k = 5..8` reproduce.

But three things in the table and its surrounding text are **wrong as committed**:

1. **The `k = 7` entry is not the best value the author found.** The table reports
   `λ_min = 0.0012838486` ("best found"), which comes from `search_lambda.py`
   (`search_results.npy`). The author's *other* script, `search3.py`, logged
   `k = 7 λ_min = 0.00119756260027` in `run_n3.log` and stored it in `best_n3.json`;
   I re-verified that configuration: it is a genuine rank-7 tuple with
   `λ_min = 0.0011975626`, `det G = 2^{-9}`. So the "best found" column is wrong by
   7 %, and the "mode" column ("search `n=3` (`n=4` search only reached 0.001769)") is
   misleading. The direction of the error is conservative (a smaller `λ` only strengthens
   the "not `2^{-Θ(k)}`" reading — the ratio to `k^{-k/2}` becomes `1.087` instead of
   `1.165`), but a table that contradicts the committed logs is a referee magnet.
2. **§3 item 9 claims a regression test that does not exist.** "*the corrected search …
   now carries a regression test (`search3.py`, batch-vs-direct assertion)*". `search3.py`
   contains **zero** `assert` statements (`grep -c assert search3.py` → `0`). Since item 9
   is the author's account of a bug that invalidated an earlier run, the absence of the
   claimed guard is material.
3. **The linear-fit numbers are not reproducible.** "*the best straight-line fit
   `−log_2 λ ≈ 1.81k − 1.84` has residuals up to 1.35 bits*". Least squares on the table's
   own values gives `1.743k − 2.237` (k=2..8), `1.848k − 2.898` (k=3..8) or
   `1.924k − 3.409` (k=4..8), with max residuals `0.91 / 0.73 / 0.0` respectively — I could
   not obtain `1.81k − 1.84` or a `1.35`-bit residual under any windowing I tried. The
   companion claim ("the fit `≈ 0.5 k log_2 k` has residuals under 0.9 bits over `k = 4..8`")
   **does** reproduce (max `0.875`). No script produces these fits.

The honest caveat ("`k ≤ 8` cannot distinguish `ck` from `c'k log k`") is correct and
appropriately placed.

### Claim 11 (the Gram route is empirically lossy) — **CONFIRMED (as a statement about these configurations)**

The computation is what it says it is. Cross-validation: my Clifford-orbit enumeration and
the author's normal-form enumeration agree as sets of rays at `n = 3` (every one of the
author's 1080 states has modulus-1 overlap with one of mine), and recomputing the first
table with **my** `Stab_3` reproduces it to six digits:

```
 k          lam        lam/k   F(min-eig) [my Stab_3]     ratio
 2     0.292893     0.146447                 0.853553       5.8
 3     0.133975    0.0446582                 0.622008      13.9
 4    0.0340742   0.00851854                 0.775238      91.0
 5    0.0174691   0.00349383                 0.630809     180.5
 6   0.00464847  0.000774745                 0.625505     807.4
 7   0.00128385  0.000183407                 0.672306    3665.7
 8  0.000159619  1.99524e-05                 0.732761   36725.5
```

The author's own span-minimisation (`fidgap.log`) re-runs and reproduces
(`min F ≈ 0.52 … 0.79`). My harder independent span-minimisation (softmax-annealed
projected gradient, 20 000 starts, `fidgap_ind.py`) was **abandoned under machine load and
did not complete**, so I am not claiming it as corroboration; the qualitative point rests
on the min-eigenvector table above, which I did reproduce independently. The
"*Does not establish*" paragraph is accurate and necessary — this is
a statement about the `λ`-extremal tuples, not about `δ_k`. One over-description in the
neighbouring text (Claim 10 (iii)): "*`λ_min ≈ 0.6·det G`, i.e. all other eigenvalues are
`≈ 1`*" — on the `k = 8` extremal tuple the other seven eigenvalues are
`0.59, 0.76, 0.84, 1.16, 1.24, 1.41, 2.00`, so "`≈ 1`" should be "of product `≈ 1.6`".
The rest of (iii) ("sparse, many orthogonal pairs, all finite `ν_ij ∈ {2,3}`") checks out
exactly (40 of 56 off-diagonal entries vanish at `k = 8`).

### Claim 12 (`λ*_k = 2^{-Θ(k log k)}`; `λ*_k` is the wrong object) — **UNVERIFIABLE (it is a conjecture, correctly labelled)**

Cannot be checked; the supporting evidence (Claims 3, 6, 10) is as described. Two notes:

* The supporting upper bound `δ_k ≤ F(|H⟩^{⊗n}) = cos^{2n}(π/8) = k^{-0.571}` at
  `k = χ(|H⟩^{⊗n}) = 2^{0.4n}` is arithmetically consistent
  (`log_2 cos²(π/8) = −0.22836`, `n = 2.5 log_2 k` ⟹ `k^{-0.5709}`), but the exponent `0.4`
  for the **exact** stabilizer rank is asserted without a citation. With the safe classical
  exact bound `χ ≤ 7^{n/6} = 2^{0.4679n}` one gets `k^{-0.488}` instead. The qualitative
  conclusion ("only polynomially small in `k`") is robust either way, but the number needs
  a reference and needs to be an *exact*-rank bound, since `δ_k` here is about `χ`, not `χ_δ`.
* The redirection ("a proof must use that `F` maximises over **all** stabilizer states") is
  a reasonable reading of Claim 11, and is honestly flagged as not a theorem.

---

## 3. The `λ*_3` analysis (§3 item 8, §5, §6 item 4) — **GAP: the cited script does not produce the cited number**

This is the sharpest defect I found.

The audition states, in three places, that the pattern relaxation "*minimise `λ_min` over
all Hermitian matrices whose entries obey Claims 1, 7, 8*" has optimum
`1 − cos(π/9) = 0.0603074`, and §5 attributes it to `k3_exact2.py`, described as
"(Claims 1+7+8)", concluding "*Establishes (modulo that lemma): `λ*_3 ∈ [0.060307, 0.133975]`*".

**Running `k3_exact2.py` as committed prints something else:**

```
  lambda_min=0.034074173711   (nu12,nu13,nu23,phase*pi/4)=(3, 1, 3, 4)  [all-nonzero]
  ...
RIGOROUS LOWER BOUND:  lambda*_3 >= 0.034074173710931  from pattern (3, 1, 3, 4)
```

The reason is that the script loops `for m in range(8)` with **no parity filter** — Claim 8
is *not* implemented, contrary to the §5 description. The five patterns that beat
`0.0603074` — `(3,1,3;m=4)`, `(3,3,1;m=4)`, `(2,2,2;m=3)`, `(2,2,2;m=5)`, `(1,3,3;m=4)` —
all violate `p ≡ ν_{12}+ν_{13}+ν_{23} (mod 2)`, so they *are* excluded by Claim 8; when I
add the one-line filter (`k3_parity.py`) the minimum becomes exactly `0.060307379214` and
is attained precisely on the permutations of `(1,3,3)` with phase `ζ_8^{±3}`, as §6 item 4
says. So **the number is mathematically right but the committed script does not support
it, and states a weaker "rigorous lower bound" instead.** Anyone who runs the scripts as a
referee will see the contradiction immediately.

Two further remarks on this section:

* The §6 item 4 non-realisability argument (`ν_{12} = 1 ⟹ |A_2| = 2 ⟹ w ∈ {1,2,1±i,0}
  ⟹ Δ/|Δ| ∈ {1, ζ_8^{±1}}`) is **correct**, and it correctly covers the relabelled
  optima `(3,1,3)` and `(3,3,1)` since `Δ` is invariant under cyclic relabelling and
  conjugated under a transposition, and `{1, ζ_8^{±1}}` is conjugation-closed.
* The truncation-lemma sketch is sound where I checked it, and is *more* generous than
  needed: Gershgorin with `λ_min < 1/16` forces `ν_{12} ≤ 2`, and for `ν_{12}=1` forces
  `ν_{13} ≤ 4` (the note says `≤ 7`) and then `ν_{23} ≤ 5` by Claim 7 (the note says `≤ 8`).
  The author's flag ("I have **not** written this out in full … the one place where I am
  relying on a sketch") is honest and the sketch does close.
* `k3_exact.py`'s docstring justification ("*any triple with `min(a,b,c) ≥ 9` has
  `λ_min > 0.86`, so `a,b,c ≤ 8` suffices*") is a non-sequitur — bounding the *minimum*
  of `a,b,c` does not bound the others — but this is superseded by `k3_exact2.py`'s
  `NUMAX = 40` and by the §5 truncation lemma, so nothing depends on it.

---

## 4. Does the whole thing constitute the progress the headline asserts?

The headline of §7 is **PARTIAL**, with three advertised deliverables. My assessment:

1. **"A quantitative improvement of the best published bound that halves the leading term
   of the exponent (`k^k·8.5^k`)".** *True and verified.* Caveat for the write-up: source
   (I) is a *correction* of Kalra–Sinha's proof (they lost a square by putting AM–GM in the
   realified space), and source (II), the dossier's flagged "Minkowski II" idea, contributes
   only `4.27^k` and is really just the sphere-packing bound. The improvement leaves the
   order `2^{-Θ(k log k)}` intact, so the *open problem is untouched*. The §8 plan already
   says the Kalra–Sinha authors must be contacted; I would go further and say the paper
   must be framed as "correction + modest improvement", not as a new technique.
2. **"A theorem explaining why the published method cannot be pushed further" (Claim 3).**
   *True for the published method* (`λ_min ≥ det G/e`). *Not true* for "any argument that
   passes through `det G`", which is what §6 obstruction 1 and the "Why this matters"
   paragraph assert — see Claim 3 above. Also, the object doing the work (the `|x̃⟩` family)
   is the definition of `BW_n` in the cited paper's own preliminaries, so the theorem is a
   one-line evaluation rather than a discovery. It is correct and worth stating; it is not
   a "wall".
3. **"Numerical evidence that the entire quantity both papers bound is the wrong one"
   (Claims 11–12).** *Supported*, at `n ≤ 3`, `k ≤ 8`, on `λ`-extremal tuples only, and
   correctly caveated.

The verdict **PARTIAL**, the refusal to call the conjecture resolved, and the recommendation
to drop `magic-1` as a *headline* problem are all, in my judgement, correct and
well-calibrated. The §8 "10 pages" plan is realistic in content, but two of its rows
("Claims 7, 8 … literature risk", "`λ*_3` exactly") are less finished than the note implies,
and the `k3_exact2.py` defect above must be fixed before anyone else runs the scripts.

**Required fixes before this is submittable:**
(a) add the Claim-8 parity filter to `k3_exact2.py` (one line) — otherwise the note's
`λ*_3 ≥ 0.060307` is contradicted by its own script;
(b) correct the `k = 7` row of Claim 10 to `0.0011975626` and re-derive the ratios in
Claim 11's table;
(c) either add the claimed batch-vs-direct regression test to `search3.py` or delete the
sentence in §3 item 9;
(d) recompute or delete the "`1.81k − 1.84`, residuals up to 1.35 bits" fit;
(e) restrict "the determinant wall" language to the `λ_min ≥ det G/e` step, and say
explicitly that (3b) leaves a non-polynomial `Φ` open and that only the unproved (3c)
would close it;
(f) attribute the `|x̃⟩` family to `kliuchnikov2024stabilizer` / Kalra–Sinha's preliminaries;
(g) cite the exact-stabilizer-rank exponent used in Claim 12.

---

## 5. Openness

I have no network access and cannot re-run the citation sweep. The dossier
(`open_problems_verified.json`, `magic-1`) records `verdict: OPEN` with five logged
searches; the audition's §0 adds a claimed live Semantic Scholar sweep with 16 citing
papers, which is consistent with the dossier's own record. I mark this **UNVERIFIABLE**
rather than confirmed, and note the audition itself flags "Residual risk: small but
nonzero."

---

## 6. Summary table

| item | verdict |
|---|---|
| §1 statement re-derivation + (MT′) erratum | CONFIRMED |
| Claim 1 overlap normal form | CONFIRMED (folklore) |
| Claim 2 Barnes–Wall tensor basis | CONFIRMED (family is KS's definition of `BW_n`) |
| Claim 3 determinant barrier | CONFIRMED as stated; prose over-reaches beyond the linear-`Φ` case |
| Claim 4 `k^k·8.5^k` improvement | CONFIRMED |
| Claim 5 denominator structure | CONFIRMED |
| Claim 6 `det G ≥ 2^{-T/2}`, sharp | CONFIRMED |
| Claim 7 `ν`-triangle | CONFIRMED (exhaustive at `n = 3,4`; 64 M triples each at `n = 5,6,7`; 0 violations) |
| Claim 8 Bargmann parity | CONFIRMED (exhaustive at `n = 3,4`; ~19 M triples each at `n = 5,6,7`; 0 violations) |
| Claim 9 distance reformulation | CONFIRMED |
| Claim 10 small-`k` numerics | GAP — `k=7` value contradicts the author's own log; non-existent regression test; irreproducible fit constants |
| Claim 11 fidelity gap | CONFIRMED (for these configurations) |
| Claim 12 `λ*_k = k^{-Θ(k)}` | UNVERIFIABLE (labelled a conjecture); uncited exact-rank exponent |
| §5/§6 `λ*_3 ∈ [0.060307, 0.133975]` | GAP — the cited script omits Claim 8 and prints `0.034074` instead |
| §0 openness | UNVERIFIABLE |

I set out to break this and could not break the mathematics. The defects are in the
reporting layer, and they are fixable in an afternoon.
