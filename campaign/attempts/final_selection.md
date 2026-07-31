# Final selection — QIP 2027 submission campaign

**Decision date:** 2026-07-31 · **Talk deadline:** 5 Oct 2026 (Singapore, 22–26 Feb 2027)
**Inputs:** three final dossiers (`gibbs-mixing-3`, `magic-3`, `qldpc-ft-2`), six fresh hostile
reviews (`campaign/reviews/<id>_final_refute_{1,2}.md`), `campaign/analysis/predictions.md`,
`campaign/attempts/audition_verdicts.md`.

---

## 0. Decision

| slot | attempt | one-line reason |
|---|---|---|
| **PRIMARY** | **`gibbs-mixing-3`** | The only candidate whose headline is a **proved, sharp, optimal constant** — resolving a conjecture stated verbatim in the latest version of a well-known paper — confirmed line-by-line by two fresh hostile referees who each tried and failed to break it with independent code. |
| **BACKUP** | **`qldpc-ft-2`** | Everything confirmed twice from scratch, in the two hottest areas on the board, with a genuinely new lower-bound theorem and near-zero scoop risk. Strictly complementary risk profile to the primary. |
| dropped | `magic-3` | The headline is **not proved**, and both referees showed the numerical evidence for the missing step is far weaker than the dossier claims (the "plateau" is a free upper bound). Plus an unretired scoop risk (arXiv:2407.20934). |

---

## 1. Why `gibbs-mixing-3` is primary

Applying the stated criteria **in order**.

### (a) Correctness confidence after all reviews — decisive

Both fresh referees rebuilt the entire setup from `2405.20322/main.tex` with no shared code and
attacked the *new* material hardest. Neither found a false theorem.

| object | referee 1 | referee 2 |
|---|---|---|
| Lemma 1 (Cauchy/Gram, `Γ ⪰ 0`, `Γ_ii = 1`) | CONFIRMED | CONFIRMED |
| Lemma 2 (Pick identity `P = Δ(J+λC)Δ`) | CONFIRMED — 3 600 exact-rational samples, 0 failures | CONFIRMED — independent charpoly-inertia test |
| **Theorem 2 (the GCDK conjecture, `≤ ½`, strict)** | **CONFIRMED** | **CONFIRMED** |
| Theorem 3 (`κ(d) = ½` optimal, not attained; `κ(1)=1/8`) | CONFIRMED | CONFIRMED |
| Theorem 4 (rectangular) | CONFIRMED | CONFIRMED |
| Theorem 5 (`‖𝗗‖ ≤ ¼‖𝗧‖+‖𝒯†[I]‖`) | CONFIRMED | CONFIRMED |
| Prop. N, Cor. 6, Thm 7(1)(2) | CONFIRMED | CONFIRMED |
| Theorems 8, 9 (Metropolis, exact) | CONFIRMED exactly | CONFIRMED exactly |
| §4.3/4.4/4.6 arithmetic | reproduced digit-for-digit | reproduced digit-for-digit |
| openness (conjecture still open) | CONFIRMED | CONFIRMED, "more strongly than either earlier referee" |

Falsification record: referee 1 ≈ 100 000 fresh instances (8 energy families × 5 matrix families,
`d ≤ 12`, degenerate/two-cluster/Cauchy spectra, 40 000 rectangular with `λ, x` over 17 decades);
referee 2 305 000 instances across four seeds plus fresh-seed L-BFGS-B to `d = 12` and a 60-digit
`mpmath` recheck; and **GCDK's own `Ω(log d)` witness** (Kwapień matrix, `d` up to 1025) — where
`‖S⁻A‖/‖A‖` climbs to 2.13 while the target ratio stays flat at ≈0.24. Every positive excess over
`½` is one ulp.

Every single defect the referees raised is in **§4.5–§4.7 framing or §0 provenance**, none in the
theorem. Referee 1: *"I would be happy to see Theorems 1–4 (+ Theorem 5) submitted."* Referee 2:
*"a clean, correct, elegant resolution of a real open problem… Fix those and I would sign it."*
That is the profile the brief asks for: a confirmed sharp theorem, with an editorial (not
mathematical) distance to submission.

Compare the other two on this criterion:

* `qldpc-ft-2` is also fully confirmed, but its headline is a **bracket, not a sharp value**:
  `4 ≤ R_3(10) ≤ 8`, `10 ≤ C_min(10) ≤ 16`, and referee 1 states that a *public* tool
  (`polytof`, arXiv:2602.15285) may beat the `8` the title is named after, and it was not run.
* `magic-3`'s headline (`χ_G(|M⟩^{⊗2}) = 4`) is **explicitly not a theorem**; and both referees
  independently showed the numerical certificate for the missing hypothesis is essentially
  vacuous — `dist²(Ω_*, W) = 4` is exactly `‖2e_A‖²`, the value Proposition Q1 hands you for
  free, so "60 restarts agree" means "60 restarts failed to beat a bound we already had".
  Referee 2 additionally found a **FALSE** structural claim (`dim stab_{𝔤𝔩(8)}(Ω_*) = 21`, not
  15) at precisely the point the whole reduction is pinned to.

### (b) Headline quality for a QIP audience

*"We prove the conjectured sharp constant ½, and it is optimal for every `d ≥ 2` and never
attained; making the published proof's constants explicit gives a coefficient of order 10³ in
its place."* Concrete, one number, provably terminal (nobody can improve `½`). It also carries a
second, exactly-computable headline: the constant is Glauber-specific, with the algebraic 2×2
Metropolis witness `49/128 + 3√1649/640 > ½`.

`qldpc-ft-2` is arguably *more* concrete operationally (70 → 8, `÷8.75` overhead, `×8.75`
threshold; `min = 34` over 6 684 672 bases), but the numbers are searches; `gibbs-mixing-3` is
the one that says "this constant is now closed forever".

### (c) Area heat / PC fit — the one place `qldpc-ft-2` wins

`predictions.md` ranks Gibbs/thermalisation/mixing **#6 (7.43)**, versus codes **#1 (8.35)** and
fault tolerance **#4 (7.80)**. This is the strongest argument for the backup and is why it stays
warm. It is partly offset:

* the paper's centre of gravity is **algorithmic** — block-encoding subnormalisation, QSVT/QPE
  query cost, Gibbs-state preparation — which is chair **Omar Fawzi**'s stated area ("quantum
  information theory with emphasis on algorithmic questions");
* `predictions.md` §2.6 explicitly names this cell as *"the purest 'we improve the constant' area
  in quantum information"* with fit 9.0, and names the technique transfer (functional
  inequalities, Pick/Nevanlinna machinery) as *"exactly the obscure-tool-from-another-field
  flavour the campaign is after"*;
* QIP 2026 accepted "Efficient and simple Gibbs sampling state preparation" and "Quantum Spin
  Chains Thermalize at All Temperatures"; 11 talks in 2026, the topic's best year.

### (d) Ten-page fit

The core proof is one page. §5 gives a full contents plan totalling 10 pp (below) built entirely
out of **confirmed** material; the contested downstream complexity story is cut to a single
hedged paragraph, which *improves* the page budget rather than straining it.

### (e) Wow factor of the technique

Highest of the three. A conjecture in quantum Gibbs sampling is closed by: positivity of the
Cauchy kernel `1/(x_i+x_j)`, one algebraic identity exhibiting a **Pick matrix** as
`Δ(J + λC)Δ`, and the **Schur product theorem** — with a second, independent proof via the
resolvent of left-translation on `L²(0,∞)` and the Sz.-Nagy–Foiaş cogenerator. Import of a
Nevanlinna–Pick-flavoured tool into quantum algorithms, with the functional analysis then made
logically redundant. That is a talk.

---

## 2. Why `qldpc-ft-2` is the backup (and not the primary)

**Kept warm because:** it is the risk-complement of the primary. Its scoop risk is near-zero
(53 citing papers of arXiv:2408.07764 read title-by-title by two referees; Open Question 3 is
untouched; Wills' own 2026 review never revisits it), whereas the primary's single live external
risk is precisely a scoop. It sits in the top-scored area pair. Everything is confirmed twice
from scratch, including two independently-built 8-`CCZ` certificates verified at the
1024-dimensional state-vector level with **exactly zero** amplitude error. Its deep-solve round
also acquired the thing the audition judge said it lacked: real theorems — the linearised kernel
polynomial `Φ_v` of 2-degree `2⁴` giving `rank D_v ≥ s−4` **sharply**, the link-graph counting
bound `C_min(s) ≥ ⌈s(s−4)/6⌉ = Ω(s²)`, exact values `C_min(5)=C_min(6)=2`, `C_min(7)=5`, and a
**proved separation** `R_3(s) < C_min(s)` for `s = 7…11`. Referee 1: *"the part of the dossier I
would most want to see published."*

**Not primary because:** (i) the headline `8` is an upper bound from a heuristic search in the
same algorithm family as a public tool the dossier itself concedes may beat it, and that tool was
not run; (ii) `min = 34` answers only the instance the source *itself* nominates as
brute-forceable — both referees flag "answer that question exactly" as an over-claim; (iii) a QIP
committee's first read is "exhaustive search plus reframing", which is the risk the audition
judge already recorded; (iv) two headline objects are still brackets, not sharp values.

**Promotion triggers.** Promote `qldpc-ft-2` to primary immediately if any of these fires:
1. the primary's pre-writing openness sweep finds a v3 of 2405.20322, or any preprint proving the
   `½` (re-run the sweep weekly until submission — see §6);
2. a referee or the writing team finds that Theorem 5's downstream corollary cannot be stated
   without the contested complexity claims (it can — see §5 §5 of the skeleton — but this is the
   only structural failure mode left);
3. the PC is announced with a QEC/FT topic chair and no algorithms/Shannon chair beyond Fawzi.

If promoted, `qldpc-ft-2`'s own blocking fixes are: the **inverted bit-order legend** on the
8-`CCZ` certificate (as documented, a hand-check fails on 512/1024 amplitudes — MSB-first is the
true convention); the self-contradictory "most quotable sentence"; the one missing line in
Theorem 12's induction (degenerate restrictions drop to degree ≤ 2 over `F_2`); the `R_3`
linear-substitution invariance statement plus the `s ≠ 10` certificate labels; softening "the
literal answer to Open Question 3"; and running `polytof`.

**`magic-3` is not held as a second reserve** for the primary slot: its fallback paper (pencil
lemma + classification of `Z∧Z' = e_A+e_B` + the chart lemma) is real and publishable, but its
abstract is "we reduce the conjecture to a question we cannot answer", and the extent-vs-rank
question (`ξ_G ≤ χ_G`? — arXiv:2407.20934 proves FLO-extent multiplicativity for 4-qubit parity
eigenstates, which would give `ξ_G(|M⟩^{⊗2}) = 4` in July 2024) must be retired before it can be
positioned at all. It should be finished as a journal paper on its own timetable.

---

## 3. PAPER BRIEF — `gibbs-mixing-3`

### 3.1 Proposed abstract (12 lines)

> Gilyén, Chen, Doriguello and Kastoryano (arXiv:2405.20322) conjectured that the discriminant
> estimate behind their coherent quantum Glauber sampler holds with constant ½. We prove it: for
> every Hermitian `H ∈ ℂ^{d×d}` and every `A ∈ ℂ^{d×d}`,
> `‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖`, strictly for `A ≠ 0`, and the constant ½ is optimal for every
> `d ≥ 2` and is never attained (in dimension one it is 1/8). The proof is elementary —
> positivity of the Cauchy kernel `1/(x_i+x_j)`, one algebraic identity exhibiting the Pick
> matrix `[(1−m_im_j)Γ_{ij}]` as `Δ(J+λC)Δ`, and the Schur product theorem — and makes the
> `L²(0,∞)` contraction argument that motivates it logically redundant. Consequently the
> continuous-time discriminant `𝗗` of their sampler, equivalently the frustration-free parent
> Hamiltonian of the purified Gibbs state `|√ρ⟩`, satisfies `‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖` with the ½
> inside optimal, whereas making the constants of their `O(·)` lemma explicit puts a coefficient
> of order `10³` there. On their own lattice model this narrows the certified spectral window of
> the parent Hamiltonian from three orders of magnitude to a factor of about four, and it is the
> first bound on `‖𝗗‖` that is simultaneously independent of `β‖H‖` and quantitatively better
> than the elementary `Θ(log β‖H‖)` estimate the lemma was designed to beat. Finally the constant
> is Glauber-specific: for Metropolis weights the Pick criterion that drives the proof fails
> exactly, already at `d = 2`, with the algebraic witness `‖S_c[D]‖ = 49/128 + 3√1649/640 > ½`.

*(Deliberately absent, on referee instruction: "every QSVT/QPE/adiabatic route", "`Õ(n log n) →
Θ(n)`", any bare "`1.5·10³`", and the word "saturates".)*

### 3.2 Section skeleton and page budget (10 pp + references)

| § | content | source in dossier | pp |
|---|---|---|---:|
| 1 | Introduction: the sampler, the conjecture (quoted from `main.tex` l. 2170), statement of Theorems A–C, what is and is not claimed downstream | §0, §10 | **1.5** |
| 2 | Setup: Bohr decomposition, the multiplier dictionary `S`, `S^±`, `S_c`; the `x_i = e^{E_i/2}` coordinates; both Bohr conventions | §1 | **1.0** |
| 3 | The proof: Lemma 1 (Cauchy/Gram, `Γ_ii = 1`), Lemma 2 (Pick identity), Theorem 2 with the two steps (Pick, then Schur), strictness by merging equal `x` | §2 | **2.0** |
| 4 | Sharpness: `κ(d) = ½` for all `d ≥ 2`, non-attainment, `κ(1) = 1/8`; the rectangular/two-Hamiltonian form; remark on the `L²(0,∞)` route as a second proof | §2.3, §2.4, Thm 4 | **1.0** |
| 5 | The discriminant corollary: Theorem 5 via GCDK's own dilation; Corollary 6 (spectral localisation, relative gap, **citing GCDK l. 1369 for `𝗗 ⪯ 0`**); the three-certificate ladder (naive `3/8+L/2`, published `≈10³`, this work `½`) with Proposition N proved; one hedged paragraph positioning against arXiv:2604.22996 | §4.1–4.5, §4.7 | **2.0** |
| 6 | The GCDK lattice model, concretely: `‖𝗧‖ = ‖𝒯†[I]‖ = 3n`; certified `‖𝗗‖ ≤ 3.75n`; exact `‖𝗗‖ = n` at `β = 0` (the two-line `Ω(n)` proof); tightness on the tested instances | §4.6 + ref-2 §4.2 | **1.0** |
| 7 | Glauber-specificity: Theorem 8 (Pick criterion fails, exactly, inside the square case), Theorem 9 (the exact 2×2 witness), the scale-free `K(γ)` comparison **rewritten** per referee 2 | §5.0–5.3 | **1.0** |
| 8 | Open problems: the sharp Metropolis constant `K(γ_M)`; the Nevanlinna–Pick characterisation of admissible detailed-balance weights; a construction meeting the certificate | §6 | **0.5** |
| — | References | — | +1 |

**Total 10.0 pp.** Supplementary (arXiv version only): the exact-arithmetic verification suite
`final_exact_checks.py` X1–X6, `final_discriminant.py`, `final_metropolis*.py`, plus the raw
openness probe dumps (see §3.5 item 11).

### 3.3 Figures / visualisations the data actually supports

All four are TikZ/pgfplots-able directly from committed tables. **Two are mandatory** (F1, F2).

**F1 — "The ladder" (mandatory; the paper's money figure).**
Log-x plot of the coefficient of `‖𝒯†[I]‖` in `‖S_c[D]‖` against `β‖H‖ ∈ [10⁰, 10¹²]`:
* the **naive constructive** curve `3/8 + L/2`, `L = 1 + ln(1+β‖H‖)/π` — points from §4.4's table
  `(0.985, 1.975, 3.074, 4.173, 5.273)` at `β‖H‖ = 10⁰, 10³, 10⁶, 10⁹, 10¹²`;
* the **implementable** variant `L_impl = ln(1+2β‖H‖/(πε))/π` — `(3.601, 4.701, 7.999)`;
* the **published** constant as a shaded horizontal band spanning §4.3's four readings
  `R1 721.8 / R3 764.9 / R2 960.9 / R4 1243.7` **plus referee 2's `R0 = 647.9`**, i.e. band
  `[648, 1244]`;
* **this work** as a flat line at `½`, annotated "optimal (Thm 3)";
* annotation of the crossover `ln(β‖H‖) = 6032`.
Both referees reproduced every number in this figure to the digit.

**F2 — "Sharpness and the log-divergence it defeats" (mandatory).**
Two panels.
*Left:* the exact two-level family `½X²/(1+X)²` vs `T = ln X²`, rising to `½` from below, with the
per-dimension numerical maxima from `kill_test2.out` (`d = 2,…,8,10`, all `½ ± 10⁻¹³`) as points,
and the 60-digit `mpmath` values `½ − r = 6.67·10⁻³, 1.39·10⁻¹¹, 1.93·10⁻²², 3.72·10⁻⁴⁴` at
`T = 10, 50, 100, 200`.
*Right:* GCDK's own `Ω(log d)` Kwapień witness — `‖S⁻A‖/‖A‖` climbing `0.54 → 1.92 → 2.13` against
`d = 33, 129, 513, 1025` and four energy scalings, while the target ratio stays flat at
`0.09–0.24`. This is the single most persuasive picture in the dossier: the quantity that
diverges, and the quantity the theorem pins at `½`.

**F3 — "The certified window narrows" (recommended).**
Log-scale interval chart, per site `n`, for the GCDK Pauli-lattice model (§4.6):
published certificate `5.77·10³ n`, naive certificate at `β‖H‖ = 10⁶` `19.19 n`, this work
`3.75 n`, and the **measured** `‖𝗗‖` band `[1.00 n, 2.76 n]` (dossier `1.0–2.4 n`, widened by
referee 2's fresh instances) with the `β = 0` exact point `‖𝗗‖ = n` marked. Second axis or inset:
certified relative gap `1/(7.5n)` vs `1/(38.4n)` vs `1/(1.15·10⁴ n)`. Caption must say "on the
instances tested", not "on physical instances".

**F4 — "Glauber vs Metropolis" (recommended, small).**
`d = 2,3,4,5` on the x-axis: the Glauber value as a flat **theorem** line at `½`; the `Ma`
suprema `0.584, 0.621, 0.621, 0.621` and `Mb` suprema `1.090, 1.122, 1.113, 1.116` as points with
their honest convergence spreads (`1.3·10⁻⁷`, `3.7·10⁻²`, `4.6·10⁻³`, `1.9·10⁻²`); the exact 2×2
witness `0.5731619…` marked as the one *certified* point above `½`. **Three significant digits
only** (referee 1), error bars shown, and no claim of saturation.

*Optional F0:* a one-column TikZ schematic of the proof chain
`⟨v,Gv⟩ = ½Σ_k⟨c^{(k)},Γc^{(k)}⟩ →(Pick, λ=x_k) ½Σ_k⟨e^{(k)},Γe^{(k)}⟩ = ½⟨v,((A†A)∘Γ)v⟩ →(Schur,
Γ_ii=1) ½‖A‖²`. Cheap, and it makes the one-page proof legible from the back of the room.

### 3.4 Three candidate titles (each with an obvious play on words)

1. **"Half Measures: the sharp constant ½ for coherent quantum Glauber dynamics"**
   — the paper is literally about a half, and about refusing to settle for half a result.
2. **"Taking Your Pick: Pick matrices, Cauchy kernels, and the optimal discriminant bound for
   quantum Gibbs samplers"** — Pick matrices; and you get to pick between two proofs.
3. **"Discriminating Taste: an optimal bound on the Gibbs-sampler discriminant, and why Metropolis
   is not to it"** — the discriminant matrix; and the constant discriminates between Glauber and
   Metropolis weights.

*(House favourite: 1 for the talk, 2 for the arXiv listing. Avoid any title containing "722" or
"10³" — see risk 2 below.)*

### 3.5 Core references

Eight essential, with arXiv ids. Ids marked **[verify]** are from general knowledge rather than
from the dossier's own committed probe output and must be checked against arXiv before the
bibliography is frozen.

1. **arXiv:2405.20322** — A. Gilyén, C.-F. Chen, J. F. Doriguello, M. J. Kastoryano, *Quantum
   generalizations of Glauber and Metropolis dynamics* (v2, 23 Jan 2026). **The source**; the
   conjecture is `main.tex` l. 2170, the lemma l. 2066, the dilation l. 2184, the corollary
   l. 2172, `prop:TruncatedIntegral` l. 1971, `𝗗 ⪯ 0` l. 1369.
2. **arXiv:2604.22996** — Y. Leng, J. Jiang, L. Lin, *Accelerating quantum Gibbs sampling without
   quantum walks* (24 Apr 2026). **Mandatory.** Cites the source as [26]; prepares `|√ρ⟩` in
   `O(√(J/Δ)·log(1/ε))` without block-encoding `𝗗`. Every downstream sentence must be positioned
   against it.
3. **arXiv:2311.09207** — Chen–Kastoryano–Gilyén, the exact KMS-detailed-balanced Gibbs sampler
   (CKG); the construction family the result applies to.
4. **arXiv:2411.04300** — the most-cited recent Gibbs-sampler construction in the campaign's local
   corpus (11 in-text citations of the source); use for "recent constructions" context. [verify
   title/authors]
5. **arXiv:2604.01192** — *Quantum Gibbs Sampling in Infinite Dimensions: generation, mixing
   times, circuit implementation* (2026); keeps the related-work paragraph current and is one of
   the three papers that cite the source in text.
6. **arXiv:1806.01838** — Gilyén, Su, Low, Wiebe, *Quantum singular value transformation and
   beyond*. The QSVT/query-cost machinery of §5. **[verify]**
7. **arXiv:2002.12508** — Lin, Tong, *Near-optimal ground state preparation* (eigenstate
   filtering). The `α/Δ` cost statement. **[verify — the companion eigenstate-filtering paper is
   arXiv:1910.14596; cite whichever carries the statement used]**
8. **arXiv:1109.1588** — Michalakis, Zwolak, *Stability of frustration-free Hamiltonians*. The
   route GCDK's spectral-gap theorems actually run through — needed for the §4.2 "what does and
   does not carry the constant" claim. **[verify]**

Optional two, if space allows: **arXiv:0911.3635** (Temme–Osborne–Vollbrecht–Poulin–Verstraete,
*Quantum Metropolis sampling*) for the Metropolis lineage of §7 **[verify]**, and
**quant-ph/0401053** (Szegedy) for the quadratic-speed-up open problem **[verify]**.
Non-arXiv, cite by book: Agler–McCarthy, *Pick Interpolation and Hilbert Function Spaces*
(the Pick-matrix criterion); Horn–Johnson, *Topics in Matrix Analysis* (Schur product theorem,
Cauchy determinant); Sz.-Nagy–Foiaş (the cogenerator remark in the second proof).

---

## 4. What a QIP PC will flag — pre-empt all of these

Ordered by how fast a referee finds them. Items 1–4 are **blocking**; 5–11 are hygiene that the
referees explicitly said would cost the paper trust.

1. **The "every route" quantifier is false — arXiv:2604.22996 refutes it.**
   Both referees, independently, as their top finding. Leng–Jiang–Lin give a QSVT route to
   `|√ρ⟩` costing `O(√(J/Δ)log(1/ε))` that never block-encodes `𝗗`, for a class that explicitly
   contains GCDK. **Actions:** (i) delete "every QSVT/QPE/adiabatic route" and "`Õ(n log n) →
   Θ(n)`" from the abstract and from Theorem 7(3); scope Theorem 7(3) to "every route that
   consumes the given block-encoding `U`"; (ii) rewrite "the Szegedy quadratic speed-up remains
   open" — as a statement about GCDK's *literal* subnormalisation-free question it is still true,
   but as written it reads as "no quadratic gap speed-up is known", which LJL contradicts;
   (iii) **correct the §0 openness row**: the dossier asserts LJL does not cite 2405.20322 (it
   does, ref. [26]) and does not discuss subnormalisation (it does, Remark 8 / App. A.4 / App. B).
   That row is trivially checkable and is the single most damaging error in the dossier.
2. **The `≈10³` is a constant GCDK never claimed, and its range is wrong on the low end.**
   They write `O(·)`. Referee 2 found a **fifth reading** the dossier missed —
   `prop:TruncatedIntegral` (l. 1971, used by GCDK themselves at l. 1407) bounds `‖S^±‖_{∞→∞}` by
   `1 + (1/π)ln(1+‖H‖/2)` directly, giving `C_pub ≈ 648`, **below** the stated range `722–1244`,
   and moving the headline gap factor from `1.54·10³` to `1.04·10³`. **Action:** state the range
   as `≈650–1250`, quote the improvement as "of order `10³`, reading-dependent", never a bare
   `1.5·10³`, and say in the abstract (not only in a limitations section) that the constant is
   *our* reconstruction of their `O(·)`.
3. **Certificate vs circuit.** Theorem 5 upper-bounds `‖𝗗‖`; it does not exhibit a block-encoding
   at that subnormalisation, and amplification cannot recover the gain (`Θ(α'/α)` queries exactly
   cancel it). Both referees flag that the *baseline* route (N) is likewise asserted to be
   constructive with no LCU written down and no ancilla/error bookkeeping — and that baseline
   carries the strongest downstream sentence. **Action:** either write the half-page LCU, or
   demote to certificate-vs-certificate and say so in the same paragraph as the claim.
4. **`Θ(n)` asserted from `n ≤ 4`, and `η^{-1}` silently dropped.** The `Ω(n)` half rests on four
   data points; and `O((α/Δ)·η^{-1}·log(1/ε))` becomes "`Θ(n)` query cost" in §4.6 and the
   abstract, although `η = exp(−Θ(β²n))` for the natural start `|Ω⟩`. **Action:** use referee 2's
   two-line proof — at `β = 0`, `𝗗 = ¼𝗧 − (3n/4)I` and `min spec 𝗧 = −n`, so `‖𝗗‖ = n` exactly,
   hence `Ω(n)` by continuity (verified numerically at `n = 1,2,3,4`) — and say plainly that what
   is `Θ(n)` is the factor `α/Δ`, not the total cost.
5. **The Metropolis "normalisation effect" sentence is wrong.** The literal reading `Ma` has
   `H = 0` value exactly `½` (both referees verified), so the ~24 % excess over `½` is **genuine**
   and is not accounted for by `√γ_M(0) = 2√γ_G(0)`. **Action:** keep `K(γ_G) = 4` vs
   `K(γ_M) ≈ 1.12` as a legitimate observation; delete "the failure of ½ to transfer is a
   normalisation effect"; lead §7 with Theorem 8 (the method provably does not transfer), which is
   normalisation-independent.
6. **Over-precision and "saturates".** `0.6209131741 ± 3.7·10⁻²` with ten significant digits
   against a spread in which 4 of 5 batches landed near `0.584`; four mutually-overlapping points
   described as saturating. **Action:** three digits, error bars shown, "flat over `d = 2..5`
   within the convergence spread".
7. **Imported facts presented as our own.** `𝗗 ⪯ 0`, `𝗗|√ρ⟩ = 0`, `spec(ℒ) = spec(𝒟)` are GCDK's
   (l. 1369) — cite them. The `¼‖𝗧‖` first term of Theorem 5 is *also* GCDK's own step
   (l. 2180–2182); only the `½` is new. Say both out loud; a referee who notices you did not will
   assume you hoped they wouldn't.
8. **"Tight to a factor 1.6–3.7 on physical instances"** is instance-set-specific: referee 2's
   fresh instances give `1.36` and `‖𝗗‖/n` up to `2.76`. Write "on the instances tested".
9. **§6.1(c) non-sequitur:** contraction of the outer map (`∫p = 1`) composed with
   `‖S^M[A]‖ = Ω(log d)‖A‖` gives `Θ(log²)`, which is what GCDK's lemma exists to beat. Delete
   the "since" clause.
10. **§4.2 over-reach:** the "carries the constant" bullet list includes `main.tex` l. 588–605 and
    l. 692–695, which do not cite the lemma at all. The following sentence ("exactly **one**
    numbered statement plus two informal remarks") is the correct version — keep only that.
11. **Provenance hygiene, which referees weaponise.** The citation count `47` does not reproduce
    (the API returns 50); §0 has **no saved artefact for any of its fourteen probes**; the
    "re-synced with the `.out` files" change is false in five places (`kill_test.out` is complete
    for `d = 2..6`, not truncated at 3; "5 batches × 20 starts" vs "6 × 40"; `H = 0` anchors
    `d = 2,4,7` not `1,3,5,7`; `T` range; a wrong comment in `final_constants.out`);
    `core.py`'s cross-check returns `nan` above spread 60 so it never covers the extremal regime.
    **Action:** dump every openness probe to a file, re-run and re-sync the scripts table, and
    scope the "two independent implementations agree" sentence.
12. **Scoop watch (the only live *external* risk).** The conjecture is verbatim in the current v2;
    four authors are active; the citation set is 50 and growing. Re-run the sweep (arXiv listing
    for v3, the four author listings, Semantic Scholar citations, an alphaXiv recency sweep)
    **weekly from now to 5 Oct**, and once more the week of submission. If it fires, promote
    `qldpc-ft-2` (§2) and keep the two open problems of §8 as the pivot within Gibbs mixing.

---

## 5. Immediate next steps

| # | task | owner | by |
|---|---|---|---|
| 1 | Fetch arXiv:2604.22996 in full; write the two positioning paragraphs (§1 and §5) and rewrite Theorem 7(3) | writing lead | week 1 |
| 2 | Re-do §4.3 with referee 2's `R0` reading; regenerate F1 with the `[648, 1244]` band | numerics | week 1 |
| 3 | Insert the `β = 0` proof of `‖𝗗‖ = n`; decide LCU-or-demote for route (N) | writing lead | week 1 |
| 4 | Rewrite §5.0/§7 (normalisation), re-quote all Metropolis numbers to 3 digits | writing lead | week 2 |
| 5 | Re-run all scripts, archive `.out` files and openness probe dumps, re-sync §3/§7 tables | numerics | week 2 |
| 6 | Build F1–F4 in pgfplots from the committed tables | figures | week 3 |
| 7 | Weekly openness sweep; log to `campaign/attempts/gibbs-mixing-3/openness_log.md` | anyone | weekly |
| 8 | Keep `qldpc-ft-2` warm: fix the bit-order legend, the quotable sentence, and Theorem 12's induction line; run `polytof` | backup owner | week 4 |
