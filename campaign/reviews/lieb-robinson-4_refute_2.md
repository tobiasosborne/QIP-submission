# Hostile referee report — `lieb-robinson-4` (Conjecture DC, CMTW arXiv:2310.09182)

Reviewer: adversarial audit #2. Date 2026-07-31.
Target: `campaign/attempts/lieb-robinson-4/audition.md` (+ `dobrushin_check.py`, `kp_obstruction.py`,
`stress_test.py`).
Source of truth: `campaign/literature/lieb-robinson/2310.09182/DC-LPPL-LI.tex`,
`campaign/literature/lieb-robinson/2510.08542/*.tex`,
`campaign/literature/lieb-robinson/open_problems_verified.json` (entry `lieb-robinson-4`).

All numerics below were produced with **my own independent code**, not the author's, in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/ref2/`
(`lib.py`, `t_random.py`, `t_extremal.py`, `t_lemmas.py`, `t_lemma2.py`, `t_witness.py`, `t_covsup.py`).
The author's three scripts were also rerun as-is and reproduce their reported outputs exactly.

---

## Bottom line

The mathematics is **sound**. I tried hard to break Theorem 1 and could not: every lemma survives a
line-by-line reading, and my independent adversarial numerics (which probe the constant ~500× harder
than the author's) find no violation. Theorem 3 is trivially true. Theorem 4 and its witness are
correct — I re-verified the combinatorics by brute-force enumeration on `Z²` and the two series in
60-digit arithmetic.

What I *can* break is smaller and lives in the numerics and in the surrounding prose:

1. **`cov_sup` in both numerics scripts does not compute the quantity the theorem bounds.** It
   maximises over real `±1` vertices; the source paper's `Cov_ρ(X;Y)` is a sup over `‖A‖=‖B‖=1` with
   `A`, `B` **not** self-adjoint, i.e. over the *complex* polydisc. I exhibit a genuine classical
   Gibbs state where the true value is **1.242×** the author's. The docstring's "computes the EXACT
   value" and "the supremum … is attained at a vertex of the cube" are both false as stated.
2. **"proportional to `e^{−bd}` to 3 significant figures" is wrong**: the author's own output spans
   `3.339e-3 … 3.491e-3`, a 4.6% spread — two significant figures at best, and the ratio is
   monotonically drifting, not constant.
3. **§2 and §5 assert as proved exactly what Observation 6 explicitly says is unproved.** §2: "every
   Kotecký–Preiss-type criterion forces a polymer weight `a(Z) ≥ S|Z|` (Lemma 6)"; §5: "Lemma 6 pins
   down that `a(Z) ≳ |Z|` is forced in the KP framework". Observation 6 says: "I have **not** proved
   this necessity direction". Internal contradiction; the honest scope is the one in Observation 6.
4. **Conjecture A misquotes the BLMT hypothesis** (`≤ 1 − δ/|Λ|` is the bound on the *update* matrix
   `D̂ = (1−1/n)I + (1/n)D^{(Φ)}`, not on the influence matrix `D^{(Φ)}`, whose column sums BLMT
   require to be `≤ 1 − γ` with **constant** `γ`). As written, Conjecture A is a *weaker* hypothesis
   than BLMT's machinery consumes, so the advertised implication does not follow.
5. **Novelty**: Theorem 1 = Dobrushin uniqueness (1968/70) + a Föllmer/Künsch-type covariance
   estimate, specialised. The author says this himself ("folklore-strength"). The genuinely new
   content is a one-line observation (the `|Z|` in the CMTW norm *is* `Σ_y Σ_{Z∋x,y}‖Ψ(Z)‖`).

None of 1–4 overturns any theorem. The report's own top-level verdict ("PARTIAL — a *thin* partial",
"the headline is untouched", "do not promote") is honest and I concur with it.

---

## 0. Is the re-derived problem statement faithful? — YES

Checked against `DC-LPPL-LI.tex`:

* Setting (L574–640): `Z^ν`, **ℓ¹ metric**, `H_x = C^D`, interaction `Ψ(X)=Ψ(X)*∈A_X`,
  `H_Λ = Σ_{X⊂Λ}Ψ(X)` — ✔ matches §1 of the audition.
* Norm `eq:norm_interactions` (L619–626): `‖Ψ‖_F = sup_{z∈Λ} Σ_{Z⋐Λ, z∈Z} |Z|‖Ψ(Z)‖ / F(diam Z)`,
  and `\sr{b}` expands (via `common.tex:207`) to `F = exp(−b·)`. So
  `‖Ψ‖_b = sup_z Σ_{Z∋z}|Z|‖Ψ(Z)‖e^{b diam Z}` — ✔ exactly as the audition writes it, including the
  quoted remark "The extra `|Z|` is included in the norm to obtain simpler explicit bounds" (L627).
* `Cov_ρ(A,B)` and `Cov_ρ(X;Y)` (L680–690): sup over `A∈A_X`, `B∈A_Y` with `‖A‖=‖B‖=1`, **no
  self-adjointness** — ✔ as the audition says (and see §2 below, where this matters).
* Conjecture DC (L1025–1040): quantifier order `∀(C_int,b,ν) ∃(β*,C_DC,c_DC,n) ∀Ψ ∀β<β* ∀Λ ∀X,Y⊂Λ`
  — ✔ matches, including "for all `X`,`Y ⊂ Λ`" (not just disjoint) and the `Λ`-independence.
* Remark `rem:high-temperature` (L1094–1112): finite range = KGK2014; `ν=1` translation-invariant;
  FU2015's proof gives only `exp(|X|+|Y|)` — ✔ matches.

The audition's added emphasis ("`‖Ψ‖_b<∞` bounds neither `|Z|` nor the number of terms per site") is
correct and is the right reading.

**Openness.** I could not independently re-check: this session's WebSearch budget was exhausted
(200/200) before I could issue a query — the same handicap the author reports. The BLMT facts the
author cites in §0 *are* accurate: `def:ham-params` (intro.tex L508–522) is bounded locality
`𝔨`, degree `𝔡`, growth `𝔤`, `p`; `thm:cmi-main` (L586–591) reads
`I_σ(A:C|B) = O(p^p |A||C|) exp(−dist(A,C)/ζ)` with
`β_c = 1/(const·e^{16p}·𝔤·𝔨²(𝔡+1))`; the retraction remark on Kuwahara–Kato–Brandão is verbatim
(L595). The author's inference that the class is *not* uniformly covered is right (a `‖Ψ‖_b<∞`
interaction has unbounded `|Z|`, so `β_c→0` as `Λ` grows). "Disjoint" is slightly too strong —
BLMT applies to each fixed finite `Λ` with a `Λ`-dependent `β_c` — but the substance is correct.
The aside "which by Pinsker-type arguments would give Conjecture DC's conclusion" is **unsupported**:
BLMT bound conditional mutual information for a tripartition, not `Cov_ρ(X;Y)`, and no conversion is
given.

---

## Claim 1 [THEOREM] — Theorem 1 (classical Conjecture DC, `n=1`, `β*=1/(10C_int)`) — **CONFIRMED**

I read the proof line by line and re-derived each step. All of it checks out.

**Step 0.** `ρ` diagonal ⇒ `Tr(ρAB) = Σ_σ μ(σ)f(σ)g(σ)` for disjoint `X,Y` with
`f(σ)=⟨σ_X|A|σ_X⟩`, `g(σ)=⟨σ_Y|B|σ_Y⟩`; `|f|,|g| ≤ 1`. ✔ The complexification bookkeeping
(`|Cov(f,g)| ≤ Σ_{j,k}|Cov(f_j,g_k)|`, hence the factor 4 → the `8` in (1)) is correct.

**Lemma 1.1.** `p/q ∈ [e^{−2ε},e^{2ε}]`, `‖p−q‖_TV = Σ(p−q)_+ ≤ e^{2ε}−1`. ✔ TV convention
(`½Σ|·|`) is used consistently throughout, including in Lemma 2 where `Σ_s|Δ(s)| = 2C(x,y)`.

**Lemma 1.2** (the load-bearing observation). `Σ_{y≠x}Δ_{xy}e^{θd(x,y)} ≤ 2Σ_{Z∋x}(|Z|−1)‖Ψ(Z)‖e^{b·diam Z} ≤ 2C_int`
for `0≤θ≤b`, using `d(x,y) ≤ diam Z` for `x,y ∈ Z` and counting each `Z∋x` exactly `|Z|−1` times. ✔

**Lemma 1.3.** `e^t−1 ≤ te^t`, `Δ_{xy} ≤ 2C_int` ⇒ `sup_x Σ_y C(x,y)e^{θd} ≤ 4βC_int e^{4βC_int} = α`. ✔
`α(1/(10C_int)) = 0.4e^{0.4} = 0.596730 < 1` ✔; `α(β)=1` at `4βC_int = W(1) = 0.5671`, i.e.
`β = 0.141786/C_int` ✔ (matches the report's Remark (i) and `stress_test.py`).

**Lemma 1.4.** `M(x,y):=C(x,y)e^{bd(x,y)}`; the triangle inequality gives `C^n(x,y)e^{bd} ≤ M^n(x,y)`,
row sums of `M^n` are `≤ α^n`, hence `C^n(x,y) ≤ α^n e^{−bd}` and `(DC)(x,y) ≤ (α/(1−α))e^{−bd}`. ✔

**Lemma 2 (comparison).** This is the only non-textbook piece and I checked it hardest.
(i) the `x=y` summand of `Pf` genuinely vanishes; the centring trick with the midpoint of the range
of `s↦f(η^{x→s})` is legitimate because `Σ_sΔ(s)=0`; `δ_y(Pf) ≤ (1−1/N)δ_y(f) + (1/N)Σ_x C(x,y)δ_x(f)`,
i.e. `δ(Pf) ≤ Aδ(f)` with `A=(1−1/N)I+(1/N)C^T ≥ 0`. ✔
(ii) `ρ(C^T)=ρ(C) ≤ ‖C‖_{∞→∞}=α<1`, so `ρ(A) ≤ 1−(1−α)/N < 1`, `Σ_n A^n = N(I−C^T)^{−1} = N D^T`;
`osc(P^n f) ≤ Σ_x δ_x(P^n f) → 0` and `μP^n=μ` give `P^n f → μ(f)` uniformly. ✔
(iii) telescoping with `μ'P'=μ'` and `|((P−P')h)(η)| ≤ N^{−1}Σ_x b_xδ_x(h)`. ✔ Index bookkeeping in
the last line is consistent with the statement.

*Numerical corroboration (mine).* `t_lemma2.py`: 900 random pairs `(μ,μ')` of **arbitrary**
full-support measures on `S^V`, `|V|=4`, `D=2` (unrelated energies, only `α(C)<1` imposed), with `C`,
`b_y`, `δ_x(f)`, `D=(I−C)^{-1}` all computed by exhaustive enumeration:
**worst LHS/RHS = 0.1176, 0 violations.**

**Step 3.** One **written slip**, harmless:

> "`b_x ≤ e^{2βΔ_{x y_j}} − 1 ≤ C(x, y_j)`"

The second inequality is written backwards (Lemma 1.1 gives `C(x,y_j) ≤ e^{2βΔ}−1`, not `≥`).
However the inequality actually needed, `b_x ≤ C(x,y_j)`, is **true directly from the definitions**:
the two conditionals being compared are `γ_x(·|(η_V,σ^{(j-1)}))` and `γ_x(·|(η_V,σ^{(j)}))`, two full
configurations that agree off `y_j`, so `b_x` is a supremum over a *subset* of the pairs defining
`C(x,y_j)`. One-line repair; no consequence. (Alternatively: replace `C` by
`C̄(x,y):=e^{2βΔ_{xy}}−1` everywhere; Lemmas 1.3–1.4 only ever use the upper bound (4), and
`D ≤ D̄` entrywise.) The restriction of `C` to `V=Λ∖Y` is handled correctly (entrywise `≤`, Neumann
series monotone), and `X ⊂ V` since `X∩Y=∅`.

**Step 4.** `#{y : d(x,y)=m} ≤ (2m+1)^ν`; `(A+2j) ≤ A(1+2j)` for `A ≥ 1`; the `min(|X|,|Y|)` by
symmetry; `(2r+1)^νe^{−br} ≤ K_ν(b)e^{−br/2}`; the overlapping case via `Cov_ρ(X;Y) ≤ 2 ≤ C_DC`. ✔
All arithmetic verified.

**Verification numerics (mine, independent).**

`t_lemmas.py` — the Dobrushin machinery from first principles on random chains (`L=5`, `D=2`,
`b=1`, `C_int=1`), computing `γ_x(·|η)` and `C(x,y)` by direct enumeration/sampling:

| check | result |
|---|---|
| eq. (4) `C(x,y) ≤ e^{2βΔ_{xy}}−1` | max violation `−5.9e-4` (i.e. none) |
| Lemma 1.2 `Σ_yΔ_{xy}e^{bd} ≤ 2C_int` | max `0.85` vs bound `2.0` |
| Lemma 1.3 `Σ_yC(x,y)e^{bd} ≤ α` | max `0.013` vs `α∈{0.597,0.999}` |
| Lemma 1.4 `C^n(x,y) ≤ α^ne^{−bd}`, `n ≤ 7` | max ratio `8.3e-3` |

`t_random.py` — random **arbitrary-`U_Z`** classical models (not just Ising products), chains
`L∈{6,…,10}`, local dimension `D∈{2,3,4}`, `b∈{0.2,…,3}`, `C_int∈{0.2,…,5}`, at
`β ∈ {β*, 0.1417/C_int (α≈0.999), 0.001/C_int}`, with the **true complex** `Cov_ρ(X;Y)`:
21 configurations, worst `Cov/bound = 2.9e-4`, **no violation**. The `D=3,4` runs confirm the
claimed `D`-independence of `β*`.

`t_extremal.py` — adversarial family designed to saturate: `Λ={0,r}`, a single pair term carrying the
entire norm, `D∈{2,3}`, `r∈{1,2,4}`, `b∈{0.5,1,2}`, `C_int∈{0.5,1,3}`, `β` down to `10⁻⁴/C_int`.
**Best ratio 0.01561 ≈ 1/64**, attained in the `β→0` limit, no violation. This is ~500× tighter than
anything the author's ensemble reaches, and it pins the true slack of the constant `8α/(1−α)` at a
factor ≈ 64 (as expected: `8α/(1−α) ≈ 32βC_int` while the extremal covariance is `≈ βC_int e^{−br}/2`).

**Verdict: CONFIRMED.** The theorem is true as stated; the one written inequality is reversed but
the needed statement is immediate from the definitions.

**Referee's novelty caveat (not a defect, but relevant to "progress").** Theorem 1 is
Dobrushin's uniqueness condition plus a Föllmer/Künsch-type covariance estimate, specialised to the
CMTW norm; the author says so explicitly in §6. The only new ingredient is Lemma 1.2 — the
observation that the `|Z|` factor in `‖Ψ‖_b` *is* the Dobrushin influence sum
`Σ_yΣ_{Z∋x,y}‖Ψ(Z)‖ = Σ_{Z∋x}(|Z|−1)‖Ψ(Z)‖`. That is a nice remark, not a theorem the community is
waiting for. Note also that the interpolation-plus-Lemma-2 route in Step 3 is longer than necessary:
Föllmer's estimate `|Cov_μ(f,g)| ≤ ¼Σ_{x,y}δ_x(f)D(x,y)δ_y(g)` gives (3) directly.

---

## Claim 2 [NUMERICS] — "Theorem 1 verified against exact enumeration" — **GAP**

`dobrushin_check.py` reruns cleanly (111 s) and reproduces `OVERALL worst ratio = 3.2326e-05, PASS`.
`stress_test.py` reruns cleanly and reproduces its table. But three things are wrong with what the
claim says it did.

**(a) `cov_sup` is not `Cov_ρ(X;Y)`.** The docstring asserts it "computes the EXACT value of
`Cov_mu(X;Y)` … (the supremum over `|f|,|g| ≤ 1` of a bilinear form is attained at a vertex of the
cube)". The source paper's `Cov_ρ(X;Y)` (DC-LPPL-LI.tex L682–690) is a sup over `A∈A_X`, `B∈A_Y`
with `‖A‖=‖B‖=1` and **no self-adjointness assumption**; for diagonal `ρ` this is the sup over the
*complex* polydisc `|f_a| ≤ 1, |g_b| ≤ 1`, whose extreme points are the torus, not the `±1` cube.
For a real matrix `M` the two need not agree. **Concrete counterexample** (`t_covsup.py`, real
classical Gibbs state on a 6-site chain, `X={0,1}`, `Y={3,4}`):

```
author's real-vertex value  = 0.0316804
true complex-polydisc value = 0.0393392      ratio 1.2418
```

(The elementary reason: `M=[[1,1],[1,−1]]` gives `2` on the real cube and `2√2` on the torus.)
So both numerics scripts systematically test a quantity that can be up to ~24% *smaller* than the
theorem's left-hand side. Since the reported margins are 4–5 orders of magnitude, the conclusion
survives — but the claim of exactness does not, and the two "independent code paths" that "agree to
`<1e-12`" only cross-check the *marginals*, not this.

**(b) "the measured `Cov({x};{y})` is proportional to `e^{−b d(x,y)}` to 3 significant figures over
`d = 1..6`" is false.** The author's own `stress_test.py` output:

```
d=1 3.3388e-03   d=2 3.3515e-03   d=3 3.3627e-03
d=4 3.4074e-03   d=5 3.4519e-03   d=6 3.4913e-03
```

a monotone 4.6% drift — two significant figures at best, and not even constant to two in the last
digit. The stronger gloss ("confirming that the decay rate `b` in (1) is exact, not merely an upper
bound") is also close to circular: the model was *built* with `J_{xy} ∝ e^{−bd(x,y)}`, and at small
`β` the two-point function is `≈ βJ_{xy}` by first-order perturbation theory. It confirms the
construction, not the theorem.

**(c) "the correlation-maximising member of the class" is unsupported.** The ferromagnetic all-pairs
model is asserted to be the worst case; it isn't. Its best ratio in the author's own scan is
`4.7e-4`; my two-site family reaches `1.56e-2`, i.e. **33× worse**. The author's random ensemble
spreads `C_int` over ~128 terms, so it never probes the constant at all — which is why the reported
`3.2e-05` "worst ratio" carries essentially no information about whether `8α/(1−α)` is correct.
A referee reading only the audition would over-trust this evidence.

Also minor: only 3 of the 14 `β` values in `stress_test.py` satisfy `α<1`, so the "β-scan" scans
almost entirely in the region where the theorem is silent.

**Verdict: GAP.** The theorem it is testing is fine (I re-verified it independently, including with
the true complex sup and a 500×-tighter adversarial family), but the numerics as documented do not
compute what they claim to compute, and two of the three headline sentences of Claim 2 are
inaccurate.

---

## Claim 3 [THEOREM] — Theorem 3 (equivalence with the bounded-locality version) — **CONFIRMED**

The proof is three lines and correct. `(⇐)`: given `Λ ⋐ Z^ν`, set `k := |Λ|`; `Ψ^{(k)}` is globally
`k`-local, `‖Ψ^{(k)}‖_b ≤ ‖Ψ‖_b` (the defining sum is over a subset of nonnegative summands), every
`Z ⊂ Λ` has `|Z| ≤ |Λ| = k` so `H^{(k)}_Λ = H_Λ` and the Gibbs states coincide; the hypothesis
supplies `k`-independent constants, so the conclusion is uniform in `Λ`. ✔

Two fair caveats, neither a defect:
* it is a *tautology-grade* equivalence — the entire content is "the constants are quantified before
  `k`", which is exactly where the difficulty was already known to be;
* the sanity check `β ≤ 1/(e k C_int)` in "Why this matters" is correct arithmetic
  (`βC_int e^{Sk} ≤ S` optimised at `S = 1/k`), but it is a statement about a *criterion*, not about
  any citable quantum clustering theorem — the audition concedes this in its Path-to-10-pages item 5.

**Verdict: CONFIRMED** (trivially true, correctly stated, honestly framed).

---

## Claim 4 [THEOREM + COUNTEREXAMPLE] — the `ν`-dichotomy — **CONFIRMED** (theorem), with an overclaim in the surrounding prose (see the separate entry below)

**Part 1 (`ν=1`).** For `Z ⋐ Z` with `|Z|=m` the points span an interval of length `≥ m−1`, so
`diam Z ≥ |Z|−1`; then for `a ≤ b`, `e^{a|Z|} ≤ e^a e^{b·diam Z}` and `W_a(Ψ) ≤ e^aC_int`. ✔
**Part 3 (`k`-local).** `e^{a|Z|} ≤ e^{ak}`. ✔

**Part 2 (the witness).** I re-derived and re-verified it independently in `t_witness.py`.

*Combinatorics, by brute-force enumeration on `Z²`:*

```
R=1: m_R=5  k_R=3  N_R=C(4,2)=6    enumerated |S_R|=6    max diam over S_R = 2  (<= 2R=2)
R=2: m_R=13 k_R=7  N_R=C(12,6)=924 enumerated |S_R|=924  max diam over S_R = 4  (<= 2R=4)
k_R = ceil(m_R/2) = R^2+R+1, strictly increasing  ->  the S_R are pairwise disjoint   ✔
```

*The two series, in 60-digit arithmetic (no float overflow, unlike the author's script):*

```
sum_R eps 2^{-R}                 = eps exactly            (the ||Psi||_b bound)
W_a partial sums, eps=1:
  b=0.5  a=1     -> 2.3e+104 by R=16   first term>1 at R=1    (predicted crossover 1.7)
  b=0.5  a=0.1   -> 3.0e+102 by R=58   first term>1 at R=20   (predicted 16.9)
  b=0.5  a=0.01  -> 1.7e+100 by R=261  first term>1 at R=175  (predicted 169.3)
  b=1.0  a=0.01  -> 6.3e+100 by R=340  first term>1 at R=273  (predicted 269.3)
  b=2.0  a=0.01  -> 2.8e+101 by R=516  first term>1 at R=471  (predicted 469.3)
```

The observed crossovers match the analytic prediction `R ≈ (log 2 + 2b)/a` to within 3%, confirming
that the divergence for small `a` is analytic and not a numerical artefact. Also `k_R ≥ m_R/2 ≥ R²`
is correct and the `1/k_R ≥ 1/(2R²+2R+1)` step in the audition is a valid (if slightly loose)
inequality in the right direction.

**Observation 6, THEOREM part.** `a(Z):=S|Z|` with `S ≥ W_S(w)` gives
`Σ_{Z'∩Z≠∅}w(Z')e^{a(Z')} ≤ Σ_{x∈Z}Σ_{Z'∋x}w(Z')e^{S|Z'|} ≤ |Z|S = a(Z)`. ✔ Correct, and the
author correctly flags the converse as unproved.

**Verdict: CONFIRMED.** Theorem 4(1,2,3) and Observation 6's theorem part are all correct.

---

## Claim 4′ [LOGIC] — the "kill test" conclusions in §2 and §5 — **GAP**

This is a separate defect from Theorem 4 itself, and it is the clearest logical break in the report.

* §2, bullet (b)/(c): "**Since every Kotecký–Preiss-type criterion forces a polymer weight
  `a(Z) ≥ S|Z|` (Lemma 6)**, **no** KP/cluster-expansion criterion of the standard form is verifiable
  on this class at **any** `β>0` when `ν ≥ 2`. The dossier's step-1 'first tool' is therefore
  **provably** unusable as stated."
* §5: "**Lemma 6 pins down that `a(Z) ≳ |Z|` is forced in the KP framework**."
* Observation 6 (= "Lemma 6"): "**[CONJECTURE part, not proved here]** I *believe* it is also
  essentially necessary … I have **not** proved this necessity direction."

§2 and §5 assert the necessity direction as established and attribute it to Lemma 6; Lemma 6
disclaims it. What *is* proved is only: the standard **sufficient** criterion with the specific
weight `a(Z)=S|Z|` is unverifiable on `K(b,C_int)` for `ν ≥ 2`. That does not exclude
(i) other weights (the audition tried `κ(diam Z+1)` and `κ|Z|^{1/ν}` and reports they "fail
structurally", but no proof is given), (ii) polymer expansions whose activities are not
`∝ β‖Ψ(Z)‖` (KGK2014's polymers are multisets of terms, not single terms), (iii) truncation +
Theorem 3, or (iv) Lee–Yang/interpolation methods, which are not KP at all. Likewise
"Hence Conjecture DC in `ν ≥ 2` **cannot be proved by any of them as stated**, without a new idea"
is, for the cited papers, true only in the trivial sense that a theorem hypothesising bounded `k, 𝔡`
does not apply to a class with unbounded `|Z|` — which needs no Theorem 4.

Name the unjustified step: **"every KP-type criterion forces `a(Z) ≥ S|Z|`" is asserted, not
proved, and is contradicted by the author's own Observation 6.**

**Verdict: GAP** (the underlying theorem is fine; the "provably impossible" framing is not earned).

---

## Claim 5 [NUMERICS] — "the witness verified" — **CONFIRMED** (with two misdescriptions)

The substance is right and I re-verified it independently at higher precision (see Claim 4). Two
things the audition says about its own script are inaccurate:

1. "the `W_a` partial sums overflow double precision by `R = 40` for `a = 1` (`>10^{300}`) **and by
   `R = 40` for `a = 0.1` at `b ≤ 1`**". Rerunning `kp_obstruction.py` verbatim: at `a=0.1` the
   `R ≤ 40` partials are `4.370e+38` (`b=0.5`) and `1.863e+21` (`b=1.0`) — nowhere near double
   overflow. Only `a=1` overflows.
2. The script never enumerates a single subset `Z`. `norm_terms` computes
   `N_R·k_R·t_R·e^{2bR}`, which by the *definition* of `t_R` is identically `ε2^{−R}`; the
   "`‖Ψ‖_b` partial sums equal `ε` to 6 digits" check is therefore a tautological re-evaluation of
   the closed form, and does not test `diam Z ≤ 2R`, `|S_R| = N_R`, the disjointness of the `S_R`,
   or the "a site `y≠0` is contained in at most the same collection" step. I checked all four by
   brute force (Claim 4 above) and they hold — but the script does not.

The `RuntimeWarning: overflow encountered in exp` at `a=1` is benign (the reported value is `inf`
and the divergence is the point).

**Verdict: CONFIRMED** (claim is true; the script is a weaker check than described).

---

## Claim 6 [CONJECTURE] — Conjecture A (quantum Dobrushin) — **UNVERIFIABLE**, with a specific misquotation

By construction this cannot be confirmed or refuted. But the bridge to BLMT is misstated, and that
matters because the whole "path to 10 pages" hangs on it.

Conjecture A demands the influence matrix satisfy `Σ_x D^{(Φ)}(x,y) ≤ 1 − δ/|Λ|`. In
`2510.08542/intro.tex` the condition is on the **column sums of `D^{(Φ)}` being `≤ 1 − γ`** with `γ`
a constant (L272–276: "if the columns of `D^{(c)}` sum to at most `1−γ`, then `Φ` is a contraction";
L336: "if the column sums of `D^{(Φ)}` are smaller than `1`, then `Φ` satisfies rapid mixing"). The
`1 − ·/n` appears only for the **update** matrix `D̂ := (1−1/n)I + (1/n)D^{(c)}` (L305, L313:
"If `‖D^{(c)}‖_{1→1} ≤ 1−γ`, then `‖D̂‖_{1→1} ≤ 1−γ/n`"). So Conjecture A as written imposes
`γ = δ/|Λ|`, i.e. a **weaker** hypothesis than BLMT consume; it would yield
`‖D̂‖ ≤ 1 − δ/|Λ|²` and mixing time `O(|Λ|² log|Λ|)`, not the `O(log n)` that the CMI argument uses.
The advertised implication — "Conjecture A + the path-coupling/disagreement-percolation machinery of
arXiv:2510.08542 would give Conjecture DC with `n = 1` for all `ν`" — therefore **does not follow as
stated**.

Second gap in that bridge: BLMT's output is CMI clustering (`thm:cmi-main`), not covariance
clustering. No step converting `I_σ(X:Y|rest) ≤ C|X||Y|e^{−d/ζ}` into
`Cov_ρ(X;Y) ≤ C|X||Y|e^{−cd}` is supplied anywhere in the audition.

The three pieces of "evidence" for Conjecture A are fine as heuristics: (i) is exactly Lemma 1.2 and
is correct; (ii) the first-order computation in §4.4 checks out — in particular
`Σ_{Z∋x,y}‖Ψ(Z)‖ ≤ (C_int/2)e^{−bd(x,y)}` is correct (it uses `|Z| ≥ 2` for `Z ∋ x,y`), and
`Σ_{Z∩X≠∅,Z∩Y≠∅}‖Ψ(Z)‖ ≤ Σ_{x∈X,y∈Y}Σ_{Z∋x,y}‖Ψ(Z)‖` holds by over-counting; (iii) is a
hand-wave. The §4.5 identification of the wall (world-line weights are not positive for
non-commuting `Ψ(Z)`) is a correct and honest statement of where the method dies.

**Verdict: UNVERIFIABLE**, and the stated route to Conjecture DC via BLMT is not established.

---

## Overall logic: does this constitute progress on the headline? — **No, and the report says so**

Conjecture DC is a statement about **quantum** Gibbs states of interactions with unbounded support
size. What is delivered is:

* the **classical** (simultaneously diagonalisable) case — correct, but this is Dobrushin 1968/70
  plus a Föllmer/Künsch-type covariance estimate; the classical statement was never the open part,
  and the only new step is a one-line norm identity;
* a **trivial** reformulation (Theorem 3);
* a correct **negative** observation about the class (Theorem 4), whose strongest advertised
  consequence ("KP provably impossible") is not proved (Claim 4′).

Nothing in the report bears on the non-commuting case, and the author states this plainly:
"Conjecture DC as stated (quantum, `ν ≥ 2`) is **not** proved and I gained no traction on the quantum
case beyond a first-order check"; "the headline is untouched"; "**Recommendation: do not promote this
item as a starter**". I agree with that self-assessment. There is no top-level overclaim here — the
overclaims are local (§2, §5, Claim 2's "exact"/"3 significant figures"/"correlation-maximising",
Claim 5's "overflow", Claim 6's BLMT condition) and all are repairable by editing.

If items 1–3 were written up, the honest framing would be: *"the CMTW interaction norm implies
Dobrushin's condition with a threshold independent of dimension, decay rate and local dimension;
consequently Conjecture DC holds for classical interactions; and the class is not reachable by the
standard KP weight in `ν ≥ 2`."* That is a 4–5 page note whose main theorem a referee will recognise
as classical. It is not a QIP submission.

---

## Appendix: reproduction log

```
python3 dobrushin_check.py     -> OVERALL worst ratio 3.232623556967958e-05  PASS      (111 s)
python3 kp_obstruction.py      -> reproduces the table; norm partials = eps exactly     (2 s)
python3 stress_test.py         -> reproduces the table; alpha(beta)=1 at beta=0.141786  (3 s)

ref2/t_lemmas.py    -> eq(4), L1.2, L1.3, L1.4 all verified from definitions, no violations
ref2/t_lemma2.py    -> Lemma 2 exact on 900 random (mu,mu') pairs: worst LHS/RHS 0.1176, 0 viol.
ref2/t_random.py    -> arbitrary-U models, D=2,3,4, complex Cov: 21 settings, worst 2.9e-4, 0 viol.
ref2/t_extremal.py  -> saturating 2-site family: best Cov/bound = 0.015613 (~1/64), 0 violations
ref2/t_witness.py   -> S_R enumerated exactly for R=1,2; diam<=2R confirmed; W_a divergence in
                       60-digit arithmetic, crossovers match (log2+2b)/a to 3%
ref2/t_covsup.py    -> true complex Cov / author's real-vertex Cov = 1.2418 on a real Gibbs state
```
