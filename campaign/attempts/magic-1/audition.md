# `magic-1` audition — the explicit δ_k relating stabilizer rank to stabilizer fidelity

**Problem.** Mehraban–Tahmasbi (arXiv:2410.24202, STOC 2025) conjecture `δ_k ≥ 2^{-k}/C`;
best known `δ_k = 2^{-Θ(k log k)}` (Kalra–Sinha, arXiv:2503.04101, *Quantum* 2026).

Everything below was produced in one session. All scripts live in this directory and are
reproducible with fixed seeds (`SEED = 20260731`).

---

## 0. Openness re-check

* Semantic Scholar citation graph of `arXiv:2410.24202` re-queried live
  (`https://api.semanticscholar.org/graph/v1/paper/arXiv:2410.24202/citations`, 16 citing
  papers as of 2026-07-31). Full list of citing works retrieved and scanned:
  2607.15559, 2605.26983, 2510.07164, 2510.05890, 2510.00752, 2510.00168, 2509.02338,
  2508.15908, 2508.01231, **2503.04101**, 2411.12730, 2410.21811, 2410.07986, 2408.06967,
  2408.06289, and one 2026 preprint without an arXiv id ("Classical and Quantum Polynomial
  Freiman–Ruzsa Algorithms"). None of them concerns `δ_k`; the only quantitative result is
  still Kalra–Sinha.
* WebSearch quota for the session was exhausted by earlier agents (200/200), so the web
  half of the spot-check could not be re-run. The dossier's own openness evidence
  (`open_problems_verified.json`, `verdict: OPEN`, five searches logged) plus the fresh
  citation sweep is what I have. **Residual risk: small but nonzero.**

**Verdict on openness: OPEN.**

---

## 1. Statement, re-derived from the source `.tex`

From `campaign/literature/magic/2410.24202/main.tex`:

* l. 256–261 (Theorem `th:main2`): *For each `k>0` there exists `δ_k > 0` such that the
  following hold. Let `|φ⟩` be a quantum state with `χ(φ) ≤ k`. Then `F(φ) ≥ δ_k`, where
  `δ_k` is a number that only depends on `k`.*
* immediately after: *We conjecture that `δ_k ≥ 2^{-k}/C` for an absolute constant `C`.*
* l. 309 (future directions) repeats it with `>` instead of `≥`.

Here `F(φ) = max_{|s⟩∈Stab_n} |⟨s|φ⟩|²` and `χ` is the *exact* stabilizer rank.

**The proof route (§`sec:proof2` of the source).** They set

```
G_k  = { G ∈ C^{k×k} : ∃ n, ∃ |s_1⟩..|s_k⟩ ∈ Stab_n with G_ij = ⟨s_i|s_j⟩ }
λ*_k = inf { λ_min(G) : G ∈ G_k , λ_min(G) ≠ 0 }
```

prove `λ*_k > 0` (Lemma `lm:lambda-min`) by a compactness argument, and deduce Theorem 2.

**Erratum spotted in the source.** Their displayed chain ends
`F(φ) ≥ |⟨s_i|φ⟩| ≥ sqrt(λ*_r/k)`, which conflates `F = |·|²` with `|·|`. The correct
consequence of their own argument (`‖A†φ‖ ≥ sqrt(λ*_r)`, then `‖·‖_∞ ≥ ‖·‖_2/√k`) is

> **(MT′)  δ_k ≥ λ*_k / k.**

I use (MT′) throughout. (Kalra–Sinha's Theorem "Lower bound on stabilizer fidelity" is
stated in the equivalent `‖c‖_1` form and is unaffected.)

**Kalra–Sinha's quantitative input** (`2503.04101/Lin_lower_bound.tex`), re-derived: the
`2k` real vectors `{|s_j⟩, i|s_j⟩}` generate a rank-`2k` **Z**-sublattice `L` of the
realification of the Barnes–Wall lattice `BW_n`; every non-zero vector of `BW_n` has norm
`≥ 1` and the minimal vectors are exactly the stabilizer states (Kliuchnikov–Schönnenbeck).
Minkowski's **first** theorem then gives `det(L) ≥ (2k)^{-k}`, and since they work with the
`2k×2k` **real** Gram matrix `G_R` (for which `det G_R = det(L)²`),

```
det G_R ≥ (2k)^{-2k}                                                              (KS-det)
```

and with `tr G_R = 2k` and AM–GM, `det G_R ≤ e·λ_min(G_R)`, whence

```
λ*_k ≥ e^{-1} (2k)^{-2k},     ‖c‖_1 ≤ √e (2k)^{(2k+1)/2},    δ_k ≥ e^{-1}(2k)^{-(2k+1)}.
```

So the entire published state of the art is *one determinant inequality*. That is the
observation everything below turns on.

---

## 2. Kill-test results

The dossier prescribed three cheap kill tests. Results:

| test | dossier prediction | outcome |
|---|---|---|
| (c) Minkowski **II** on `BW_n` collapses to the same `(2k)^{-2k}` | "highest-probability failure, check first" | **HIT.** Minkowski II by itself contributes only a `4.27^k` factor (Claim 4(II)); the `k log k` in the exponent is untouched by it. (A *separate* observation — putting the AM–GM step on the complex `k×k` Gram matrix rather than the realified `2k×2k` one — does halve the leading exponent; see Claim 4(I). That is not Minkowski's second theorem.) |
| (a) arithmetic separation: denominators already `2^{Θ(k log k)}` at `k=3` | kills the "easy" route | **HIT, but for a different reason.** The denominators are `2^{Θ(νk)}` where `ν = max_{i≠j} ν_ij` is *unbounded in `n`*, not bounded by anything in `k` (Claim 5). The separation bound I get is sharp (Claim 6) — and sharply useless. |
| (b) small-`k` search finds `λ_min < 2^{-ck log k}` | conjecture false, pivot to construction | **NOT hit.** Exhaustive/heuristic search up to `k = 8` gives values *consistent with* `k^{-k/2}` but is far from decisive (§5). |

**Neither (a) nor (b) is a clean kill of the problem**; they kill the dossier's *attack*.
What replaced it is Claim 3, which is strictly stronger than kill test (c): it shows that the
determinant chain used by *all* published work is capped at `2^{-(1/2)k log_2 k}`, so
`2^{-O(k)}` is unreachable that way no matter how good the determinant bound becomes.

---

## 3. Work log (in order, including dead ends)

1. Read `2410.24202/main.tex` §`sec:proof2` and `2503.04101/Lin_lower_bound.tex`,
   `prelims.tex`. Re-derived (KS-det) and (MT′). Spotted the `F` vs `|·|` slip.
2. **Kill test (c) first, as instructed.** Minkowski II with `λ_1 ≥ 1` gives
   `det L ≥ vol(B_{2k})/2^{2k}` — a `4.27^k` gain, no change of order. While setting this
   up I had to be careful about complex vs realified Gram matrices, and that is where the
   larger, unrelated gain came from: Kalra–Sinha apply AM–GM to the `2k×2k` real Gram matrix,
   which costs them a *square* (`det G_R = (det G)²`). Putting AM–GM on the `k×k` complex
   Gram halves the leading exponent. → Claim 4.
3. Built an exact enumerator of `Stab_n` for `n ≤ 4` (`stab.py`), validated against
   `|Stab_n| = 2^n ∏(2^j+1)` = 6, 60, 1080, 36720. Exhaustive/heuristic minimisation of
   `λ_min` over `k`-tuples.
4. **Dead end #1 (arithmetic separation, the dossier's step 2).** Clearing denominators
   makes `G` integral over `Z[i]` after a global-phase gauge, with denominator `2^{ν}`,
   `ν = max ν_ij ≤ n`. `ν` is *not* bounded by any function of `k`; two stabilizer states
   can have `ν = n`. So this cannot be `n`-free by itself. It does yield the sharp
   Claim 6 (`det G ≥ 2^{-T/2}`), which is a new and often much better determinant bound
   than (KS-det), but not `n`-free.
5. **Dead end #2 (truncation / clustering).** Zeroing the entries with `ν_ij > ν_0`
   perturbs `G` by `≤ k 2^{-ν_0/2}` and makes the denominator `2^{ν_0}`, giving
   `λ_min ≥ 2^{-kν_0/2}/e − k2^{-ν_0/2}`. This is *never* positive for `k ≥ 2`: the
   determinant bound decays in `ν_0` exactly `k` times faster than the perturbation. This
   is a structural, not a cosmetic, failure — it is the same phenomenon as Claim 3.
6. **The turn.** Instead of trying to improve the determinant bound, ask how small
   `det G` can actually be. The Barnes–Wall tensor basis `{|x̃⟩}` (Claim 2) gives
   `det G = k^{-k/2}` with `λ_min = k^{-1.7716}`. That settles it: the determinant is
   genuinely `2^{-Θ(k log k)}`, so the determinant is a **barrier**, not a tool
   (Claim 3). This is the main output of the audition.
7. Rigidity lemmas discovered while trying to prove `λ*_k ≥ 2^{-O(k)}` by a finite
   case analysis: the `ν`-triangle inequality (Claim 7) and the Bargmann-phase parity
   rule (Claim 8). Both verified numerically with zero violations.
8. **Dead end #3 (pattern relaxation).** The relaxation "minimise `λ_min` over all
   Hermitian matrices whose entries obey Claims 1, 7, 8" is *not* tight already at
   `k = 3`: it gives `1 − cos(π/9) = 0.06031`, whereas the true `λ*_3` appears to be
   `1 − √3/2 = 0.13397`. The pattern achieving `0.06031` is `(ν_12,ν_13,ν_23) = (1,3,3)`
   with Bargmann phase `ζ_8^{±3}`; a direct normal-form computation (§6) shows that when
   `ν_12 = 1` the Bargmann phase is forced into `{1, ζ_8, ζ_8^{-1}}`, excluding it. So the
   finite-case-analysis route needs a *complete* set of realisability constraints, which I
   do not have.
9. **A bug, caught and fixed.** My first vectorised local search built the border of the
   candidate Gram matrix with the wrong conjugation, so it minimised over Hermitian
   matrices that are *not* Gram matrices. All numbers from that run were discarded; the
   corrected search reproduces the exhaustive values and now carries a regression test
   (`search3.py`, batch-vs-direct assertion). The exhaustive results of
   `search_lambda.py` were never affected.

---

## 4. Claims

Throughout: `s_1,…,s_k` are `n`-qubit stabilizer states (unit vectors, fixed but arbitrary
global phases), `G_ij = ⟨s_i|s_j⟩`, and the states are linearly independent so `G ≻ 0`.
`ζ_8 = e^{iπ/4}`. For `s ≠ s'` (as rays) put `ν(s,s') = −log_2 |⟨s|s'⟩|² ∈ Z_{>0} ∪ {∞}`.

---

### Claim 1 (THEOREM). Overlap normal form.

*For any two `n`-qubit stabilizer states `s, s'`, either `⟨s|s'⟩ = 0` or*
```
⟨s|s'⟩ = ζ_8^{m} · 2^{-ν/2}      for some m ∈ Z and some integer 0 ≤ ν ≤ n,
```
*and `ν = 0` iff `s = s'` up to phase. More precisely, writing
`|s⟩ = 2^{-a/2} Σ_{x∈A} i^{f(x)}|x⟩` and `|s'⟩ = 2^{-a'/2} Σ_{x∈A'} i^{f'(x)}|x⟩` in the
standard affine/quadratic normal form (`A, A'` affine subspaces of `F_2^n` of sizes `2^a`,
`2^{a'}`, `f, f' : A → Z_4`), we have*
```
⟨s|s'⟩ = 2^{-(a+a')/2} · z ,   z = Σ_{x ∈ A∩A'} i^{f'(x)-f(x)} ∈ Z[i],
z = 0  or  z = i^u (1+i)^{a+a'-ν}  for some u ∈ Z.                                    (1.1)
```

**Proof.** Every stabilizer state has the displayed normal form (Dehaene–De Moor;
Van den Nest). The first display of (1.1) is immediate, and `z ∈ Z[i]` because every
summand is a fourth root of unity.

Next, `|⟨s|s'⟩|²` is a power of `2` or `0`. Indeed let `S, S' ⊆ P_n` be the stabilizer
groups; `|s⟩⟨s| = 2^{-n} Σ_{P∈S} P` and likewise for `s'`, so
`|⟨s|s'⟩|² = tr(|s⟩⟨s|·|s'⟩⟨s'|) = 2^{-n} Σ_{P ∈ S∩S'} ε(P)`, where the sum runs over the
group `S∩S'` (intersection inside the Pauli group *with* signs) and `ε(P) = +1` for
`P ∈ S∩S'`. If `S` and `S'` contain the same Pauli with opposite signs, then
`|s⟩⟨s|·|s'⟩⟨s'| = 0` and the overlap vanishes. Otherwise `S∩S'` is a subgroup of order
`2^j` for some `0 ≤ j ≤ n` and `|⟨s|s'⟩|² = 2^{j-n} = 2^{-ν}` with `ν = n - j`. Also `ν = 0`
forces `S = S'`, i.e. `s = s'` up to phase.

Finally, if `z ≠ 0` then `|z|² = 2^{a+a'} |⟨s|s'⟩|² = 2^{a+a'-ν}` is a power of `2`. In
`Z[i]` (a UFD) the only prime above `2` is `1+i`, so an element of norm `2^t` is
`i^u (1+i)^t`. Since `(1+i) = √2 ζ_8`, we get
`⟨s|s'⟩ = 2^{-(a+a')/2} i^u (1+i)^{a+a'-ν} = i^u ζ_8^{a+a'-ν} 2^{-ν/2}`, and `i = ζ_8²`. ∎

*Numerical check.* `stab.py` verifies `|⟨s|s'⟩|² ∈ {0} ∪ {2^{-j}}` for **all** pairs at
`n = 1,2,3` and `nu_metric.py` checks integrality of `ν` for all pairs at `n ≤ 3`.

---

### Claim 2 (THEOREM). The Barnes–Wall tensor basis.

*Let `m ≥ 1`, `k = 2^m`. Put `|0̃⟩ = |0⟩`, `|1̃⟩ = (|0⟩+|1⟩)/(1+i)` and, for
`x ∈ {0,1}^m`, `|x̃⟩ = ⊗_{i=1}^m |x̃_i⟩`. These are `k` linearly independent `m`-qubit
stabilizer states (a `Z[i]`-basis of `BW_m`) whose Gram matrix `G^{(m)}` satisfies*

1. `ν(x̃, ỹ) = h(x,y)` *(Hamming distance)*, hence `max_{x≠y} ν = m = log_2 k`;
2. `det G^{(m)} = 2^{-m·2^{m-1}} = k^{-k/2}`;
3. `λ_min(G^{(m)}) = (1 - 1/√2)^m = k^{-log_2(1/(1-1/√2))} = k^{-1.771553…}`;
4. `‖c‖_1` *for the worst unit vector in the span is* `≤ √k·λ_min^{-1/2} = k^{1.3858…}`.

**Proof.** `|1̃⟩ = ζ_8^{-1}|+⟩` is a stabilizer state, so each `|x̃⟩` is. `G^{(m)} = G^{⊗m}`
with `G = [[1, ζ_8^{-1}/√2],[ζ_8/√2, 1]]`, because `⟨0|1̃⟩ = 1/(1+i) = 2^{-1/2}ζ_8^{-1}` and
overlaps of tensor products multiply. Hence:

(1) `|⟨x̃|ỹ⟩| = ∏_i |⟨x̃_i|ỹ_i⟩| = 2^{-h(x,y)/2}`.

(2) `det(A ⊗ B) = det(A)^{dim B} det(B)^{dim A}`; by induction
`det(G^{⊗m}) = (det G)^{m 2^{m-1}}`, and `det G = 1 - 1/2 = 1/2`. With `k = 2^m`,
`m 2^{m-1} = (k log_2 k)/2`.

(3) Eigenvalues of `G` are `1 ± 1/√2`; the spectrum of `G^{⊗m}` is the set of products, so
`λ_min = (1-1/√2)^m`. Since `k = 2^m`, `λ_min = 2^{-m·log_2(1/(1-1/√2))} = k^{-1.7715…}`.

(4) `‖c‖_1 ≤ √k‖c‖_2 ≤ √k λ_min^{-1/2}` for any unit vector in the span. ∎

*Numerical check.* `tensor_family.py` builds the states explicitly for `m ≤ 5`, verifies
unit norms, and checks (2), (3) numerically to `1e-9` and symbolically in sympy for
`m ≤ 4`. Output: `det = 0.5, 0.0625, 2.4414e-4, 2.3283e-10, 8.2718e-25` matching `k^{-k/2}`;
`λ_min = 0.29289, 0.085786, 0.025126, 0.0073593, 0.0021555` matching `(1-1/√2)^m`.

---

### Claim 3 (THEOREM). The determinant barrier.

*Define `D_k = min { det G : G a Gram matrix of k linearly independent stabilizer states }`
(the min is over all `n`). Then for every `k = 2^m`,*
```
D_k ≤ det G^{(m)} = k^{-k/2} = 2^{-(1/2) k log_2 k} ,                                (3.1)
```
*while `λ_min(G^{(m)}) = k^{-1.7716}`, so*
```
λ_min(G^{(m)}) / det(G^{(m)}) = k^{k/2 - 1.7716} = 2^{(1/2)k log_2 k - Θ(log k)} .   (3.2)
```
*Consequently:*

**(3a)** *The chain used by Kalra–Sinha and by every variant considered in the literature —
"`λ*_k ≥ (a lower bound on det G)/e`" — is **capped**: whatever lower bound `B_k ≤ D_k` one
proves for the determinant, it yields at most*
```
λ*_k ≥ B_k/e ≤ D_k/e ≤ k^{-k/2}/e = 2^{-(1/2)k log_2 k - O(1)} .
```
*So `δ_k ≥ 2^{-O(k)}` is **unreachable** by this chain, no matter how good the determinant
bound; and improving Minkowski's theorem cannot help, because the obstruction is `D_k`
itself. In particular, of the exponent `2k log_2 k` in Kalra–Sinha's bound, the improvement
in Claim 4 removes exactly half and no further improvement of the same type can remove more
than another half.*

**(3b)** *More generally, if `Φ` is non-decreasing and `λ_min(G) ≥ Φ(det G)` holds for all
stabilizer Gram matrices, then evaluating at `G^{(m)}` forces `Φ(k^{-k/2}) ≤ k^{-1.7716}`.
So the `Φ`-route can only survive if `Φ` is a genuinely non-polynomial function of the
determinant — e.g. `Φ(t) ≈ (log_2(1/t))^{-O(1)}`. Claim 10 supplies numerical evidence that
even that is impossible (see (3c)).*

**(3c) (NUMERICS, not proved).** On every extremal configuration found for `k ≤ 8`
(§ Claim 10) one has `λ_min = (0.53 … 0.66)·det G`, i.e. the det-minimising configurations
have `λ_min ≍ det G`. If this persists, `Φ(D_k) ≍ D_k` and the cap in (3a) is the *true*
cap for the whole `Φ`-route.

**Proof of (3.1), (3.2), (3a), (3b).** (3.1) and (3.2) are Claim 2(2)+(3) — `G^{(m)}` is an
admissible Gram matrix, so `D_k ≤ det G^{(m)}`. For (3a): a bound of the stated shape
produces the number `B_k/e`, and `B_k ≤ det G` for every admissible `G`, in particular
`B_k ≤ det G^{(m)} = k^{-k/2}`. Since `k^{-k/2}/e = 2^{-(1/2)k log_2 k - O(1)}` is
`2^{-ω(k)}`, no such bound is `2^{-O(k)}`. For (3b): apply the hypothesis to `G^{(m)}` and
use `det G^{(m)} = k^{-k/2}`, `λ_min(G^{(m)}) = k^{-1.7716}`. ∎

**Why this matters.** Kalra–Sinha's route, and the dossier's proposed upgrade of it via
Minkowski's second theorem, are both of the form `λ_min ≥ (lower bound on det G)/e`.
Claim 3(a) says this family of arguments is capped at `2^{-(1/2)k log_2 k}` **for a
structural reason**: the determinant of a stabilizer Gram matrix really is
superexponentially small (the Barnes–Wall tensor basis attains `k^{-k/2}`), while its
smallest eigenvalue on that family is only polynomially small. Proving the
Mehraban–Tahmasbi conjecture therefore requires an argument that never passes through
`det G` — and, by Claims 11–12, probably one that never passes through `λ*_k` either.

---

### Claim 4 (THEOREM). Improvement of the best published bound by a factor `k^k · 8.5^k`.

*Let `G` be the (complex, `k×k`) Gram matrix of `k` linearly independent stabilizer states.
Then*
```
det G ≥ π^k / (4^k · k!) = 2^{-k log_2 k + 1.0937 k - O(log k)} ,                     (4.1)
λ*_k ≥ π^k / (e · 4^k · k!) ,       δ_k ≥ π^k / (e k · 4^k · k!) ,                    (4.2)
‖c‖_1 ≤ √(e k) · k^{k/2} · 2^{-0.547 k + o(k)}   for every unit vector in the span.   (4.3)
```
*Kalra–Sinha prove `λ*_k ≥ e^{-1}(2k)^{-2k}` and `‖c‖_1 ≤ √e (2k)^{(2k+1)/2}`. The bound
(4.2) is larger by a factor `2^{k log_2 k + 3.09k - O(log k)} = k^k · 8.5^k`, and (4.3) is
smaller by a factor `k^{k/2}·2.92^k`. In particular the leading term of the exponent is
halved: `δ_k ≥ 2^{-k log_2 k + O(k)}` instead of `δ_k ≥ 2^{-2k log_2 k - O(k)}`.*

The improvement has two independent sources, (I) and (II) below.

**(I) The AM–GM step belongs on the complex Gram matrix, not the realified one.**
Kalra–Sinha work throughout with the `2k×2k` **real** Gram matrix `G_R` of
`{|s_j⟩, i|s_j⟩}`. Writing `G = A + iB` (`A = Re G`, `B = Im G`), one has
`G_R = [[A, −B],[B, A]]` and therefore
```
det G_R = |det(A+iB)|² = (det G)² ,      det L = √(det G_R) = det G ,               (4.4)
```
while the spectrum of `G_R` is the spectrum of `G` with every eigenvalue doubled, so
`λ_min(G_R) = λ_min(G)`. Minkowski's first theorem on `L` (all non-zero vectors of norm `≥1`,
since `L ⊆ BW_n` and stabilizer states are the minimal vectors of `BW_n`) gives
`1 ≤ √(2k)·det(L)^{1/(2k)}`, i.e. `det L ≥ (2k)^{-k}`; by (4.4) this is a statement about the
**complex** determinant, `det G ≥ (2k)^{-k}`, and Kalra–Sinha's `det G_R ≥ (2k)^{-2k}` is its
square. Now apply AM–GM to `G` itself (`k` eigenvalues, `tr G = k`):
```
det G = λ_min · ∏_{j<k} λ_j ≤ λ_min ( (Σ_{j<k}λ_j)/(k−1) )^{k−1} ≤ λ_min (k/(k−1))^{k−1} ≤ e λ_min.
```
Hence `λ_min ≥ det G / e ≥ e^{-1}(2k)^{-k}`, the **square root** of the published bound.
(Kalra–Sinha instead apply AM–GM to `G_R`, obtaining `λ_min ≥ det G_R/e = (det G)²/e`, which
is weaker because `det G ≤ 1`.)

**(II) Minkowski's second theorem in place of the first.** Let `λ_1 ≤ … ≤ λ_{2k}` be the
successive minima of `L` w.r.t. the Euclidean ball `B_{2k}`. Since `λ_1 ≥ 1`, all `λ_i ≥ 1`.
Minkowski's second theorem, `λ_1⋯λ_{2k}·vol(B_{2k}) ≤ 2^{2k} det L`, then gives
```
det L ≥ vol(B_{2k})/2^{2k} = π^k/(4^k k!) ,
```
which by (4.4) is (4.1). This is larger than `(2k)^{-k}` by
`π^k(2k)^k/(4^k k!) = (πe/2)^k/√(2πk)·(1+o(1)) = 4.27^k/√(2πk)·(1+o(1))`.

**Proof of (4.2), (4.3).** (4.2) is (4.1) combined with `λ_min ≥ det G/e` from (I) and with
(MT′) `δ_k ≥ λ*_k/k`. For (4.3): if `|φ⟩ = Σ_j c_j |s_j⟩` is a unit vector then
`1 = c^† G c ≥ λ_min ‖c‖_2²`, so `‖c‖_2 ≤ λ_min^{-1/2}` and
`‖c‖_1 ≤ √k ‖c‖_2 ≤ √(k/λ_min) ≤ √(e k · 4^k k!/π^k)`. Taking `log_2` and Stirling gives
the stated form. ∎

*Numerical cross-check (`realify.py`, `verify_claims.py`).* (4.4) is verified to `1e-9` on
every configuration used in this note; every configuration satisfies (4.1), (4.2) and
`det G ≤ e λ_min`. Exponents (`log_2`) of the successive bounds:

| `k` | KS `e^{-1}(2k)^{-2k}` | (I) `e^{-1}(2k)^{-k}` | (I)+(II) = (4.2) | barrier `k^{-k/2}` (Claim 3) | conjecture `2^{-k}` |
|---|---|---|---|---|---|
| 4 | −25.44 | −13.44 | −7.42 | −4.00 | −4 |
| 8 | −65.44 | −33.44 | −19.53 | −12.00 | −8 |
| 16 | −161.44 | −81.44 | −51.27 | −32.00 | −16 |
| 32 | −385.44 | −193.44 | −130.26 | −80.00 | −32 |
| 64 | −897.44 | −449.44 | −319.74 | −192.00 | −64 |

**Confirmation of kill criterion (c).** Minkowski II contributes only the `4.27^k` factor
(II) — the `k log k` in the exponent is untouched by it, exactly as the dossier predicted.
The factor-2 gain in the exponent comes from (I), which has nothing to do with Minkowski.
Claim 3 shows that even a *perfect* determinant bound stops at `2^{-0.5 k log_2 k}`, so the
remaining room in this whole family of arguments is at most another factor of `2` in the
exponent — and `2^{-O(k)}` is unreachable.

---

### Claim 5 (THEOREM). Denominator structure; why arithmetic separation is not `n`-free.

*After conjugating `G` by a diagonal unitary (which changes neither eigenvalues nor
determinant) all entries of `G` lie in `Z[i][1/(1+i)] = Z[i,1/2]`, with `(1+i)`-adic
valuation*
```
v(G_ij) = −ν_ij   (i ≠ j),      v(G_ii) = 0.
```
*In particular the common denominator is `2^{ν}` with `ν = max_{i≠j, ν_ij<∞} ν_ij`, and
`ν` is bounded by `n` and by nothing else: for every `n` there are two stabilizer states with
`ν = n` (e.g. `|0^n⟩` and `|+^n⟩`).*

**Proof.** By Claim 1, `⟨s_i|s_j⟩ = i^{u_ij} ζ_8^{a_i+a_j} (1+i)^{-ν_ij}` where `a_j` is the
support exponent of `s_j` (this is the rearrangement
`2^{-(a+a')/2}(1+i)^{a+a'-ν} = (1+i)^{-ν} ζ_8^{a+a'}` used in Claim 1). Replace `|s_j⟩` by
`ζ_8^{-a_j}|s_j⟩` — a global phase, so still the same stabilizer state, and the effect on `G`
is conjugation by `diag(ζ_8^{a_j})`. The new entries are `i^{u_ij} ζ_8^{2a_i}(1+i)^{-ν_ij}
= i^{u_ij + a_i}(1+i)^{-ν_ij} ∈ Z[i,1/2]`, with valuation `−ν_ij` since `i^t` is a unit.
(The set `{i^t (1+i)^{-ν}}` is closed under complex conjugation because
`\overline{(1+i)} = -i(1+i)`, so the matrix stays Hermitian.) `|⟨0^n|+^n⟩|² = 2^{-n}`. ∎

**Consequence (kill test (a)).** A Liouville/denominator separation bound gives
`det G ≥ 2^{-(denominator exponent)}`, i.e. `2^{-Θ(νk)}`, and `ν` is an `n`-dependent
quantity. The dossier hoped the denominators would be `2^{O(k)}`; they are not, and no
`k`-only bound on `ν` exists. **Kill test (a) is hit** (though for a different reason than
stated: it is `n`-dependence, not a `2^{Θ(k log k)}` denominator at `k = 3`).

---

### Claim 6 (THEOREM). A sharp valuation determinant bound.

*Let `T = max { Σ_{i=1}^k ν_{i,σ(i)} : σ ∈ S_k , ν_{i,σ(i)} < ∞ for all i }` (the maximum
weight of a perfect matching in the `ν`-matrix through non-zero entries; `T ≥ 0` since
`σ = id` is admissible; `T < ∞` since `det G ≠ 0`). Then*
```
det G ≥ 2^{-T/2} ,    and in particular   det G ≥ 2^{-kν/2}.                         (6.1)
```
*The bound is **tight**: the family `G^{(m)}` of Claim 2 has `T = km` and
`det G^{(m)} = 2^{-km/2}` exactly.*

**Proof.** Use the gauge of Claim 5, so `G_ij ∈ Z[i,1/2]` with `v(G_ij) = -ν_ij`
(`v = v_{(1+i)}`, normalised by `v(1+i) = 1`, so `v(2) = 2`). Expand
`det G = Σ_{σ} sgn(σ) ∏_i G_{i σ(i)}`. Each term with some `ν_{iσ(i)} = ∞` vanishes; every
other term has valuation `−Σ_i ν_{iσ(i)} ≥ −T`. Since `v(x+y) ≥ min(v(x),v(y))`,
`v(det G) ≥ −T`.

Now `det G ∈ Z[i,1/2]` and `det G` is a positive real, hence `det G ∈ Z[1/2] ∩ R_{>0}`, i.e.
`det G = 2^{-e}·(odd integer)` for some `e ∈ Z`. For such an element `v(det G) = -2e`
(as `v(2)=2` and odd integers are units at `1+i`). Therefore `-2e ≥ -T`, i.e. `e ≤ T/2`, and
`det G ≥ 2^{-e} ≥ 2^{-T/2}`.

Tightness: for `G^{(m)}` we have `ν_{xy} = h(x,y) ≤ m` and the permutation `x ↦ x̄`
(bitwise complement) achieves `h = m` in every row, so `T = km`; and
`det G^{(m)} = 2^{-m2^{m-1}} = 2^{-km/2}`. ∎

**Comparison.** (6.1) beats the Minkowski-I bound `det G ≥ (2k)^{-k}` whenever
`ν < 2 log_2(2k)`, and beats (4.1) whenever `ν ≲ 2 log_2 k − 2.19`. On the extremal
configurations found numerically (§5) it is essentially
exact: at `n = 3` the optimal `k`-tuples for `k = 5,6,7,8` have `det G = 2^{-5}, 2^{-7},
2^{-9}, 2^{-12}` and `λ_min ≈ 0.6 · det G`.

---

### Claim 7 (THEOREM). The `ν`-triangle inequality.

*For stabilizer states `s, s', s''`, **if** `⟨s|s''⟩ ≠ 0` then*
```
ν(s, s'')  ≤  ν(s, s') + ν(s', s'') .                                                 (7.1)
```
*Equivalently: `⟨s|s''⟩ = 0` or `|⟨s|s''⟩| ≥ |⟨s|s'⟩|·|⟨s'|s''⟩|`. The hypothesis
`⟨s|s''⟩ ≠ 0` cannot be dropped (`|0⟩, |+⟩, |1⟩`).*

**Proof.** If `⟨s|s'⟩ = 0` or `⟨s'|s''⟩ = 0` the right side is `∞`. Otherwise apply a Clifford
`U` with `U|s'⟩ ∝ |0^n⟩`; all overlaps' moduli are unchanged. Now `s' = |0^n⟩` has support
`{0}`, so by Claim 1, `⟨s'|s⟩ ≠ 0` forces `0 ∈ A` (the support of `s`) and
`|⟨s'|s⟩| = 2^{-a/2}`, i.e. `ν(s,s') = a`; likewise `ν(s',s'') = a''`. By (1.1),
`⟨s|s''⟩ = 2^{-(a+a'')/2} z` with `z ∈ Z[i]`; if `z ≠ 0` then `|z| ≥ 1`, so
`|⟨s|s''⟩| ≥ 2^{-(a+a'')/2}`, i.e. `ν(s,s'') ≤ a + a'' = ν(s,s') + ν(s',s'')`. ∎

*Numerical check (`nu_metric.py`).* Exhaustive over **all** ordered triples for `n = 1,2,3`
(6³, 60³, and 800 000 sampled + all triples through the fixed reference) and 4 000 000
random triples at `n = 4`: **0 violations**. (The first run of the script, which did not
exclude `ν(s,s'') = ∞`, reported many "violations" — precisely the necessary exception.)

---

### Claim 8 (THEOREM). Bargmann-phase parity.

*Let `s_1,s_2,s_3` be stabilizer states with all three pairwise overlaps non-zero, and let
`Δ = ⟨s_1|s_2⟩⟨s_2|s_3⟩⟨s_3|s_1⟩` (independent of the phase conventions, and Clifford
invariant). Then*
```
|Δ| = 2^{-(ν_12+ν_13+ν_23)/2},    Δ/|Δ| = ζ_8^{p}   with   p ≡ ν_12+ν_13+ν_23  (mod 2).  (8.1)
```

**Proof.** `Δ` is unchanged by `|s_j⟩ ↦ e^{iθ_j}|s_j⟩` and by a common Clifford, so apply a
Clifford making `s_1 = |0^n⟩` and choose the phases of `s_2, s_3` so that their amplitude at
`x = 0` is real positive (possible: `0` lies in both supports since the overlaps with
`|0^n⟩` are non-zero). Then with `a_j = ` support exponent of `s_j`,
`⟨s_1|s_2⟩ = 2^{-a_2/2}`, `⟨s_3|s_1⟩ = 2^{-a_3/2}`, `ν_{12}=a_2`, `ν_{13}=a_3`, and by (1.1)
`⟨s_2|s_3⟩ = 2^{-(a_2+a_3)/2} w` with `w = Σ_{x∈A_2∩A_3} i^{g(x)} ∈ Z[i]`, `g(0)=0`.
Hence `Δ = 2^{-(a_2+a_3)} w`, so `|w| = 2^{(a_2+a_3-ν_{23})/2}` and, by Claim 1,
`w = i^u (1+i)^t` with `t = a_2+a_3-ν_{23} = ν_{12}+ν_{13}-ν_{23}`. Since
`(1+i)^t = 2^{t/2}ζ_8^t`, the phase of `Δ` is `i^u ζ_8^t = ζ_8^{2u+t}`, so
`p ≡ t ≡ ν_{12}+ν_{13}+ν_{23} (mod 2)`. The modulus statement is immediate. ∎

*Numerical check (`bargmann_parity.py`).* All triples for `n = 1, 2`; 800 000 triples for
`n = 3`; 600 000 for `n = 4`. Modulus mismatches: 0. Phase not in `(π/4)Z`: 0.
**Parity violations: 0.**

---

### Claim 9 (THEOREM). Exact reformulation as a distance problem.

*Let*
```
μ_k = inf { dist(|s_k⟩, span{|s_1⟩,…,|s_{k-1}⟩})² : s_1..s_k stabilizer states,
                                                    s_k ∉ span{s_1..s_{k-1}} }.
```
*Then*
```
μ_k / k  ≤  λ*_k  ≤  μ_k .                                                            (9.1)
```

**Proof.** Fix a `k`-tuple and let `d_j = dist(s_j, span\{s_i\}_{i≠j})`. Standard linear
algebra gives `(G^{-1})_{jj} = 1/d_j²` (indeed `d_j² = det G / det G_{ĵ}` with `G_{ĵ}` the
principal minor, and `(G^{-1})_{jj} = det G_{ĵ}/det G`). Hence
`λ_max(G^{-1}) ≥ max_j (G^{-1})_{jj} = 1/min_j d_j²` and
`λ_max(G^{-1}) ≤ tr(G^{-1}) = Σ_j d_j^{-2} ≤ k/min_j d_j²`. Since
`λ_min(G) = 1/λ_max(G^{-1})`,
`min_j d_j²/k ≤ λ_min(G) ≤ min_j d_j²`. Taking infima over configurations gives (9.1). ∎

**Reading.** `λ*_k ≥ 2^{-O(k)}` is *equivalent* (up to the factor `k`) to: *a stabilizer state
is never closer than `2^{-O(k)}` to the linear span of `k−1` other stabilizer states without
lying in it.* This is the cleanest form of the problem I know and is the form I would attack
next.

---

### Claim 10 (NUMERICS). Values of `λ_min` for small `k`.

Scripts: `stab.py` (state enumeration, validated by exact counts 6/60/1080/36720),
`search_lambda.py` (exhaustive + local search, correct Gram construction throughout),
`search3.py` (vectorised best-improvement local search, with a batch-vs-direct regression
test). Clifford transitivity is used to fix `s_1 = |0^n⟩` in the exhaustive runs.

| `k` | `λ_min` best found | `log_2` | mode | `k^{-k/2}` | KS bound `e^{-1}(2k)^{-2k}` |
|----|----|----|----|----|----|
| 2 | 0.2928932188 = 1−1/√2 | −1.772 | exhaustive `n=2,3`; `n=4` search agrees | 0.500 | 1.4e−3 |
| 3 | 0.1339745962 = 1−√3/2 | −2.900 | exhaustive `n=2,3`; `n=4` search agrees | 0.192 | 7.9e−6 |
| 4 | 0.0340741737 | −4.875 | exhaustive `n=2`; `n=3,4` search agree | 0.0625 | 2.2e−8 |
| 5 | 0.0174691315 | −5.839 | search `n=3`, `n=4` agrees | 0.01789 | 3.7e−11 |
| 6 | 0.0046484724 | −7.749 | search `n=3` (`n=4` search only reached 0.004879) | 0.00463 | 4.1e−14 |
| 7 | 0.0012838486 | −9.605 | search `n=3` (`n=4` search only reached 0.001769) | 0.00110 | 3.3e−17 |
| 8 | 0.0001596189 | −12.613 | search `n=3` (full basis of `C^8`) | 0.000244 | 2.0e−20 |

Two independent search codes (`search_lambda.py`, `search3.py`) reproduce the `k ≤ 6` values;
`n = 4` searches match `n = 3` exactly for `k = 2,3,4,5` and fall slightly short for `k = 6,7`
(the `n = 4` search space is 34× larger and the runs were budget-limited), i.e. **no evidence
that increasing `n` beyond 3 lowers `λ*_k`** for these `k`.

**What this does and does not establish.** These are rigorous **upper** bounds on `λ*_k`
(each is a genuine Gram matrix of explicit stabilizer states). They are *not* proofs that
`λ*_k` equals these values — the searches for `k ≥ 5` are heuristic, and only `n ≤ 4` was
explored. What is suggestive: (i) the values are stable when `n` grows from 2→3→4 wherever
both were computed, consistent with the infimum being attained at small `n`; (ii) they track
`k^{-k/2}` remarkably closely for `4 ≤ k ≤ 8` (ratios 0.55–1.17), i.e. they are consistent
with `λ*_k = 2^{-Θ(k log k)}` and *not* with `λ*_k = 2^{-Θ(k)}` — the best straight-line fit
`−log_2 λ ≈ 1.81k − 1.84` has residuals up to 1.35 bits, the fit `≈ 0.5 k log_2 k` has
residuals under 0.9 bits over `k = 4..8`; (iii) on the extremal configurations
`λ_min ≈ 0.6 · det G`, i.e. all other eigenvalues are `≈ 1` — these are *not* the
Barnes–Wall tensor configurations of Claim 2, but sparse ones with many orthogonal pairs and
all finite `ν_ij ∈ {2,3}`.

**Caveat, stated plainly:** `k ≤ 8` cannot distinguish `ck` from `c'k log k`. I would not
claim the conjecture is false on this evidence.

---

### Claim 11 (NUMERICS). The Gram route is *empirically* lossy by orders of magnitude.

Script `fidelity_gap.py`. For each extremal `k`-tuple of Claim 10 (`n = 3`), let `|φ⟩` be the
minimum-eigenvector combination — the *worst* coefficient vector, the one that makes the
Mehraban–Tahmasbi/Kalra–Sinha bound bite — and compute its **true** stabilizer fidelity
`F(φ) = max_{s ∈ Stab_3} |⟨s|φ⟩|²` by brute force over all 1080 states:

| `k` | `λ*_k(n≤3)` | MT bound `λ*_k/k` | true `F(φ_min-eig)` | ratio |
|----|----|----|----|----|
| 2 | 0.29289 | 0.14645 | 0.85355 | 5.8 |
| 3 | 0.13397 | 0.044658 | 0.62201 | 13.9 |
| 4 | 0.034074 | 0.0085185 | 0.77524 | 91.0 |
| 5 | 0.017469 | 0.0034938 | 0.63081 | 180.5 |
| 6 | 0.0046485 | 0.00077475 | 0.62550 | 807.4 |
| 7 | 0.0012838 | 0.00018341 | 0.67231 | 3665.7 |
| 8 | 0.00015962 | 0.000019952 | 0.73276 | **36725.5** |

Minimising `F` over the **whole span** (4000 random unit vectors per configuration, then 30
projected-gradient steps away from the 4 best-overlapping stabilizer states, `fidgap.log`)
gives essentially the same picture:

| `k` | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| `min F` found over span | 0.7910 | 0.6409 | 0.6531 | 0.5185 | 0.5178 | 0.5244 | 0.5315 |
| ratio to `λ*_k/k` | 5.4 | 14.4 | 76.7 | 148.4 | 668.3 | 2859.0 | **26639.6** |

The true fidelity stays above `0.5` — essentially constant — while the bound obtained from
`λ*_k` collapses. *Establishes:* on these configurations the inequality `δ_k ≥ λ*_k/k` is
lossy by a factor growing at least like `2^{Θ(k)}`, and empirically like `1/λ*_k`.
*Does not establish:* that `δ_k` is large in general — the span-minimisation is heuristic,
these are the `λ`-extremal tuples rather than the `F`-extremal ones, and `n ≤ 3`, `k ≤ 8`.

### Claim 12 (CONJECTURE). `λ*_k = 2^{-Θ(k log k)}`, and the Mehraban–Tahmasbi conjecture is not a Gram-matrix statement.

Based on Claim 10 (values tracking `k^{-k/2}`), Claim 6 (which is *exactly* tight on those
extremal configurations), and Claim 3, I conjecture `λ*_k = k^{-Θ(k)}`. Together with
Claim 11 this says: **the object `λ*_k` that both published papers bound is the wrong
object.** `λ*_k` is (conjecturally) superexponentially small, whereas `δ_k` is plausibly only
polynomially small — the best upper bound on `δ_k` I know is
`δ_k ≤ F(|H⟩^{⊗n}) = cos^{2n}(π/8) = k^{-0.571…}` at `k = χ(|H⟩^{⊗n}) = 2^{0.4n}`, i.e. only
*polynomially* small in `k`. A proof of `δ_k ≥ 2^{-k}/C` must therefore use that `F` is a
maximum over **all** stabilizer states, not only over the `k` states of the decomposition.
This is a concrete, actionable redirection for anyone attacking the conjecture, and it is the
single most useful thing this audition produced after Claim 3.

---

## 5. Numerical experiments — what each does and does not establish

* `stab.py` — exact enumeration of `Stab_n`, `n ≤ 4`. Validated against the closed-form
  count `2^n∏_{j=1}^n(2^j+1)` and against `|⟨s|s'⟩|² ∈ {0}∪{2^{-j}}`. *Establishes:* the
  state list is complete and correct. *Does not establish:* anything about `n ≥ 5`.
* `tensor_family.py` — independent construction of the Claim-2 family from explicit tensor
  products, numeric + symbolic verification of `det` and `λ_min`. *Establishes:* Claim 2
  numerically for `m ≤ 5` (it is proved in general).
* `nu_metric.py`, `bargmann_parity.py` — exhaustive/large-sample verification of Claims 7
  and 8. *Establishes:* no counterexample exists at `n ≤ 3` (exhaustive) and none was found
  at `n = 4`. Both are proved in general anyway.
* `search_lambda.py`, `search3.py` — minimisation of `λ_min` over `k`-tuples. *Establishes:*
  upper bounds on `λ*_k`. *Does not establish:* optimality for `k ≥ 5` or `n ≥ 5`.
* `k3_exact.py` (Claims 1 only), `k3_exact2.py` (Claims 1+7+8) — enumeration of all Gram
  *patterns* compatible with the rigidity lemmas for `k = 3`, with `ν ≤ 40`, plus the cases
  with one or more vanishing overlaps. Minimum over admissible patterns:
  `1 − cos(π/9) = 0.0603074`, the smallest root of `8t³−24t²+18t−1`. **This becomes a
  rigorous lower bound `λ*_3 ≥ 1 − cos(π/9)` once one adds the (easy, one-paragraph)
  truncation lemma**: by Gershgorin, `λ_min ≥ 1 − max_i Σ_{j≠i}2^{-ν_ij/2}`; if
  `ν_12 ≤ ν_13 ≤ ν_23` then `λ_min < 1/16` forces `ν_12 ≤ 2`; if `ν_12 = 2` it forces
  `ν_13 ≤ 2` and then `ν_23 ≤ 4` by Claim 7; if `ν_12 = 1` it forces `ν_13 ≤ 7` and then
  `ν_23 ≤ 8`. So `ν ≤ 8 < 40` always. I have **not** written this out in full and it is the
  one place in this note where I am relying on a sketch — flagged as such.
  *Establishes (modulo that lemma):* `λ*_3 ∈ [0.060307, 0.133975]`, the upper end being the
  exhaustive `n ≤ 3` search value `1 − √3/2`. *Does not establish:* the exact value. §6 shows
  the lower end is not attainable, so the truth is very likely `1 − √3/2 = 0.133975`.
* `realify.py` — verifies `det G_R = (det G)²`, `λ_min(G_R) = λ_min(G)`, and that every
  configuration used here satisfies (KS-det), Claim 4(I), Claim 4(II) and `det G ≤ e λ_min`.
* `verify_claims.py` — verifies Claim 6 (`det G ≥ 2^{-T/2}`, `T` computed by
  `scipy.optimize.linear_sum_assignment`) on the Barnes–Wall family (equality, as predicted)
  and on all extremal configurations, plus the Claim 4 vs Kalra–Sinha ratios.
* `fidelity_gap.py` — computes the true stabilizer fidelity `F(φ)` of the worst state in the
  span of the extremal `k`-tuples, by brute force over all of `Stab_n`. This measures the
  loss in (MT′).

---

## 6. Obstructions — the precise mathematical wall

1. **The determinant wall (proved, Claim 3).** Every published bound, and every bound the
   dossier proposed, factors through `λ_min ≥ det G / e`. The Barnes–Wall tensor basis has
   `det G = k^{-k/2}` and `λ_min = k^{-1.7716}`; the ratio is `2^{Ω(k log k)}`. So the whole
   determinant strategy is capped at `2^{-Θ(k log k)}` regardless of how good the determinant
   lower bound gets. This is the wall, and it is a theorem, not a difficulty.

2. **No `k`-only bound on the denominators (proved, Claim 5).** The arithmetic-separation
   route yields `det G ≥ 2^{-T/2}` (Claim 6, sharp), but `T` is controlled by `ν ≤ n` and
   nothing forces `ν = O(log k)`.

3. **Truncation does not close (computed, §3 item 5).** Discarding entries with
   `ν_ij > ν_0` costs `k2^{-ν_0/2}` in `λ_min` and buys only `2^{-kν_0/2}` in `det`; the
   trade is never favourable. Any multi-scale/clustering version of Mehraban–Tahmasbi's
   compactness argument runs into this, which is why their argument is genuinely
   non-quantitative.

4. **The pattern relaxation is not tight (computed, §3 item 8).** Claims 1/7/8 do not
   characterise realisable Gram matrices. At `k = 3` the relaxation's optimum
   `1 − cos(π/9)` is achieved only by the pattern `(ν_12,ν_13,ν_23) = (1,3,3)` with Bargmann
   phase `ζ_8^{±3}`, and that is *not realisable*: by the normal form in the proof of
   Claim 8, if `ν_12 = 1` then the support of `s_2` has 2 points, so
   `w = Σ_{x∈A_2∩A_3} i^{g(x)}` with `g(0)=0` is a sum of at most two fourth roots of unity
   one of which is `1`, i.e. `w ∈ {1, 2, 1±i, 0}`, forcing `Δ/|Δ| ∈ {1, ζ_8^{±1}}`. Getting
   the *complete* list of realisability constraints for general `k` is the missing
   combinatorial input, and it looks like a genuine research problem (it is a question about
   configurations of Lagrangian subspaces of `F_2^{2n}` together with Weil-representation
   cocycle data).

---

## 7. Verdict

**PARTIAL.** Two of the dossier's three kill criteria are hit, so the prescribed attack is
dead; but the audition produced complete proofs of six statements that were not in the
literature (Claims 3, 4, 6, 7, 8, 9, plus the erratum (MT′)), including a **quantitative
improvement of the best published bound that halves the leading term of the exponent**
(Claim 4: `δ_k ≥ 2^{-k log_2 k + O(k)}` in place of the published `2^{-2k log_2 k - O(k)}`,
a gain of `k^k·8.5^k`; stabilizer extent bound down by `k^{k/2}·2.92^k`) and, more
importantly, a **theorem explaining
why the published method cannot be pushed further** (Claim 3) together with **numerical
evidence that the entire quantity both papers bound is the wrong one** (Claims 11–12: the
worst state in the span of the `λ`-extremal `k`-tuples has stabilizer fidelity `> 0.5` for
all `k ≤ 8`, while `λ*_k/k` has fallen to `2·10^{-5}`).

The headline (`δ_k ≥ 2^{-O(k)}`) is **not** reached and I see no route to it from here that
does not require a genuinely new idea. Calling this STRONG or claiming the conjecture is
resolved in either direction would be inflation: `k ≤ 8` numerics cannot separate `2^{-ck}`
from `2^{-c'k log k}`, and Claim 12 is a conjecture, not a theorem.

---

## 8. Path to 10 pages

A 10-page QIP-style paper is available *now* from Claims 3, 4, 6, 7, 8, 9 + Claim 10, titled
something like *"The determinant barrier for stabilizer rank versus stabilizer fidelity"*.
Content and remaining difficulty:

| item | status | remaining work | difficulty |
|---|---|---|---|
| Claim 4 (`k^k·8.5^k`, leading exponent halved) | proved | write-up; re-verify the `det G_R = (det G)²` step against Kalra–Sinha's published version (this is a correction to their argument as much as an improvement, and must be phrased carefully and communicated to the authors) | easy (1 day) |
| Claim 3 (determinant barrier) | proved | write-up; add the `k` not a power of `2` case (tensor a smaller family; loses only constants) | easy (1 day) |
| Claim 6 (`det G ≥ 2^{-T/2}`, sharp) | proved | write-up | easy (0.5 day) |
| Claims 7, 8 (rigidity lemmas) | proved | check the literature — these are elementary enough that they may be folklore; the `ν`-triangle inequality in particular | easy, but **literature risk** |
| Claim 9 (distance reformulation) | proved | write-up | easy |
| Claim 10 (numerics) | done for `k ≤ 8`, `n ≤ 4` | push to `n = 5` with a sparse representation, `k ≤ 12`; this is what decides Claim 11 | medium (2–4 days of compute + code) |
| `λ*_3` exactly | `[0.060307, 0.133975]` | complete the `k=3` realisability analysis (finite; the argument in §6 item 4 does most of it) | medium (2 days) |
| Claims 11–12 (the Gram route is the wrong route) | numerics done | make it a theorem for at least one infinite family: exhibit `k`-tuples with `λ_min = 2^{-Θ(k log k)}` *and* prove every state in their span has `F = Ω(1)` | medium–hard |
| **Headline `δ_k ≥ 2^{-O(k)}`** | open | needs a non-determinant argument. Best guesses: (i) a *Hermite-invariant* bound for rank-`2k` sublattices of `BW_n` generated by minimal vectors — if `γ = O(√k)` then `det G ≥ k^{-k}(1+o(1))^k`, a factor-2 gain in the exponent, still not the headline; (ii) abandon `λ*_k` entirely and exploit that `F` maximises over **all** stabilizer states (Claims 11–12) — e.g. bound `F(φ)` below by `E_s |⟨s|φ⟩|²`-type second-moment arguments over the Clifford 3-design, which sees the whole state and not just the chosen basis | **hard / open** |

**Honest recommendation for the campaign.** As a *headline* problem, `magic-1` should be
dropped: the determinant barrier (Claim 3) is a theorem, and the only remaining routes are
either a modest constant-factor grind or a genuinely new idea. As a *paper*, what is here is
a real, self-contained, correct 8–10 pages that halves the leading exponent of the best
published bound (`2^{-2k log_2 k}` → `2^{-k log_2 k + O(k)}`), proves that at most another
factor of 2 is available by any determinant argument, and redirects the field away from
`λ*_k` — but it remains a "we improve the constant and prove the method is stuck" paper,
which is a strong QIP poster rather than a QIP talk.
