# Hostile referee report — `magic-1` (Mehraban–Tahmasbi `δ_k ≥ 2^{-k}/C`)

**Target:** `campaign/attempts/magic-1/audition.md` (+ scripts in that directory)
**Ground truth:** `campaign/literature/magic/open_problems_verified.json` entry `magic-1`;
sources `campaign/literature/magic/2410.24202/main.tex`, `campaign/literature/magic/2503.04101/*.tex`
**Reviewer effort:** all scripts re-run; an independent stabilizer-state enumerator written from
scratch (Pauli-group / Lagrangian route rather than the affine-normal-form route); independent
exhaustive and heuristic searches with different seeds and different code; independent
exhaustive (up to Clifford) verification of Claims 7 and 8; independent exact analysis of `k = 3`.

**Bottom line.** The nine THEOREM claims are, as mathematics, **correct**. I could not break any of
them, and I could not beat any of the `λ_min` upper bounds with independent code and different
seeds. The report is unusually honest: it does *not* claim the conjecture, it flags its own
sketches, and it records a bug it caught. But there are four real defects a referee should
insist on:

1. **Claim 4(II) is misattributed.** The `4.27^k` gain is *not* from Minkowski's **second**
   theorem. With `λ_1 ≥ 1`, Minkowski II gives literally the same bound as Minkowski I in its
   volume (convex-body) form. The gain comes entirely from replacing the crude Hermite-constant
   corollary `γ_d ≤ d` that Kalra–Sinha cite by the volume form of Minkowski **I**. This
   propagates into the §2 kill-test table, which credits Minkowski II with a factor it does not
   supply.
2. **`k3_exact2.py` does not compute the number `audition.md` attributes to it.** The script does
   *not* impose Claim 8 (Bargmann parity); re-running it prints
   `RIGOROUS LOWER BOUND: lambda*_3 >= 0.034074173710931`, not the `1 − cos(π/9) = 0.0603074`
   quoted in §3 item 8, §5 and §6 item 4. The quoted number is recoverable — I recovered it by
   adding the four-character parity filter — but the deliverable as shipped contradicts the
   write-up, and both `k3_exact*.py` print "RIGOROUS LOWER BOUND" for a truncated (`ν ≤ 40`,
   resp. `ν ≤ 14`) enumeration whose truncation lemma is admitted to be unwritten.
3. **§6 obstruction 4 ("the pattern relaxation is not tight; the complete set of realisability
   constraints looks like a genuine research problem") is overstated at `k = 3`.** I wrote the
   complete `k = 3` constraint in ~40 lines (`scratchpad/k3_normal2.py`) and it pins
   `λ*_3 = 1 − √3/2 = 0.13397459…` exactly. The §8 line item "`λ*_3` exactly — medium (2 days)"
   is a 30-minute computation.
4. **Claim 11's second table is numerically wrong, and its headline sentence is false.** The
   minimum stabilizer fidelity over *all* 3-qubit pure states is `5/12 = 0.416667` (I compute it
   independently), and I find states with exactly that fidelity already inside the `k = 5, 6, 7, 8`
   spans — where the audition reports minima of `0.5185 / 0.5178 / 0.5244 / 0.5315`. So "the true
   fidelity stays above `0.5`" is **false**, every entry of the "min `F` found over span" row for
   `k ≥ 5` is `24–28 %` too high, and the "ratio" row is correspondingly wrong. The table is also internally inconsistent
   (`0.5178` at `k = 6` vs `0.5315` at `k = 8`, although the `k = 8` span is *all of* `C^8` and
   therefore has the smallest minimum). Separately, the evidential value of the whole claim is
   much weaker than advertised: every configuration lives at `n = 3`, where the fidelity of every
   state is bounded below by the absolute constant `5/12`, so "essentially constant" is forced by
   `n ≤ 3` and says nothing about `k`.

None of these overturn the headline of the audition, because the audition's headline is
**PARTIAL / drop it**, which is the right call.

### Verdict table

| item | verdict |
|---|---|
| Problem statement re-derived from `2410.24202` | CONFIRMED (faithful) |
| Erratum (MT′) `δ_k ≥ λ*_k/k` | CONFIRMED |
| Claim 1 — overlap normal form | CONFIRMED |
| Claim 2 — Barnes–Wall tensor basis | CONFIRMED (but it *is* Kalra–Sinha's definition of `BW_n`) |
| Claim 3 — determinant barrier | CONFIRMED (math); framing over-sold |
| Claim 4 — `k^k·8.5^k` improvement | CONFIRMED; (II) misattributed to Minkowski **II** |
| Claim 5 — denominator structure | CONFIRMED |
| Claim 6 — `det G ≥ 2^{-T/2}` | CONFIRMED |
| Claim 7 — `ν`-triangle inequality | CONFIRMED (exhaustively re-verified at `n = 3`) |
| Claim 8 — Bargmann-phase parity | CONFIRMED (exhaustively re-verified at `n = 3`) |
| Claim 9 — distance reformulation | CONFIRMED |
| Claim 10 — `λ_min` table | CONFIRMED as upper bounds; `k = 7` entry is not the best their own code found; `n`-stability claim unsupported |
| Claim 11 — Gram route lossy | first table CONFIRMED; **second table FALSE** |
| Claim 12 — `λ*_k = 2^{-Θ(k log k)}` conjecture | GAP |
| §5/§6 — `λ*_3 ∈ [0.0603, 0.1340]`, realisability "a research problem" | **FALSE** — `λ*_3 = 1 − √3/2` exactly (proof below) |
| §5 — "`k3_exact2.py` (Claims 1+7+8) gives `1 − cos(π/9)`" | **FALSE as shipped** (script omits Claim 8) |
| §0 — openness | UNVERIFIABLE (my WebSearch budget also exhausted) |
| §7 — overall verdict PARTIAL / drop as headline | CONFIRMED (honest and correct) |

---

## 0. Is the re-derived problem statement faithful to the source?

Yes.

* `2410.24202/main.tex` l. 256–259: Theorem `th:main2` and, immediately after,
  *"We conjecture that `δ_k ≥ 2^{-k}/C` for an absolute constant `C`."* — quoted correctly.
* l. 309 repeats it with strict `>` — noted correctly by the audition.
* `sec:proof2` (l. 699 ff.) defines `G_k` and `λ*_k` exactly as the audition reproduces them,
  and Lemma `lm:lambda-min` is the compactness statement `λ*_k > 0`.
* The Kalra–Sinha input is reproduced faithfully: `2503.04101/Lin_lower_bound.tex` l. 12 states
  `det(G) ≥ (2k)^{-2k}` for the **`2k × 2k` real** Gram matrix, and `prelims.tex` l. 153 gives
  the Hermite-form Minkowski theorem `‖x‖ ≤ √n |det L|^{1/n}` they use, plus `‖v‖ ≥ 1` for
  `v ∈ BW_n` (l. 149).

**The erratum (MT′) is real.** `2410.24202/main.tex` l. 742 ends
`F(φ) ≥ |⟨s_i|φ⟩| ≥ sqrt(λ*_r/k)`. Since `F = max_s |⟨s|φ⟩|²` and `|⟨s_i|φ⟩| ≤ 1`, the step
`F ≥ |⟨s_i|φ⟩|` is unjustified (it is the *stronger* of the two). What the argument gives is
`F(φ) ≥ |⟨s_i|φ⟩|² ≥ λ*_r/k`, i.e. **`δ_k ≥ λ*_k/k`**, exactly as the audition says. Cross-check:
Kalra–Sinha's `‖c‖_1` route gives `F ≥ 1/‖c‖_1² ≥ λ_min/k`, the same thing — so KS are indeed
unaffected, as the audition states. (Their displayed `δ = min_i sqrt(λ_i/k)` also uses an
undefined `λ_i`; presumably `λ*_i`.) **CONFIRMED.**

**Openness.** I cannot re-verify: the session's WebSearch budget is exhausted (200/200), exactly
as the audition reports. `UNVERIFIABLE` on my side; the dossier's own `verdict: OPEN` with five
logged searches stands.

---

## 1. Claim-by-claim

### Claim 1 (THEOREM) — overlap normal form. **CONFIRMED**

Proof read line by line.

* Normal form `2^{-a/2} Σ_{x∈A} i^{f(x)}|x⟩` with `f : A → Z_4` is the standard one (it absorbs
  `i^{l·x}(−1)^{q(x)}` because `(−1)^q = i^{2q}`). `z = Σ_{x∈A∩A'} i^{f'−f} ∈ Z[i]`. ✓
* `|⟨s|s'⟩|² = 2^{-n} Σ_{P} ±1` over the unsigned Paulis common to `S, S'`: the write-up is terse
  but correct. The complete argument is that `χ(P) = ±1` (signs agree / disagree) is a character
  of the common unsigned group `T`; if `χ` is non-trivial the sum vanishes, and the audition's
  observation that `P ∈ S`, `−P ∈ S'` forces `⟨s|s'⟩ = 0` is the same statement. ✓
* `Z[i]` is a UFD with the single prime `1+i` above `2`, so `|z|² = 2^t ⟹ z = i^u(1+i)^t`, and
  `(1+i) = √2 ζ_8` gives the displayed form. ✓

*Nit:* the headline `⟨s|s'⟩ = ζ_8^m 2^{-ν/2}` is phase-convention dependent (states carry
arbitrary global phases); only the "more precisely" version is unconditional. Harmless, but the
statement should say so.

*My numerics:* my independent enumerator (Lagrangian + sign route) reproduces
`|Stab_n| = 6, 60, 1080` for `n = 1,2,3` and matches their `n = 3` list state-for-state
(1080/1080 rays matched, `max|⟨s|s'⟩| = 1 − 2e−16`). `|⟨s|s'⟩|² ∈ {0, 2^{-j}}` verified for all
pairs at `n ≤ 3`.

### Claim 2 (THEOREM) — Barnes–Wall tensor basis. **CONFIRMED**

`|1̃⟩ = (|0⟩+|1⟩)/(1+i) = ζ_8^{-1}|+⟩`; `G = [[1, ζ_8^{-1}/√2],[ζ_8/√2, 1]]`, `det G = 1/2`,
eigenvalues `1 ± 1/√2`. `det(G^{⊗m}) = (det G)^{m2^{m-1}} = 2^{-m2^{m-1}} = k^{-k/2}`,
`λ_min = (1−1/√2)^m = k^{-1.7715533…}`. Re-run of `tensor_family.py` reproduces
`det = 0.5, 0.0625, 2.4414e-4, 2.3283e-10, 8.2718e-25` and
`λ_min = 0.29289, 0.085786, 0.025126, 0.0073593, 0.0021555`, matching to `1e-9`, and sympy
confirms `det = 1/2, 1/16, 1/4096, 1/4294967296` exactly. ✓

*Novelty caveat, not an error:* this family is **literally Kalra–Sinha's own definition of
`BW_n`** (`2503.04101/prelims.tex`: "`|+̃⟩ = 1/(1+i)(|0⟩+|1⟩)` … `BW_n` is generated by `Z[i]`
combinations of all `|x̃⟩`"). The determinant of the Barnes–Wall lattice is classical. The
audition does say "a `Z[i]`-basis of `BW_m`", but a paper must not present this as new.

### Claim 3 (THEOREM) — the determinant barrier. **CONFIRMED (math) — framing over-sold**

`(3.1)`, `(3.2)`, `(3a)`, `(3b)` are immediate from Claim 2 and are correct as stated. `(3c)` is
reproduced: re-running `verify_claims.py` gives `λ_min/det G` on the extremal `n = 3` tuples

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| λ_min/det | 0.5858 | 0.5359 | 0.5452 | 0.5590 | 0.5950 | 0.6573 | 0.6538 |

matching the claimed "0.53 … 0.66". ✓

Two criticisms of the *interpretation*, which §6 item 1 states as "This is the wall, and it is a
theorem":

* The theorem is one line given Claim 2 ("an admissible Gram matrix has determinant `k^{-k/2}`,
  so no lower bound on the determinant exceeds that"). Calling it *the main output of the
  audition* (§3 item 6) is generous.
* More importantly, `(3c)` says the determinant route is *within a factor `≈ 1.7` of optimal* on
  the configurations that actually minimise `λ_min`. So what Claim 3 demonstrates is not that
  "the determinant is a barrier, not a tool" but that **`λ*_k` itself is superexponentially
  small** — which is Claim 12, and which already kills the whole `λ*_k` route regardless of
  the determinant. The "wall" is the object, not the method. The report half-acknowledges this
  in `(3c)` but then reverts to the method-is-stuck framing in §6 and §7.

### Claim 4 (THEOREM) — improvement by `k^k · 8.5^k`. **CONFIRMED, with a misattribution in (II)**

The mathematics is right, and (I) is a genuine and easily-defensible improvement on the
published bound.

**(I)** With `G = A + iB` and `G_R = [[A,−B],[B,A]]`: `det G_R = |det(A+iB)|² = (det G)²` and the
spectrum of `G_R` is that of `G` with multiplicities doubled, so `λ_min(G_R) = λ_min(G)`. Both
verified numerically to `1e-9` on every configuration (`realify.py`, re-run). Kalra–Sinha
(`Lin_lower_bound.tex` l. 12 and the Claim at l. 36–42) apply Minkowski **and** AM–GM to `G_R`,
obtaining `λ_min ≥ det(G_R)/e = (det G)²/e`; since `det G ≤ 1` (Hadamard, unit diagonal), moving
AM–GM to the `k × k` complex `G` (`tr G = k`) gives `λ_min ≥ det G/e`, the **square root**. This
is correct and is a real gain. I re-read the KS source: there is no ambiguity — their `G` is
unambiguously the `2k × 2k` real Gram matrix. ✓

**(II) — the misattribution.** The audition writes "Minkowski's second theorem *in place of the
first*", and §2's kill-test table records "Minkowski II by itself contributes only a `4.27^k`
factor". Both are wrong about the source of the gain:

* Minkowski's second theorem with `λ_1 ≥ 1` gives `det L ≥ vol(B_{2k})/2^{2k}`.
* Minkowski's **first** theorem in convex-body form, applied to the ball of radius `λ_1`, gives
  `λ_1^{2k} vol(B_{2k}) ≤ 2^{2k} det L`, i.e. **exactly the same bound**.

So Minkowski II contributes *nothing* over Minkowski I. The `4.27^k` comes from replacing the
Hermite-constant corollary `γ_d ≤ d` (which is what KS's `prelims.tex` Theorem `minkowski`
states) with the sharp volume form of Minkowski I. This matters twice: the proof of (4.1) as
written is valid but mislabelled, and §2's "kill criterion (c) confirmed" narrative is built on a
false attribution. The dossier's attack idea ("replace Minkowski I by Minkowski II") was in fact
never tested — what was tested was "replace the Hermite corollary by the volume bound".

**Arithmetic, all re-derived independently:**
* `vol(B_{2k}) = π^k/k!`, so `det G ≥ π^k/(4^k k!)`. `log_2 = −k log_2 k + 1.0942k − O(log k)` ✓
  (audition says `1.0937 k`).
* gain over `(2k)^{-k}`: `(πk/2)^k/k! = (πe/2)^k/√(2πk)(1+o(1))`, `πe/2 = 4.2704` ✓.
* gain over KS: `π^k k^{2k}/k! = (πe)^k k^k/√(2πk)`, `πe = 8.5397` ✓ (`k^k · 8.5^k`).
* `‖c‖_1` ratio: `2√(π/4)√e = 2.9226` ✓ (`k^{k/2} · 2.92^k`).
* Claim-4 table (`log_2` of the bounds) reproduced exactly by re-running `realify.py`:
  `k=4: −25.44, −13.44, −7.42`; `k=64: −897.44, −449.44, −319.74`. ✓

**Script defect.** `verify_claims.py` §(1) does **not** check (4.1). It checks
`det G ≥ (π²/16)^k/(k!)²`, which is the *square* of (4.1), and reports the ratio
`18.2^k/(2πk)` — an exponent with no `k^k` in it, i.e. not the `k^k·8.5^k` of Claim 4. It is a
stale artefact of an earlier draft. (`realify.py` does check the right bound, `new2`, and passes.)

### Claim 5 (THEOREM) — denominator structure. **CONFIRMED**

`⟨s_i|s_j⟩ = i^u ζ_8^{a_i+a_j}(1+i)^{-ν_ij}` follows from Claim 1 by
`2^{-(a+a')/2} = (1+i)^{-(a+a')} ζ_8^{a+a'}`; the gauge `|s_j⟩ ↦ ζ_8^{-a_j}|s_j⟩` (a global phase,
so the same stabilizer state) turns the entries into `i^{u+a_i}(1+i)^{-ν_ij} ∈ Z[i,1/2]` with
valuation `−ν_ij`. `Z[i][1/(1+i)] = Z[i,1/2]` because `(1+i)² = 2i`. `ν(|0^n⟩, |+^n⟩) = n`. All ✓.
(Trivial slip: the gauge is conjugation by `diag(ζ_8^{−a_j})`, not `diag(ζ_8^{a_j})`; irrelevant.)

### Claim 6 (THEOREM) — `det G ≥ 2^{-T/2}`, sharp. **CONFIRMED**

The valuation argument is correct in every step: `v(det G) ≥ −T` by ultrametricity over the
permutation expansion; `det G ∈ Z[i,1/2] ∩ R_{>0} = Z[1/2]_{>0}`, hence `= 2^{-e}·odd` with
`v = −2e` (odd rational integers are units at `1+i`), hence `e ≤ T/2` and `det G ≥ 2^{-T/2}`.
`T < ∞` follows from `det G ≠ 0` (no admissible permutation ⟹ zero determinant). Tightness on
`G^{(m)}`: `T = km` via the complement permutation, `det = 2^{-km/2}`. ✓ Re-running
`verify_claims.py` confirms equality on the BW family for `m = 1..5` and the (sometimes strict)
inequality on all extremal tuples, with `T = 2, 6, 8, 12, 14, 20, 24` for `k = 2..8`. ✓

### Claim 7 (THEOREM) — `ν`-triangle inequality. **CONFIRMED**

Proof correct: Clifford `s' ↦ |0^n⟩`; then `ν(s,s') = a`, `ν(s',s'') = a''`, and
`⟨s|s''⟩ = 2^{-(a+a'')/2} z` with `z ∈ Z[i]`, so `z ≠ 0 ⟹ |z| ≥ 1`. The stated necessity of the
hypothesis `⟨s|s''⟩ ≠ 0` is right (`|0⟩,|+⟩,|1⟩`).

*My verification, stronger than theirs.* Because the statement is Clifford invariant it suffices
to fix the **middle** state to `|0^n⟩`. Doing so makes the check exhaustive rather than sampled:
at `n = 3` I tested all `1080² = 1 166 400` pairs `(s, s'')` with `s' = |000⟩` — **0 violations**
(`scratchpad/claims78.py`). This is a genuinely exhaustive verification at `n = 3`, which the
audition's `nu_metric.py` (all triples at `n ≤ 3`) also achieves but at 1080× the cost.

### Claim 8 (THEOREM) — Bargmann-phase parity. **CONFIRMED**

Proof correct. One unflagged dependency: writing `w = i^u(1+i)^t` with
`t = ν_12+ν_13−ν_23` requires `t ≥ 0`, which is Claim 7; the proof of Claim 8 does not cite it.
Not a gap (Claim 7 is proved), but it should be cited.

*My verification:* again exhaustive up to Clifford (fix `s_1 = |0^n⟩`): at `n = 3`, 416 973
admissible triples, **0** modulus mismatches, **0** phases outside `(π/4)Z`, **0** parity
violations.

### Claim 9 (THEOREM) — distance reformulation. **CONFIRMED**

`(G^{-1})_{jj} = 1/d_j²`, `max_j (G^{-1})_{jj} ≤ λ_max(G^{-1}) ≤ tr(G^{-1}) ≤ k/min_j d_j²`,
`λ_min(G) = 1/λ_max(G^{-1})`. Both inequalities of `(9.1)` follow. ✓

### Claim 10 (NUMERICS) — values of `λ_min` for small `k`. **CONFIRMED as upper bounds; two defects**

*What I reproduced independently* (own enumerator, own search code, seed 777, and separately
exhaustive enumeration):

| `k` | exhaustive `n=2` (mine) | exhaustive `n=3`, `s_1=|000⟩` (mine) | my local search `n=3` | audition |
|---|---|---|---|---|
| 2 | 0.292893218813 | 0.292893218813 | 0.292893218813 | 0.2928932188 ✓ |
| 3 | 0.133974596216 | 0.133974596216 | 0.133974596216 | 0.1339745962 ✓ |
| 4 | 0.034074173711 | — | 0.034074173711 | 0.0340741737 ✓ |
| 5 | — | — | 0.017469131550 | 0.0174691315 ✓ |

and my `n = 4` search (different code, seed 4242, pool 6000) independently returns
`0.2928932188 / 0.1339745962 / 0.03407417371` for `k = 2,3,4`. Every configuration used in the
audition was checked to consist of *genuine* stabilizer states (each matches my independently
generated list up to phase) and the `λ_min` / `det G` values reproduce in 50-digit arithmetic
(`scratchpad/verify_cfgs.py`). `λ*_2 = 1 − 1/√2` is provable in one line (`λ_min = 1 − 2^{-ν/2}`),
and I prove `λ*_3 = 1 − √3/2` below. No numerical-conditioning issue: all reported `λ_min ≥ 1.6e−4`
on `k ≤ 8` unit-diagonal Gram matrices, i.e. ~12 orders of magnitude above `eigvalsh` noise.

**Defect A (bookkeeping).** The table column is headed "`λ_min` best found", but for `k = 7` it
reports `0.0012838486` (from `search_lambda.py`, `search_results.npy`) while the author's own
`search3.py` run recorded `0.0011975626` in `best_n3.json` / `run_n3.log` — a *better* value. For
`k = 8` the reverse holds (`0.0001596189` from `search_lambda.py` beats `0.00017383` from
`search3.py`). The table silently mixes the two runs and is not the minimum of them for `k = 7`.
Harmless for correctness (all values are valid upper bounds) but it is exactly the kind of thing
a referee will catch.

**Defect B (inference).** Two statements in the discussion are not supported by the data:

* *"no evidence that increasing `n` beyond 3 lowers `λ*_k`"* — true only in the vacuous sense.
  The `n = 4` runs were budget-limited and returned **worse** values for `k = 6,7,8`
  (`0.004879 / 0.001769 / 0.000313` vs `0.004648 / 0.001198 / 0.000160`). A search that fails to
  match the `n = 3` optimum carries no information about whether `n = 4` can beat it.
* *"they track `k^{-k/2}` remarkably closely for `4 ≤ k ≤ 8` … consistent with
  `λ*_k = 2^{-Θ(k log k)}` and not with `2^{-Θ(k)}`"* — the fit is confounded. The best
  configurations at `k = 4` and `k = 8` are **full bases** of `C^4` and `C^8` (`n = 2`, `n = 3`),
  a structurally special situation forced by the constraint `k ≤ 2^n` with `n ≤ 3`. The
  increments of `−log_2 λ*_k` are `1.13, 1.98, 0.96, 1.91, 1.96, 2.78`, i.e. large exactly at
  `k = 4` and `k = 8`. That is the signature of the `k = 2^n` sampling, not of `log k` growth.
  The audition's own caveat ("`k ≤ 8` cannot distinguish `ck` from `c'k log k`") is right, but the
  specific "and *not* with `2^{-Θ(k)}`" should be deleted.

### Claim 11 (NUMERICS) — the Gram route is empirically lossy. **FALSE (second table); first table CONFIRMED**

**First table (CONFIRMED).** `F(φ_min-eig)` computed by brute force over all 1080 states —
I recomputed every entry against my *independently generated* state list:

| `k` | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| audition | 0.85355339 | 0.62200847 | 0.77523841 | 0.63080890 | 0.62550459 | 0.67230609 | 0.73276120 |
| mine | 0.85355339 | 0.62200847 | 0.77523841 | 0.63080890 | 0.62550459 | 0.67230609 | 0.73276120 |

Exact agreement.

**Second table (FALSE).** The row "min `F` found over span" is not a minimum. Two independent
facts, both established by my own min–max optimiser (softmax-smoothed, many restarts and
temperatures, `scratchpad/minq.py`, `scratchpad/minarg.py`):

* The minimum stabilizer fidelity over **all** 3-qubit pure states is `5/12 = 0.4166667`
  (my optimiser converges to `0.4166666666666665`).
* That value is already attained *inside the `k = 5, 6, 7, 8` spans*: my optimiser returns
  `0.416667` for all four. For `k = 8` no computation is even needed — the tuple is linearly
  independent at `n = 3`, so its span is `C^8` and its minimum is exactly `5/12`.

| `k` | 5 | 6 | 7 | 8 |
|---|---|---|---|---|
| audition "min `F` over span" | 0.5185 | 0.5178 | 0.5244 | 0.5315 |
| my value | 0.416667 | 0.416667 | 0.416667 | 0.416667 (`= 5/12`, forced) |
| audition's ratio to `λ*_k/k` | 148.4 | 668.3 | 2859.0 | 26639.6 |
| corrected ratio | 119.3 | 537.9 | 2272.0 | 20883.6 |

So every entry of that row for `k ≥ 5` is `24–28 %` too high, the "ratio to `λ*_k/k`" row is
correspondingly wrong, and the headline sentence *"The true fidelity stays above `0.5`"* is
**false** — the true minimum is `5/12 < 0.5`. The audition's own numbers are additionally
internally inconsistent: `0.5178` at `k = 6` versus `0.5315` at `k = 8`, although the `k = 8`
tuple is linearly independent at `n = 3` so its span is **all of `C^8`** and must therefore have
the *smallest* minimum. The projected-gradient routine in `fidelity_gap.py` (4000 random starts,
30 steps, a fixed step size of `0.25` on the top-4 stabilizer states) is simply not converged.

**The unstated confound (applies even after the numbers are fixed).** Every configuration is at
`n = 3`. Since every span is a subspace of `C^8`, `min_{φ∈span} F(φ) ≥ 5/12` **for every `k`,
automatically**. So "essentially constant" is a property of `n = 3`, not a discovery about the
configurations, and the growing "ratio" column is nothing but `1/λ*_k` with a numerator pinned at
`Θ(1)` for trivial reasons. The audition's caveat paragraph mentions `n ≤ 3` but does not
identify this mechanism, and §7 then sells the table as "numerical evidence that the entire
quantity both papers bound is the wrong one".

The *conclusion* the claim draws (the `λ*_k` route is lossy on these configurations by a factor
`≍ 1/λ*_k`) survives — with the corrected minima it is if anything slightly stronger — but the
claim as written contains a false inequality and a table of non-minima.

### Claim 12 (CONJECTURE) — `λ*_k = 2^{-Θ(k log k)}`; `λ*_k` is the wrong object. **GAP**

The *conclusion* is plausible and the strategic advice ("a proof must use that `F` maximises over
all stabilizer states") is sound and is, in my view, the most useful thing in the document. But
both supporting legs have defects:

* Leg 1 is Claim 11, whose second table is numerically false and whose constancy is forced by
  `n ≤ 3` (see above). Note in particular that §7's summary sentence — *"the worst state in the
  span of the `λ`-extremal `k`-tuples has stabilizer fidelity `> 0.5` for all `k ≤ 8`"* — is
  **false**: it is `5/12 = 0.4167` for `k ≥ 5`.
* Leg 2: *"the best upper bound on `δ_k` I know is `δ_k ≤ F(|H⟩^{⊗n}) = cos^{2n}(π/8) = k^{-0.571}`
  at `k = χ(|H⟩^{⊗n}) = 2^{0.4n}`."* The exponent `0.4` is (essentially) the **approximate**
  stabilizer-rank exponent `0.3963`; the best published bound on the **exact** rank of `|H⟩^{⊗n}`
  is `χ ≤ 7^{n/6} = 2^{0.4679n}`, which gives `δ_k ≤ k^{-0.488}`, not `k^{-0.571}`. Since Theorem
  `th:main2` and `δ_k` are about the exact rank `χ`, the wrong exponent is used. The qualitative
  conclusion ("only polynomially small in `k`") survives, so this is a constant slip, not a
  collapse — but it is a slip in the one quantitative statement that carries Claim 12.
* Leg 3 (Claim 6 being "exactly tight on those extremal configurations") is *not* exactly right
  either: re-running `verify_claims.py`, `det G = 2^{-T/2}` holds with equality only for
  `k = 2,4,6,8` and is strict for `k = 3,5,7` (`0.25` vs `0.125`, `0.03125` vs `0.015625`,
  `0.001953` vs `0.000977`). "Exactly tight on those extremal configurations" is false for half
  of them.

---

## 2. Things I checked that the audition did not, and one place where it undersells itself

### `λ*_3` is exactly `1 − √3/2` — the `k = 3` case is *closed*, not open

§5 gives the bracket `λ*_3 ∈ [0.060307, 0.133975]` and §6 item 4 concludes that a *complete* set
of realisability constraints "looks like a genuine research problem … a question about
configurations of Lagrangian subspaces of `F_2^{2n}` together with Weil-representation cocycle
data". For `k = 3` it is not. Here is the whole argument (implemented in
`scratchpad/k3_normal2.py`, ~40 lines, runs in a second):

1. Gershgorin: if every `ν_ij ≥ 3` then every row sum is `≤ 2·2^{-3/2} = 0.7071`, so
   `λ_min ≥ 0.2929`. Hence for the minimiser `ν_min ≤ 2`. Relabel so `ν_12 = ν_min` and apply a
   Clifford sending `s_1 ↦ |0^n⟩`.
2. Then `A_2 = supp(s_2)` is a *linear* subspace of dimension `a_2 = ν_12 ∈ {1,2}` (it contains
   `0` because `⟨s_1|s_2⟩ ≠ 0`), likewise `a_3 = ν_13`, and after fixing phases so both amplitudes
   at `0` are real positive, `⟨s_2|s_3⟩ = 2^{-(a_2+a_3)/2} w` with
   `w = Σ_{x ∈ A_2∩A_3} i^{g(x)}`, `g(0) = 0` — this is exactly the audition's own Claim 8 proof.
3. The **only** extra input needed is that `g` is *linear + 2·quadratic* over `F_2`:
   `g(x) = l·x + 2q(x)`. Enumerating all such `g` on a space of dimension `j ≤ a_2 ≤ 2` gives the
   complete list of achievable `w`:
   `d = 1: {0, 2, 1±i}`, `d = 2: {0, ±2i, 2, −2, 2±2i, 4}` — and *nothing else*.
4. Sweeping `a_3 ≤ 16` (larger `a_3` is excluded by the same Gershgorin bound) over these `w`
   gives, for every realisable `(ν_12,ν_13,ν_23, Bargmann phase)`,
   `min λ_min = 0.13397459621556 = 1 − √3/2`, attained at `(2,2,2)` with phase `ζ_8^{±2}` —
   which is exactly the configuration the search finds. The zero-overlap case gives
   `λ_min = 1 − √(2^{-ν_12}+2^{-ν_13}) ≥ 1 − √3/2` too (the value `0` at `ν_12 = ν_13 = 1` is the
   linearly dependent triple `|0⟩,|+⟩,|−⟩`).

So `λ*_3 = 1 − √3/2` exactly. Note that step 3 is precisely the ingredient the audition *used*
(in §6 item 4, to kill the `(1,3,3)` pattern) but did not realise was the whole story: the
audition's own relaxation is loose only because it enumerates all `w` of the right modulus
instead of the ones a quadratic form can produce. Consequently:

* the bracket `[0.060307, 0.133975]` in §5 collapses;
* §6 obstruction 4 is not an obstruction at `k = 3`;
* §8's "`λ*_3` exactly | medium (2 days)" is wrong by two orders of magnitude in effort.

(This does *not* mean the `k`-general realisability problem is easy — my step 3 is easy only
because `a_2 ≤ 2` for `k = 3`.)

### Attempts to break the numerics that failed (i.e. things the audition got right)

* **Different code, different seeds.** My own vectorised best-improvement search (own sweep
  implementation, all candidates scanned rather than a pruned pool, seed 777) at `n = 3`
  reproduces `0.292893218813 / 0.133974596216 / 0.0340741737109 / 0.01746913155 /
  0.00464847238071` for `k = 2..6` — i.e. the audition's values are optima of the search
  landscape, not lucky seeds.
* **Bigger `n`.** An independent pooled search at `n = 4` (seed 4242, pool 6000, own code)
  returns exactly the `n = 3` values for `k = 2,3,4`. I did **not** find any `n = 4`
  configuration beating `n = 3`. (This does not vindicate the audition's "`n`-stability"
  inference — see Claim 10 Defect B — but it is consistent with it.)
* **Conditioning.** All reported `λ_min` values are `≥ 1.6e−4` on `k ≤ 8` unit-diagonal Gram
  matrices; recomputed in 50-digit arithmetic (`mpmath`) they agree with the double-precision
  values to 12 significant figures. `det G` values are exact dyadics
  (`1/2, 1/4, 1/16, 1/32, 1/128, 1/512, 1/4096`). No conditioning or complex-phase issue.
* **Genuineness of the configurations.** Every state in every configuration used in the report
  matches (up to phase) a state in my independently generated list. No fake "stabilizer" states.
* **`ν` patterns of the extremal tuples.** The audition's claim that they are "sparse ones with
  many orthogonal pairs and all finite `ν_ij ∈ {2,3}`" is exactly right: I get
  `ν ∈ {2,3,∞}` with `4/8/13/20` orthogonal pairs for `k = 5/6/7/8`.
* **Claim 4's tables.** Every `log_2` figure in Claim 4's comparison table reproduces to two
  decimals.

### `k3_exact2.py` does not implement what §5 says it implements

§5: *"`k3_exact2.py` (Claims 1+7+8) — enumeration of all Gram patterns compatible with the
rigidity lemmas for `k = 3` … Minimum over admissible patterns: `1 − cos(π/9) = 0.0603074`."*

Re-running the shipped script:

```
Twelve smallest patterns compatible with (P1)+(P2):
  lambda_min=0.034074173711   (nu12,nu13,nu23,phase*pi/4)=(3, 1, 3, 4)
  ...
RIGOROUS LOWER BOUND:  lambda*_3 >= 0.034074173710931  from pattern (3, 1, 3, 4)
```

The script's own docstring lists only `(P1)` and `(P2)`; there is no parity filter in the code
(`for m in range(8)` is unconditioned). Adding the one-line filter `(m − Σν) % 2 == 0` does
recover `0.060307379214` at `(1,3,3,±3)` — I verified this (`scratchpad/k3_parity.py`) — so the
*number* in `audition.md` is right. But (i) the deliverable contradicts the write-up, and (ii)
both `k3_exact.py` and `k3_exact2.py` print "RIGOROUS LOWER BOUND" for an enumeration truncated
at `ν ≤ 14` / `ν ≤ 40` whose truncation lemma §5 admits is unwritten. The word "rigorous" should
not appear in either script's output.

### The `§6` item-3 truncation computation

`λ_min ≥ 2^{-kν_0/2}/e − k2^{-ν_0/2}` is never positive for `k ≥ 2`: correct (for `k ≥ 2` the
first term decays at least twice as fast in `ν_0`). ✓

### Overall logic: does the package constitute the asserted progress?

The asserted progress is (§7): *not* the conjecture; rather (a) a `k^k·8.5^k` improvement of the
best published bound with the leading exponent halved, (b) a theorem that the determinant route
cannot be pushed past `2^{-(1/2)k log_2 k}`, (c) evidence that `λ*_k` is the wrong object, (d) an
erratum in `2410.24202`.

* (a) is **real and correct**, and the dominant part of it — factor (I) — is a two-line
  observation that Kalra–Sinha applied AM–GM to the realified Gram matrix. That is a legitimate
  and citable improvement, but it is a *bookkeeping* improvement to someone else's proof, and
  the paper must say so plainly. Factor (II) is real but is Minkowski **I** done sharply, not
  Minkowski II.
* (b) is **correct but nearly trivial**, and by the audition's own `(3c)` the determinant route is
  within `1.7×` of optimal on the extremal configurations, so it is not really a "barrier".
* (c) is **weak**: see Claim 11.
* (d) is **correct and worth reporting to the authors**.

The self-assessment "PARTIAL … as a headline problem, `magic-1` should be dropped" is, in my
judgement, **right**, and the document does not inflate it. The residual inflation is local
(Claim 3 called "the wall"; Minkowski II credited with (II); Claim 11 called evidence). With
those corrected the honest summary is: *one square-root-strength improvement of a published
constant, a trivial-but-worth-stating cap on the method, four small rigidity lemmas of uncertain
novelty, and a correct erratum.* That is a poster, as the audition itself concludes.

### Literature risk I could not discharge

The session's WebSearch budget is exhausted (200/200), so I could not check whether Claims 7 and
8 are folklore. Both are elementary consequences of the affine/quadratic normal form and I would
expect at least Claim 7 (equivalently: `|⟨s|s''⟩| ≥ |⟨s|s'⟩||⟨s'|s''⟩|` unless zero) to be known;
Bargmann invariants of stabilizer states are an active topic. The audition flags this risk
itself. `UNVERIFIABLE`.

---

## 3. Reproduction log

| script | status |
|---|---|
| `stab.py` | ✔ reproduces `6/60/1080/36720`, `|⟨s|s'⟩|² ∈ {0}∪2^{-j}` |
| `tensor_family.py` | ✔ numeric + sympy match Claim 2 |
| `realify.py` | ✔ all assertions pass; Claim-4 table reproduced |
| `verify_claims.py` | ✔ passes, **but §(1) checks the square of (4.1), not (4.1)** |
| `fidelity_gap.py` | ✔ first table reproduces exactly against my independent state list; ✘ second table ("min F over span") is wrong by 24–28 % for `k ≥ 5` and non-monotone |
| `k3_exact2.py` | ✘ prints `0.034074…`, not the `0.060307…` quoted in §5 (no parity filter) |
| `search_lambda.py` / `search3.py` | ✔ values reproduce; the two disagree at `k = 7,8` and §4's table mixes them |
| my independent enumerator | ✔ matches their `n=3` state list 1080/1080 |
| my independent exhaustive `n≤2`, `k≤4` and `n=3`, `k≤3` | ✔ `0.292893218813 / 0.133974596216 / 0.034074173711` |
| my independent local search `n=3` (seed 777, own code) | ✔ reproduces `k = 2..6` exactly |
| my independent pooled search `n=4` (seed 4242, own code) | ✔ reproduces `k = 2,3,4`; no `n=4` configuration beats `n=3` |
| my exhaustive-up-to-Clifford check of Claims 7, 8 at `n=3` | ✔ 0 violations of either, over `1.17e6` pairs / `4.17e5` triples |
| my complete `k=3` realisability analysis | new: `λ*_3 = 1 − √3/2` exactly |
| my independent min–max fidelity optimiser | min `F` over all 3-qubit states `= 5/12 = 0.4166667`; attained inside the `k = 5,6,7,8` spans, refuting the audition's `0.5185 / 0.5178 / 0.5244 / 0.5315` |

## 4. Required corrections before this could be written up

1. Re-label Claim 4(II): "the volume form of Minkowski's first theorem", not "Minkowski's second
   theorem". Fix §2's kill-test row (c) accordingly, and state explicitly that Minkowski II gives
   no gain here.
2. Ship a `k3_exact2.py` that enforces Claim 8, and delete the word "rigorous" from both `k3`
   scripts' output until the truncation lemma is written.
3. Fix `verify_claims.py` §(1) to check `π^k/(4^k k!)`.
4. Fix the `k = 7` entry of Claim 10 (use `0.0011975626`), and state which script each row comes
   from.
5. Delete "and *not* with `λ*_k = 2^{-Θ(k)}`" from Claim 10(iii); the `k = 2^n` confound makes the
   fit uninformative.
6. Delete or re-run the second table of Claim 11: the correct minima are `5/12 = 0.416667` for
   `k ≥ 5` (I verified `k = 5,6,7,8` explicitly; `5/12` is the global 3-qubit minimum, so it is a
   lower bound for every `k`, and for `k = 8` it is exact because the span is all of `C^8`), not `0.5185 / 0.5178 / 0.5244 / 0.5315`. Remove the sentence "the
   true fidelity stays above `0.5`" (false) and the same sentence in §7. State the `n = 3` floor
   (`5/12`) explicitly so the reader can see that the constancy is an artefact of `n ≤ 3`.
7. Correct the `|H⟩^{⊗n}` exponent in Claim 12 (`2^{0.4679n}` for exact rank ⟹ `δ_k ≤ k^{-0.488}`).
8. Replace §5's bracket and §6 item 4 with the exact value `λ*_3 = 1 − √3/2` (proof above), or
   credit it as still open only for `k ≥ 4`.
9. State Claim 2 as a restatement of Kalra–Sinha's own definition of `BW_n`, not as new.
10. Cite Claim 7 inside the proof of Claim 8 (the step `t ≥ 0`).
