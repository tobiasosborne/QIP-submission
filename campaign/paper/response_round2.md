# Response to the round-2 PC decision (MINOR REVISION)

**Paper:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum
Glauber dynamics* (`campaign/paper/main.tex` → `main.pdf`)
**Decision:** `campaign/reviews/pc_decision_round2.md` (consolidated items 1–14), from
`pc_round2_{it-chair,alg-chair,math-phys,ham-complexity,veteran}.md`
**Mathematical ground truth:** `campaign/attempts/gibbs-mixing-3/final_v2.md`. Nothing below
adds mathematics that is not either in that dossier, an instantiation of a fact already cited
from GCDK, or standard block-encoding bookkeeping with a citation. Where a required change
would have needed new mathematics we say so explicitly and rescope; those entries are marked
**RESCOPED**.

**Status of the bundle.** `latexmk -pdf main.tex` compiles with zero errors, zero warnings,
zero overfull/underfull boxes, zero undefined citations or references. Body = **12 pages**
(pp. 1–12), references pp. 13–14, appendices A–D pp. 15–20; 20 pages total. All four figures
render; all citations resolve. **No printed number changed** except the three the decision
required (items 7d, 7e).

New verification script for this round: `campaign/paper/round3/round3_checks.py` (+ `.out`).

---

## 1. Repair the "never worse than the elementary estimate" claim by naming its comparator — **DONE**

*(decision item 1; it-chair 1, alg-chair 2, math-phys R1, ham-complexity 3)*

The comparator is now **defined once**, as GCDK's published bound, and used at every claim
site. `prop:N` is **unchanged** (exact `L := ‖𝒮‖_{∞→∞}`), per decision §4.1, and **no
numerical threshold is pinned**, per §4.2.

| what was done | where |
|---|---|
| New display `L_pub := ½ + π⁻¹ln(1+β‖H‖/2) ≥ ½`, named "the comparator", with the one-line proof `3/8 + L_pub/2 ≥ 5/8 > ½` | `main.tex` §5.2, Eq. (11) and the paragraph introducing it |
| Abstract: "never worse than **GCDK's published form of** the elementary Θ(log β‖H‖) estimate" | abstract |
| §1: "never larger than **GCDK's published form of** the elementary Θ(log β‖H‖) estimate that their lemma exists to beat" | §1, "Results" |
| §5.2: "never worse than route (N) **as certified by Eq. (11)**" | §5.2, end of "Where route (G) sits" |
| Table 1 row (N) now reads `3/8 + L_pub/2, Eq. (11)`, and the caption says explicitly that row (N) is the comparator **and not `prop:N`'s exact `L`** | Table 1 + caption |
| The `0.690, 1.614, …` values are now labelled as the `L_pub` certificate | §5.2 |
| it-chair's added sentence, verbatim in substance: with the exact norm the elementary route is the **better** certificate at β‖H‖ = O(1); at β = 0, `L = 0` and route (N) certifies **3n** against Theorem 4's **3.75n**; consistent with Theorem 2 since ½ is approached only as β‖H‖ → ∞; and at β = 0 the truth is ⅛‖𝒯†[I]‖, so 3/8 is loose by 3× and ½ by 4× | §5.2, paragraph before Table 1 |

Arithmetic re-checked in `round3_checks.py` C4 (β = 0: route (N) = 3n, Theorem 4 = 3.75n,
truth n; `L_pub ≥ ½` ⇒ `3/8+L_pub/2 ≥ 5/8`).

## 2. Self-adjointness hypothesis, and frustration-freeness from the right premise — **DONE (all five sites + the decomposition)**

*(decision item 2; all five reviewers. Decision §6: "fixing four of five is worse than fixing
none")*

(a) The hypothesis is stated at **all five** sites:

1. **abstract** — "their discriminant 𝗗 — *for Hermitian jumps*, the negative of a parent
   Hamiltonian of |√ρ⟩, frustration-free with respect to the jump decomposition — obeys …
   *for every completely positive 𝒯*";
2. **§1 ¶1** — "…which, *when the jump operators are Hermitian*, annihilates the purification
   |√ρ⟩ and whose negative is then a parent Hamiltonian…";
3. **§5.1** — "The parent-Hamiltonian reading needs more: for *Hermitian* jumps (𝒯
   self-adjoint), GCDK's standing hypothesis, one has 𝗗 ⪯ 0 and 𝗗|√ρ⟩ = 0…";
4. **Corollary 5** — now opens "*Let the jumps be Hermitian.*";
5. **Theorem 9** (cost) — now opens "*Let the jumps be Hermitian, so that 𝗗 ⪯ 0 with top
   eigenvalue 0 at |√ρ⟩*", which is what `Δ = gap(𝗗) = gap(ℒ)` and the target eigenvalue 0
   depend on.

(b) **Theorem 4 needs no such hypothesis** — said in one clause where 𝗗 is defined: "Theorem 4
below is a pure norm bound, valid for every completely positive 𝒯 — also GCDK's generality,
and the strongest form of the result."

(c) **Frustration-freeness is derived from the decomposition, not from `𝗗 ⪯ 0`**
(ham-complexity's form, adopted). §5.1 now says: `𝗗 ⪯ 0` with `𝗗|√ρ⟩ = 0` gives a PSD parent
Hamiltonian with zero ground energy, which "is not frustration-freeness, a property of a
decomposition"; then, since `𝒮_c[D] = Σ_a 𝒮_c[D^a]`, one has `𝗗 = Σ_a 𝗗^a` with `𝗗^a` the
discriminant of the **single-jump** map `A^a[·](A^a)†`, itself self-adjoint, so **GCDK's own
two facts apply term by term** and each `−𝗗^a ⪰ 0` separately annihilates `|√ρ⟩`. The terms are
noted as **quasi-local, not local**, since `𝒮_c[σ^a_α]` is a time average.

*No new mathematics:* the per-term statement is GCDK's cited fact instantiated at a single
Hermitian jump. We also verified it ourselves rather than relying on a reviewer's numerics:
36 instances of the lattice model (three Hamiltonian families, `n ≤ 3`, four β, `3n` jumps
each) give `λ_max(𝗗^{a,α}) ≤ 1.0·10⁻¹⁵`, `‖𝗗^{a,α}|√ρ⟩‖ ≤ 6.9·10⁻¹⁶`, `Σ 𝗗^{a,α} = 𝗗` to
`2.2·10⁻¹⁵`; and over 400 random CP maps with non-Hermitian Kraus operators 𝗗 has a positive
eigenvalue in 400/400 cases (largest +1.40) while Theorem 4 holds on all of them. Recorded in
Appendix D; script `round3/round3_checks.py` C1–C2.

## 3. Table 1's constructive column — **DONE (row split; no printed value changed)**

*(decision item 3; alg-chair 1, it-chair 3. Done in the same pass as item 1, per §6.)*

Table 1 now has **four** rows:

| row | coefficient | β‖H‖-dep. | constructive | lattice |
|---|---|---|---|---|
| **(N)** | `3/8 + L_pub/2`, Eq. (11) | Θ(log β‖H‖) | **no** | 17.03 n |
| **(N′)** | `3/8 + L_{ε′}/2` (Prop. 7) | Θ(log β‖H‖) | **yes** | 33.11 n |
| **(G)** | `C_pub`, reconstructed | none | no | 3.19–6.12·10³ n |
| **(T)** | ½, optimal by Thm 2 | none | no | 3.75 n |

Downstream label hygiene, all in the same pass: Proposition 7's title is now "row (N′): the
elementary certificate as a circuit"; its statement ends "exactly **row (N′) of Table 1**";
§5.3 opens "Route **(N′)** *is* a circuit"; §6 attributes 17.03 n to row (N) and 33.11 n to row
(N′) ("the only constructive row"); the §5.3 box lists "(N), (N′), (G) and (T)" and adds "only
row (N′) is a circuit"; Appendix B says the LCU matches Proposition 6 "with `L` replaced by the
implementable `L_{ε′}` — this is what makes row (N′) a circuit and row (N) only a certificate".
The figure legend inherits nothing wrong: Fig. 1(a)'s dashed curve is labelled "elementary:
17.0 n" and the caption now names the comparator Eq. (11). **17.03 n, 33.11 n, 4.54×, 8.83×
are unchanged.**

## 4. Theorem 9: two hypothesis/scope repairs — **(a) RESCOPED (option 1 of the two offered), (b) DONE**

*(decision item 4; alg-chair 4, 5)*

**(a)** The decision offered two repairs. We take the **first**: item (3) is now stated *for
`ε_BE = 0`*, as Lin–Tong state it, and the scope paragraph says what Proposition 7 must then
do:

> "The hypothesis ε_BE = 0 in (3) is Lin–Tong's and we do not weaken it: Proposition 7 delivers
> error ε(α_𝕋+α_G²) = 6nε on the lattice model, so feeding it into (3) needs a perturbation of
> the filtering guarantee that we do not carry out — the natural sufficient condition being
> that ε(α_𝕋+α_G²) be a small fraction of ηΔ, which inflates Proposition 7's subnormalisation
> only logarithmically, through L_{ε′}."

**Not done, because:** the alternative — asserting "`ε_BE = O(ηΔ)` suffices and is achievable at
polylog cost" — is a perturbation theorem for the eigenstate-filtering guarantee under an
inexact block-encoding. It is **not in the dossier**, it is not in the round-2 record, and
Lin–Tong do not state it. Writing it down would be new mathematics, which this revision is not
permitted to invent, so we state the honest weaker thing: the hypothesis as Lin–Tong give it,
the mismatch named out loud, the natural sufficient condition named as a condition and not as a
theorem, and the (checkable) remark that the cost of shrinking ε is only logarithmic in the
subnormalisation. The result is that Theorem 9(3) is now *true as stated* and the gap to
Proposition 7 is visible rather than hidden.

**(b)** "Items (1) and (2) are the new content and (2) is sharp" → "**(2) is sharp *in the ½***,
not in the assembled ¼‖𝕋‖+‖𝒯†[I]‖, which §6 reports loose by 1.31–3.75×", matching the
abstract's and §5.1's phrasing.

## 5. Regime tension, and the comparator of Θ(n log n) → Θ(n) — **DONE**

*(decision item 5; ham-complexity 1, 2. No route-(N) curve added, per §4.5.)*

**(a)** New paragraph in §6, "*Two regimes, and they do not overlap*": `Δ ≥ ½` holds only for
`β < β*`, while `‖H‖ = Θ(n)` for a local `H`, so inside that regime `β‖H‖ = O(β*n)` and
`β‖H‖ = 10⁶` is out of reach at the sizes plotted — "the 4.54× and the `Δ ≥ ½` that turns
certificates into relative gaps cannot be had at the same `n`". The closed form is given once,

> `0.8(1+L_pub) = 1.2 + 0.2546 ln(1+β‖H‖/2)`,

with the in-regime values **1.66× at β‖H‖ = 10** and **2.20× at 10²** quoted beside the 4.54×,
and the instruction that "every relative-gap statement here should be read with that closed form
beside it". Fig. 1's caption carries `0.8(1+L_pub)` for the same purpose. Derivation and values
re-checked in `round3_checks.py` C3 (`3(1+L_pub)n` against `3.75n`; 1.656, 2.201, 4.542).
Panel (b), where the collision was displayed, is gone (item 9).

**(b)** Route (G) is already Θ(n): the abstract now reads "improves from **that elementary**
Θ(n log n) **certificate** to Θ(n) — **the rate Θ(n) is already GCDK's, the optimal constant is
ours**", and §6's "What is Θ(n), and what is not" adds: "The *rate* Θ(n) is not new: GCDK's
Corollary 4 already certifies ‖𝗗‖ = O(n) here with an unspecified constant — row (G) of Table 1
carries no β‖H‖ dependence either — so what Theorem 4 contributes on this model is the optimal
constant, and the improvement in rate is over the elementary certificate alone."

## 6. The one-line gap in the proof of Proposition 13 — **DONE (verbatim as supplied)**

*(decision item 6; math-phys R5, ham-complexity 6)*

The continuity step is now split into two cases: where `|ψ| < 1` the two-node Schur–Pick
inequality is written out and gives continuity; otherwise, if `|ψ(w₀)| = 1` for some
`w₀ ∈ (−1,1)`, the diagonal Pick entry `(1−ψ(w₀)²)/(1−w₀²)` vanishes, positive semidefiniteness
forces every off-diagonal `(1−ψ(w₀)ψ(w_j))/(1−w₀w_j)` to vanish, so `ψ ≡ ψ(w₀) ∈ {±1}` is
constant, hence continuous. Statement unchanged.

*Placement note (an authors' structural call, flagged here so it is not mistaken for a
deletion):* the **statement** of Proposition 13 and its discussion stay in §7.1, in the body;
the **proof** now sits in Appendix A under "Proof of Proposition 13", with a one-line summary of
its three steps in §7.1. This is what paid for the required additions inside the 12-page body
cap. No content was dropped.

## 7. Attribution and printed-digit corrections — **DONE (a–e)**

*(decision item 7, all five reviewers)*

* **(a) l. 2021 → l. 2017**, and "one line earlier" is gone: the footnote now reads "the ‖𝒮‖
  bound is *an unnumbered step inside its proof*, at l. 2017 of the v2 source". (The unrelated
  "one line earlier" in Appendix C, about the ½ in GCDK's own geometric sums, is now "which they
  derive immediately above it inside the same proof".)
* **(b)** §7 opening: "in the sentence **immediately following** the proof of their Lemma 6".
* **(c)** §5.2: "the estimate GCDK refer to **in the closing paragraph of** their §4.2.1".
* **(d)** Table 2, scale-16 row: `2.133` → **`2.132`** (rounded down; our own recomputation gives
  2.1325, `round2/round2_checks.out`).
* **(e)** Crossovers now **round down, never up**: `e^{3336}` → **`e^{3335}`**, `e^{85}` →
  **`e^{84}`**, `e^{6406}` kept, with the sentence "every exponent here is the floor of the
  computed value". Our recomputation from the printed `C_pub` gives 3335.7, 6406.1 and 84.7
  (`round3_checks.py` C5; the decision's 3334.7/3335.4 comes from evaluating `2π(C_pub−5/8)`
  slightly low — `2π·530.785 = 3335.0`). Printing the floor is true under every value in the
  reported 3335.4–3335.7 range and cannot round the claim the wrong way, which is the defect the
  decision identified.

## 8. Stale standalone figure artefacts — **DONE (done last, after 1, 3, 5, 9 settled)**

*(decision item 8; it-chair 5, verified by the chair)*

Rather than re-synchronising two copies of each plot by hand, the four standalone `.tex` files
are now **thin wrappers** that `\input` the very same `*_body.tex` that `main.tex` uses, over a
shared `figures/_standalone_preamble.tex` (palette, house axis style, `panellabel`, plus
`\newlabel`s mirroring `main.aux` so in-plot `\ref`s keep the paper's numbering). A standalone
PDF can no longer drift from the paper. All four PDFs were rebuilt **after** the figure change
of item 9:

* `fig1_filters.pdf` (now a single panel), `fig2_sharpness.pdf`, `fig3_certified_window.pdf`
  (now panel (b) = Pick matrix), `fig4_glauber_vs_metropolis.pdf` — all rebuilt 2026-07-31,
  all four compile clean, no `??` references.
* The stale **comment headers** are gone with the old files: the wrappers carry no caption draft
  and no printed number, and point at `main.tex`'s `\caption` as the caption of record. The
  extracted text of `fig3_certified_window.pdf` now contains `17.0 n`, `3.75 n`,
  `(3.2–6.1)·10³ n` and no `19.2 n`, `38.4 n` or `(7.8–14.9)·10³`.
* `figures/README.md` updated: new layout, the wrapper rule, the round-3 panel move, and the
  round-2 `C_pub` readings (531.4 … 1020.1) replacing the superseded 647.9 … 1243.7.

## 9. Fig. 1(b) deleted; the Pick-matrix panel promoted into the body — **DONE**

*(decision item 9; veteran 3 as scoped by §4.4, with math-phys O7 and ham-complexity opt-6)*

* Panel (b) of the body figure (`Δ/‖𝗗‖`, i.e. `0.5 /` panel (a)) is **deleted**.
* Its reading is a caption clause: "*Divide by Δ ≥ ½ (valid for β < β\*) to read each row as a
  relative-gap bound, with 0.8(1+L_pub) for the β‖H‖ dependence of the gain over the elementary
  row.*"
* The freed slot holds the **Pick-matrix panel** (formerly `fig:filters`(b)): `λ_min` of
  `P_ij = (1−m_i m_j)Γ_ij` on the node set `x = (2,½)` over `λ ∈ [1/20,20]`, Glauber against
  Metropolis, with the 1151/2000 sweep quoted there.
* The appendix filter figure is now a single panel and its caption points forward to
  Fig. 1(b); the two body cross-references (§3 "plots both criteria", §7 "the narrower sweep")
  now point at **Fig. 1(b)**.
* **Fig. 3(b) is kept**, per decision §4.4.

## 10. Abstract: comparators named — **DONE (length left to us, per §4.6)**

*(decision item 10; veteran 4, ham-complexity 2)*

* Items 1, 2 and 5(b) are carried into the abstract (see above).
* The two multipliers are **defined rather than dropped**: "*Against the same elementary
  certificate at β‖H‖ = 10⁶ the improvement is 4.5×, 8.8× against the only constructive
  certificate (§6)*".
* The asymptotic and the numerical statement are now **separate sentences**, so the 4.5× can no
  longer read as the content of Θ(n log n) → Θ(n).
* it-chair opt-1 taken: "…and `z ↦ z/(z+λ)` **maps that half-plane into the unit disc**", the §3
  phrasing, replacing the compressed "a Schur-class self-map of it" (also fixed in §1's
  "Technique" paragraph).
* The exact surd was **kept** (dropping it was veteran's suggestion, not a requirement); the
  abstract lost ~2 lines overall as a side effect of the rewrites.

## 11. Certificate/circuit repetition cut; meta-commentary deleted — **DONE**

*(decision item 11; veteran 5 as partially adopted in §4.3)*

Of the seven sites the chair counted, **two remain**, exactly as promised in round 1:

| site | round 2 | now |
|---|---|---|
| abstract | disclaimer clause | **kept** (the one abstract clause) |
| §5.3 box | disclaimer ×2 | **kept** (the box; heading retitled, see below) |
| §1 | "All of this concerns *certificates*, in the sense drawn once and for all in §5.3" | reduced to a four-word cross-reference |
| Table 1 caption | "row (T) is a certificate, not a circuit" | **cut** (the constructive column carries it) |
| §5.4 | "an improvement in what a *certificate* guarantees, not in any circuit we exhibit" | **cut** (Theorem 9(2)'s own "not constructive" parenthetical stays: it is part of a theorem statement) |
| §6 | "Every row is a certificate; only one is constructive" | **cut** |
| Fig. 1 caption | "Every row is a certificate (§5.3)" | **cut** |

Meta-commentary deleted: §5.2's "*That is the honest headline, and it is sharper than
'≈10³→1'*" is gone; the §5.3 box heading "**Consequence, and the one place we state it**" —
a sentence about the paper's own structure — is now "**Consequence: certificate, not circuit**".
**The attribution paragraphs stay** (§4.3): "Attribution, said out loud" (§5.1), "Attribution,
and what is *not* claimed" (§6), "Technique, at its true altitude" (§1), "A scale-free
comparison — a legitimate observation, and nothing more" (§7).

## 12. Appendix B's error accounting made checkable — **DONE**

*(decision item 12; alg-chair 8)*

The one sentence mixing relative and absolute error is replaced by an explicit *Error
accounting* paragraph that (i) fixes the convention (all errors absolute), (ii) states the two
composition rules with a citation — product `(α₁,·,δ₁)×(α₂,·,δ₂) → (α₁α₂,·,α₁δ₂+α₂δ₁)`, and
errors add under LCU [Gilyén et al., Lemma 53 and its LCU companion], (iii) records that GCDK's
Theorem 5 is an **absolute** guarantee, so at subnormalisation `α_G` it contributes `ε′α_G`, and
that `𝒮_c` damps an incoming error by ½, and (iv) enumerates **the eight contributions** —
one quadrature in (a), two `𝒮̃` and one quadrature in (b), two quadratures in (c), two in the
first term of Eq. (10) — summing to

> total error ≤ `ε′[(3+2L_{ε′})α_G² + α_𝕋]`, and `3+2L_{ε′} ≤ 8(1+L_ε)` for every
> `ε ∈ (0,1/3]` because `L_{ε′} ≤ L_ε + π⁻¹ln(8(1+L_ε))`,

so the proposition's own `ε′ = ε/(8(1+L_ε))` gives `≤ ε(α_𝕋+α_G²)` as claimed. **The conclusion
and every printed number survive** (`ε′ = 1.30·10⁻⁸`, `L_{ε′} = 10.035`, `33.11 n`): the
inequality `3+2L_{ε′} ≤ 8(1+L_ε)` holds with a wide margin at the paper's own values
(23.07 ≤ 77.2). This is bookkeeping with a cited standard rule, not new mathematics.

## 13. Local precision edits — **DONE (a–d)**

* **(a)** *(alg-chair 7)* Proposition 8 retitled "**what every circuit in 𝓕 must pay**", and the
  (N′)/𝓕 relationship is now explicit: "*Neither item exhibits a member of 𝓕 costing Θ(log):
  route (N′) is a **three-branch LCU of** 𝓕 circuits applied to the three terms of Eq. (12), not
  a single one, and (1) says that the one-circuit instantiation M = D is worse.*"
* **(b)** *(math-phys R4)* §1's roadmap now says "**a second proof of the Pick inequality
  (Lemma 2)**", and the Remark after Theorem 3 is titled "**a second proof of the Pick
  inequality**".
* **(c)** *(math-phys R6)* The scale-free paragraph now labels every reading: `K` "replaces the
  outer map too, so it is a statement about reading **(Mb)**"; `K(γ_M) ≈ 1.1` is marked "*in
  (Mb)*"; the 0.62 excess is marked as "a statement about the literal reading **(Ma)**". Fig. 3's
  caption adds "Panel (a) is (Ma) throughout, panel (b) is (Mb) throughout".
* **(d)** *(veteran 6)* §1's "Results" paragraph opens with the display
  `(𝒮⁻[M])_{ij} = x_j M_{ij}/(x_i+x_j)`, `(𝒮_c[M])_{ij} = √(x_i x_j) M_{ij}/(x_i+x_j)` in an
  eigenbasis of `H` with `x_i = e^{E_i/2}`, "so the theorem is a statement about two Cauchy-type
  kernels". To avoid printing the same dictionary twice, §2 now points back at it (it is
  Eq. (1)) instead of repeating the display.

## 14. Submission format — **PARTIALLY DONE; one owner decision remains**

*(decision item 14; veteran 7. De-anonymisation is again not required, §4.7.)*

* `\date{\today}` — **removed**. A submission PDF whose date changed on every rebuild was a real
  defect; the date field is now empty.
* `\author{[anonymized for review]}` → `\author{Anonymous submission}`, preceded by a two-line
  comment naming it as **the single line to replace** if the CFP is not anonymous, and pointing
  at `SUBMISSION_NOTES.md` §4.1/§4.8.
* **Not done, because it is not ours to decide:** the author list, order, affiliations and
  acknowledgements, and the choice between anonymous and named submission, are owner decisions
  (`SUBMISSION_NOTES.md` §4.1); and the extended-abstract/full-version split depends on a CFP we
  cannot verify. What we can guarantee is that the bundle is *ready for either*: the body is
  exactly **12 pages** and the four appendices are separable at `\appendix` with no forward
  dependence from the body except by explicit cross-reference. Both items are carried in
  `SUBMISSION_NOTES.md` §4 as blocking pre-upload actions.
* Round-1 item 21 (internal paths, notes-numbering, reader-facing numbering) remains done.

---

## Interactions the decision told us not to fix independently (§6)

* **Items 1 and 3 were done in one pass** — the row's coefficient definition and the row split
  landed together; the table was never inconsistent in between, and no printed value moved.
* **Items 5(a) and 9 were done together** — deleting the panel removed the display of the
  collision, and §6 gained the closed form and the in-regime values in the same edit.
* **Item 8 was done last**, after 1, 3, 5 and 9 had settled the figure; the figures were
  regenerated exactly once.
* **Item 2 touched all five sites plus the frustration-freeness sentence** in a single edit.

## Guidance not required, and what we did with it (§7, §4.9)

* **Promoting Proposition 13 to a co-headline: not done.** We considered it seriously — five
  reviewers name it the most transferable result. We kept it in §7.1 because the paper's title,
  abstract and Theorem 1 are about the constant ½, and a co-headline would have required either
  a second abstract paragraph or the loss of the honest scoping the same reviewers priced into
  their +1. What we did instead, at zero page cost: the abstract's closing clause now reads "*we
  characterise exactly which acceptance weights the argument does cover: those that are
  Schur-class in the cogenerator coordinate*", and §1's "Results" names Proposition 13 in the
  same sentence as Theorems 11–12. The talk will open with it, as the decision advises.
* **Not taken (authors' discretion, §4.9):** compressing Appendix C; the exact `K(γ_M) =
  (5√5−9)/2` at `d = 2`; retitling; the `β‖H‖ → 0` and "truth at β = 0" columns in Table 1; the
  closed form in Theorem 2's statement; the Fig. 3(a) optimiser budget; Titchmarsh for `‖A‖ ≤ π`.
  Each is a taste or structure call, and the 12-page body cap left no room for additions that
  were not required.
* **Taken:** it-chair opt-1 (the Schur-class phrasing, item 10 above).

## Page budget — how 12 pages were held

The required additions (items 1, 2, 5, 12, 13d and the four-row table) are worth about a page
and a half of new text. It was paid for by: moving the **proof** of Proposition 13 to
Appendix A (item 6, note); deleting the meta-commentary and five of the seven
certificate/circuit disclaimers (item 11); folding §2's duplicate multiplier dictionary into the
new §1 display (item 13d); moving the `L_ε` evaluations from §5.2 to Appendix B, where they are
used; compressing §5.5, §6 and §8 without dropping a fact; and two typographic changes —
uniform 5 pt theorem spacing and slightly tighter sectional spacing (`\@startsection`
parameters). Margins, font size, class, line spacing and figure count are unchanged.

## What was *not* touched, deliberately

The mathematics of Theorems 1–4, 10, 11, 12 and Proposition 13, which the decision records as
settled and does not reopen: no theorem statement, no proof (beyond the required closure in
Proposition 13) and no printed constant was altered. `prop:N` keeps the exact norm
`L := ‖𝒮‖_{∞→∞}` (decision §4.1); no β‖H‖ threshold is printed (§4.2); the attribution
paragraphs stay (§4.3); Fig. 3(b) stays (§4.4); no route-(N) curve at `β‖H‖ = Θ(n)` was added
(§4.5); the abstract was not cut to a word target (§4.6); the paper was not de-anonymised (§4.7).
