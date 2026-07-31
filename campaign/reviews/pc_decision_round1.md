# QIP 2027 — Area Chair / Meta-Review, Round 1

**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum
Glauber dynamics* (`campaign/paper/main.tex`)
**Reviews consolidated:** `pc_round1_{it-chair,alg-chair,math-phys,ham-complexity,veteran}.md`

| Reviewer | Seat | Score | Confidence |
|---|---|---|---|
| it-chair | quantum information theory | 0 (borderline) | 4 |
| alg-chair | quantum algorithms | +1 (weak accept) | 4 |
| math-phys | open systems / operator theory | +1 (accept-leaning) | **5** |
| ham-complexity | Hamiltonian complexity | 0 (borderline) | 4 |
| veteran | generalist | 0 (borderline) | 4 |

**Mean +0.4, no negative score, no dissent on correctness.**

## DECISION: **MINOR REVISION**

---

## 1. Why MINOR and not ACCEPT

Five reviewers independently downloaded the GCDK source, re-derived the mathematics by hand, and
re-ran the numerics — two of them symbolically, three in exact rational/surd arithmetic. **None
found a mathematical error in any theorem.** Every attribution to arXiv:2405.20322v2 that any
reviewer checked was accurate; every printed digit of Table 1, all five `C_pub` readings, the exact
surd `49/128 + 3√1649/640`, and the `β = 0` lattice discriminant reproduced. That is an unusually
strong correctness signal and I record it as the primary finding of round 1.

The paper is nevertheless not submission-ready, for reasons none of which touch Theorems
`thm:main`, `thm:sharp`, `thm:rect`, `thm:disc`, `thm:metropick`, `thm:metrowitness`:

- **Three claims are false, unproved, or unsupported by their citations.** Open Problem 1 asserts
  that `c < ∞` is open when it is demonstrably infinite (it-chair, with 300-digit evidence);
  `thm:beta0` asserts an `n`-independent β-threshold that does not follow from the continuity
  argument given (ham-complexity); and `thm:cost`(3) misquotes Lin–Tong by dropping `η` from inside
  the logarithm (alg-chair) — in a paper that boasts two lines earlier that `η^{-1}` "is never
  dropped".
- **The headline band is internally inconsistent, and all five reviewers led with it.** Unanimity
  at this level is decisive.
- **Three reviewers independently require the same novelty recalibration** (the Pick inequality is
  the classical Schur-class/Szegő-kernel fact). Convergence from the algorithms, operator-theory
  and Hamiltonian-complexity seats is not a matter of taste.

## 2. Why MINOR and not MAJOR

Every required change has a bounded, explicitly stated fix path, and each reviewer who raised an
item said so in terms ("all actionable without new mathematics" — math-phys; "No new mathematics is
needed either way" — alg-chair R4; "does not need new mathematics — the estimate is already in
GCDK" — ham-complexity 2). The three theorem-level items each admit a *proof-or-retreat* resolution
that is a single pass either way:

- `thm:beta0`: supply ham-complexity's half-line from GCDK's per-site perturbation estimate, **or**
  restrict the theorem to `β = 0` and report the β > 0 behaviour as observed on the 112 instances.
- `prop:L`: define the circuit class precisely, **or** demote to a Remark and soften "cannot".
- Open Problem 1: prove `c = ∞`, **or** simply delete the openness claim and the "clean
  finite-dimensional extremal problem" advertisement.

No reviewer asks for new theorems as a condition of acceptance. The volume of items is large (21
consolidated) but the depth is uniformly shallow. One revision pass suffices.

---

## 3. Adjudication of conflicts and overrules

### 3.1 OVERRULED: alg-chair R1, final bullet — the figure data is correct

alg-chair requires: *"`figures/data/fig3_readings.csv` gives `coeff_of_n = 3888.13` for R0 while
`6 × 647.897 = 3887.38` (0.02% mismatch, likely a different truncation of the ℓ-sum). Make the
figure data and eq. (19) agree."*

**This is a miscomputation by the reviewer and must not be actioned.** The ladder coefficient is
`α = ¼‖𝕋‖ + 2C_pub‖𝒯†[I]‖ = (0.75 + 6C_pub)n` on the lattice model, not `6C_pub n`. I computed
`3888.13 − 6 × 647.897 = 0.748` — exactly the `¼‖𝕋‖ = 0.75n` term the reviewer omitted. The CSV is
right, eq. (19) is right, and math-phys independently reproduces `3888.13n` for R0 using the correct
formula. **Editing the figure data to "agree" would inject an error into a currently correct file.**
No change. Authors: ignore this bullet; the other three bullets of alg-chair R1 stand (item 1 below).

### 3.2 PARTIALLY OVERRULED: it-chair 4 — do not adopt `C_pub ≈ 364–492` as the reported bracket

it-chair requires two tightenings inside GCDK's own proof and demands the reconstruction be
re-reported as `364–492`, spread 1.35.

Tightening (ii) — replacing GCDK's rounded shorthand `5.81` by their own exact geometric sum
`(1+e^{1/4})/(2(1−e^{−1/4})) = 5.163`, giving `INNER = 37.98` — is a pure **fidelity** correction to
a transcription the paper claims is faithful. **Adopt it.**

Tightening (i) — taking `min(½, e^{−|ℓ|/4}e^{1/4}B(|ℓ|))` term by term — is **overruled as a
required change**. It is not a *reading* of GCDK's argument; it is a different and better argument
that the authors would be constructing on GCDK's behalf. Requiring it would (a) reopen the very
"which reconstruction?" regress the paper spends a page trying to close, (b) enlarge the section
that four of five reviewers say is the weakest and most error-prone part of the paper
(veteran O2: "not a contribution, it is bibliographic forensics"; ham-complexity O7; math-phys O3;
alg-chair R8), and (c) sharpen the adversarial tone toward GCDK that veteran explicitly warns
against. Adopting it would make the paper worse.

The legitimate core of it-chair's complaint — that the reconstruction is presented as tighter than
it is, and that the inflated bracket props up the abstract's "order 10³" — is fully addressed by the
consolidated item 11: report the tightening as a labelled remark, add math-phys's robustness
computation, and demote the `10³` out of the abstract. I verified that this closes the issue: even
granting GCDK a perfectly tight inner estimate (`INNER = 1`, `C_pub ≈ 14`) the crossover still sits
at `ln(1+β‖H‖) ≈ 82`, i.e. `β‖H‖ ≈ e^{82}`; at it-chair's own `C_pub = 364` it is `e^{2282}`. **The
headline conclusion is reading-independent, and once that is stated the bracket stops being
load-bearing.** That is the correct resolution, and it is better than either reviewer's proposal.

### 3.3 SCOPED: it-chair 7 / math-phys O1 / ham-complexity 5 — Open Problem 2 is *not* closed

it-chair requires the authors to state the `H^∞`-ball criterion "or explain why the `H^∞` route does
not settle it", and characterises OP2 as "very likely already answered". math-phys calls the same
observation "a clean and essentially complete answer to your own open problem".

The characterisation is correct and must go in (item 10). But I overrule the framing that it *closes*
OP2, and the authors must not be pushed into claiming that it does. The paper's OP2 as written
concerns when **the argument of §3** yields ½ — and that is exactly the condition the Schur-class
statement characterises. It does **not** characterise which weights have **sharp constant** ½: a
weight could fail the Pick condition and still have extremal ratio ½, since failure of the
positivity criterion only breaks *this proof route*. Metropolis happens to fail both (the criterion
by `thm:metropick`, the constant by `thm:metrowitness`), but that is a theorem about Metropolis, not
a general implication.

**Required form:** state and prove the Schur-class characterisation of the *Pick condition* as a
proposition (Pick's theorem for the Szegő kernel of the right half-plane, plus the normal-families
passage from all finite node sets to `(0,∞)`), drop "apparently untouched", and reformulate OP2
around what genuinely remains open: the sharp constant for weights outside the class, and
quantitative control. Claim exactly what is proved — the standard this paper sets for itself
everywhere else.

### 3.4 PARTIALLY OVERRULED: veteran 5(a) — do not delete the "first … quantitatively useful" claim

veteran requires deleting or qualifying *"the first bound on ‖𝔇‖ at once β‖H‖-independent and
quantitatively useful"* on the grounds that "quantitatively useful" is author-defined and "first" is
unverifiable.

I overrule the deletion. math-phys (2.3(iii)) judges this observation "a service to the field" and,
having checked it, "robust" — and it is the paper's genuine second contribution. Deleting it would
remove the only framing under which the work reads as more than a constant. **Required instead:**
make the property precise where it is first used, support it with the reading-independent robustness
computation (item 11), and drop the unverifiable priority word "first" in favour of the substantive
statement. veteran's 5(b) and 5(c) stand unchanged.

### 3.5 SOFTENED: veteran 7 — format, not de-anonymisation

veteran asserts "QIP review is not double-blind. Supply author names and affiliations." I will not
require de-anonymisation on an unverified premise about the 2027 CFP. **Required:** conform to
whatever the CFP specifies for anonymity and for the extended-abstract/full-version split, and —
unconditionally — strip the internal working paths and notes-numbering comments from the `.tex`
header (alg-chair O7 concurs; this is a de-anonymisation risk regardless of policy).

### 3.6 Conflicts resolved in favour of the more specific reviewer

- **Kwapień sweep ranges** (four reviewers). ham-complexity is the only one who located the missing
  row (`2.1325 / 0.0876` at energy scale 16). Adopt their resolution: add the row or state the wider
  sweep. Folded into item 17.
- **`L` for the baseline** (it-chair 5, math-phys R4). Both derive the identical chain
  (`3.074 → 2.713`, `19.19n → 17.03n`, `5.12× → 4.54×`); I reproduced all three. Required as item 8.
- **`prop:Nprime` arithmetic** (math-phys R3 alone; four reviewers reproduced `28.95n` without
  noticing it contradicts the proposition's own `ε′`). I confirmed math-phys: with the stated
  `ε′ = ε/(8(1+L_ε)) = 1.30·10^{-8}` one gets `L_{ε′} = 10.035` and `α_N = 33.11n`, so `7.7× → 8.8×`.
  math-phys is right and is the confidence-5 reviewer. Required as item 7. Note this correction runs
  **in the authors' favour**, which is worth stating: the required-change list is not one-directional.

### 3.7 Interaction the reviewers missed — flagged to the authors

Items 1, 8 and 11 are **coupled**, and fixing them independently will reintroduce inconsistency.
The crossover condition is `3/8 + L/2 > C_pub`. With the currently used loose
`L = 1 + ln(1+β‖H‖)/π` this is `ln(1+β‖H‖) > 2π(C_pub − 7/8)`; with the tighter
`L = ½ + ln(1+β‖H‖/2)/π` required by item 8 it becomes `ln(1+β‖H‖/2) > 2π(C_pub − 5/8)`, and with
the corrected `INNER` of item 11 every `C_pub` moves. **The crossovers must be recomputed once, from
the final `L` and the final `C_pub`, not merely relabelled R2 → R4.** Do items 8 and 11 first, then
item 1.

---

## 4. Consolidated REQUIRED changes

Deduplicated across all five reviews, ordered by importance. Parenthetical tags give provenance.

1. **Fix the R0/R2/R4 bracket inconsistency everywhere.** *(all five reviewers — unanimous)*
   Adopt R0–R4 throughout, which is what "≈650–1250", `2C_pub ∈ [1.30, 2.49]·10³` and Fig. 3's band
   and legend already mean. Specifically: §5 "`5.77·10³n` (R2)" → `7.46·10³n` (R4) and
   "`1/(1.15·10⁴n)`" → `1/(1.49·10⁴n)`, which then agrees with the "factor `1.04–1.99·10³`" already
   printed three lines below and with the figure; §4.2 "`>6.03·10³` (R2)" → the R4 value; abstract
   "`e^{4070}`–`e^{6032}`" → the R0–R4 pair, and fix the `e^{4070}` rounding (the value is 4065.4,
   quoted beside a four-significant-figure companion). **Recompute, do not relabel** — see §3.7.
   *(Do not touch `figures/data/fig3_readings.csv`; it is correct — see §3.1.)*

2. **Open Problem 1: the claim that `c < ∞` uniformly is open is false.** *(it-chair 6)*
   Delete the openness assertion and withdraw *"Our framework reduces the upper-bound side to a
   clean finite-dimensional extremal problem"* — as it stands the route yields no finite bound.
   Either prove `c = ∞` or report it as a clearly labelled numerical demonstration
   (`c² = 1.93, 30.7, 1.01·10⁴, 9.63·10⁶, 2.98·10¹³, 2.06·10²⁰` at `n = 4,…,32`, 300-digit, with the
   Glauber control flat at `1.000000`). The mechanism — the corner of `min(1,(1+w)/(1−w))` at
   `w = 0`, i.e. `λ = x_i` — is the same degeneracy `thm:metropick` exploits and should be named.
   Also: `n` is undefined there; the paper uses `d` for dimension.

3. **`thm:beta0`: prove or delete the `n`-independent β-threshold.** *(ham-complexity 2)*
   Continuity of the spectrum at fixed `n` does not give a threshold uniform in `n`. Either add the
   half-line from GCDK's per-site perturbation estimate (summing the `3n` terms gives
   `‖𝔇_β − 𝔇_0‖ ≤ C(β)·3n` with `C(β) → 0`, hence `‖𝔇_β‖ ≥ (1−3C(β))n` below a locality-determined
   threshold), with the citation — or restrict the theorem to `β = 0` and report the extension as
   observed on the 112 instances tested.

4. **Restore `η` inside the logarithm in `thm:cost`(3).** *(alg-chair R2)*
   Lin–Tong give `O((α/(ηΔ)) log(1/(ηε)))` queries to `U` plus `O(1/η)` queries to the
   state-preparation oracle. The paper prints `O((α/Δ)η^{-1}log(1/ε))`. Since §6 establishes
   `η = exp(−Θ(β²n))`, the dropped `η` costs `Θ(β²n)` inside the log — and the paper claims two
   lines earlier that `η^{-1}` "is never dropped". Restore both.

5. **Do not assert an uncited query *lower* bound.** *(alg-chair R3, it-chair 9)*
   §1: *"Every route to `|√ρ⟩` that consumes such a block-encoding **pays** a query cost linear in
   that subnormalisation [lin2020…, gilyen2019QSVT]"* — those are upper bounds; `thm:cost`(1) proves
   only `α ≥ ‖𝔇‖ − ε_BE`, a statement about block-encodings, not queries; and Low–Chuang's
   `Θ(α′/α)` is an upper bound with a folklore converse. Either soften ("all known routes pay linear
   in `α`, and no amplification route is known that beats `Θ(α′/α)`") or prove the `Ω(α/Δ)` statement
   via the `H → H/α` rescaling reduction. Same wording recurs in the boxed "Consequence".
   This is the paper's own certificate/circuit discipline slipping in the opposite direction.

6. **`prop:L` is not a proposition as stated.** *(alg-chair R4; math-phys O4 concurs)*
   "Any construction of the form 'block-encode `M`, then apply the time-average LCU'" is not a
   mathematically defined class, yet the surrounding prose ("provably cannot", "the natural LCU
   family cannot produce one") reads as a no-go. Either define the class precisely — circuits from
   the Appendix B Step-0 template with an arbitrary `(α_M, m, 0)`-block-encoding as inner oracle and
   any non-negative quadrature `{p_k}` with `Σp_k → ∫p` — or demote to a Remark and replace "cannot"
   by "does not" in every sentence that leans on it.

7. **`prop:Nprime` / Appendix B: two defects.** *(math-phys R3, R9)*
   (a) The proposition states `α_N = ¼α_𝕋 + (¾ + L_{ε′})α_G²` with `ε′ = ε/(8(1+L_ε))`, but the
   quoted row uses `L_ε = 8.651`, not `L_{ε′}`. I confirmed: `ε′ = 1.30·10^{-8}`, `L_{ε′} = 10.035`,
   `α_N = 33.11n` — not `28.96n` — and the "7.7×" in §5 becomes **8.8×**. Use `L_{ε′}` consistently
   or state explicitly why `L_ε` is the right number. (Also `28.954` rounds to `28.95`.)
   (b) Step 0's justifying clause is false: `SEL† = Σ_k|k⟩⟨k| ⊗ e^{−iĤt_k}` acts on the time
   register **and the system**. What the argument needs — and what is true — is that it acts
   trivially on the `m_M` flag register. The construction is correct; fix the clause.

8. **Use GCDK's tighter `‖𝒮‖_{∞→∞}` bound for the baseline too, or justify the asymmetry.**
   *(it-chair 5, math-phys R4)*
   The paper uses GCDK's `prop:TruncatedIntegral` for reading R0 (which makes their constant look
   smallest) but the looser `cor:concreteBounds` for route (N) (which makes the baseline the paper
   beats look largest). With `‖𝒮‖_{∞→∞} ≤ ½ + π^{-1}ln(1+‖H‖/2)`: `3/8 + L/2 = 2.713` not `3.074`
   at `β‖H‖ = 10⁶`, the lattice row is `17.03n` not `19.19n`, and `5.12×` becomes `4.54×` (all three
   independently confirmed). In a paper whose rhetorical stance is even-handedness this asymmetry is
   the first thing a hostile reader will find. Also state where `L` comes from — it is currently
   introduced as "the information-theoretic `L`" with no citation.

9. **Calibrate the technique claim; the Pick inequality is classical.**
   *(alg-chair R6, math-phys R7, ham-complexity 5 — three reviewers, three seats)*
   Add, in §1 (Technique) and beside `lem:pick`: `C_ij = 1/(x_i+x_j)` is the Szegő kernel of the
   right half-plane, `φ_λ(z) = z/(z+λ)` is a Schur-class self-map there (since
   `|z+λ|² − |z|² = 2λ Re z + λ² > 0`), and `lem:pick` is therefore the classical Pick positivity
   criterion instantiated at a Möbius map — of which the `Δ(J+λC)Δ` factorisation and the
   `L²(0,∞)` resolvent are two elementary routes. State plainly that the *contribution* is the
   identification of GCDK's composite map with that object, plus the Schur step that converts the
   unit diagonal into ½ and nothing better. This costs nothing — the sharpness, the rectangular form
   and the Metropolis dichotomy are the new mathematics — and it pre-empts an objection that will
   otherwise be raised from the floor. While there, add the one-sentence conceptual explanation of
   `thm:metropick`: `min(1, x/λ)` is not the boundary value of any analytic function on the
   half-plane, so there is no Schur-class multiplier to appeal to; the failure is structural.

10. **Open Problem 2: replace "apparently untouched" with the characterisation — and scope it
    honestly.** *(it-chair 7, math-phys O1, ham-complexity 5, veteran 2.2)*
    In the cogenerator coordinate the stated condition is exactly the Pick condition for the Szegő
    kernel, so it holds **iff** `φ_λ` is the restriction to `(0,∞)` of an analytic map of the right
    half-plane into the closed unit disc, for every `λ > 0` (equivalently: `ψ(w) := f̃((1−w)/(1+w))`
    lies in the closed unit ball of `H^∞(D)`). Note the discriminating test that shows it is an
    `H^∞`-ball criterion and not a real-interval sup criterion: `ψ(w) = 1 − w²` has `|ψ| ≤ 1` on
    `(−1,1)` but `‖ψ‖_{H^∞} = 2` and fails, while `(1−w²)/2` passes. **State this as a proposition
    with proof** (Pick + normal families), using the Agler–McCarthy reference already carried.
    **Then reformulate OP2 around what remains genuinely open** — see §3.3: this characterises when
    *the §3 argument* yields ½, not which weights have sharp constant ½. Do not claim more.

11. **Reconstruction of `C_pub`: fix fidelity, add robustness, demote.**
    *(it-chair 4 partially overruled — see §3.2; math-phys R4/O2; alg-chair R8; veteran O2 and 5(b))*
    (a) Use GCDK's exact geometric sum `(1+e^{1/4})/(2(1−e^{−1/4})) = 5.163` rather than their
    rounded `5.81`, giving `INNER = 37.98` not `46.31`; propagate.
    (b) Add one labelled sentence that a tighter transcription of the same proof — replacing
    `e^{−|ℓ|/4}e^{1/4}B(|ℓ|)` by its minimum with the unconditional `‖𝒮_c‖_{∞→∞} ≤ ½` that GCDK
    themselves invoke — brings the bracket to `≈364–492`, so the reader knows the reconstruction is
    an upper bound on GCDK's argument and not a lower one.
    (c) **Add the robustness computation** and make it the headline of §4.2: even granting GCDK a
    perfectly tight inner estimate (`INNER = 1`, `C_pub ≈ 14`) the crossover still sits at
    `β‖H‖ ≈ e^{82}`. I verified this. It makes the "never quantitatively better in any physical
    regime" conclusion independent of every reading, and retires a page of apology.
    (d) Move the five readings to an appendix and remove `C_pub` and the "factor of order 10³" from
    the abstract; lead instead with `Θ(n log n) → Θ(n)` and the honest `4.54×`/`8.8×` against route
    (N). Wherever the `10³` survives, name its comparator: *improves over that reconstruction*.

12. **Quantify the Leng–Jiang–Lin comparison instead of only disclaiming it.**
    *(alg-chair R5; ham-complexity O3, it-chair opt-3 concur)*
    §4.4 currently says "our results say nothing about" it and stops; for this committee that is the
    decisive scoping question. Give the head-to-head on the paper's own lattice model: with `J = 3n`
    and `Δ ≥ ½` their route is `O(√n)` against `α/Δ = Θ(n)` here, i.e. quadratically ahead in `n`
    *after* this paper's improvement — and say what the `Ω(log d)` subnormalisation of
    `B^♯ = 𝒮⁻[A]` (which the paper correctly identifies) does to that `√n`. Quote their overlap
    hypothesis `|⟨φ|σ^{1/2}⟩|² = Ω(1)` alongside their cost, by the paper's own standard on `η^{-1}`.
    Also define `J`, which is never introduced. Per it-chair, this **strengthens** the paper: the
    constant is optimal for the object bounded, and the object itself is avoidable.

13. **Rewrite the abstract.** *(it-chair 1 and 10, ham-complexity 4, veteran 5, alg-chair R8)*
    (a) *"the published constant, our reconstruction of an `O(·)` they never claimed, is ≈650–1250"*
    is self-contradictory and is the single most quotable line in the paper; a hurried reader
    extracts "GCDK's constant is 650–1250", which is exactly what the body works to prevent. Rewrite
    so it cannot be misread — and per item 11(d), preferably remove it from the abstract altogether.
    (b) *"the Pick criterion fails **exactly** at `d = 2`"* reads as "and only at"; `thm:metropick`
    says **already** at `d = 2`.
    (c) Repair the non-sentence *"for all `H=H†`, `A`, strictly for `A≠0`"*.
    (d) Drop the unverifiable "first"; keep the substance, now supported by item 11(c) — see §3.4.
    (e) *"the parent Hamiltonian of `|√ρ⟩`"* drops the "up to sign" the introduction correctly
    carries; `𝔇 ⪯ 0`, so the parent Hamiltonian is `−𝔇`.

14. **Cite GCDK by numbered statement, not by LaTeX source line.** *(veteran 2, it-chair 8)*
    Roughly twenty citations are by source line and are unverifiable from the published PDF; they
    will also rot on GCDK v3. veteran has done the mapping: the conjecture is the sentence following
    their **Lemma 6**; the discriminant corollary is **Corollary 4**; the `Ω(log d)` witness is
    **Proposition 4**; the `‖𝒮^±‖_{∞→∞}` bound is **Proposition 5**; the implementable-`𝒮` theorem
    is **Theorem 5**; the concrete `∞→∞` bounds are **Corollary 3**. Drop GCDK's private labels
    (`eq:ScD`, `cor:concreteBounds`, `thm:SImp`, `sec:coherentDynDisc`) from the visible text.
    Where an attribution genuinely points at an unnumbered step inside a proof, cite as "in the proof
    of Corollary 4" and keep the line number in a footnote. The attribution claims are central to
    this paper; they must be checkable without downloading a tarball.

15. **Attribute the `β = 0` discriminant.** *(ham-complexity 3)*
    GCDK already identify `𝒟₀[X] = Σ_a(½tr_a[X] − X)` as the generator of local depolarizing with
    gap 1, whose spectrum is `{−|supp P|}`, so `‖𝔇‖ = n` at `β = 0` follows from their line. By the
    paper's own standard ("**Attribution, said out loud.** *Only the ½ is new.*"), `thm:beta0` must
    carry the same pointer, with the paper contributing the exact `¼𝕋 − (3n/4)I` form and the
    comparison to `3.75n`.

16. **Fix the Kwapień attribution.** *(veteran 8)*
    `kwapien1970MainTriangleProjection` is Kwapień **and Pełczyński** — credit both. GCDK's
    Proposition 4 uses the *antisymmetric* `A = Σ_{i<j}(|i⟩⟨j| − |j⟩⟨i|)/(i−j)` with `‖A‖ ≤ π`; state
    which matrix was actually evaluated, and say explicitly that the "scale" column rescales GCDK's
    integer energies (their statement is at unit scale).

17. **Reconcile the three reports of the Kwapień sweep.**
    *(alg-chair R7, math-phys R6, veteran 4, ham-complexity 6)*
    §4.3 says the controlled quantity "stays flat at `0.13–0.24`"; App. C says `0.09–0.24` and that
    `‖𝒮⁻[A]‖/‖A‖` "climbs to `2.13`"; Table 1 prints `0.132–0.240` with maximum `2.052`. Adopt
    ham-complexity's resolution: add the scale-16 row (`2.1325 / 0.0876`) that produces the extremes,
    or state in both places that the quoted extremes come from a wider scale sweep than the table
    shows.

18. **Reconcile the two Metropolis Pick-failure counts.** *(math-phys R5, veteran 3, it-chair opt-2)*
    §6 says `1207 of 2000`; the Fig. 1 caption says `1151` of `2000` three-node sets. Either state
    the two sampling laws explicitly in six words, or make it one number.

19. **`thm:sharp`: scope the non-attainment clause.** *(math-phys R8)*
    "κ(d) = ½ for every `d ≥ 2` and the supremum is not attained. Moreover κ(1) = 1/8" reads as
    covering `d = 1`, where `1/8` **is** attained by every `A ≠ 0`. Add "(for `d ≥ 2`)".

20. **Presentation.** *(veteran 6, math-phys 2.4 and O3, alg-chair O2/2.4, ham-complexity 2.5)*
    (a) Make the first page readable by a non-specialist: `𝔇`, `𝒮_c`, `𝒮⁻`, "subnormalisation of a
    block-encoding" and the Bohr decomposition are all used before definition, and the "Results"
    paragraph is largely disclaimers. Two sentences of plain English on what a discriminant matrix is
    and why its norm costs queries.
    (b) Halve the hedging. The certificate/circuit disclaimer appears in the abstract, §1, §4.2,
    §4.3 (boxed), §4.4 (boxed again), §5 and §7. Keep the §4.3 box and one abstract sentence; delete
    the repetitions. Past a point, uniform qualification stops signalling care and starts preventing
    the reader from telling which qualifications are load-bearing.
    (c) Add the one-line trivial comparison `‖𝒮_c[D]‖ ≤ ½‖D‖` before `thm:main`, and note
    `‖D‖ = Ω(log²d)‖𝒯†[I]‖` on GCDK's own witness — this makes visible at a glance that the content
    is that `𝒮_c` **cancels** rather than merely damps the blow-up.
    (d) Replace the (N)/(G)/(T) prose ladder with a table (coefficient; `β‖H‖`-dependence;
    constructive Y/N; value on the lattice model).

21. **Submission hygiene and format.** *(veteran 7, alg-chair format note and O7, ham-complexity
    format note)*
    Unconditionally: strip the internal working paths and the notes-numbering comments from the
    `main.tex` header (`campaign/attempts/gibbs-mixing-3/final_v2.md`, "so that the numbering of this
    paper agrees with the source notes") — a de-anonymisation risk and, per veteran, a signal that
    the manual `N`/`N′`/`L`/`1′` tags exist for the authors rather than for readers; renumber for
    readers. Conditionally on the CFP: conform on anonymity, and split into extended abstract plus
    full version if that structure is retained. **I do not require de-anonymisation** — see §3.5.

---

## 5. Guidance to the authors beyond the required list

Four of five reviewers, from four different seats, independently say the same thing about where the
value of this work lies, and I endorse it as the committee's collective advice for round 2:

> The memorable content is not the constant. It is that whether a detailed-balance acceptance rule
> carries a constant-factor-optimal discriminant bound is a Nevanlinna–Pick positivity condition on
> its weight — Glauber passes, Metropolis fails, and the failure is a corner, not an accident.

it-chair states that turning the `H^∞` criterion into a theorem "would change my assessment of
significance materially" and move them to clear accept; math-phys names it as one of two things that
would move them to +2; ham-complexity calls it "the most exciting thing in the submission" and says
answering it "would be a clear accept"; veteran says it "could produce three follow-up papers" and
would move them to +1. **Items 9 and 10 are the minimum required version of this. The optional
version — restructuring the paper around the Pick criterion, with the constant second and the
`C_pub` reconstruction in an appendix — is, on the record above, the single highest-leverage change
available and would plausibly move this submission from a mean of +0.4 to a clear accept.** It is
not required for round 2, but the authors should understand what it is worth.

Reviewers' remaining optional suggestions (Fig. 2's necessity, bibliography pruning, the closed form
`K(γ_M) = (5√5−9)/2` at `d = 2`, the `η` derivation footnote, promoting Fig. 1(b) into the body,
Table 1's scale-16 row, the title) are left to the authors' discretion.

## 6. Disposition

**MINOR REVISION.** Return to the same five reviewers for a verification pass on items 1–8 and 10–11
only; items 9 and 12–21 are editorial and need chair sign-off, not re-review. The mathematics of
`thm:main`, `thm:sharp`, `thm:rect`, `thm:disc`, `thm:metropick` and `thm:metrowitness` is settled
and is **not** reopened by this decision — five independent verifications, including symbolic and
exact-arithmetic reproduction, found no error in any of them. Every required change above is
downstream of the theorem.
