# Hostile referee report — `lieb-robinson-4` (Conjecture DC, CMTW arXiv:2310.09182)

**Target:** `campaign/attempts/lieb-robinson-4/audition.md` (+ `dobrushin_check.py`,
`kp_obstruction.py`, `stress_test.py`)
**Ground truth:** `campaign/literature/lieb-robinson/2310.09182/DC-LPPL-LI.tex`,
`campaign/literature/lieb-robinson/open_problems_verified.json` (entry `lieb-robinson-4`),
`campaign/analysis/problem_shortlist.md` §8 (the "dossier")
**Referee code (independent, written from scratch):**
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/`
— `ref_thm1.py`, `ref_lemma2.py`, `ref_thm4.py`, `ref_adversarial.py`, `adv2.py`, `noise_check.py`

**Bottom line.** The central mathematics (Theorem 1) survives a line-by-line attack and an
adversarial numerical attack: it is correct. Theorems 3 and 4 are also correct but much weaker
than the surrounding prose asserts. The report's *interpretive* layer is where it breaks: the
repeatedly-asserted conclusion that "no Kotecký–Preiss criterion is verifiable on the class at any
β > 0 for ν ≥ 2" is **false for the report's own witness**, and the claim that "every route in the
dossier's attack sketch is eliminated" is false — two of the dossier's five routes are never
mentioned. The author's own §6 verdict ("PARTIAL — a thin partial", "folklore-strength") is more
honest than §2/§5, and is essentially right.

---

## 0. Statement fidelity (§1 of the report) — **CONFIRMED**

Checked against `DC-LPPL-LI.tex` directly.

* Setting (lines 573–640): `Z^ν` with **ℓ¹ metric**, `H_x = C^D` with `D` fixed, interaction
  `Ψ(X)=Ψ(X)* ∈ alg_X`, `H_Λ = Σ_{X⊂Λ} Ψ(X)`. ✓
* Norm `eq:norm_interactions` (line 620):
  `‖Ψ‖_F = sup_{z∈Λ} Σ_{Z⋐Λ, z∈Z} |Z|‖Ψ(Z)‖ / F(diam Z)`, `F(r)=e^{-br}` for short range. The
  report's `‖Ψ‖_b = sup_z Σ_{Z∋z}|Z|‖Ψ(Z)‖e^{b·diam Z}` is **exact**. ✓
  The quoted rationale ("The extra |Z| is included in the norm to obtain simpler explicit bounds")
  is verbatim (line 628). ✓
* `Cov_ρ(A,B)` and `Cov_ρ(X;Y) = sup_{A∈alg_X, B∈alg_Y, ‖A‖=‖B‖=1}|Cov_ρ(A,B)|` — verbatim, and
  the report is right that no self-adjointness is imposed. ✓
* `conj:DC` (line 1026): quantifier structure (`∀ C_int,b,ν ∃ β*,C_DC,c_DC,n ∀ Ψ,β,Λ,X,Y`) is
  reproduced correctly, and the "constants may not depend on Λ,X,Y" emphasis is right (the tex
  states this explicitly at line 637: "the various constants … do not depend on Λ"). ✓
* The Remark `rem:high-temperature` attributions (KGK2014 finite-range; ν=1 translation-invariant;
  FU2015 giving only `exp(|X|+|Y|)`) are all present at lines 1094–1110. ✓

The report's emphasis that `‖Ψ‖_b<∞` bounds neither `|Z|` nor the number of terms per site is
correct and is the load-bearing observation of the whole document.

---

## 1. Claim 1 [THEOREM] — Conjecture DC for classical interactions — **CONFIRMED**

I checked every step; I then tried to break it numerically with my own code. It holds.

### 1.1 Line-by-line

* **Step 0.** For `ρ` diagonal and `X∩Y=∅`, `⟨σ|AB|σ⟩ = ⟨σ_X|A|σ_X⟩⟨σ_Y|B|σ_Y⟩` because `A⊗1` and
  `1⊗B` act on disjoint tensor factors; `|f| ≤ ‖A‖` because a diagonal matrix element of `A` is
  bounded by `‖A‖`. So `Cov_ρ(A,B)=Cov_μ(f,g)` for **arbitrary** (non-diagonal, non-self-adjoint)
  `A,B` — the reduction to a classical covariance is legitimate and is exactly what is needed for
  the quantum-flavoured `Cov_ρ(X;Y)`. Complexification costs a factor 4 (`Σ_{j,k=1}^2`). ✓
* **Lemma 1.1** (`‖p−q‖_TV ≤ e^{2ε}−1`). Correct; the ratio bound `p(s)/q(s)∈[e^{−2ε},e^{2ε}]` is
  right and `Σ_s(p−q)_+ ≤ Σ_s q(s)(e^{2ε}−1)` is right. TV is used consistently as
  `½Σ|p−q| = Σ(p−q)_+` throughout (matches `Σ_s|Δ(s)| = 2C(x,y)` later). ✓
* **(4)** `C(x,y) ≤ e^{2βΔ_{xy}}−1` with `Δ_{xy}=2Σ_{Z∋x,y}‖Ψ(Z)‖`. The factor 2 in `Δ` is right:
  `|U_Z(s,η)−U_Z(s,η')| ≤ 2‖Ψ(Z)‖`. ✓
* **Lemma 1.2** — the one genuinely new observation. `Σ_{y≠x}Δ_{xy}e^{θd(x,y)} ≤ 2Σ_{Z∋x}(|Z|−1)‖Ψ(Z)‖e^{b·diam Z} ≤ 2‖Ψ‖_b`.
  Uses `d(x,y) ≤ diam Z` for `x,y∈Z` and `θ ≤ b`; the counting ("each `Z∋x` is counted `|Z|−1`
  times") is correct. ✓ This is where the CMTW `|Z|` factor is consumed, exactly as advertised.
* **Lemma 1.3.** `e^t−1 ≤ te^t`, `Δ_{xy} ≤ 2C_int`, giving `α = 4βC_int e^{4βC_int}`. ✓
  At `β = 1/(10C_int)`: `α = 0.4e^{0.4} = 0.596730…` ✓ (I recomputed). The claimed threshold
  `α(β)=1` at `β = 0.14179/C_int` is `W(1)/4 = 0.5671433/4 = 0.14178…` ✓.
* **Lemma 1.4.** `C^n(x,y)e^{bd(x,y)} ≤ M^n(x,y)` by the triangle inequality along paths; row sums
  of `M` are `≤ α` by Lemma 1.3 with `θ=b`; hence `M^n(x,y) ≤ α^n` and
  `(DC)(x,y) = Σ_{n≥1}C^n(x,y) ≤ (α/(1−α))e^{−bd(x,y)}`. ✓
* **Lemma 2 (comparison).** This is the workhorse and I checked it in detail.
  * `μP = μ` for the averaged heat-bath kernel ✓ (each single-site kernel preserves `μ`).
  * (i) the `x=y` summand vanishes ✓; the centring trick gives `C(x,y)δ_x(f)` ✓; the second sum
    gives `δ_y(f)` because `η^{x→s}` and `η'^{x→s}` still differ only at `y` ✓; hence
    `A = (1−1/N)I + (1/N)C^T ≥ 0` entrywise, so iteration `δ(P^nf) ≤ A^nδ(f)` is legitimate ✓.
  * (ii) `ρ(C^T) ≤ ‖C‖_{∞→∞} = α`, eigenvalues of `A` are `(1−1/N)+λ/N`, modulus `≤ 1−(1−α)/N<1`;
    `Σ_n A^n = (I−A)^{-1} = N(I−C^T)^{-1} = N D^T` ✓. `osc(P^nf) ≤ Σ_xδ_x(P^nf) → 0` plus
    `μ(P^nf)=μ(f)` gives uniform convergence to `μ(f)` ✓.
  * (iii) telescoping via `μ'P'=μ'` ✓; `|((P−P')h)(η)| ≤ N^{-1}Σ_x b_xδ_x(h)` ✓; index bookkeeping
    `Σ_{x,y}δ_y(f)D(y,x)b_x = Σ_{x,y}δ_x(f)D(x,y)b_y` ✓.
  * **Numerical confirmation** (`ref_lemma2.py`, exact brute force, `n=5`, `D=2`, exact
    interdependence matrix by enumerating all `η,η'` pairs, exact `D=(I−C)^{-1}`, 40 random
    interaction pairs × 4 random `f`): worst ratio `|μ(f)−μ'(f)| / (δ^T D b) = 0.0518 ≤ 1`. ✓
* **Step 3.** The write-up contains one **transposed inequality chain**: it prints
  `b_x ≤ e^{2βΔ_{x y_j}}−1 ≤ C(x,y_j)`, but (4) says `C(x,y) ≤ e^{2βΔ_{xy}}−1`, so the second
  inequality is written in the wrong direction. The *needed* statement `b_x ≤ C(x,y_j)` is
  nevertheless **true**, and in fact holds with equality: `μ^{σ^{(j-1)}}` and `μ^{σ^{(j)}}` are the
  conditionals of the same full-lattice `μ` for two boundary configurations differing only at
  `y_j`, so `b_x = sup_η ‖γ_x(·|η,σ)−γ_x(·|η,τ)‖_TV` is literally an instance of the sup defining
  `C_Λ(x,y_j)`. I verified this numerically: `ref_lemma2.py`, worst `b_x / C_Λ(x,y_j) = 1.000`
  over 30 random systems, i.e. `≤` always, with equality attained. So this is a **cosmetic typo,
  not a gap** — the correct chain is `b_x ≤ C(x,y_j) ≤ e^{2βΔ_{x y_j}}−1`.
  The rest of Step 3 (`Cov_μ(f,g)=Cov_μ(F,g)`, `|Cov| ≤ ‖g‖_∞ osc(F)`, the `|Y|`-fold interpolation,
  `δ_x(f)=0` off `X`, `δ_x(f) ≤ 2`) is correct, and the restriction `D_V ≤ D_Λ|_V` used implicitly
  is valid because all matrices are entrywise non-negative.
* **Step 4.** `#{y : d(x,y) ≤ m} ≤ (2m+1)^ν` in ℓ¹ ✓; `((2r+1)+2j)^ν ≤ (2r+1)^ν(1+2j)^ν` ✓;
  `min(|X|,|Y|)` by symmetry ✓; the `X∩Y ≠ ∅` case handled by `Cov ≤ 2 ≤ C_DC` ✓ (and `dist=0 ⟺
  X∩Y≠∅` on a lattice with integer distances).

### 1.2 Attempts to break it numerically (my code, my parameters)

| test | setup | worst `Cov/RHS(1)` |
|---|---|---|
| random many-body, `ν=1`, `N=8`, `D=2`, `b∈{0.3,1}` | 4 seeds × 9 region pairs | `8.0e-05` |
| random many-body, `ν=2` (`3×4`), `D=2`, `C_int=2` | 4 seeds | `2.1e-05` |
| random many-body, `D=3`, `N=7` | 2 seeds | `6.4e-05` |
| random, `β` pushed to `0.1417/C_int` (`α=0.9991`) | 3 seeds | `1.6e-07` |
| **adversarial** Powell maximisation over all `≤3`-body couplings, `N=4`, `D=2,3,4`, `β/C_int ∈ {0.01,0.1,0.1417}` | 4 restarts each | **`1.44e-02`** |
| analytic extremal family (2 sites, norm-saturating Ising, `sup_β`) | exact | **`1/64 = 0.015625`** |

Crucially my covariance is the **complex** `∞→1` norm of the joint covariance matrix, i.e. the
actual `Cov_ρ(X;Y) = sup_{‖A‖=‖B‖=1}|Cov_ρ(A,B)|` (alternating phase maximisation, 20–40
restarts) — not the real `±1` sup the author's scripts use. No violation anywhere; the observed
ceiling `1/64` is exactly what the proof's slack predicts (factor 4 from complexification, factor
2 from `Δ = 2Σ‖Ψ‖`, factor 8 from `e^{2ε}−1 ≥ 2ε` and `α/(1−α) ≥ α`).

**Verdict: CONFIRMED.** Theorem 1 is true as stated, with `n=1`, `c_DC=b/2` in form (2), and
`β* = 1/(10C_int)` independent of `ν, b, D`.

**But** — and the report says so itself — this is the classical Dobrushin uniqueness argument
(Dobrushin 1968 + Föllmer/Künsch comparison) specialised to the CMTW norm. Conjecture DC is a
statement about *non-commuting* interactions; a theorem restricted to simultaneously-diagonal `Ψ(Z)`
is not progress on it. The one non-textbook ingredient is Lemma 1.2, three lines long.

---

## 2. Claim 2 [NUMERICS] — "Theorem 1 verified against exact enumeration" — **GAP**

`dobrushin_check.py` reruns bit-for-bit: `OVERALL worst ratio 3.232623556967958e-05`, `PASS`.
No violation, and my independent implementation agrees. That part is fine. Three defects:

1. **Several reported covariances are pure floating-point noise.** I recomputed the same
   instances in `float128` (`noise_check.py`). For the `|X|=|Y|=1`, `dist=6` pairs:

   | instance | `cov` (float64) | `cov` (float128) | rel. diff |
   |---|---|---|---|
   | inst0 | `3.822e-14` | `3.440e-14` | **11%** |
   | inst2 | `1.335e-14` | `1.107e-14` | **21%** |
   | inst4 | `2.007e-14` | `1.957e-14` | 2.6% |

   Those rows of the printed table carry no information: `μ` has `2^16` entries of size `~1e-5` and
   the covariance is formed as `P − p⊗q` with `O(1)` summands, so the noise floor is `~1e-16`
   absolute. Rows with `Cov ~ 1e-14/1e-15` are below or at it. (Larger-`|X|` rows are clean:
   rel. diff `≤ 1e-5`.)
2. **The tested quantity is not the quantity in the theorem.** `cov_sup` maximises over
   `f ∈ {±1}^{S^X}`, i.e. the *real* `∞→1` norm; `Cov_ρ(X;Y)` is the *complex* one, which can be
   strictly larger for a real matrix (e.g. `M=[[1,1],[1,−1]]`: real sup `2`, complex sup `2√2`).
   In fairness I measured `cov_complex/cov_real = 1.000` on every one of the 18 instances I
   re-ran, so nothing is hidden here — but the script does not establish that.
3. **The sharpness claim is wrong as written.** Claim 2 says `stress_test.py` shows
   `Cov({x};{y})` "is proportional to `e^{−b d(x,y)}` to 3 significant figures over `d = 1..6`".
   The actual output is `ratio = 3.3388e-03, 3.3515e-03, 3.3627e-03, 3.4074e-03, 3.4519e-03,
   3.4913e-03` — a monotone **4.6% drift**, i.e. agreement to 2 significant figures, not 3. The
   conclusion drawn from it ("the decay rate `b` in (1) is exact") is plausible on other grounds
   (the model's couplings are `∝ e^{-bd}` by construction, so first order in `β` gives `e^{-bd}`
   trivially) but is not what the numbers show.

Minor: the "two independent code paths agree to `<1e-12`" check runs only on `inst==0` of each
parameter setting (4 of 24 instances), and both paths are the same binning computation written
twice. `stress_test.py` scans only three `β` values with `α<1` and never samples the interesting
window `β ∈ (0.1, 0.1417)/C_int` where `α → 1`.

The test is also, as the author concedes, 4–13 orders of magnitude slack; it would have passed
identically if the constant in (1) were 10⁴ times smaller. It is a sign-error check, nothing more.

**Verdict: GAP** — the headline ("no violation") reproduces and is independently corroborated, but
the "3 significant figures / decay rate is exact" sub-claim is false as stated and part of the data
set is numerical noise.

---

## 3. Claim 3 [THEOREM] — reduction to bounded-locality interactions — **CONFIRMED (but vacuous)**

The proof is correct: put `k := |Λ|`, truncate `Ψ^{(k)}(Z) := Ψ(Z)·1[|Z| ≤ k]`; then `Ψ^{(k)}` is
`k`-local, `‖Ψ^{(k)}‖_b ≤ ‖Ψ‖_b` (dropping non-negative summands from a sup of sums), and
`H^{(k)}_Λ = H_Λ` because every `Z ⊂ Λ` has `|Z| ≤ |Λ|`. Since the assumed constants are uniform
in `k`, the conclusion is uniform in `Λ`. ✓ No error.

However the framing is unsupportable:

* The "equivalent" statement quantifies over **all** `k` with constants **independent of `k`**.
  With that uniformity built in, the equivalence is a definitional restatement, not a reduction.
  The information content is: *"every interaction on a finite volume is trivially `|Λ|`-local"*.
* That observation is **already in the source paper**, four lines after the norm is defined
  (`DC-LPPL-LI.tex` line 633): *"Note that on finite `Λ`, every interaction can be seen as a
  finite-range interaction with range `R ≤ diam Λ`. However, the range `R` will enter our bounds
  explicitly."* CMTW state the same content for `diam` that Theorem 3 states for `|Z|`. So the
  claim that this is "a much sharper formulation than the one in the source paper" is not
  defensible.
* "Why this matters" says KP *is* verifiable for `k`-local members (`β ≤ 1/(ekC_int)`). I checked
  that arithmetic and it is right (`a(Z)=S|Z|` with `S=1/k`, `W_S ≤ e^{Sk}C_int = eC_int`). But
  KP-verifiability is not a proof of decay of correlations: it would need a quantum
  cluster-expansion theorem whose hypothesis is exactly that criterion, which the report itself
  says (§7, item 4) it could not locate. So even the `k`-local case is not reduced to anything
  known.

**Verdict: CONFIRMED** as a mathematical statement; the surrounding significance claims are not.

---

## 4. Claim 4 [THEOREM + COUNTEREXAMPLE] — the ν-dichotomy — **GAP**

### 4.1 Theorem 4 itself: correct

* **(1)** `ν=1`: `diam Z ≥ |Z|−1` for a finite `Z ⊂ Z`, so for `a ≤ b`,
  `e^{a|Z|} ≤ e^a e^{b·diam Z}` and `W_a(Ψ) ≤ e^aC_int`. ✓
* **(3)** `k`-local: `W_a ≤ e^{ak}C_int`. ✓
* **(2)** the `ν=2` witness. I re-derived and re-verified it with exact integer/rational
  arithmetic and 60-digit mpmath (`ref_thm4.py`):
  * `m_R = 2R²+2R+1` ✓, `k_R = ⌈m_R/2⌉` strictly increasing (so the `S_R` are pairwise disjoint,
    checked to `R=200`) ✓, `N_R = C(m_R−1, k_R−1)` ✓, and `#{Z∈S_R : y∈Z} = C(m_R−2,k_R−2) ≤ N_R`
    for `y ≠ 0` ✓ (so the sup over sites is attained at the origin, as claimed).
  * `diam Z ≤ 2R` for `Z ⊆ B_R` in ℓ¹ ✓; with `t_R = ε2^{-R}/(N_R k_R e^{2bR})` the norm is
    `Σ_R N_R k_R t_R e^{2bR} = ε Σ_R 2^{-R} = ε` exactly ✓.
  * `W_a ≥ Σ_R ε 2^{-R} e^{-2bR} e^{a k_R}/k_R` with `k_R ≥ R²` ⇒ divergence for every `a>0`.
    Verified at high precision past the analytic crossover `R ≈ (log 2 + 2b)/a`: e.g. `a=0.01,
    b=0.5` the term is `2.1e-34` at `R=100`, `8.3e+22` at `R=200`, `1.9e+397` at `R=400`;
    `a=0.001, b=0.5` still negative-exponent at `R=800` (`1.7e-316`) and `6.2e+260` at `R=2000`. ✓
  * The `Ψ(Z)` are tensor products of a fixed diagonal `σ^z`, hence classical ✓, hence covered by
    Theorem 1 ✓.

So **Theorem 4(1)(2)(3) are CONFIRMED**, and Observation 6's `[THEOREM part]`
(`a(Z)=S|Z|`, `S ≥ W_S(w)` ⇒ KP) is a correct one-line sufficiency argument.

### 4.2 The conclusion drawn from it is false

The report states, flatly and without hedging, in §2:

> "Since every Kotecký–Preiss-type criterion forces a polymer weight `a(Z) ≥ S|Z|` (Lemma 6), **no**
> KP/cluster-expansion criterion of the standard form is verifiable on this class at **any** `β>0`
> when `ν ≥ 2`."

and again in `kp_obstruction.py`'s docstring ("NO such criterion can be verified on K(b,Cint) for
nu>=2, at ANY beta>0") and in §5 ("Theorem 4(2) makes this a theorem about the class").

**This is false, and it is falsified by the report's own witness.** In the witness *every* polymer
contains the origin, so every pair of polymers is incompatible and, for any weight,

```
   Σ_{Z' : Z'∩Z ≠ ∅} w(Z')e^{a(Z')}  =  Σ_{all Z'} w(Z')e^{a(Z')}   —  the same constant for every Z.
```

Take the **constant** weight `a(Z) ≡ 1`. The KP criterion then reads
`e·β·Σ_{Z}‖Ψ(Z)‖ ≤ 1`, and `Σ_Z ‖Ψ(Z)‖ = Σ_R N_R t_R = ε Σ_R 2^{-R}e^{-2bR}/k_R`, which is tiny.
Computed exactly (`ref_thm4.py`):

| `b` | `ε` | `β` | `Σ_{Z'} w(Z')e^{1}` | `≤ a(Z)=1` ? |
|---|---|---|---|---|
| 0.5 | 1 | **1.0** | 0.18128 | **yes** |
| 1.0 | 1 | 1.0 | 0.063159 | yes |
| 2.0 | 1 | 1.0 | 0.0083306 | yes |

So the Kotecký–Preiss criterion *is* satisfiable for this interaction, at `β` of order 1, with a
perfectly standard weight. What Theorem 4(2) actually proves is the much narrower statement the
author correctly writes in Observation 6's honest-scope sentence: *the criterion with the specific
weight `a(Z)=S|Z|` is unverifiable*. §2, §5 and the script docstring assert the general statement
as established, citing a "Lemma 6" that (a) is called Observation 6, and (b) explicitly says the
necessity direction is **not** proved.

Worse, the *heuristic* offered for necessity is exactly wrong for this witness. Observation 6 says
"for interactions such as the witness …, the inequality `Σ_{Z'∩Z≠∅} ≤ Σ_{x∈Z}Σ_{Z'∋x}` is tight up
to a constant". For the witness the left side is `Σ_{all Z'}w(Z')` while the right side is
`|Z|·Σ_{Z'∋0}w(Z') = k_R·Σ_{all Z'}w(Z')` — the two differ by a factor `k_R → ∞`. The witness is
maximally *un*tight for that inequality, because it is a single-site pathology (a "hot spot" at the
origin), not the many-body-entropy pathology described in §5.

A witness that would actually support the §5 narrative would have to be translation-invariant (or
at least have polymers spread over the lattice) so that the union bound over `x∈Z` is genuinely
tight. The report does not construct one.

**Verdict: GAP.** Theorem 4(1)(2)(3) and Observation 6's sufficiency half are correct and
independently verified; the criterion-level conclusion that the numbered claim is *named after*
("the ν-dichotomy **for the cluster-expansion criterion**") is unjustified, and its supporting
heuristic is refuted by an explicit computation on the report's own object.

---

## 5. Claim 5 [NUMERICS] — the witness verified — **CONFIRMED**

`kp_obstruction.py` reruns bit-for-bit. The norm partial sums equal `ε` to 6 digits; `W_a` partial
sums overflow at `R=40` for `a=1` (all `b`) and for `a=0.1` at `b ≤ 1`, exactly as the analytic
crossover `R ≈ (log2+2b)/a` predicts. My independent exact-arithmetic / 60-digit reimplementation
reproduces every number and pushes the small-`a` cases past their (much larger) crossover radii,
confirming the divergence is analytic rather than an artefact. The report's own caveat on this
point ("the divergence for small `a` is analytic, not numerical") is accurate and honest.

Two cosmetic issues: `nu1_contrast()` "verifies" `|Z|−1 ≤ diam Z` by drawing distinct integers and
checking `n−1 ≤ max−min`, which is a tautology (it also ignores its own `b, a, Cint` arguments —
dead parameters); and one `RuntimeWarning: overflow` is emitted rather than handled. Neither
affects the claim.

---

## 6. Claim 6 [CONJECTURE] — Conjecture A (quantum Dobrushin) — **UNVERIFIABLE**

Nothing is proved, and the report says so. What I *can* check is the fidelity of the citations it
rests on, and those are mostly accurate:

* BLMT's quantum Dobrushin condition (`2510.08542`, `rapid.tex` `def:quantum-dobrushin`) is
  `‖D^{(Φ)}‖_{1→1} = max_{‖x‖_1=1}‖D^{(Φ)}x‖_1 ≤ 1 − γ/n`, i.e. a **column-sum** condition. The
  report's `Σ_x D^{(Φ)}(x,y) ≤ 1 − δ/|Λ|` is the same thing. ✓
* The jump operators `A^P = σ^{1/4}Pσ^{-1/4}` for 1-local Paulis `P` ✓ (`intro.tex`).
* The evidence item (i) — `Σ_y Σ_{Z∋x,y}‖Ψ(Z)‖ = Σ_{Z∋x}(|Z|−1)‖Ψ(Z)‖ ≤ C_int` — is correct
  (it is Lemma 1.2 at `θ=0`).
* Evidence item (iii) is empty: "the energy-vs-entropy heuristic gives `β_c ≳ log D / C_int`,
  matching the form of `β*`" — but the report's own `β* = 1/(10C_int)` contains no `log D`, so
  there is no form being matched.
* "Conjecture A + the path-coupling/disagreement-percolation machinery of arXiv:2510.08542" —
  BLMT use path coupling in **quantum Wasserstein-1**, not disagreement percolation; the latter
  appears nowhere in that paper. Terminological, but the report elsewhere makes precise citation a
  selling point.

**Verdict: UNVERIFIABLE** (an explicitly unproved conjecture; nothing to check beyond citation
fidelity, which is adequate).

---

## 7. §0 openness re-check — **CONFIRMED**

My `WebSearch` budget was also exhausted (same environmental limit the author reports — that
excuse is genuine, not a dodge). I re-pulled the Semantic Scholar citation graph of
arXiv:2310.09182 independently: 20 citing works, titles include "Uniform-in-temperature locality
estimates…" (2508.15907), "Strong Decay of Correlations for Gibbs States in Any Dimension"
(2401.10147), "Clustering Theorem in 1D Long-Range Interacting Systems at Arbitrary Temperatures",
"Conditional Independence of 1D Gibbs States…". None announces Conjecture DC.

I fetched the abstract of 2401.10147 and it confirms the report's characterisation verbatim: the
hypothesis is *"each of its marginals admits a local effective Hamiltonian with short-range
interactions"*, and the proof uses "Araki's expansionals, quantum belief propagation and cluster
expansions" — a different statement, as the report says.

I also verified the BLMT claims in §0 against `2510.08542/intro.tex`:
`thm:cmi-main` is `I_σ(A:C|B) = O(p^p|A||C|)·exp(−dist(A,C)/ζ)` with
`β_c = 1/(C e^{16p} 𝔤 k²(𝔡+1))` ✓, `def:ham-params` defines locality/degree/growth exactly as
described ✓, and the retraction remark for Kuwahara–Kato–Brandão is present verbatim ✓.

One inaccuracy: "a polynomial (bilinear) prefactor, which **by Pinsker-type arguments would give
Conjecture DC's conclusion**". `thm:cmi-main` bounds the *conditional* mutual information of a
tripartition `A|B|C` of the **whole** system; that does not imply a bound on `I(A:C)` or on
`Cov(A;C)` by Pinsker. The disjointness conclusion the report draws (BLMT's hypothesis class has
`k=𝔡=∞` on this class, so `β_c=0`) is nevertheless correct and is what matters.

**Verdict: OPEN is CONFIRMED** to the extent checkable offline.

---

## 8. §2 "kill-test conclusion" — **FALSE**

> "Kill-test conclusion: the problem survives, but **every route in the dossier's attack sketch is
> eliminated** except a genuinely new one (a quantum Dobrushin comparison theorem)."

The dossier (`problem_shortlist.md` §8) lists five steps, and `open_problems_verified.json` lists
five `attack_ideas`. The audition addresses:

| dossier route | addressed? |
|---|---|
| 1. KP cluster expansion with tuned weight | discussed — but **not** eliminated (see §4.2 above) |
| 2. entropy counting / Penrose-tree bounds | folded into the same (non-)elimination |
| 3. coarse-graining at scale `L ~ b^{-1}log(...)` | argued dead (§4.1); the argument is a sketch, but plausible |
| 4. **Lee–Yang / Barvinok–Patel–Regts zero-free strip** | **never mentioned** — `grep -i "lee.yang\|barvinok\|zero-free\|interpolat"` over `audition.md` returns only the word "Interpolate" inside the proof of Theorem 1 |
| 5. cash out the LPPL / local-indistinguishability corollaries | not applicable |

and `attack_ideas[1]` of the verified JSON — **quantum belief propagation** (Hastings/Kim/Kuwahara),
which is the *main tool of the source paper itself* — is likewise never discussed.

So the "kill-test conclusion" overstates on two counts: the route it claims to have killed
(KP) it has not killed, and two routes it does not mention are declared eliminated.

---

## 9. Does this constitute progress on the headline?

No, and the report's §6 says so. For the record:

* The headline is *quantum*, `ν ≥ 2`, polynomial prefactor. Nothing in the document touches the
  non-commuting case beyond a first-order-in-`β` shape check (§4.4, which itself carries a stray
  factor 2: `Σ_{Z∋x,y}‖Ψ(Z)‖ ≤ C_int e^{-bd(x,y)}` from Lemma 1.2, not `(C_int/2)e^{-bd}`).
* What is established is: the classical case (Dobrushin, folklore, with one three-line new
  observation), a tautological reformulation, and a genuine but narrower-than-advertised
  combinatorial fact about the class.
* The report's own recommendation ("do not promote this item as a starter unless someone already
  has quantum Dobrushin technology in hand") is, in my judgement as referee, correct — and after
  §4.2 the case is slightly *worse* than the report thinks, because the claimed method-level
  obstruction to cluster expansion is not established.

---

## 10. Summary of verdicts

| # | Claim | Verdict |
|---|---|---|
| §1 | Re-derived problem statement faithful to source tex | **CONFIRMED** |
| §0 | Openness (OPEN) | **CONFIRMED** (offline-checkable extent) |
| 1 | THEOREM — Conjecture DC for classical interactions, `n=1`, `β*=1/(10C_int)` | **CONFIRMED** (one transposed inequality in Step 3; the needed direction is true with equality) |
| 2 | NUMERICS — Theorem 1 vs exact enumeration | **GAP** (reproduces; "3 significant figures / decay rate exact" is false; some data at the float64 noise floor; tests the real not the complex sup) |
| 3 | THEOREM — equivalence with bounded-locality version | **CONFIRMED** (correct but tautological; the same observation is already in `DC-LPPL-LI.tex` line 633) |
| 4 | THEOREM + COUNTEREXAMPLE — ν-dichotomy for the cluster-expansion criterion | **GAP** (Thm 4(1)(2)(3) confirmed; the criterion-level conclusion is unjustified and its necessity heuristic is refuted — KP holds for the witness with constant weight `a≡1` at `β=1`) |
| 5 | NUMERICS — the witness | **CONFIRMED** |
| 6 | CONJECTURE — quantum Dobrushin (Conjecture A) | **UNVERIFIABLE** |
| §2 | "every route in the dossier's attack sketch is eliminated" | **FALSE** (Lee–Yang/Barvinok and quantum belief propagation never addressed; KP not eliminated) |
