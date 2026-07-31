# QIP 2027 — Programme Committee review (round 2)

**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent
quantum Glauber dynamics*
**Reviewer:** veteran generalist PC member
**Round:** 2 (revision of a round-1 MINOR REVISION decision; response letter
`response_round1.md` consulted only to check that the revisions are real)
**Score:** **0** (borderline) — **Confidence: 4**

---

## 1. What the paper claims, in my own words

Gilyén–Chen–Doriguello–Kastoryano (GCDK, arXiv:2405.20322) build coherent quantum Glauber and
Metropolis samplers. In an appendix they prove a lemma bounding the norm of the composite map
`A ↦ S_c[(S⁻[A])† S⁻[A]]` by `O(‖A†A‖)`, and immediately afterwards conjecture that the
constant is `½`. This paper:

1. **Proves the conjecture** (Thm 1): `‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖` for every Hermitian `H`
   and every `A`, strictly for `A ≠ 0`. The proof is one page. In the coordinates
   `x_i = e^{E_i/2}` the two maps are Schur multipliers `x_j/(x_i+x_j)` and
   `√(x_i x_j)/(x_i+x_j)`. Three classical facts do everything: the Cauchy matrix
   `1/(x_i+x_j)` is PSD, so `Γ_ij = 2√(x_i x_j)/(x_i+x_j)` is a Gram matrix with unit diagonal;
   the Pick identity `[(1−m_i m_j)Γ_ij] = Δ(J+λC)Δ ⪰ 0` for `m_i = x_i/(x_i+λ)`; and Schur's
   product theorem, which converts the unit diagonal into exactly `½`.
2. **Proves `½` is optimal and never attained** for every `d ≥ 2` (Thm 2), with `κ(1) = 1/8`
   attained; and gives the rectangular/two-Hamiltonian form needed for Stinespring dilations
   (Thm 3).
3. **Carries the constant downstream** (Thm 4): `‖𝔇‖ ≤ ¼‖𝕋‖ + ‖𝒯†[I]‖`, where both steps of
   the proof are GCDK's own and only the `½` is new. Section 5.2 compares three certificates —
   the elementary term-by-term estimate (N), a reconstruction of GCDK's `O(·)` (G), and the new
   optimal one (T) — and argues that (G) is never quantitatively better than (N) in any
   physical regime, so the defensible headline is "β‖H‖-independent *and* never worse than the
   elementary estimate", not "10³ → 1".
4. **Draws a certificate/circuit boundary** (§5.3): Thm 4 upper-bounds `‖𝔇‖`; it exhibits no
   block-encoding at that subnormalisation, and Prop 8 shows a precisely defined family `F` of
   time-average LCU circuits cannot produce one, because the gain is a cancellation *inside*
   `S_c` and an LCU only ever adds subnormalisations. Amplification costs `Θ(α′/α)`, which
   cancels the gain exactly.
5. **Positions honestly against the walk-free route** (§5.5): Leng–Jiang–Lin (arXiv:2604.22996)
   prepare `|√ρ⟩` in `O(√(J/Δ))` queries without ever block-encoding `𝔇`, so on the lattice
   model they are quadratically ahead of the `α/Δ = Θ(n)` certified here.
6. **Shows `½` is Glauber-specific** (Thms 11–12): the Pick criterion fails for Metropolis
   weights already at `d = 2`, and an exact `2×2` witness gives `49/128 + 3√1649/640 ≈ 0.5732
   > ½`. Prop 13 characterises exactly which acceptance weights the argument covers: those
   whose symbol lies in the closed unit ball of `H^∞(𝔻)` in the cogenerator coordinate.

---

## 2. Evaluation

### 2.1 Correctness — I could not break it, and I tried

I re-derived essentially everything that is checkable. What I personally verified:

* **Pick identity (Lemma 2)** symbolically in sympy for `n = 2,3,4,5` with free positive
  symbols: `simplify(P − Δ(J+λC)Δ) = 0` in every case. Correct.
* **Theorem 1** by direct random search: `2·10⁴` random `(H,A)`, `d ≤ 6`, energy scales over
  four decades — maximum ratio `0.4830`. **Theorem 3** (rectangular) over 4000 random
  `(λ ∈ ℝ_+^m, x ∈ ℝ_+^n, A ∈ ℂ^{m×n})` with `λ, x` over 16 decades: maximum `0.4999975`,
  `G ⪰ 0` throughout.
* **Theorem 2** in 60-digit arithmetic on the extremal family: deficits
  `6.67·10⁻³, 1.39·10⁻¹¹, 1.93·10⁻²², 3.72·10⁻⁴⁴` at `T = 10, 50, 100, 200`. These are the
  paper's printed values to the digit.
* **Theorem 11** in exact rational arithmetic: `x = (2,½)`, `λ = 2` gives
  `Q = [[0,3/5],[3/5,15/8]]`, `det = −9/25`; `λ = 1` gives `[[0,2/5],[2/5,3/2]]`,
  `det = −4/25`. Both exactly as printed.
* **Theorem 12** in exact symbolic arithmetic from the dictionary: `D = [[17/32,−3/8],[−3/8,1]]`,
  `S_c[D] = [[17/64,−3/20],[−3/20,1/2]]`, `tr = 49/64`, `det = 353/3200`, top eigenvalue
  `49/128 + 3√1649/640 = 0.57316194222731518159…`. Every digit printed in the paper is right.
  I also reproduced the `(Ma)` supremum at `d = 2` numerically: `0.58422`, matching the
  `0.584 ± 0.000` in Fig. 3.
* **Table 2 (the Kwapień–Pełczyński sweep)**: I rebuilt it from scratch to `d = 1025`. All six
  rows reproduce, including `‖A‖ = 3.1309` (printed 3.131) and the round-2 scale-16 row
  (`2.132/4.547/0.593/0.088` against the printed `2.133/4.547/0.593/0.088`).
* **Open Problem 1's `c² = ∞` demonstration** at 300 digits: I get
  `1.926, 30.68, 1.014·10⁴, 9.626·10⁶` at `d = 4,8,12,16`, and a Glauber control of
  `0.9619, 0.9905, 0.9956, 0.9974`. Exactly the printed values.
* **The whole arithmetic chain of §5.2, §6 and App. B/C**: `L = ½ + ln(1+β‖H‖/2)/π`; the
  ladder `0.690, 1.614, 2.713, 3.813, 4.912`; `L_ε = 8.651`, `ε′ = 1.30·10⁻⁸`,
  `L_{ε′} = 10.035`; `17.03n`, `33.11n`, `3.75n`, `4.54×`, `8.83×`;
  `INNER = (1+(1+e^{1/4})/(2(1−e^{−1/4})))² = 37.980`; the five readings
  `531.4/592.0/627.3/788.1/1020.1`; the band `3.19–6.12·10³ n`; gains `0.85–1.63·10³`;
  crossovers `e^{3336}` and `e^{6406}`; the `INNER = 1` robustness value `C_pub ≈ 13.99`,
  crossover `e^{85}`; the `13%` Corollary-3 remark. **Every one of these reproduces.** I found
  no arithmetic error anywhere in the paper.
* **Theorem 10** by hand: `𝕋_a = σ_x⊗σ_x − σ_y⊗σ_y + σ_z⊗σ_z = 4|Ω⟩⟨Ω| − I`, spectrum
  `{3,−1,−1,−1}`; `𝔇 = ¼𝕋 − (3n/4)I`; `spec(𝔇) = [−n,0]`. Correct.
* **Attributions against the GCDK v2 source**, which I downloaded. Their theorem environments
  use independent counters, and by counting them: `lem:ADiscBound` **is** their Lemma 6; the
  discriminant corollary **is** their Corollary 4; `cor:concreteBounds` **is** their
  Corollary 3; the Kwapień witness **is** their Proposition 4; `prop:TruncatedIntegral` **is**
  their Proposition 5; `thm:SImp` **is** their Theorem 5; `thm:SSOStrength` **is** their
  Theorem 19. The conjecture quotation is verbatim and is indeed at l. 2170. The
  `¼‖𝕋‖` step (l. 2180–2182) and the dilation (l. 2184) are quoted accurately. The claim
  "exactly one numbered statement of GCDK depends on their Lemma 6 — their Corollary 4" is
  literally true: `\Cref{lem:ADiscBound}` occurs exactly twice in their source, at l. 2170 and
  inside Corollary 4's proof. The `§4.2.1` identity (their eq. `ScD`), the
  `log(‖H‖)‖A‖` remark, the `§6.2.1` depolarizing quotation, the Metropolis remark closing
  Lemma 6, the `Δ ≥ ½` gap bound and the `§1.8` Szegedy question are all where the paper says
  they are and say what the paper says they say. This is the most accurate set of
  cross-citations I have checked in a QIP submission.
* **Five random references** (Leng–Jiang–Lin 2604.22996; Fang–Lu–Tong–Zhao 2604.07214;
  Gamarnik–Kiani–Zlokapa 2411.04300; Bergamaschi–Chen 2510.08533; GCDK 2405.20322) verified via
  the arXiv API: all exist, titles/authors/dates correct, and the GCDK v2 date (23 Jan 2026) in
  footnote 1 is right. I additionally checked seven DOIs via Crossref (Nature Physics 22(7)
  1123–1127; PRL 136; Studia Math 34(1) 43–67; Math. Ann. 77 7–23; Crelle 140 1–28; CMP for
  Ding–Li–Lin; GSM 44). All correct.

**One genuine mathematical defect** — a hypothesis that is missing, not a wrong proof. See
required change 1. Theorem 4 itself is a triangle inequality and is unaffected.

I found nothing else wrong. Verification practice in this paper is exemplary and I say so
without qualification.

### 2.2 Significance — this is where I get grumpy

The paper is scrupulously honest, which is a virtue, and the honesty is also the problem: by
the paper's own accounting the result changes nothing anyone can run.

* The gain is a **certificate, not a circuit** (§5.3 box), and Prop 8 proves the natural circuit
  family does not realise it. Amplification "exactly cancels the gain".
* The **published bound it improves on (G) was never quantitatively useful anyway** — §5.2's
  own headline is that route (N), the elementary term-by-term estimate, beats route (G) below
  `β‖H‖ ≈ e^{85}` even granting GCDK a perfectly tight inner estimate. So the improvement
  actually available to a user is `17.03n → 3.75n`: a factor **4.5**, in a quantity that no
  known circuit achieves.
* The **quantity itself may be obsolete**: §5.5 concedes that Leng–Jiang–Lin (April 2026)
  prepare `|√ρ⟩` in `O(√(J/Δ))` without ever block-encoding `𝔇`, i.e. quadratically ahead in
  `n`, and that "our results say *nothing* about the cost of the walk-free route".
* **No mixing-time consequence, no gap consequence**: §6's last paragraph says GCDK's
  discrete-time gap theorem is untouched and their gap bounds never invoke the lemma.
* The **technical content is one page of 1911/1915 mathematics**. The paper says so itself
  ("that inequality is classical"), which is the right thing to do, and it correctly locates
  its own novelty in the *identification* plus the Schur step. But a PC has to price that.

What is genuinely valuable, and what I would build a talk around if I had to: (i) the sharpness
and non-attainment, which close the question rather than improve it; (ii) Prop 13, the
`H^∞`-ball characterisation of which acceptance weights admit this argument at all — this is
the one result with a life beyond GCDK's Corollary 4, since it tells a sampler designer,
before any circuit exists, whether a proposed acceptance rule can carry a constant-optimal
discriminant bound; (iii) the Glauber/Metropolis dichotomy with an exact witness. Items (ii)
and (iii) are, to my taste, more interesting than the titular `½`, and they are buried in §7.

### 2.3 Novelty

Real but narrow. Nobody has proved this conjecture (I checked: it is verbatim in the current
v2, and GCDK's Lemma 6 is still `O(·)`). The import from Nevanlinna–Pick interpolation is a
nice piece of taste rather than a new technique; the paper does not oversell it. Prop 13 is
"classical interpolation theory instantiated", as the paper says. Nothing here is claimed that
isn't delivered — the title/abstract/paper alignment is, unusually, exact.

### 2.4 Clarity — the weakest dimension

The mathematics is legible; the *paper* is not, for a QIP audience.

* The **first page is unreadable to a generalist**. By the end of paragraph 2 the reader has
  been handed discriminant, subnormalisation, block-encoding, Bohr decomposition, "Szegedy's
  object", coherent reweighing, uniform singular-value amplification and a three-way certificate
  taxonomy — and has not yet seen a single inequality in coordinates. The one display that
  would make the whole paper obvious to anyone — the two Schur multipliers `x_j/(x_i+x_j)` and
  `√(x_i x_j)/(x_i+x_j)` — does not appear until §2.
* The **prose reads like a response letter**, because that is what it grew out of. Paragraph
  headings include "Attribution, said out loud", "Technique, at its true altitude",
  "Consequence, and the one place we state it", "A scale-free comparison — a legitimate
  observation, and nothing more", "What is `Θ(n)`, and what is not", "What this does not give",
  "the honest headline", "*we do not adopt it, because it is a better argument constructed on
  GCDK's behalf*". The word "certificate" occurs 28 times. Every one of these is individually
  defensible; collectively they turn a clean 5-page result into a 12-page act of
  self-litigation and make the paper exhausting to read.
* **Abstract: 309 words, 16 typeset lines, eleven numbers**, including the exact surd
  `49/128 + 3√1649/640` and the multipliers `4.5×`/`8.8×` whose comparators are defined only in
  §5.2 and §6. This is not an abstract, it is a précis of the rebuttal.
* **Figures do not earn their space.** There are four; three are in the appendix; the body has
  one. Fig. 1(b) is *literally* Fig. 1(a) turned upside down — since `Δ ≥ ½` is a constant, the
  certified relative gap is `0.5 / (panel (a))`. Half of the body's only figure is a
  reciprocal. Fig. 3(b) is four data points and one horizontal line, i.e. one sentence. Fig. 4
  is a monotone curve and its exponential decay, corroborating a two-line closed form. The one
  panel that would genuinely help a reader — Fig. 2(b), `λ_min` of the Pick matrix, Glauber
  never negative vs Metropolis indefinite — is the one exiled to Appendix D.

### 2.5 Fit and timing for QIP 2027

Topic fit: good. Quantum Gibbs sampling is one of the two or three hottest areas in the field
and there will be a session for it. Timing: the conjecture is live and GCDK v2 is six months
old; it will not stay open forever with four active authors on it. Against that, the walk-free
routes of 2026 are already moving the community off the quantity this paper sharpens, and a
talk that ends with "the competing route is quadratically faster and does not use my theorem"
is a hard 25 minutes.

Would this be a strong talk? It could be a *charming* one — a one-page proof with a Pick matrix
on the board is exactly the kind of thing that plays well live. It will not be an important one.

---

## 3. REQUIRED changes

1. **§5.1 and Corollary 5 assert `𝔇 ⪯ 0` at a generality where it is false; add the missing
   hypothesis.** The offending line is in §5.1:

   > "be the continuous-time discriminant of [GCDK, §4.2.1 and the proof of Corollary 4] ---
   > equivalently, since `𝔇 ⪯ 0`, the negative of the frustration-free parent Hamiltonian of
   > `|√ρ⟩`"

   introduced by "Let `𝒯[·] = Σ_a A^a[·](A^a)† be completely positive". For a general CP map
   this is wrong: GCDK's detailed balance (their Theorem 8, `thm:CoherentRule`) requires **`𝒯`
   self-adjoint**, and without it neither `𝔇 ⪯ 0` nor `𝔇|√ρ⟩ = 0` holds. I checked: over 3000
   random CP maps with non-Hermitian Kraus operators (`d ≤ 7`, `≤ 6` Kraus), `𝔇` had a strictly
   positive eigenvalue in **2943** cases (largest `+2.35`) and `‖𝔇|√ρ⟩‖/‖ |√ρ⟩ ‖` was `0.27`
   on the first instance; with Hermitian Kraus operators, **0** violations and residual
   `1.1·10⁻¹⁶`. The fix is one clause — add "self-adjoint" to the hypothesis of §5.1 and of
   Corollary 5 (and to the corresponding abstract clause "whose negative is the
   frustration-free parent Hamiltonian of `|√ρ⟩`"). **Theorem 4 is unaffected**; it is a
   triangle inequality and needs no hypothesis. No new mathematics is required.

2. **Fix the wrong source line number in the §5.2 footnote.** The footnote reads

   > "its proof obtains the `‖S‖` bound one line earlier (l. 2021 of the v2 source)"

   The bound `‖S‖_{∞→∞} ≤ ½ + π⁻¹ln(1+‖H‖/2)` is at **l. 2017** of the v2 source; l. 2021 is
   `\begin{align*}` in the unrelated "Another smooth approximation" paragraph. The other three
   line numbers you give (2170, 2180–2182, 2184) are correct, which is precisely why this one
   matters: you have made line numbers a reproducibility claim, so they must all be right.

3. **Delete Fig. 1(b), or replace it with information.** Panel (b) is `Δ/‖𝔇‖` computed as
   `½ / (panel (a))`; since `Δ ≥ ½` is a constant, it contains no datum panel (a) does not.
   One clause in the caption ("divide by `Δ ≥ ½` to read this as a relative-gap bound") does
   the same work. Use the space for the Pick-matrix panel (currently Fig. 2(b)), which is the
   only picture in the submission that makes the proof visible. The same objection applies to
   Fig. 3(b) in Appendix D — four points against a horizontal line is a sentence, not a figure.

4. **Cut the abstract to ~150 words.** Specifically: drop the exact surd (`"an exact 2×2
   witness of value 49/128 + 3√1649/640 > ½"` → "an exact `2×2` witness above `½`"); drop
   `"by 4.5× over that elementary certificate and 8.8× over the only constructive one at
   β‖H‖ = 10⁶"` entirely, since neither comparator is defined until §5.2/§6; and do not put an
   asymptotic-in-`n` statement (`Θ(n log n) → Θ(n)`) and a numerical statement at fixed
   `β‖H‖ = 10⁶` in the same sentence — they are different comparisons and the juxtaposition
   reads as though the `4.5×` is the content of the `Θ(n log n) → Θ(n)`.

5. **Convert the self-litigation into ordinary declarative mathematics.** Replace the paragraph
   headings "Attribution, said out loud", "Technique, at its true altitude", "Consequence, and
   the one place we state it", "A scale-free comparison — a legitimate observation, and nothing
   more", "the honest headline" with neutral ones, and state the certificate/circuit scope
   **once** (the §5.3 box is the right place) rather than in §1, §5.3, §5.4, §6, Table 1's
   caption, Fig. 1's caption and the abstract. This is presentational, but at the current
   density it costs the paper roughly two pages and a great deal of the reader's goodwill.

6. **Put the theorem in coordinates on page 1.** Add to the "Results" paragraph the one display
   that makes the paper self-explanatory to a broad audience: in an eigenbasis of `H` with
   `x_i = e^{E_i/2}`, `(S⁻[M])_{ij} = x_j M_{ij}/(x_i+x_j)` and
   `(S_c[M])_{ij} = √(x_i x_j) M_{ij}/(x_i+x_j)`, so the theorem is a statement about two
   Cauchy-type Schur multipliers. Currently a reader must reach §2 before anything is concrete.

7. **The submission is not in submittable form.** `\author{[anonymized for review]}` and
   `\date{\today}` are placeholders, and QIP is not double-blind. A single 20-page article is
   also not the venue's format (extended abstract + full/technical version). I raised this in
   round 1 and the response letter defers it to "the owner"; it is not a scientific point, but
   the PDF as it stands cannot be uploaded, and the chair will need it resolved.

---

## 4. Optional suggestions

1. **Retitle for the programme.** "Half Measures" is a good talk title and a poor listing
   title — a reader scanning the QIP programme cannot tell what the paper is about. Something
   naming Pick matrices or the discriminant bound would serve the paper better; keep "Half
   Measures" for the slide.
2. **Lead §5.3 with Open Problem 3** (a construction meeting the certificate). It is the most
   interesting thing in the paper for an algorithms audience and currently arrives on p. 12.
3. **Promote Prop 13 and §7.1.** The `H^∞`-ball criterion is the result with the longest half
   life. Consider making it a co-headline in the abstract rather than a trailing clause, and
   giving the `ψ = 1−w²` vs `(1−w²)/2` discriminating example a displayed line — it is the
   cleanest illustration in the paper that this is a genuine `H^∞` condition and not a sup
   condition on `(−1,1)`. (I reproduced it: `λ_min` down to `−0.46` on random four-node sets
   for `1−w²`, identically `0` for `(1−w²)/2`.)
4. **Cite Titchmarsh for `‖A‖ ≤ π`** on the Kwapień–Pełczyński matrix, as GCDK do in their
   Proposition 4's proof, rather than only reporting the measured `3.131`.
5. **Bibliography polish:** the Ding–Li–Lin CMP entry can carry volume 406, issue 3, and the
   Rouzé–Stilck França–Alhambra PRL is 136(6) 060601. Everything else I checked is correct and
   complete.
6. **§6's "What is `Θ(n)`, and what is not"** is one of the best paragraphs in the paper and
   should not be a paragraph heading apologising for a previous version — state it as a
   proposition-adjacent remark and move on.

---

## 5. Verdict

I would not fight for this talk, and I would not block it.

Everything in this paper is right. I checked more of it than I check of most submissions —
symbolically, in exact rational arithmetic, in 300-digit floating point, and against the
downloaded source of the paper it is about — and I could not find a single wrong number, a
single misattribution, or a single reference that does not exist. The round-1 revisions are
real, not cosmetic: the `INNER` constant was genuinely recomputed from GCDK's own geometric
chain, the baseline `L` was genuinely tightened to the step inside their Proposition 5's proof
(making the comparison symmetric, which was the right call), the Kwapień scale-16 row is
present and reproduces, `η` is back inside the logarithm, the family `F` is now defined, the
`β = 0` theorem retreated to what is actually proved, and Prop 13 is a real addition. This is
what a revision should look like.

But my job is to ask whether a QIP audience should spend 25 minutes on it, and here the paper
argues against itself with unusual effectiveness. It settles a constant in an `O(·)` that gates
exactly one corollary of one paper; the bound it improves on was, by this paper's own §5.2,
never quantitatively better than a two-line elementary estimate; no circuit realises the gain
and the paper proves the natural family cannot; amplification cancels it; and a route published
three months before this submission is quadratically faster and never touches the quantity at
all. The mathematics that does the work is Pick 1915 and Schur 1911. What is left is a
beautifully executed, scrupulously honest, one-page theorem with a sharp constant and a pretty
dichotomy — a very good paper of a kind that QIP accepts when it has room and passes over when
it does not.

If the PC has slots, this is a pleasant talk and a credit to the programme's standards of
scholarship. If the PC is choosing between this and a result that changes what anyone can
compute, it should choose the other one.

**SCORE: 0** (borderline) — **CONFIDENCE: 4**
