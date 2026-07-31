# Audition verdicts — QIP 2027 campaign

**Judge:** audition-judge subagent · **Date:** 2026-07-31
**Inputs:** 8 audition reports (`campaign/attempts/<id>/audition.md`), 12 hostile refutations
(`campaign/reviews/<id>_refute_{1,2}.md`), `campaign/analysis/problem_shortlist.md`.

**Decision: three problems advance —  `gibbs-mixing-3` (rank 1), `magic-3` (rank 2),
`qldpc-ft-2` (rank 3). Five are eliminated. No reserve promotion is required.**

---

## 0. Scoring rule actually applied

Per the campaign rule, a claim counts **only to the extent the two independent refuters confirm
it**. I graded each audition on the *confirmed residue*, not on its self-assessment:

* **CONFIRMED** claims → count in full as verified progress.
* **GAP** → unproven-but-possibly-fixable; weighted by how deep the refuters' specifics say the
  gap is. A gap in a *load-bearing* numerical object (e.g. `gibbs-mixing-7` Claim 7) is treated
  as near-fatal; a gap in a presentation layer (e.g. `magic-3` Claim 11) is treated as cosmetic.
* **FALSE** → toxic. The test applied was: *does the attack survive at all without it?* For
  `magic-1` and `lieb-robinson-4` the answer is "yes, but what survives is a poster"; for
  `magic-3` the two FALSE items are comparison rhetoric, not load-bearing, and the theorem
  stands untouched.

An important asymmetry emerged: **every single audition was honest about its own headline.** No
report claimed a result its refuters overturned. The eliminations below are therefore not
eliminations for dishonesty; they are eliminations because the confirmed residue is too thin
for a QIP talk.

---

## 1. Verdict summary

| id | self-verdict | refuters' confirmed residue | judge |
|---|---|---|---|
| `gibbs-mixing-3` | STRONG | **All 6 claims CONFIRMED twice.** Conjecture proved, constant optimal. Defects cosmetic only. | **ADVANCE (1)** |
| `magic-3` | PARTIAL | **Claims 1–10, 12 CONFIRMED twice.** New pencil lemma + complete classification neither refuter could break or find in the literature. One structural gap (O), confirmed irreducible by chart change. | **ADVANCE (2)** |
| `qldpc-ft-2` | PARTIAL–STRONG | **All claims CONFIRMED** by two from-scratch reimplementations; headline *framing* over-sold. | **ADVANCE (3)** |
| `magic-1` | PARTIAL (drop) | Theorems confirmed but the improvement is a bookkeeping correction; Claim 11's second table **FALSE**; the "barrier" holds only for the linear-Φ step; `λ*_3` solved by a referee in 40 lines. | ELIMINATE |
| `gibbs-mixing-7` | PARTIAL | **Claim 7 GAP** (both refuters): the load-bearing `n ≤ 640` evidence is for a *different generator*; plus an undisclosed `h`-regime mismatch. | ELIMINATE |
| `lieb-robinson-4` | PARTIAL (thin) | Theorem 1 is confirmed but is classical Dobrushin folklore; Theorem 3 tautological; the method-level obstruction is **FALSE**. | ELIMINATE |
| `shannon-entropy-1` | DEAD | Self-killed with an exact classical counterexample; the predicted headline is provably false. | ELIMINATE |
| `learning-10` | DEAD | Answer to the open problem is NO, in five lines, from the source paper's own Fact. | ELIMINATE |

---

## 2. Survivors, in rank order

### Rank 1 — `gibbs-mixing-3` (the sharp constant ½ in the coherent quantum Metropolis discriminant)

**Confirmed progress.** Both refuters wrote independent implementations from `main.tex` (not
from the author's `core.py`), attacked with ~100 000 adversarial instances across five
structured families, exact rational arithmetic, 60-digit `mpmath`, and — decisively — GCDK's
own `Ω(log d)` log-divergent witness at `d = 1025`. Neither could produce a ratio above ½.
Verdicts: Claims 1, 1′, 2, 3, 4, 5, 6 all **CONFIRMED**. Refuter 2's summary: *"It is also, in
my judgement, the right proof: the Laplace/Gram factorisation isolates precisely why the
log-divergence of `S⁻` does not obstruct the ½ — the `‖ω(s)‖²` step is diagonal."*

This is the only item on the board where the target theorem is **proved**, sharp, and
independently re-verified. `Claim 1′` (the Pick-matrix identity, checked in exact rational
arithmetic over a 10²⁴ dynamic range) makes the functional-analytic route logically redundant,
so the whole paper can be elementary linear algebra.

**Why it ranks first.** Verified progress is maximal (the headline exists today); remaining
distance is 4–5 days of writing plus one contained technical pass; both-ways-publishability is
moot because the theorem is proved; and the wow factor is real — an `≈ 722 → 1` collapse of the
block-encoding subnormalisation constant of the whole coherent Metropolis–Hastings algorithm,
which sits at the algorithmic end that chair Fawzi reads. Its only unretired risk is openness
(see marching orders).

**Residual risks.** (a) Openness: both refuters had exhausted WebSearch and could only
corroborate, not strengthen, the negative result — the strongest evidence is that the
conjecture sentence is verbatim in the local v2 tex (mtime 2026-01-23). (b) Length: the core
proof is one page; the paper's weight comes from the corollary chain, which is the one piece of
unfinished work.

---

### Rank 2 — `magic-3` (Gaussian rank of two copies of the fermionic magic state)

**Confirmed progress.** Two refuters attacked Claim 8 (the classification of
`{(Z,Z') : Z∧Z' = e_A+e_B}`) hardest — 240 independent Gauss–Newton/Levenberg–Marquardt solves
between them, including starts concentrated entirely in the mixed block, plus scale-invariant
"force the mixed block" searches — and could not find a single solution with a nonzero `A–B`
block, nor a flaw in the seven-step proof. Both called the classification *the* most valuable
output and neither could find it in the literature. Refuter 2 additionally **strengthened**
Claim 4: a Gröbner normal-form computation shows the moment identity holds identically on the
entire constraint variety, retiring the audition's only self-flagged soft spot.

What is proved and confirmed: the **pencil lemma** (Claim 3) — the structural statement
Cudby–Strelchuk said they lacked, reducing an 87-parameter problem on a 28-dimensional variety
to 4×4 linear algebra; the **complete classification** (Claims 7–8); and **Claim 9**: no rank-3
Gaussian decomposition of `|M⟩^{⊗2}` exists in which all three atoms have nonzero vacuum
amplitude — a Zariski-dense open condition on `(S_8)³`. Roughly 6.5 pages exist modulo LaTeX.

**Why it ranks second.** Highest upside on the board: closing gap (O) yields
`χ_G(|M⟩^{⊗2}) = 4` unconditionally — the first unconditional fermionic Gaussian-rank lower
bound above the trivial one, the fermionic counterpart of a statement still missing for qubits,
in the best-fit area (magic, 7.85, ratio 2.49, ten-page fit 9.5), with the highest-wow imported
technique (secants of the spinor variety). The confirmed fallback is a real paper.

**Residual risks, stated plainly.** (a) Gap (O) is *structural*, not bookkeeping: both refuters
independently computed `dim Lie Stab_{so(16,C)}([Φ]) = 42` and verified that **every** element
preserves the splitting `Λ^{ev}A⊗Λ^{ev}B ⊕ Λ^{od}A⊗Λ^{od}B`, so the `(1,1)` stratum
(e.g. `e_1∧e_5`, a genuine even Gaussian state) is unreachable from the vacuum chart by any
chart change. The auditor's self-assessed 45% is judged *optimistic* by refuter 2: in the
`(1,1)` stratum the entire graded bookkeeping of Claim 2 must be rebuilt. (b) The fallback's
abstract is weaker than advertised — the audition's claim that Claim 9 is "strictly stronger
than Cudby–Strelchuk's `Z_3Z_4` restriction" is **FALSE** (both refuters; explicit witness
`|00110000⟩ ∈ S_sym \ U`, and C–S's appendix does treat `a_0^i = 0`). The two theorems are
incomparable. This must be corrected before anything is shown to anyone.

---

### Rank 3 — `qldpc-ft-2` (minimal CCZ count in constant-overhead magic-state distillation)

**Confirmed progress.** The strongest reproduction record in the whole campaign. Two refuters
wrote independent GF(2^s) arithmetic, independent enumerators (different DFS order, different
pruning, one with a pseudorandomly permuted vertex order), and objectives evaluated by full
2^s-point Möbius transforms rather than the seven-term formula. Both returned **byte-identical
histograms**: 6 684 672 leaves, `min = 34` attained by exactly 20 bases, `max = 86`, and the
same 20 minimiser sets. Refuter 2 verified the `16`-CCZ result **end-to-end on the full
1024-dimensional state vector**: the circuit built from the 16-basis ANF, followed by the CNOT
relabelling, reproduces the paper's `|U₁₀⟩` with max amplitude error **exactly 0.0**. Refuter 2
also checked the source's own error analysis (`ζ = Cn`, `p_th ≥ liminf 1/(C·2^…)`) and confirms
that a factor-`r` reduction in `C` *literally* divides the overhead constant by `r` and
multiplies the published threshold lower bound by `r` — so the operational claim is supported
by the source, not hand-waved. Claims 1, 2, 3, 4, 5, 7, 8(a),(b),(c) **CONFIRMED**; Claim 6 is
a theorem for `5 ≤ s ≤ 10` and survived refuter sampling out to `s = 16`.

**Why it ranks third despite everything being confirmed.** Both refuters land on the same
objection, and it is the right one: Open Question 3 *itself* nominates the `s = 10` exhaustive
search as the available fallback ("*we may be able to try an exhaustive search of all the
self-dual bases, but can we efficiently identify the optimal solution for general `s`?*"). The
audition executed exactly that fallback. The two halves the question actually poses —
"analytically determine" and "general `s`" — are untouched, and Claim 4 (self-dual normal bases
are *not* optimal, with a clean `Z₁₀`-orbit divisibility proof) makes the analytic half look
*harder*. Refuter 2's recommendation, which I adopt: **PARTIAL**, not PARTIAL–STRONG. Wow
factor is the lowest of the three survivors — a QIP committee may read it as "a computer search
with a nice reframing", which the audition's own §8 anticipates.

**Why it advances anyway.** It is the portfolio's safety asset. It sits in the top-scored
eligible area by a distance (error-correcting codes 8.35 × fault tolerance 7.80, the single
clearest trend signal in 765 talks); the deliverable is *certified today* with a
hand-checkable witness; and the `16` is a genuine, basis-free, 4.375× constant-factor
improvement to the only known constant-overhead distillation protocol — which is the campaign
brief verbatim. Zero variance, moderate ceiling.

---

## 3. Eliminations, with reasons

### `magic-1` — ELIMINATE (confirmed theorems, but the residue is a poster)

All nine theorem-claims survived two hostile reviews. But the confirmed residue is: (i) a
`k^k·8.5^k` improvement whose dominant factor is a **correction of Kalra–Sinha's bookkeeping**
(they applied AM–GM in the realified space and lost a square) — real and citable, but a
two-line observation about someone else's proof; (ii) a "determinant barrier" that refuter 2
shows holds only for the *linear* step `λ_min ≥ det G/e`, not for "any argument through
`det G`" — a `Φ(t) ≈ (log 1/t)^{-c}` is consistent with everything in the note and would prove
the conjecture; (iii) Claim 11's second table is **FALSE** (the true minimum stabilizer fidelity
is `5/12 < 0.5`, not the reported `0.52–0.53`, and its near-constancy is forced by `n ≤ 3`,
not discovered) — which guts the "λ*_k is the wrong object" evidence; and (iv) refuter 1 closed
`λ*_3 = 1 − √3/2` exactly in ~40 lines, deleting a §8 line item budgeted at two days. Refuter 1
also found that `magic-1`'s "new" Barnes–Wall tensor family *is* Kalra–Sinha's own definition of
`BW_n`, and possibly already analysed by Bravyi et al. with ultrametric machinery. Auditor and
both refuters independently recommend dropping it as a headline. Concur.

### `gibbs-mixing-7` — ELIMINATE (the load-bearing claim is about the wrong operator)

Claims 1–6 confirmed, and Claim 5 (a geometry-free Hamming light cone for any classical
Hamiltonian in a transverse field) is a genuinely nice, sharp, reusable lemma — both refuters
verified it against brute-force `e^{-iHt}` on three families of `H₀` with no violation. But the
audition's advertised surprise, "the exact Davies generator has `Θ(1)` gap uniformly to
`n = 640`", is **GAP** in both reviews for the same reason: the symmetric sector is **not
invariant** under the Davies generator built from `{σ^z_i, σ^x_i}` (the anticommutator term does
not compress), ~40–56 % of the jump weight leaks out, and the object computed to `n = 640` is a
different generator. Honest evidence reaches only `n ≤ 10`. Refuter 2 found a second,
independent problem the report never discloses: Claims 1 and 7 live in **disjoint `h`-windows**
30–200× apart, and running the author's own code inside the window where Claim 1 applies
(`h = 0.01`) shows the gap falling like `n^{-0.73}`, *not* flat. The proposed Option A paper's
centrepiece (§5, "turn Claim 7 into a theorem") is therefore currently a theorem about the wrong
operator. Add: Claim 1's novelty is inflated (GKZ's own Table 1 already lists Curie–Weiss), and
every GKZ citation label in the report is wrong (Prop 3.19 → 4.6, Def 3.8 → 3.4, Lemmas 3.16/17
→ 4.4/4.5). Option B is 25–35 pages and 3–6 months. Not a QIP deadline bet.

### `lieb-robinson-4` — ELIMINATE (thin partial; the method-level obstruction is false)

The auditor's own recommendation is "do not promote", and the refutations make the case worse,
not better. Theorem 1 is confirmed — and is Dobrushin 1968 plus a Föllmer/Künsch covariance
estimate, with a three-line new observation (the `|Z|` in the CMTW norm *is* the Dobrushin
influence sum). Theorem 3 is confirmed and tautological, and refuter 1 found the same
observation already in the source at `DC-LPPL-LI.tex` line 633. The document's most quotable
claim — "no KP/cluster-expansion criterion is verifiable on this class at any `β > 0` for
`ν ≥ 2`" — is **FALSE**: refuter 1 showed KP is satisfied *for the report's own witness* at
`β = 1` with the constant weight `a ≡ 1`, because every polymer in that witness contains the
origin, making it a single-site hot spot rather than the many-body-entropy pathology the
narrative requires. The "every route in the dossier is eliminated" kill-test conclusion is also
false (Lee–Yang/Barvinok and quantum belief propagation are never mentioned). Nothing touches
the non-commuting case. The remaining content is one hard theorem (Conjecture A), not a paper.

### `shannon-entropy-1` — ELIMINATE (DEAD, cleanly)

Self-killed within the first hour and then nailed down: an explicit, exactly-verified classical
counterexample (rational arithmetic for the trace distance, 80-digit `mpmath` for the entropies,
three independent code paths) shows `Ω_{d,d}(δ) > g_{d²}(δ)`, and an asymptotic theorem shows
the true modulus has `δ log(1/δ)`-coefficient `≥ 2 − 2/d`, versus `1` for *every*
Audenaert–Fannes-type modulus. The predicted headline is false, and the residual gap to
Shirokov's 2015 bound is a factor `d/(d−1) → 1`. Worth a 4-page courtesy note to the
Berta–Costa Rico–Kossmann–Lami–Zeiss group; not a submission slot. Note for the portfolio: this
was the PC-alignment play (Fawzi / Tomamichel / Datta / Beigi), and the campaign now has no
entropy-flavoured target. See §5.

### `learning-10` — ELIMINATE (DEAD, and embarrassingly so)

The answer to the open problem is **NO**, and `k = s` is attained for every `s` by the
normalised sums of mutually anticommuting Weyl operators — which is the family the *same paper*
states and proves twenty-five lines below the footnote posing the problem. Kill criterion (a)
fired in under ten minutes. Unitarity constrains only *commuting* pairs, so the "extra rigidity"
the attack depended on does not exist. The only surviving question is a purely classical
Boolean-analysis problem (Fourier dimension vs sparsity for unimodular `u : F_2^m → U(1)`) with
no quantum content and no quantum consumer. Four pages of comment exist; the promised learning
payoff is unreachable because the route it depends on is false.

---

## 4. Marching orders for the deep-solve round

### `gibbs-mixing-3`

**Build on (confirmed):** Claims 1, 1′, 2, 3, 4, 5, 6. Write the paper off **Claim 1′** (the
Pick identity `P = Δ(J + λC)Δ`) so the main theorem needs no `L²(0,∞)` operator theory —
refuter 2 verified this route closes provided one adds the Schur product theorem step
(`(A†A)∘Γ ⪯ ‖A‖²·I`, valid since `Γ ⪰ 0` with unit diagonal). Add that one sentence.

**Close, in this order:**
1. **Openness, day 1, before any writing.** This is the only unretired risk; both refuters
   marked it UNVERIFIABLE. Run a real web sweep: arXiv listing for 2405.20322 (is there a v3?),
   author listings for Gilyén / Chen / Doriguello / Kastoryano since Jan 2026, and a free-text
   search for the discriminant-norm constant. If scooped, pivot immediately (see fallback).
2. **The downstream complexity bookkeeping** (§8 row 5, the only real remaining work, 1–2 days):
   determine which of GCDK §5–6 complexity statements actually carry the ≈722 constant, and
   state the resulting query-cost / gate-count improvement. This is what makes the abstract an
   *algorithms* result rather than a matrix-analysis note, and is what the Fawzi-facing framing
   needs.
3. **Fix the four defects both refuters named.** (i) Rewrite the §0 Metropolis sentence — GCDK
   assert only `O(·)` for Metropolis, never `½`, so "is false" must become "the conjectured
   constant does not transfer verbatim", and the normalisation caveat (`√γ_M(0) = 1` vs
   `f_G(0) = ½`, so the naturally-normalised comparison constant is 2, not ½) must **lead**, not
   be buried. (ii) Re-sync §1/§5 with the actual `.out` files: `kill_test.out` is truncated at
   `d = 3`, `metropolis.py` crashed at `d = 4`, and `d = 7` has since completed. (iii) Fix the
   two constant-comparison slips in Claim 5's remark: the published coefficient of `‖T†[I]‖` is
   `2 × 722 ≈ 1444` (two `S_c[D]` terms), and the `S⁻ = ½I + S^{[f̂_G]}` reading pushes 722 to
   ~910–1000 — pick one reading and state it. (iv) Replace `verify_proof.py` §S3/§S3′ with the
   exact rational/symbolic tests; as recorded they carry no information (§S3 reports the same
   `0.979948` for `λ = 0.2, 1, 5`).
4. **Before writing §6:** resolve the inconsistent `d = 3` Metropolis suprema (`metropolis.out`
   `0.6024` vs `metropolis2.out` `0.5841` — at least one search is under-converged), and attach
   a `~10⁻³` error bar to every `Mb` number (refuter 2 diagnosed the cause: the `e^{-|ν|/4}`
   multiplier's Poisson time-kernel has `1/t²` tails and the quadrature truncates at `T = 60`).

**Target theorem.** *For every Hermitian `H ∈ ℂ^{d×d}` and every `A ∈ ℂ^{d×d}`,
`‖S_c[(S⁻[A])† S⁻[A]]‖ ≤ ½‖A†A‖`, with strict inequality for `A ≠ 0`; the constant `½` is
optimal for every `d ≥ 2` and is not attained (`κ(1) = 1/8`). Consequently the continuous-time
discriminant of the coherent quantum Metropolis–Hastings sampler of arXiv:2405.20322 satisfies
`‖𝗗‖ ≤ ¼‖𝗧‖ + ‖𝒯†[I]‖`, replacing an implied constant of order 10³ by 1 — and the constant `½`
is Glauber-specific: for Metropolis weights the analogous bound fails, with the exact `2×2`
witness `49/128 + 3√1649/640 > ½`.*

**Submittable fallback if the full target fails.** The target is already proved, so the only
failure modes are external. (a) If the downstream bookkeeping turns out thin, Claims 1–4 plus
Claim 6 are a complete, self-contained short paper on the sharp constant and its
Glauber-specificity. (b) **If scooped**, pivot the same machinery to the two open questions the
audition's own §6 isolates, both untouched and both self-contained: the sharp Metropolis
constant (`½c²` with `c² = sup_{λ,x} ‖Γ^{-1/2} diag(m) Γ diag(m) Γ^{-1/2}‖`, and whether `c` is
even finite uniformly in `n`), and the Nevanlinna–Pick characterisation of *which*
detailed-balance weight functions `γ` admit the constant `½` (Glauber does, Metropolis does
not). Both are pretty, neither is in the literature, and the framework that poses them is the
one just built.

---

### `magic-3`

**Build on (confirmed):** Claims 1–10 and 12. In particular Claim 3 (pencil lemma), Claims 7–8
(the classification — the paper's most valuable and most independently interesting asset), and
Claim 9 (the vacuum-chart non-existence theorem).

**Close, in this order:**
1. **Day 1, cheap and mandatory.** Adopt refuter 2's Gröbner/ideal-membership proof of Claim 4
   (`q − 1` lies in the constraint ideal, so the identity holds on the *entire* variety with no
   case split) — this retires the audition's only self-flagged soft spot in one line. Fix the
   `(2,2)` bidegree sign (`α⊗γ' + α'⊗γ − Pol(M,M') = 0`). **Delete the FALSE "strictly stronger
   than Cudby–Strelchuk" claim** in §7.4 and in "Biggest risk" and restate as *"a different,
   arguably more natural restriction — dense open rather than closed — but not a strengthening
   of the published result"*. Add the missing chart hypothesis to the §8 reusable criterion
   (which is FALSE as stated). Fix `s06_core.py:102`'s hardcoded false line. Re-derive Claim
   11's table with the scaling symmetry fixed (`‖Z‖ = ‖Z'‖`, or Newton-refine) or drop the error
   bars — as committed they are not reproducible.
2. **The whole game: gap (O), the `⟨0|s_i⟩ = 0` chart.** Do *not* look for another chart change
   — both refuters independently confirmed this is impossible (`dim Lie Stab([Φ]) = 42`, every
   element block-preserving, `e_1∧e_5` at distance 1 from the orbit). Stratify instead. Up to
   `Stab(Φ) ⊇ SL(A)×SL(B)`, the swap, and the two full-block particle–hole involutions, the
   invariant is `(p,q) = (|S∩A|, |S∩B|)` modulo `p ↦ 4−p`, `q ↦ 4−q`, `(p,q) ↦ (q,p)` — four
   classes: `(0,0)` (done, Claim 9), `(1,1)`, `(2,0)`, `(2,2)`. In each, write
   `s = c·PH_S(exp∧ N)` and redo the degree-0/degree-2 bookkeeping of Claim 2 in the *shifted*
   grading; the pencil structure will not survive unchanged and must be rederived. **Attack
   `(1,1)` first** — it is the class in `Λ^{od}A ⊗ Λ^{od}B` that is unreachable from the vacuum
   chart, and refuter 2 warns the bookkeeping there must be rebuilt from nothing.
3. **Timebox (O) to two weeks.** If `(1,1)` has not yielded by then, ship the fallback. Do not
   let this run: the audition's 45% is judged optimistic by a referee who checked the
   obstruction independently.

**Target theorem.** *`χ_G(|M⟩^{⊗2}) = 4` unconditionally: `|M⟩^{⊗2}` is not a linear combination
of three pure even fermionic Gaussian states. Equivalently, `|M⟩^{⊗2} ∉ σ_3(S_8)`. Proof via the
pencil lemma (any minimal rank-3 decomposition forces the three Thouless 2-forms into a
2-plane with a distinguished basis `Z∧Z' = e_A + e_B`) together with the complete classification
of `{(Z,Z') : Z∧Z' = e_A + e_B}`, which forces `Pf(Z)Pf(Z') = 1/16` and hence a contradiction
with the moment identity `m₃₀m₀₃ − m₂₁m₁₂ = 1`.*

**Submittable fallback if (O) fails.** A real 10-page paper, and the marching order is to write
it so that it stands on the classification rather than on the restricted non-existence:
*"Pencils of 2-forms and Gaussian rank: the solution variety of `Z∧Z' = e_A+e_B`, and
`χ_G(|M⟩^{⊗2}) = 4` on a Zariski-dense open set of decompositions."* Contents: the `exp∧` chart;
the pencil lemma with the `rank B_Ω` invariant (`rank B_T = 12` vs `rank B_{X∧X} = 28`); the
uniform moment identity; the classification (Claims 7–8) as an independent structural theorem;
Claim 9; and the reusable rank-≥4 criterion for other even 8-mode states — **stated with the
vacuum-chart hypothesis**. Frame Claim 9 as *incomparable to*, not stronger than,
Cudby–Strelchuk. This is publishable and honest; it is a weaker abstract than the target, and
the deep-solve round should know that going in.

---

### `qldpc-ft-2`

**Build on (confirmed):** Claims 1, 2, 3, 4, 5, 7, 8(a),(b),(c). All independently reproduced
twice from scratch; the `16`-CCZ pipeline is verified end-to-end at the state-vector level with
exact zero error.

**Reframe the paper before writing a line.** Lead with **`C_min(10) ≤ 16`** — basis-free, factor
4.375 against the published 70, with a threshold consequence that refuter 2 verified is
supported by the source's own error analysis (`ζ = Cn`, per-`|M⟩` error `≤ C·p_ph`, overhead
`Cn/k`, `p_th ≥ liminf 1/(C·2^{…})`). Present `min_B N_CCZ(B) = 34` as the exact answer to the
literal question, and **state explicitly that the source itself nominates the exhaustive search
as the available route** — do not repeat "this is literally the number Open Question 3 asks
for". Both refuters flagged the current framing; a QIP committee will too.

**Close, in priority order:**
1. **Any rigorous lower bound on `C_min(10)`** (Obstruction O3). This is the single
   highest-value missing piece: even `C_min(10) ≥ 10` turns the paper from "a search" into "a
   theorem with a matching search". Routes already tried and known too weak: the
   isotropic-subspace bound gives only `r ≥ 2` (because `F_32` is totally `D`-isotropic — refuter
   1 confirmed `Tr_{F_1024/F_32}(y) = y + y^{32} = 0`), and the counting bound is **invalid** for
   a named form (both refuters). Try instead: catalecticant / substitution-method rank lower
   bounds for symmetric cubic forms over `F_2`, or exploit the confirmed identity
   `3·N_CCZ(B) = Σ_{i<j} wt_B(z_{ij})` with the explicit `z_{ij}` closed form plus a character-sum
   estimate on those weights.
2. **Claim 6, `N_CCZ(B) ≡ s (mod 4)`** — the paper's would-be theoretical centrepiece. Two hard
   constraints from the refutations that must shape any attempt: it is **false at `s = 2, 3`**
   (`N_CCZ = 0, 1`), so any proof must genuinely consume `s ≥ 5` and cannot be formal; and the
   congruence is *not* a general fact about symmetric trilinear forms and the orthogonal group
   (O1's transvection counterexample is correct), so the proof must use `f = tr(x^7)`
   specifically. **Delete O1's "most promising reformulation"**: refuter 2 showed the mod-2 chain
   collapses to `N_CCZ ≡ 3N_CCZ (mod 2)`, a tautology carrying zero information. Only the mod-12
   statement `3N_CCZ = Σ_{i<j} wt_B(z_{ij})` has content.
3. **A general-`s` construction from Claim 5** (tensor-product self-dual bases) with an explicit
   `N_CCZ = O(s²)` upper bound — the audition's own assessment and mine agree this is the most
   promising route to a general-`s` theorem, and it is medium difficulty, not hard.
4. **Housekeeping (half a day, all named by refuters).** Fix `6 820 156 → 6 820 166`. Fix the
   `s = 11` column header "self-dual minimum (**exact**)" — the branch-and-bound never terminated
   (`bnb_s11.txt` is 0 bytes), so it is `≤ 47`. Drop the claim that cross-checks #3 and #5 are
   independent (the alternate field polynomial is a guaranteed pass by isomorphism; `step10_bnb`
   shares every common-mode failure with `step3`) — the honest count is three independent checks,
   which is still plenty. Either fix `step11_gl_search.py` (it uses the *same* numeric seed as
   `step12`, returns `cur` rather than the best value, and saves no output) or delete the
   "independently reproduced" sentence; refuter 1's different-seed rerun of `step12` supplies the
   missing evidence and should be cited instead. Add refuter 2's argument that the extra CNOT
   circuit keeps errors inside the `s` qubits of a single qudit — hence remains a single-qudit
   error, the unit the code corrects — so "can only help the threshold" is *earned*, not
   asserted. Replace `polys[14]` (reducible: `x^14+x^5+x^3+1` has root 1) and its guard with a
   real irreducibility test before anyone pushes to `s = 14`. Re-run openness with a real web
   sweep.

**Target theorem.** *`min_B N_CCZ(B) = 34` over all 6 684 672 self-dual bases of `F_1024/F_2`
(exact, exhaustive, with a hand-checkable explicit optimal basis), versus the value 70 exhibited
in arXiv:2408.07764; and `C_min(10) ≤ 16`, i.e. `|U₁₀⟩` can be prepared from 16 `|CCZ⟩` states
plus Cliffords — a 4.375× reduction in the CCZ conversion overhead of the only known
constant-overhead magic-state-distillation protocol, and a matching factor in its threshold
lower bound. Self-dual normal bases, the natural algebraic candidates, are provably not optimal
(`10 | N_CCZ` for any of them, excluding 34).* **Stretch:** `N_CCZ(B) ≡ s (mod 4)` for all
`s ≥ 5`, and a lower bound `C_min(s) = Ω(s)`.

**Submittable fallback if the full target fails.** It already exists and is certified: Claims
1–5, 7, 8 plus the `s ≤ 11` table plus Claim 6 stated as a conjecture. That is an honest,
complete, machine-checkable short paper answering the `F_1024` half of a *Nature Physics* open
question and delivering a 4.4× constant-factor improvement to a live protocol. If neither the
lower bound nor Claim 6 closes, ship it as-is rather than stretching the framing — the framing
is precisely what both refuters attacked.

---

## 5. Reserves

**No promotion is required this round:** three auditions produced viable candidates, comfortably
above the "fewer than 2" trigger.

One contingency is worth recording. The portfolio has lost its **PC-alignment / entropy** slot:
`shannon-entropy-1` is dead by a rigorous counterexample, and no survivor is entropy-flavoured
(the three survivors are Gibbs-sampling algorithmics, fermionic magic, and qLDPC/FT). If
`gibbs-mixing-3`'s day-1 openness check fails — the one scenario that would drop the portfolio
to two — the designated replacement is **R3, `shannon-entropy-4`** (extended vs non-extended
sandwiched Rényi radius, arXiv:2407.13728): `ten_page_fit = 10`, `tractability = 8`, a
finite-dimensional convex-optimisation comparison settleable by Sion minimax plus Moreau
decomposition, with a computable `r = 3` qutrit test case, sitting squarely in chair Fawzi's and
general chair Tomamichel's area — and, uniquely on the board, **essentially zero scoop risk**
(two years old, nine citing papers, nobody has looked). R2 (`learning-5`) is the second
contingency and would additionally restore coverage of the largest topic by volume, which
`learning-10`'s death vacated.
