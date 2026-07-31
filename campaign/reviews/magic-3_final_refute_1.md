# Hostile referee report — `magic-3` FINAL dossier

**Target.** `campaign/attempts/magic-3/final.md` (deep-solve round, 2026-07-31).
**Problem.** Cudby–Strelchuk, arXiv:2307.12654 line 729: `χ_G(|M⟩^{⊗2}) = 4`.
**Referee.** Fresh; had not seen this material before. All verification below uses code I
wrote from scratch in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/final_ref/`
(`ext.py`, `thmC.py`, `bideg.py`, `wsolve.py`, `fastlm.py`, `als.py`, `simil.py`,
`extra.py`). Nothing from the author's directory was imported into my code; the author's
scripts were separately *re-run* for reproducibility. The two earlier reviews
(`magic-3_refute_{1,2}.md`) were read **after** all of the below was produced.

---

## 0. Executive summary

The mathematics survived. I attacked every theorem line by line and re-derived the two
load-bearing computations (Theorem C's exact `Ω(λ)`, and the bidegree system with its signs)
from scratch, and I could not find a false theorem. In particular the three items that changed
most since the audition — **Theorem 4's new uniform proof**, the **`(2,2)` sign fix**, and the
**Theorem A/B/C engine** — are all correct.

What I *did* break is the **presentation of the numerical certificate** and two **provenance
claims**, and I am raising one **openness risk that is materially larger than §9 item 6
admits**.

Ranked:

1. **[FRAMING — the sharpest puncture] The "striking exact value" argument of §7.2 is
   unfounded, and I can explain the plateau completely.** The observed minimum is not an
   accident of `Ω_*`; across the whole family the numerics obeys

   > `dist²(a e_A + b e_B + cΘ, W) = min(a², b², 4c²)`   (empirically, all 19 data points).

   All three terms are the values of *explicitly known* strata of `W̄`: drop `e_A` (Prop. Q1
   gives `(0,b,c) ∈ W`, residual `a²`); drop `e_B` (residual `b²`); or keep `a,b` exact inside
   the Theorem-7 family `M = M' = 0`, where the `(2,2)` block is `α⊗γ' + α'⊗γ` of rank `≤ 2`,
   so the best approximation of `cΘ = −c·Id₆` leaves exactly `(6−2)c² = 4c²`. `Ω_* = (2,2,1)`
   is precisely the point where **all three tie at 4**. So "`2.857… = 2/7` exactly", presented
   as "*further evidence — though still not proof — that dist(Ω_*, W̄)² = 4*", is not evidence
   at all: it is the best trivially available upper bound, computed at the one representative
   where the bound is maximally degenerate. This paragraph must be deleted or rewritten.
   (I verified the formula on `(1,1,1) → 1`, `(1,1,2) → 1`, `(1,2,3) → 1`, `(1,1,0.37) → 0.5476
   = 4·0.37²`, `(4,1,2) → 1`, `(1,1,0.5) → 1`, `(1,1,0.1) → 0.04`, `(1,1,10) → 1`,
   `(17,17,4) → 64 = 4·4²`, `(2,2,1) → 4`, `(4,1,1) → 1`, `(9,1,1) → 1` — the first eight are
   *the dossier's own committed outputs*, re-derived; the rest are mine.)
2. **[FRAMING] The "27–30 orders of magnitude", "decisive" margin is representative-dependent
   and would look bad at another representative of the *same* GL-orbit.** The dossier's own
   Remark after Theorem C says the `GL`-class of `a e_A + b e_B + cΘ` depends only on `ab/c²`,
   so the criterion may be run at any convenient member. `Ω_* = (2,2,1)` has `ab/c² = 4`; so
   does `(4,1,1)`. I get `dist²((4,1,1)) = 1.000000` with `‖Ω‖² = 23`, i.e. **relative residual
   `4.35·10⁻²` — below the dossier's own "random 4-form, NOT in `W`" control of `7.7·10⁻²`.**
   Worse, the dossier's own `s26_nf.out` reports `(1,1,10)` at `1.661·10⁻³` (I reproduce
   `1.661130·10⁻³`), 46× below that control, and `s25.out` reports the *actual* `Ω(ξ)` family
   members at `9·10⁻⁶ … 4·10⁻⁴`. A referee who opens those files will conclude the
   relative-residual statistic is meaningless and that only the absolute plateau (`4` vs `10⁻³¹`)
   carries signal. Say that, and drop "30 significant digits of margin" from the abstract.
3. **[PROVENANCE — FALSE as stated] `s27.out` is stale and mislabels the decisive control
   row.** The committed `s27.out` contains
   `control: a=0 -> e_B+Theta   min 1.250e-01` — which, read literally, says the `a = 0`
   boundary is **not** in `W`, contradicting Prop. Q1 *and* the dossier's §7.2 table (which
   lists `e_B+Θ` at `3.4·10⁻²⁹`). I re-ran `s27_certify.py 60 4`: the current script prints the
   same six numbers with *different* labels (`e_A+e_B+Theta (abc != 0)` → `1.250e-01`;
   `control: e_B+Theta, a=0 (IN W)` → `3.425e-29`). So the numbers are right and the committed
   artifact's labels are wrong. But §7.2 opens with "**Provenance, exactly.**" and names
   `s27.out` as the source of six rows it does not, as committed, contain. Regenerate the file.
4. **[PROVENANCE — FALSE as stated] §5's description of `s28_bidegree.py` is not what the
   script does.** §5 claims the script verifies "*imposing `M' = −α̃⁻¹α̃'M` drives the `(3,1)`
   block to `2.7·10⁻¹⁵` (control with a random `M'`: `10.1`); imposing `M' = −Mγ̃'γ̃⁻¹` drives
   the `(1,3)` block to `2.0·10⁻¹⁵`*". The committed `s28_bidegree.py` contains **no `(1,3)`
   check and no random-`M'` control**, and prints none of those three numbers (what it does
   print for `(3,1)` is an uninterpretable "ratio spread over entries: 2.026e+16"). The
   underlying facts are *true* — I verified them independently (`1.97·10⁻¹⁵` and
   `4.46·10⁻¹⁵` respectively, with the random-`M'` control at `11.4`) — but the sentence as
   written is a false citation of an artifact.
5. **[OPENNESS — the largest unretired risk, and larger than §9 item 6 says]** See §5 below.
   Short version: **arXiv:2407.20934** (Reardon-Smith, 2024) *cites the source paper* and proves
   the FLO extent is multiplicative for 4-qubit parity eigenstates, hence
   `ξ_G(|M⟩^{⊗2}) = ξ_G(|M⟩)² = 4`. If the standard extent-vs-rank inequality `ξ ≤ χ` transfers
   to the Gaussian dictionary, the conjecture was settled in July 2024. `final.md` never
   mentions this paper; the audition dismissed it in a single clause without addressing the
   inequality. This must be settled before submission, and it is not a "web sweep" issue —
   the paper is already in the dossier's own citation dump.
6. **[GAP, minor] Theorem 9's proof omits one case**: `m = 3`, atoms pairwise non-proportional,
   `dim P = 1`. Theorem 3 only produces `Z∧Z' = ψ_4` when `dim P = 2`; the `dim P ≤ 1` argument
   given is attached only to the "two `s_i` proportional" branch. One-line fix (the same
   `rank B_Ω` argument works verbatim, and Theorem B's proof *does* list this case).
7. **[GAP, minor] Prop. Q2's last step is not proved.** "`D(R)` is invertible because
   `rank(D(R)Λ²M) ≥ 4` with `Λ²M` invertible, together with the eigenvalue list" — with
   `Λ²M` invertible, `rank(D(R)Λ²M) = rank D(R) = rank(cId − K)`, which can be **5** (exactly
   when `c` is one of the two nonzero eigenvalues of `K`), and that is compatible with
   `κ' = 0`, `rank D(R) = 5`. So the "Moreover `Λ²M = c·D(R)⁻¹ + …`" clause is unjustified.
   The *main* claim of Q2 (`M` invertible) is fine and I checked it.
   Separately, §0 paraphrases Q2 as "*any hypothetical solution must have `M` invertible*",
   silently dropping its `Pf(α) ≠ 0` hypothesis. The `Pf(α) = 0` stratum is untouched here
   (Theorem 8's case (b) does not transfer: it used `Ω_{(2,2)} = 0`).
8. **[SLOPPY] §0(VI) and §7.2's error bar say "`≤ 6·10⁻³²` for every control 4-form that is in
   `W`"**, contradicted by the dossier's own rows `3.4·10⁻²⁹` and `4.4·10⁻²⁹` for `e_B + Θ`.
   (My solver does reach `2.8·10⁻³²` on that target, so the claim is achievable — but not by
   the committed run.)
9. **[SLOPPY] §7.4's six `ε_i+ε_j` rows must be equal** — the six classes are permuted
   transitively by the Weyl group of the `SL(4)` that stabilises `Ω_*`, realised by signed
   permutation matrices — yet the table reports `5.039926 … 5.275888`, a 5 % spread. The sweep
   is under-converged (my analytic optimisation of that stratum gives `5.0`). Harmless, since
   Q4 is a theorem, but it is presented as data.

**Verdict: not submission-ready.** The mathematics is genuinely good and, with items 3–9
fixed, the *conditional* paper of §10 is a real paper. But item 5 has to be retired first: if
`ξ_G ≤ χ_G`, the headline is two years old.

---

## 1. Citations against the source tex — CONFIRMED

Checked line by line against `campaign/literature/magic/2307.12654/revised_manuscript_2.tex`:

| dossier claim | tex | verdict |
|---|---|---|
| line 686 `|M⟩ = (|0⟩+|15⟩)/√2` | ✓ verbatim | ok |
| line 692 definition of `χ_G` (least `k`, `c_i ∈ ℂ`, `|s_i⟩` Gaussian) | ✓ | ok |
| line 699 `χ_G(|M⟩)=2`, `χ_G(|M⟩^{⊗k}) ≤ 2^k` | ✓ (source's own typo `\ket{M}^{\otimes k}` unclosed) | ok |
| line 729 the conjecture | ✓ | see note |
| line 748 `\begin{prop}` symmetry-restricted `χ̃_G(|M⟩|M⟩) = 4`, `O_j = Z_{4j−1}Z_{4j}` | ✓ | ok |
| line 209 `G_n := {U|0⟩^{⊗n} : U ∈ 𝒢_n}`, "*Since MGCs preserve the parity of inputs, these states are of definite even parity*" | ✓ (209–211) | ok |
| line 297 `f(0,15) = a_0a_{15} − a_3a_{12} + a_5a_{10} − a_6a_9` | ✓ `eq:f_0_15` | ok |
| line 813 "*further results on lower bounds … will require new techniques*" | ✓ | ok |
| appendix's third case "*the reasoning follows much as the above, and we exclude the details*" | ✓ line 1341 | ok |

*Note on the conjecture quote.* The tex actually reads "`we conjecture that the Gaussian rank
of 2 copies of $\ket{M}$ is $\chi_2(\ket{M}) = 4$`" — the source's own notation slip. The
dossier renders it as `χ_G(|M⟩^{⊗2}) = 4`. Meaning preserved, but a quotation offered as
verbatim (`line 729: "we conjecture that …"`) should reproduce the symbol the source used, or
mark the substitution.

*On §8.3.* The claim "*the source's appendix explicitly treats `a_0^i = 0` in sub-cases*" is
correct (two such subsections exist), and the dossier's mitigating remark that the last case
is "*only sketched*" is if anything generous: the third case is **entirely omitted**, and the
whole appendix is introduced as "*a sketch proof of Prop. rank to give a flavour of our proof
techniques*" (line 1226). The incomparability witness is also correct: `|00110000⟩ = e_3∧e_4`
is an even computational basis state (hence Gaussian), satisfies `Z_3Z_4 = Z_7Z_8 = +1`, and
has zero vacuum amplitude — so `S_sym ⊄ U₀`. §8.3 is honest and I have no complaint about it.

---

## 2. Theorems, line by line

Conventions independently rebuilt (`ext.py`, own `wedge_sign`, own 256-dim algebra):
`Φ = 1 + e_A + e_B + e_{[8]}` with all four signs `+1`; `e_A∧e_B/E = +1`; `Θ∧Θ/E = 6`;
`e_A∧Θ = 0`; `‖Θ‖² = 6`; `‖Ω_*‖² = 14`; `Θ = −Σ_{i<j}θ_{ij}` exactly. All ✓.

**Theorem 1 (chart).** CONFIRMED. `ι_i exp^∧N = (ι_iN)∧exp^∧N`; `{b_i,b_j} = −N_{ij}−N_{ji} = 0`;
`W_ψ ∩ span{a_i^†} = 0` because `ker(e_c∧·) = e_c∧Λ^•` has zero `∅`-component. Cartan is now
cited explicitly (change-log 10) — good.

**Theorem 2.** CONFIRMED (trivial).

**Theorem 3 (pencil lemma).** CONFIRMED. I re-derived (c): Cauchy–Binet gives
`det S = Σ_{i<j}ν_iν_j d_{ij}²`; the kernel relation forces `ν ∝ (d_{23},d_{31},d_{12})`, and
substituting gives `det S = d_{12}d_{23}d_{31}/D` — the dossier's value, and I get the same.
(d) is correct and the "Note" defending it (`Sym²P`, not `Λ⁴`) is the right defence.

**Theorem 4 (moment identity, NEW uniform proof).** CONFIRMED, and it is a genuinely nice
proof. I re-derived every step by hand: `det M₂ = −1` ⟹ `V` invertible ⟹ `{1,x,y}` is a basis
of functions on the three (necessarily distinct) points; `l = (0, m_{21}, m_{30})`,
`k = (1, m_{12}, m_{21})`, `r = (0, m_{03}, m_{12})`; the two evaluations of `L(x²y²)` give
`m_{21}m_{12} + m_{30}m_{03}` and `1 + 2m_{12}m_{21}`. No case split, no genericity, no
Gröbner. `s22_claim4_uniform.py` re-runs and confirms parts (A)–(E). This is a strict
improvement on both the audition and refuter 2's certificate.

**Theorem 5, Theorem 6.** CONFIRMED. I re-derived `λ_0 = 24π`, `λ_1 = 2σ`, `λ_2 = 2`,
`λ_3 = 2σ'`, `λ_4 = 24π'` (using `Z^{∧2}∧e_A/E = 2Pf(Z_B)` and `e_B∧e_A = +E`), and both
displayed linear conditions, and `a_0a_3 − a_1a_2 = a_0a_3(1−16ππ')`.

**The bidegree system (§5).** CONFIRMED independently in my own `bideg.py` with the dossier's
stated bases `(12,13,14,23,24,34)` / `(56,57,58,67,68,78)`:
`(4,0)` and `(0,4)` exact; `‖(3,1) block‖ = ‖α̃M' + α̃'M‖` to `10⁻¹⁵` and imposing
`M' = −α̃⁻¹α̃'M` drives it to `1.97·10⁻¹⁵` (random-`M'` control `11.4`); imposing
`M' = −Mγ̃'γ̃⁻¹` drives `(1,3)` to `4.46·10⁻¹⁵`; least squares of the `(2,2)` block against
`{α⊗γ', α'⊗γ, Pol(M,M')}` returns **`(1, 1, −1)`** with residual `9.3·10⁻¹⁵`; and `Θ = −Id₆`
exactly. **The `(2,2)` sign fix (change-log 2) is correct and the audition's `+Pol` was
wrong.** (Provenance complaint: see §0 item 4.)

**Theorem 7.** CONFIRMED.

**Theorem 8 (classification).** CONFIRMED. I checked every step:
Step 1 (`det(xα̃+yα̃') = Pf(xα+yα')²` and the eigenvalue pairing `κ,κ,κ',κ'`) — correct, using
`Pf(xα+yα') = x²Pf α + xy⟨α,α'⟩ + y²Pf α'`.
Step 2 (`D(R)` eigenvalues `2κ, 2κ', (κ+κ')^{×4}`, rank `≥ 5` by Fitting) — correct; I verified
numerically that `D(R)`'s spectrum is the multiset of pairwise sums of `spec(R)`.
Step 3 (`Λ²(I+tR) = I + tD(R) + t²Λ²R`, `Pol(M,RM) = D(R)Λ²M`, Sylvester ⟹ `rank M ≤ 3`) —
correct; I verified `Pol(M,RM) = D(R)Λ²M` numerically to `3.7·10⁻¹⁵`.
Steps 4, 5, 6, 7 — each correct, including the subtle bits: `α_0 = Λ²(col M)` and the co-image
are decomposable so have zero Pfaffian; in Step 7, `ker R = ker α̃' = U` with `dim U = 2`,
`0` is a simple eigenvalue of `D(R)` so `ℂ⁶ = ker ⊕ im` and `α' ∉ im D(R)`; and
`col M ⊆ ker(R − sI)` contradicts `dim ≤ 2 < 3`.
The dichotomy deduction (symmetries `(α)`, `(β)`) and case (b) (`SL(A)×SL(B)` normal form,
disjoint row/column supports, `Pol(M,M') ∈ span{e_{13},e_{14},e_{23},e_{24}}⊗Λ²B` meeting
`span{α,α'}⊗Λ²B` in `0`) are both correct.
This really is the strongest asset in the dossier and I could not dent it.

**Theorem 9.** GAP (minor) — see §0 item 6. Everything else in it is right.

**Theorem A (chart lemma).** CONFIRMED. `U ↦ (U s_i)_∅ = ±β(U⁻¹e_{[8]}, s_i)` is regular on the
connected, hence irreducible, `Spin(16,ℂ)`; it is not identically zero because the `Spin`-orbit
of the vacuum is the whole cone of nonzero pure even spinors; finite intersections of dense
opens are dense open. Corollary A′ is correct (Zariski-dense `𝒟` meets nonempty open `𝒰`), and
the length-`≤ r` vs length-`r` bookkeeping is fine.

**Theorem B.** CONFIRMED, all five cases. (The `m = 2` chain
`½(ν_1 + ν_1²/ν_2)N_1^{∧2} = (ν_1/2ν_2)N_1∧N_1` uses `ν_1+ν_2 = 1`, which holds.)

**Corollary B′.** CONFIRMED. The chart-group argument (rescale, then `exp(X∧)`, which acts by
`N ↦ N+X` and preserves both chart membership and decomposition length) is correct; `Ω` is a
morphism on `𝒱`; `Λ⁴ \ W̄` is open; `𝒟` nonempty open in an irreducible variety hence dense.
The "*Why `W̄` and not `W`*" paragraph is exactly right and is the kind of care I want to see.

**Theorem C.** CONFIRMED, and this is the computation I most wanted to break. I redid it from
scratch in exact `sympy` rational arithmetic over my own 256-dimensional algebra
(`thmC.py`), applying `∏_{i=1}^4 (1 + λ ι_i ι_{i+4})` to `Φ`:

```
Psi_0 = 1 + lam^4
Psi_2 = -lam^3 * m_I                    (masks 17,34,68,136, each coeff -lam^3)
Psi_4 = e_A + e_B + lam^2 * Theta       (verified identically, True)
Psi_6 = lam * (...)
Psi_8 = E
Omega(lam) - [ (e_A+e_B)/(1+l^4) + l^2 Theta/(1+l^4)^2 ] == 0   ->  True
4*Omega(1) - Omega_*                    == 0   ->  True
```

Every sign in §6 is right. `s26_explicit_U.py` also re-runs and agrees. The `SL(4)`-invariance
argument for why only `⟨e_A,e_B,Θ⟩` can appear is correct.

**Prop. Q1.** CONFIRMED (I checked that the `a = 0` construction realises *every* `(0,b,c)`).
**Prop. Q2.** PARTIAL — see §0 item 7.
**Prop. Q3.** CONFIRMED (including the injectivity of `·∧m_I : Λ²A → Λ³A⊗B`).
**Prop. Q4.** CONFIRMED. The weight bookkeeping is right (`6·2 + 12·1 + 4 = 28`), and all three
cases are complete. `s29_weightcase.py` re-runs and reproduces the table exactly — with the
convergence caveat of §0 item 9.

**Lemma W1 / W2.** Correct as stated. I confirm `rank dφ = 54` at 5 random points, so
`dim W = 54` and the generic fibre is 2-dimensional (not 1, as the scaling orbit alone would
suggest); only the bound `≤ 55` is used, so nothing depends on this, but the parenthetical
deserves a word of explanation.

---

## 3. Numerics — rerun, stress-tested, and re-interpreted

**(a) Reproduction.** I wrote two independent solvers (scipy `least_squares` with an analytic
holomorphic Jacobian and a real embedding; and my own damped complex Gauss–Newton), plus a
third, structurally different method: **alternating exact least squares**, which solves for
`Z'` given `Z` by *linear* lstsq and vice versa (this is the projection formulation
`dist² = min_Z ‖Ω − P_{im L_Z} Ω‖²`, a minimisation over `ℙ²⁷` only). All three agree:

| target | `‖Ω‖²` | my LM (40 restarts) | my ALS (40 restarts) | dossier |
|---|---|---|---|---|
| `T = e_A+e_B` | 2 | `1.0·10⁻³²` | — | `1.2·10⁻³²` ✓ |
| `Θ` | 6 | `7.5·10⁻³³` | — | `2.5·10⁻³²` ✓ |
| `e_B+Θ` | 7 | `2.8·10⁻³²` | — | `3.4·10⁻²⁹` ✓(see §0.8) |
| `(1,1,1)` | 8 | `1.000000` | `1.00000000` | `1.000` ✓ |
| `(1,1,2)` | 26 | `1.000000` | — | `1.000` ✓ |
| `(1,2,3)` | 59 | `1.000000` | — | `1.000` ✓ |
| **`Ω_* = (2,2,1)`** | 14 | **`4.000000`** | **`4.00000000`** | **`4.000`** ✓ |
| `(17,17,4)` | 674 | `64.000000` | `64.00000000` | `64.0` ✓ |
| `(4,1,1)` | 23 | `1.000000` | — | not tested |
| `(9,1,1)` | 88 | `1.000000` | — | not tested |
| `(1,1,10)` | 602 | `1.000000` | — | `1.000` ✓ |

So **Claim N1 is fully reproducible** and the dossier's numbers are honest. Fresh seeds, fresh
scales, a fresh implementation and a fresh *algorithm* all land on the same plateau, and the
5th percentile equals the minimum. As a numerical classification this is sound.

**(b) What the plateau actually is** — §0 item 1. `min(a², b², 4c²)` fits all 19 points I have
(including all eight of the dossier's own committed family rows, e.g. `(1,1,0.37) → 0.5476 =
4(0.37)²` and `(4,1,2) → 1`). Two consequences the dossier should absorb:
 * the "exact rational plateau" paragraph in §7.2 must go;
 * conversely, the *structure* is worth reporting honestly: the search never finds anything
   below the best of three explicitly-known strata of `W̄`. That is a cleaner and more
   defensible statement than "an exact rational plateau is what one expects".
 The ALS minimisers are *not* the trivial boundary points (e.g. for `Ω_*` the best image is
 `(1.500, 1.419, 0.555)` with off-family norm `1.72`), so the landscape has a flat valley at
 the trivial value — which is exactly why 60 restarts landing identically proves less than the
 dossier implies.

**(c) Tolerance / conditioning.** No sensitivity found: switching `rcond`, restart scales
(`10^{−1.5 … +1.5}`), seeds, and solver family changes nothing beyond the 8th digit.

**(d) Claim 11 (§7.1).** Re-ran `s24_claim11_redo.py 40`: **39/40 accepted, and every entry of
the table reproduces to the digit** (`6.21e-17 / 1.57e-16 / 4.46e-16`;
`|Pf(Z)Pf(Z')−1/16| ∈ [1.73e-18, 9.02e-17]`; mixed block `≤ 1.94e-29`; `σ, σ' ≤ 2.8e-16`).
Change-log item 6 is fully discharged — this was a real fix.

**(e) Claim N2 (§7.3).** The dossier's self-assessment is correct and, unusually, correctly
harsh: the committed optimiser stalls at `1.379727` on the in-chart control whose true plateau
is `0.25`, so nothing may be concluded. I agree, and I agree with leaving the number out of the
headline. Note `s27.out` nevertheless *prints* "VERDICT (N2): no rank-3 decomposition found …
residual bounded away from 0", which contradicts the dossier's own instruction; delete that
line from the script before anyone quotes it.

**(f) Prop. Q4 table (§7.4).** Reproduces exactly; convergence caveat as in §0 item 9. My own
analytic optimisation of the `ε_i+ε_j` stratum gives `5.0` (minimise
`(2−x)²+(2−y)²+(1−u)²+(1−v)²+4` subject to `xy = uv`), consistent with the best reported value
`5.0399` being slightly unconverged.

**(g) A targeted attack I ran and could not complete.** Using Q2's structure I reduced the
`abc ≠ 0`, `Pf(α) ≠ 0`, `M` invertible branch to a **24-complex-parameter** problem: given
`(α,α',γ,γ')`, `X := Λ²M = −D(R)⁻¹(K + cId₆)` is forced, and `X` must be a *proper similitude*
of the Plücker form (`XᵀQX = det(M)·Q`), which is exactly the condition for `X` to be `Λ²` of a
genuine `4×4` matrix. I verified the reduction end-to-end numerically (all four bidegree blocks
to `10⁻¹⁵`). This is a much smaller search than the 56-parameter one and is, in my view, the
right thing to run before submission — it would either produce a counterexample or make the
"no solution" evidence far stronger than the current 60 restarts in 56 unknowns. My run did not
finish within the time I had; I record it as an open, cheap, high-value check rather than as a
result.

---

## 4. Framing — is every sentence of the abstract earned?

The proposed §10 abstract:

> "*We prove a pencil structure theorem … classify the solution variety of `Z∧Z' = e_A+e_B`
> completely, and deduce that `|M⟩^{⊗2}` has no length-3 decomposition into Gaussian states with
> nonzero vacuum amplitude — a dense open, and therefore generic, restriction which is
> incomparable to the symmetry restriction of Cudby–Strelchuk. We then remove the chart
> hypothesis in principle: a spinor-chart lemma reduces the unrestricted conjecture to the
> single explicit question whether the 4-form `2e_A + 2e_B + Θ` on `ℂ⁸` is a wedge of two
> 2-forms, which we verify numerically to 30 significant digits of margin but do not prove.*"

Sentence by sentence:

* "pencil structure theorem" — **earned** (Theorem 3).
* "classify … completely" — **earned** (Theorems 7–8); "irreducible 11-dimensional" also checks
  out (an open subset of the irreducible quadric `Pf(ζ_A)+Pf(ζ_B)=0` in `ℂ¹²`).
* "no length-3 decomposition … nonzero vacuum amplitude" — **earned** modulo the one-line gap
  of §0 item 6.
* "dense open, and therefore generic" — **earned** (`U₀` is dense open in `S₈`).
* "incomparable to … Cudby–Strelchuk" — **earned**, and correctly so (change-log item 3 is a
  real and creditable retraction).
* "reduces the unrestricted conjecture to the single explicit question" — **earned**
  (Theorems A + B + C).
* **"which we verify numerically to 30 significant digits of margin" — NOT EARNED.** Nothing was
  verified to 30 digits. What was computed is: a local search over 56 complex unknowns never
  descended below `4.000000` in `N ≈ 100` restarts, while known members of `W` are driven to
  `10⁻³¹` (machine epsilon squared). There is no "margin" in the sense of digits of a verified
  quantity, and no error model bounding the probability that the global minimum was missed. A
  QIP referee will puncture this in one sentence. Replace with something like: "*which we
  support with a calibrated global search that never descends below the best of three
  explicitly known strata of `W̄`, but do not prove.*"

Other framing points I checked and accept: §8.2's `⌈128/29⌉ = 5` secant count is right; the
Clifford-group caveat on Theorem A is right; §9 items 1, 5, 8, 9 are honest. §0's "Items
(I)–(V) below are proved unconditionally and in full" is very slightly overstated given items
6 and 7 above.

---

## 5. Openness — GAP, and the biggest risk in the dossier

The recorded evidence *does* exist: `scratchpad/s2/2307.12654.json` contains exactly 34 citing
papers with titles and abstracts, so "34 citing papers scanned" is a real artifact, and
`open_problems_verified.json` records `verdict: OPEN` with `quote_verified: true` (the quote
does match line 729). The v2 tex does still state the conjecture and prove only the
symmetry-restricted proposition. So the *headline* verdict is plausible.

But the sweep is title/abstract-level and it **misidentifies the closest related work**.
`open_problems_verified.json` names "*Learning Gaussian Operations and the Matchgate
Hierarchy*" as the "closest related work … (a learning question)". The actually closest entry
in the very same dump is:

> **arXiv:2407.20934, O. Reardon-Smith, "The fermionic linear optical extent is multiplicative
> for 4 qubit parity eigenstates" (2024)** — abstract: "*We show that the FLO extent of a tensor
> product of any pure state and a 4 qubit parity eigenstate is the product of the extents of the
> two tensor factors.*"

`|M⟩` is a 4-qubit even-parity eigenstate. The source paper itself states `F_G(|M⟩) = 1/2`
(line 688) and `ξ_G ≥ 1/F_G` (line 607), and the trivial decomposition gives `ξ_G(|M⟩) ≤ 2`;
hence `ξ_G(|M⟩) = 2` and, by Reardon-Smith, `ξ_G(|M⟩^{⊗2}) = 4`. **If the standard
extent-vs-rank inequality `ξ ≤ χ` (the reason extent-based simulation is never worse than
rank-based) holds for the Gaussian dictionary, then `χ_G(|M⟩^{⊗2}) ≥ 4` and the conjecture was
resolved in July 2024** — by a paper that cites Cudby–Strelchuk directly.

I could not settle the inequality here (no web access, and I could not prove it from the
definitions in the time available — the naive Cauchy–Schwarz route fails because the coefficient
vector of a minimal-rank decomposition is unbounded when the atoms are nearly parallel, which
*is* possible for a continuous dictionary). So I record it as UNVERIFIABLE-but-critical rather
than FALSE. Two facts make this worse than §9 item 6 admits:

1. the audition *did* see arXiv:2407.20934 and dismissed it in one clause ("*neither of which
   touches exact Gaussian rank of `|M⟩^{⊗2}`*") without engaging the extent-rank relation;
2. `final.md` drops the mention entirely — §9 item 6's summary of the evidence ("*34 citing
   papers scanned by title+abstract with no claim of the unrestricted result*") is literally
   true and strictly less informative than what the audition had.

**Required before submission:** (i) read arXiv:2407.20934 and pin down whether `ξ_G ≤ χ_G`
holds for the FLO/Gaussian dictionary; (ii) if it does, the dossier's headline and §8.1's "first
unconditional fermionic Gaussian-rank lower bound above the trivial one" must be withdrawn, and
the paper repositioned around Theorems 7–8 + A + B (which remain new and valuable); (iii) if it
does not, say so explicitly in the paper — a referee will ask.

---

## 6. Verdicts

| # | claim | verdict |
|---|---|---|
| 1 | Citations of arXiv:2307.12654 (lines 209, 297, 686, 692, 699, 729, 748, 813, appendix) | CONFIRMED (one notation substitution in a "verbatim" quote) |
| 2 | Theorem 1 (chart description) | CONFIRMED |
| 3 | Theorem 2 (graded system) | CONFIRMED |
| 4 | Theorem 3 (pencil lemma) | CONFIRMED |
| 5 | Theorem 4 (moment identity, NEW uniform proof) | CONFIRMED |
| 6 | Theorems 5–6 (`I_3` conditions) | CONFIRMED |
| 7 | Bidegree system; `(2,2) = −Pol`; `Θ = −Id₆` | CONFIRMED (audition's `+Pol` was wrong) |
| 8 | Theorems 7–8 (classification of `Z∧Z' = e_A+e_B`) | CONFIRMED |
| 9 | Theorem 9 (non-existence in the vacuum chart) | GAP — `m=3`, pairwise non-proportional, `dim P = 1` uncovered (one-line fix) |
| 10 | Theorem A + Corollary A′ (chart lemma) | CONFIRMED |
| 11 | Theorem B + Corollary B′ (degree-4 criterion) | CONFIRMED |
| 12 | Theorem C (exact `Ω(λ)`, reduction to `Ω_* ∉ W̄`) | CONFIRMED (re-derived exactly, from scratch) |
| 13 | Prop. Q1 | CONFIRMED |
| 14 | Prop. Q2 | GAP — "`D(R)` invertible" unproved; §0 drops the `Pf(α)≠0` hypothesis |
| 15 | Prop. Q3 | CONFIRMED |
| 16 | Prop. Q4 (+ §7.4 table) | CONFIRMED (table under-converged) |
| 17 | Claim N1 numerics (`min = 4` for `Ω_*`) | CONFIRMED as a computation |
| 18 | §7.2 "exact rational plateau is further evidence" | FALSE — plateau `= min(a²,b²,4c²)`, the best of three known strata |
| 19 | §0(VI)/§7.2 "27–30 orders of magnitude, decisive" | GAP — representative-dependent; `(4,1,1)`, same `GL`-class as `Ω_*`, gives `4.35·10⁻²` < their own not-in-`W` control `7.7·10⁻²` |
| 20 | §7.2 "Provenance, exactly … from `s27.out`" | FALSE — `s27.out` labels are stale and mislabel `e_B+Θ` |
| 21 | §5 "Verified from scratch in `s28_bidegree.py`: `(3,1)` → `2.7e-15`, control `10.1`, `(1,3)` → `2.0e-15`" | FALSE — the script performs none of these |
| 22 | §0(VI)/§7.2 "`≤ 6·10⁻³²` for every control in `W`" | FALSE — their own rows are `3.4·10⁻²⁹`, `4.4·10⁻²⁹` |
| 23 | Claim 11 table (§7.1) | CONFIRMED (reproduces to the digit) |
| 24 | Claim N2 (§7.3) status "not evidence" | CONFIRMED (but `s27.out`'s printed VERDICT line contradicts it) |
| 25 | Abstract: "verify numerically to 30 significant digits of margin" | FALSE — not earned by anything computed |
| 26 | Openness (`verdict: OPEN`) | GAP — evidence exists but is title-level and misses arXiv:2407.20934 (FLO extent multiplicativity ⟹ `ξ_G(|M⟩^{⊗2}) = 4`); resolve `ξ_G ≤ χ_G` before submission |

**submission_ready: NO.** Fix items 9, 14, 20, 21, 22, 25 (all cheap), rewrite §7.2's
interpretation around `min(a²,b²,4c²)`, and — non-negotiably — retire item 26.
