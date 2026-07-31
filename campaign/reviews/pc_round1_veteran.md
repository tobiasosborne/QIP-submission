# QIP 2027 — Programme Committee review (round 1)

**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum Glauber dynamics*
**Files reviewed:** `campaign/paper/main.tex`, `main.pdf` (17 pp., A4), `figures/*`, `references.bib`
**Reviewer persona:** veteran generalist PC member
**Score:** 0 (borderline)  **Confidence:** 4

---

## 1. Summary of the claims, in my own words

Gilyén–Chen–Doriguello–Kastoryano (GCDK, arXiv:2405.20322) build coherent quantum Glauber
samplers. Deep in their Appendix A they need a bound on the composite Schur-multiplier map
`A ↦ S_c[(S⁻[A])† S⁻[A]]`; they prove it only up to an unspecified `O(·)` (their Lemma 6) and
then write, verbatim, that they conjecture the tight constant is ½.

This submission proves that conjecture and settles it sharply. Concretely:

1. **Theorem 1.** For every Hermitian `H ∈ C^{d×d}` and every `A`,
   `‖S_c[(S⁻[A])† S⁻[A]]‖ ≤ ½‖A†A‖`, strictly for `A ≠ 0`.
2. **Theorem 2.** ½ is optimal for every `d ≥ 2` and is never attained; in `d = 1` the sharp
   constant is `1/8`. **Theorem 3** is the rectangular / two-Hamiltonian version.
3. The proof is three classical ingredients: (i) the Cauchy kernel `[1/(x_i+x_j)]` is PSD, so
   `Γ_ij = 2√(x_i x_j)/(x_i+x_j)` is a Gram matrix with **unit diagonal**; (ii) a one-line
   *Pick identity* `[(1−m_i m_j)Γ_ij] = Δ(J + λC)Δ` with `m_i = x_i/(x_i+λ)`, which is exactly the
   Nevanlinna–Pick positivity criterion for the relevant contraction; (iii) the Schur product
   theorem, which converts the unit diagonal into ½. A second, `L²(0,∞)`-resolvent proof is in
   Appendix A.
4. **Theorem 4.** Plugging Theorem 1 into GCDK's own two-step argument makes their discriminant
   corollary explicit: `‖𝔇‖ ≤ ¼‖𝔗‖ + ‖T†[I]‖`, with the ½ inside optimal. The authors are
   emphatic (correctly) that only the ½ is theirs.
5. Section 5.2 reconstructs the constant hidden inside GCDK's `O(·)` — five defensible readings,
   giving ≈650–1250 — and observes that under every reading the "constant-free" published bound is
   quantitatively worse than the *elementary* `Θ(log β‖H‖)` estimate it was designed to beat, for
   any `β‖H‖` below `e^{4065}`–`e^{7809}`. The claimed headline is therefore not "10³ improvement"
   but "first `β‖H‖`-independent bound that is also quantitatively useful".
6. A long and, to the authors' credit, unusually honest **certificate/circuit** discussion:
   Theorem 4 upper-bounds `‖𝔇‖`; it exhibits no block-encoding at that subnormalisation;
   Proposition L shows the natural LCU family provably cannot produce one; amplification does not
   rescue it. Section 5.5 concedes that the walk-free route of Leng–Jiang–Lin (arXiv:2604.22996)
   does not contain `‖𝔇‖` at all, so the results say nothing about it.
7. **Theorems 8–9.** ½ is Glauber-specific: for Metropolis weights the Pick matrix is indefinite
   already at `d = 2`, and there is an exact `2×2` witness with
   `‖S_c[D]‖ = 49/128 + 3√1649/640 ≈ 0.5732 > ½`.
8. Two open problems that I think are the most interesting thing in the paper: the sharp
   Metropolis constant, and *which detailed-balance weights admit ½* — a self-contained
   Nevanlinna–Pick-flavoured classification question.

---

## 2. Evaluation

### 2.1 Correctness — I believe it, and I checked a lot of it myself

I did not take the mathematics on trust. What I personally verified:

* **The Pick identity (eq. 8)** — verified symbolically in sympy for free positive symbols
  `x₁,…,x₄, λ`: `simplify(P − Δ(J+λC)Δ) = 0` exactly. Given `C ⪰ 0` (standard) and `J ⪰ 0`, the
  rest of Lemma 2 is immediate. The strictness argument via distinct nodes is correct as written.
* **Theorem 1 numerically** — 120 000 random `(H, A)` instances, `d ∈ {2,3,4,5,6,8}`, energy
  spreads over four decades: largest ratio observed **0.49720**, never above ½. Independent of the
  authors' code.
* **Theorem 2's extremal family** — `r(T) = ½e^T/(1+e^{T/2})²`. At 60 digits (mpmath) the deficits
  are `6.67·10⁻³, 1.39·10⁻¹¹, 1.93·10⁻²², 3.72·10⁻⁴⁴` at `T = 10,50,100,200`, matching the paper's
  Section 4 sentence digit for digit. `r(0) = 1/8 = κ(1)` ✓.
* **Theorem 9 (the Metropolis witness)** — reproduced in exact rational/surd arithmetic:
  `S^M[A]`, `D = [[17/32,−3/8],[−3/8,1]]`, `S_c[D] = [[17/64,−3/20],[−3/20,1/2]]`, trace `49/64`,
  determinant `353/3200`, top eigenvalue exactly `49/128 + 3√1649/640 = 0.5731619422273152…`.
  Every stated quantity is right.
* **Theorem 8** — the `Q` matrices for `x = (2,½)`, `λ ∈ {2,1}` and their determinants `−9/25`,
  `−4/25` are correct.
* **Theorem 6 / the lattice model** — I built `𝔗_a = σx⊗σx − σy⊗σy + σz⊗σz` and confirmed
  spectrum `{3,−1,−1,−1}` and `𝔗_a = 4|Ω⟩⟨Ω| − I`; built the full `β = 0` discriminant for
  `n = 1,…,4` and confirmed `‖𝔇‖ = n` exactly and top eigenvalue `0` ✓, against the certificate
  `3.75n` ✓.
* **All the arithmetic in §5.2, §5.3, §6 and App. B** — `INNER = 46.306` ✓; the five readings
  `C_pub = 647.90, 721.82, 764.85, 960.89, 1243.68` ✓ (I reimplemented the `OUTER` sum);
  `L = 5.3976` and `L_impl = 8.6515` at `β‖H‖ = 10⁶, ε = 10⁻⁶` ✓; `19.19n` and `28.95n` ✓;
  `3/8 + L/2 ∈ {0.985, 1.975, 3.074, 4.173, 5.273}` ✓; crossings at `ln(1+β‖H‖) = 4065 (R0)`,
  `6032 (R2)`, `7809 (R4)`.
* **Table 1** — I reimplemented GCDK's `Ω(log d)` witness (integer ladder `H`, antisymmetric
  `A_{ij} = 1/(i−j)`) from scratch and reproduced **all five rows** to all three printed digits:
  `(0.520, 0.271, 0.110, 0.132)`, `(1.247, 1.554, 0.444, 0.167)`, `(1.634, 2.670, 0.513, 0.160)`,
  `(1.338, 1.789, 0.451, 0.240)`, `(2.052, 4.209, 0.580, 0.158)`. My first, naive implementation
  overflowed at `d = 1025`, scale 4 exactly where the paper warns it would; the overflow-free
  formulation (`1/(1+e^{ν/2})`, `1/(2cosh(ν/4))`, never forming `x_i`) reproduces the row.
* **The attributions to GCDK** — I downloaded arXiv:2405.20322 and read the relevant appendix.
  The conjecture is quoted **verbatim** and is exactly the sentence following their Lemma 6;
  Corollary 4 is `‖𝔇‖ = O(‖𝔗‖+‖T†[I]‖)`; the identity the paper calls `eq:ScD` matches GCDK's
  displayed `S_c[D] = ½S_c[A†A] + ½S_c[S[A†]A] − ½S_c[A†S[A]] − ½S_c[A†]S_c[A]`; the
  "might be as large as `log(‖H‖)‖A‖`" remark is real and in context; their Proposition 5 does give
  `‖S^±‖_{∞→∞} ≤ 1 + (1/π)ln(1+‖H‖/2)`; their Corollary 3 gives
  `‖S^{[f̂]}‖ ≤ 1 + min((1/π)ln(1+‖H‖), ⌈log₂ d⌉)`; their Proposition 4 is the `Ω(log d)` witness;
  and the Metropolis remark ("*a similar argument shows the same result for the Metropolis
  variant*") is quoted accurately. **No misattribution found.** I also checked
  arXiv:2604.22996 (Leng–Jiang–Lin): title, authors, the `O(√(J/Δ)log(1/ε))` query count and the
  "*we assume that the relevant individual block-encodings have been rescaled to unit
  subnormalization*" assumption are all as the submission describes, so §5.5's criticism is fair.

I found **no mathematical error**. The theorem is true, the sharpness is true, the witness is
true, and the downstream corollary follows. This is a well-built, unusually well-verified paper,
and Appendix C is the most complete verification record I have seen in a QIP submission.

### 2.2 Significance — the problem

Here is where my enthusiasm stops. Strip away the careful hedging and ask what a QIP audience
takes home:

* A constant in an **appendix lemma** of one paper goes from an unspecified `O(·)` to the optimal ½.
* By the submission's own accounting (§6, "What this does not give"), **exactly one numbered
  statement** of GCDK carries this constant, plus one informal remark. The discrete-time gap
  theorem is untouched. The mixing-time results are untouched (they run through
  Michalakis–Zwolak). There is no mixing-time improvement.
* The improvement is a **certificate, not a circuit**. Proposition L proves that the natural LCU
  family cannot realise it, and amplification provably cannot buy it back. So no algorithm anyone
  can write down today gets faster by one query.
* The advertised "factor of order 10³" is measured against **the submission's own reconstruction of
  a constant GCDK never claimed**. Against the honest comparator — the elementary term-by-term
  bound that GCDK themselves point at — the gain on the lattice model is `5.1×` or `7.7×`, and
  asymptotically `Θ(n log n) → Θ(n)` in `α/Δ`. That is a log factor in a quantity that appears in
  no implemented route.
* And the *live* direction in this area right now is precisely the walk-free one
  (Leng–Jiang–Lin; Fang–Lu–Tong–Zhao), whose cost does not contain `‖𝔇‖` at all. §5.5 says so, in
  the authors' own words: "*our results say nothing about the cost of the walk-free route*."

I want to be fair: the authors are painfully aware of all of this and say every word of it out
loud. I respect that enormously — it is the opposite of the overclaiming I usually complain about.
But candour about a small result does not make it a large one, and a QIP talk slot is 25 minutes
of the community's collective attention.

The genuinely significant thing in this paper is **not** the constant. It is the observation that
the whole question is a **Nevanlinna–Pick positivity criterion on the detailed-balance weight**,
and that this criterion is exactly where Glauber and Metropolis diverge. Open Problem 2 —
characterise the weights `√γ(ν) = f̃(e^{ν/2})` for which `[(1 − f̃(λ/x_i)f̃(λ/x_j))Γ_ij] ⪰ 0` — is a
clean, self-contained question whose answer would tell sampler designers something before they
write a circuit. *That* is the talk I would want to hear. It is currently the third-to-last
paragraph of the paper.

### 2.3 Novelty

The theorem is new (it resolves a stated open conjecture). The proof technique — importing a Pick
criterion into a quantum-algorithms constant — is a genuine and pleasing import, and the direction
of import is the useful one. The Metropolis dichotomy is new and clean. Section 5.2 (five readings
of somebody else's `O(·)`) is not research; it is bibliographic forensics, and it is the longest
single argument in the body.

### 2.4 Clarity

Mixed, and this is fixable.

**Good:** the setup is short and the "dictionary" `(S⁻[M])_ij = x_j/(x_i+x_j) M_ij` is exactly the
right way to present this. The one-page proof genuinely is one page and genuinely is readable.

**Bad:**

* The **abstract does not survive contact with a tired reader**. Seventeen lines, three em-dash
  parentheticals, a hedge inside a hedge ("*the published constant, our reconstruction of an `O(·)`
  they never claimed, is ≈650–1250*"), and a telegraphic clause ("*for all `H=H†`, `A`, strictly for
  `A≠0`*") that is not a sentence. A PC member skimming 250 abstracts will not extract the result.
* The **first page is not readable by a broad quantum-information audience**. The Introduction
  assumes the reader already knows what `S_c`, `S⁻`, the discriminant matrix, the Bohr
  decomposition, subnormalisation and block-encodings are, and it is largely a set of disclaimers
  about what the result does not do. QIP explicitly asks for an intro a non-specialist can read;
  this is not it.
* Every claim is chased by a scope warning, sometimes in a boxed quote, sometimes twice
  ("*stated here and repeated with every downstream claim*"). The intent is honourable; the effect
  is that the reader loses the thread of what *is* being claimed.
* The manual theorem tags — "Proposition N", "Proposition N′", "Proposition L", "Lemma 1′" —
  interleaved with numbered Theorems 1–9 make cross-referencing genuinely confusing, and the source
  comment admits they exist "so that the numbering of this paper agrees with the source notes".
  Submitted papers should be numbered for their readers, not for the authors' notes.

**Figures.** Four figures, of which two earn their space and two do not.
Fig. 3 (certified window) is the money figure and is well made. Fig. 4 (Glauber vs Metropolis) is
informative and honestly annotated ("optimiser convergence, not statistics" — good). Fig. 1(b) (the
`λ_min` of the Pick matrix crossing zero for Metropolis) is the single best picture in the paper and
should be promoted into the body. But Fig. 1(a) plots three elementary closed-form filters, and
**Fig. 2 spends a full-width figure plotting `r(T) = ½e^T/(1+e^{T/2})²` and its deficit** — a
monotone one-line function whose four relevant values are already printed in the text. Fig. 2 does
not earn its space.

**Citation practice — this is my biggest formal complaint.** The paper cites GCDK roughly twenty
times by *LaTeX source line number*: "`[11, main.tex l. 2170]`", "l. 2180–2182", "l. 1936–1938",
"l. 1971", "l. 1401", "l. 1091", "l. 588–605", "l. 690–696". No reader of the published PDF can
follow a single one of these without downloading and recompiling the source, and they will rot the
moment GCDK post v3. I checked: **every one of them has a perfectly good numbered anchor.** The
conjecture is the sentence following **Lemma 6**; the discriminant corollary is **Corollary 4**;
the `Ω(log d)` witness is **Proposition 4**; the `‖S^±‖_{∞→∞}` bound is **Proposition 5**; the
implementable-`S` theorem is **Theorem 5**; the concrete `∞→∞` bounds are **Corollary 3**; the
`S_c[D]` identity is displayed in the discussion of **Theorem 5** / §4.2.1. There is no excuse for
line numbers.

### 2.5 Fit and timing for QIP 2027

Topic fit is good: quantum Gibbs samplers are unambiguously a QIP-2027 topic, and a sharp constant
in a named conjecture is a legitimate QIP result type. Timing is the awkward part — the
subnormalisation of `𝔇` is the quantity the field started routing *around* in 2026. The paper
knows this and says so. As a **talk**, I think it is thin. As a **poster**, or as a short talk in a
session on structural results for Gibbs samplers, it would be a good addition, and the Pick-criterion
framing could genuinely seed follow-up work.

---

## 3. REQUIRED changes

These are all editorial/consistency/attribution. I do **not** believe the mathematics is wrong.

1. **Fix the R0/R2/R4 inconsistency — the same paragraph uses two different brackets.** The
   abstract says the published constant "*never beats the elementary `Θ(log β‖H‖)` bound below
   `β‖H‖ ≈ e^{4070}–e^{6032}`*" and §5.2 says "*only when `ln(1+β‖H‖) > 4.07·10³` (reading R0) or
   `> 6.03·10³` (R2)*". But the quoted bracket `C_pub ≈ 650–1250` runs R0→**R4**, and I compute the
   R4 crossing at `ln(1+β‖H‖) = 7809`, not 6032. Likewise §6 says "*the reconstructed published
   certificate `3.89·10³ n` (reading R0) to `5.77·10³ n` (R2), i.e. `Δ/‖𝔇‖ ≥ 1/(7.78·10³ n)` down
   to `1/(1.15·10⁴ n)`*" — but three lines later the same paragraph says the improvement is a
   "*factor `1.04–1.99·10³`*", and `1.99·10³` is `7462.8/3.75`, i.e. **R4**, and Fig. 3's own
   annotations say `(3.9–7.5)·10³ n` and `1/((7.8–14.9)·10³ n)`, i.e. **also R4**. So the text and
   its own figure contradict each other. Pick one convention (I suggest: quote R0–R4 everywhere,
   since that is what "650–1250" already means) and propagate it through the abstract, §5.2, §6 and
   the Fig. 3 caption and annotations.

2. **Replace every LaTeX-source line-number citation to GCDK with the numbered statement.** Quoted
   offenders: "`\hfill\citep[\texttt{main.tex} l.\,2170]{gilyen2024GlauberMetropolis}`" (→ the
   sentence following their Lemma 6); "`the corollary at l.\,2172`" (→ their Corollary 4);
   "`\GCDK's step at l.\,2180--2182`"; "`their dilation at l.\,2184`"; "`l.\,1936--1938`"
   (→ their Proposition 4); "`\texttt{prop:TruncatedIntegral}, l.\,1971`" (→ their Proposition 5);
   "`(l.\,1401)`"; "`(l.\,1091)`"; "`(l.\,588--605)`"; "`(l.\,690--696)`";
   "`\texttt{thm:SSOStrength} (l.\,1949\,ff.)`". Also drop the internal label names
   (`eq:ScD`, `cor:concreteBounds`, `thm:SImp`, `sec:coherentDynDisc`) in favour of the public
   numbering — these are GCDK's private labels and mean nothing to a reader. Footnote 1
   ("*Line numbers throughout refer to the LaTeX source of arXiv:2405.20322v2*") then goes away.

3. **Reconcile the two Metropolis Pick-failure counts.** §7 body: "*fails to be positive
   semidefinite in `1207` of `2000` random node sets*". Fig. 1 caption: "*In this figure's own sweep
   of `2000` random three-node sets the Metropolis Pick matrix fails to be positive semidefinite
   `1151` times*". Either say explicitly that these are two different experiments (and how they
   differ), or make them one number.

4. **Reconcile the two ranges quoted for the same table.** §5.3: "*the quantity Theorem 1 controls
   stays flat at `0.13`–`0.24`*". Appendix C: "*the quantity Theorem 1 controls stays flat at
   `0.09`–`0.24`*". Table 1's target column runs `0.132`–`0.240` (I recomputed every entry
   independently); `0.09` appears nowhere in the table. Fix.

5. **Rewrite the abstract for a QIP reader.** Specifically: (a) delete or qualify "*the first bound
   on `‖𝔇‖` at once `β‖H‖`-independent and quantitatively useful*" — "quantitatively useful" is
   defined by the authors in §5.2 and "first" is unverifiable by a reader; the same phrase recurs in
   §1 "Results" and should be fixed in both places. (b) Move the `C_pub ≈ 650–1250` reconstruction
   out of the abstract entirely: it is a claim about a number the cited authors never wrote, and in
   an abstract it reads as a comparison against a straw man. (c) Repair
   "*for all `H=H†`, `A`, strictly for `A≠0`*" into a sentence.

6. **Rewrite the first page so a non-specialist can read it.** As submitted, paragraph 1 of §1 uses
   `𝔇`, `S_c`, `S⁻`, "subnormalisation of a block-encoding" and the Bohr decomposition before any
   of them is defined, and the "Results" paragraph is mostly disclaimers. QIP asks for a
   broad-audience opening; give one or two sentences of plain English on *what a discriminant matrix
   is and why its norm is the thing that costs queries* before the machinery starts.

7. **Fix the submission format.** The file is a single 17-page article (11 pp. body + 2 pp.
   references + 4 pp. appendices) with no separation between a short extended abstract and the
   technical version, and the author block reads "`[anonymized for review]`". QIP review is not
   double-blind. Supply author names and affiliations, and split the submission into the extended
   abstract plus a full technical version (or an arXiv link) as the CFP requires. While you are in
   there, strip the internal build comments from the top of `main.tex` — "*Single source of
   mathematical truth: campaign/attempts/gibbs-mixing-3/final_v2.md*" and "*so that the numbering of
   this paper agrees with the source notes*" should not ship.

8. **Name the `Ω(log d)` witness correctly.** §5.3 and Table 1 call it "*the Kwapień matrix
   `1/(i-j)`*" citing `kwapien1970MainTriangleProjection`, which is **Kwapień and Pełczyński**.
   GCDK's Proposition 4 uses the *antisymmetric* `A = Σ_{i<j} (|i⟩⟨j| − |j⟩⟨i|)/(i−j)` with
   `‖A‖ ≤ π` on the ladder `H = Σ_{k=−2ⁿ}^{2ⁿ} k|k⟩⟨k|`. State which matrix you actually evaluated
   (I reproduced your numbers with the antisymmetric one, so presumably that), credit both authors,
   and say explicitly that the "scale" column rescales GCDK's integer energies — GCDK's own
   statement is at unit scale.

---

## 4. Optional suggestions

1. **Lead with the Pick criterion, not with the constant.** The title and abstract sell "½". The
   memorable content is "*whether a detailed-balance acceptance rule carries a constant-factor-optimal
   discriminant bound is a Nevanlinna–Pick positivity condition on its weight, and Glauber passes
   while Metropolis fails*". Retitle around that and Open Problem 2 becomes the natural climax
   rather than an afterthought.

2. **Cut §5.2 to a third of its length and move the five readings to an appendix.** Reconstructing
   somebody else's unstated constant to a spread factor of 1.92 is careful work, but it is not a
   contribution, it is the longest argument in the body, and — however scrupulously hedged — it
   reads as adversarial towards GCDK. Keep the one sentence that matters (the published `O(·)` is
   asymptotic only and never beats the elementary bound in any physical regime) and the honest
   comparator (`5.1×`/`7.7×` over route (N)).

3. **Drop Figure 2.** Its content is `r(T) = ½e^T/(1+e^{T/2})²` and its deficit; the four deficit
   values are already in the §4 text and are more useful there. Promote Fig. 1(b) into the body next
   to Lemma 2 — it is the one picture that explains the whole paper.

4. **Delete "That sentence is still there."** and similar asides ("*which is evidently a typo*").
   They add nothing and set an unnecessarily forensic tone toward a paper you otherwise treat
   scrupulously.

5. **Prune the bibliography.** 62 entries, of which 29 are never cited (Davies I & II, Hastings,
   Kastoryano–Brandão, the Bardet et al. pair, Bhatia, Paulsen, Levin–Peres, …). BibTeX hides this
   in the PDF, but a reader who opens `references.bib` sees a padded file, and the one sentence of
   §1 that cites twelve papers at once as scenery does not engage with any of them.

6. **Consolidate the scope warnings.** One clearly-marked "Scope" box in §5.3, referenced by name
   thereafter, would carry the same honesty at a third of the word count and would let the results
   breathe.

7. **Give the reader one number to remember.** Somewhere on page 1 there should be a single
   sentence of the form "on GCDK's own lattice model the certified `α/Δ` drops from `X` to `Y`",
   with `X` the elementary bound (the honest comparator), not the reconstructed one.

---

## 5. Verdict

Would I fight for this talk? **No — but I would not fight against it either.**

This is a correct, elegant, scrupulously honest and exceptionally well-verified paper. I checked
the Pick identity symbolically, the theorem numerically over `10⁵` instances, the Metropolis witness
in exact arithmetic, the lattice model by exact diagonalisation, all four figure-and-text constants,
four of five rows of Table 1 by independent reimplementation, and every attribution against the
actual GCDK source. Everything holds up. The authors even anticipated my objections and wrote them
into their own paper, which is more than I can say for most submissions I read.

But the result is a sharp constant in an appendix lemma, whose only downstream consequence is a
better *certificate* for a quantity that — the paper concedes — no constructible circuit attains,
that leaves the gap and mixing-time results untouched, and that the field's most active current
direction routes around entirely. Against the honest comparator the win is a factor of 5–8 and a
log. The "10³" in the abstract is against a number the cited authors never claimed, and if that
framing survives to the camera-ready I will be much less charitable.

What keeps this above water for me is the Pick criterion. The import of a Nevanlinna–Pick
positivity condition into a quantum-sampler constant is a real idea, it explains rather than merely
proves, and the classification question it opens is the kind of thing that could produce three
follow-up papers. If the authors restructure around that — Pick criterion first, constant second,
constant-reconstruction to an appendix — this becomes a paper I would happily see in a session, and
I would move to +1.

As submitted: **borderline. Score 0, confidence 4.** I would vote poster/short talk, and I would
not object if a colleague who cares more about Gibbs-sampler constants than I do argued it up to a
short slot.
