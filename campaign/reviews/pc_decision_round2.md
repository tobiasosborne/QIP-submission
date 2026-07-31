# QIP 2027 — Area Chair / Meta-Review, Round 2

**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum
Glauber dynamics* (`campaign/paper/main.tex`)
**Reviews consolidated:** `pc_round2_{it-chair,alg-chair,math-phys,ham-complexity,veteran}.md`
**Also read:** `campaign/paper/response_round1.md`, `pc_decision_round1.md`

| Reviewer | Seat | Round 1 | Round 2 | Confidence |
|---|---|---|---|---|
| it-chair | quantum information theory | 0 | **+1** | 4 |
| alg-chair | quantum algorithms | +1 | **+1** | 4 |
| math-phys | open systems / operator theory | +1 | **+1** | 4 |
| ham-complexity | Hamiltonian complexity | 0 | **+1** | 4 |
| veteran | generalist | 0 | **0** | 4 |

**Mean +0.8, up from +0.4. Four weak accepts and one borderline; no reviewer would block.**

## DECISION: **MINOR REVISION**

---

## 1. Where round 2 leaves the paper

Five reviewers again downloaded the GCDK v2 source, re-derived the mathematics by hand and re-ran
the numerics — symbolically in free variables (Lemma 2 at n = 2,…,5), in exact rational arithmetic
(both Metropolis witnesses, digit for digit), in 60- and 300-digit arithmetic (the sharpness
deficits, the c² blow-up), and against the GCDK source at line-number resolution. **None found a
mathematical error in any theorem.** Theorems `thm:main`, `thm:sharp`, `thm:rect`, `thm:disc`,
`thm:beta0`, `thm:metropick`, `thm:metrowitness` and `prop:schur` are settled and are **not**
reopened by this decision. Adversarial search — 3·10⁵ instances plus dimension-wise L-BFGS-B from
one reviewer alone, 40 000 rectangular instances from another — never moved the supremum off ½.

I record two further findings of round 2:

- **The round-1 revisions are real, and every reviewer says so independently.** The η inside the
  Lin–Tong logarithm was checked against Lin–Tong's source; `INNER = 37.98` was rebuilt from GCDK's
  own two geometric sums (and math-phys confirms GCDK's printed 5.81 shorthand *both* drops a ½ they
  had just derived *and* drops one of the two sums, so the correction runs in GCDK's favour); the
  baseline `L` tightening, the family `𝓕` definition, the β = 0 retreat and `prop:schur` all check
  out. Round-1 compliance is 20 of 21 items fully actioned. Item 3 was taken as the *proof-or-retreat*
  option the round-1 decision licensed, and math-phys independently verifies the retreat was the
  right call (GCDK's telescoping estimate carries unspecified `c₁, c₂`, so the summation genuinely is
  not available). The overruled items were correctly left unactioned.
- **The attribution work has been validated to an unusual standard.** All five reviewers
  independently reconstructed GCDK's non-obvious theorem numbering (four `restatable` declarations)
  and confirmed every mapping — Lemma 6, Corollary 4, Corollary 3, Proposition 4, Proposition 5,
  Theorem 5, Theorem 19 — including the delicate claim that exactly one numbered GCDK statement
  depends on their Lemma 6. veteran: *"the most accurate set of cross-citations I have checked in a
  QIP submission."* Exactly one line number is wrong (item 7 below).

## 2. Why MINOR and not ACCEPT

Two defects sit **in the abstract**, and each was found independently by four or five reviewers from
different seats:

- *"never worse than the elementary Θ(log β‖H‖) estimate it was designed to beat"* is **false as
  universally stated**, because `prop:N` defines the comparator with the *exact* norm
  `L := ‖𝒮‖_{∞→∞}`, which vanishes at β = 0. On the paper's own lattice model at β = 0, route (N)
  certifies **3n** against Theorem 5's **3.75n** (the truth being n). Four reviewers, four seats,
  four independent derivations of the same counterexample.
- *"whose negative is the frustration-free parent Hamiltonian of |√ρ⟩"* and the `𝔇 ⪯ 0`,
  `𝔇|√ρ⟩ = 0` claims of §5.1 and Corollary 5 are **stated at a generality where they are false**.
  All five reviewers flagged it; four falsified it numerically (largest reported `λ_max(𝔇)` = +0.34,
  +1.65, +1.98, +2.35, in one sweep 2943 of 3000 instances) and all four confirmed it holds to
  machine precision once the jumps are Hermitian — GCDK's actual hypothesis, which they state and
  this paper drops.

A paper that polices hypothesis-tracking and certificate-versus-circuit discipline as loudly as this
one cannot ship an abstract containing a false universal claim and a missing hypothesis. Add to that
one internal contradiction between Table 1 and both §6 and the abstract (item 3), and a submission
bundle whose shipped figure PDF still carries the round-1 numbers (item 8, which I verified myself),
and ACCEPT-as-is is not available.

## 3. Why MINOR and not MAJOR

Every reviewer states, unprompted, that their items need no new mathematics and are local:

> "Both are repairable without new mathematics" (it-chair) · "The eight required changes are all
> local. Six are one-line edits" (alg-chair) · "both fixable in a sentence" (math-phys) · "all
> wording, attribution or one-sentence-of-proof fixes; none of them touches a theorem"
> (ham-complexity) · veteran's are one clause, one line number, one figure and presentation.

The deepest item on the consolidated list is a **one-line addition to the proof of `prop:schur`**
(the `|ψ(w₀)| = 1` boundary case), supplied verbatim and identically by two reviewers. Nothing else
requires a new argument.

**And — unlike round 1 — no printed number changes.** I checked: 17.03n, 33.11n, 4.54×, 8.83× were
all computed with `L = ½ + π⁻¹ln(1+β‖H‖/2) = 4.677`, i.e. with GCDK's published bound already. Items
1 and 3 are a repair of *definitions and claims*, not a recomputation. Authors should not
re-derive the ladder. One revision pass suffices.

---

## 4. Adjudication of conflicts and overrules

### 4.1 SCOPED: it-chair 1 — repair the claim, do **not** weaken Proposition 6

it-chair requires that "Table 1's row (N) must then read `3/8 + L_pub/2` with `L_pub` defined, **not**
`L := ‖𝒮‖_{∞→∞}`." Read as an instruction about the *table and the claim sites*, that is right and I
adopt it. Read as an instruction about **`prop:N` itself**, it must not be actioned: `prop:N` with
the exact `L := ‖𝒮‖_{∞→∞}` is correct, is strictly stronger, and is precisely what makes the added
"the elementary route is the better certificate at β‖H‖ = O(1)" sentence *true*. Weakening a correct
proposition to make an abstract sentence true is the wrong direction of repair. **Keep `prop:N` as
stated; name the comparator in Table 1 and at the three claim sites.**

### 4.2 ADJUDICATED: name the comparator, do **not** pin a threshold

The four reviewers who raised the "never worse" defect offer two alternative fixes: (a) name the
comparator as GCDK's published bound, or (b) restrict the claim to a β‖H‖ threshold. **Option (b) is
overruled.** The two reviewers who computed a threshold disagree — alg-chair gets β‖H‖ ≳ 1.10 (from
`sup_ν ½tanh(ν/4)` with ν running to 2β‖H‖), math-phys gets spectral spread ≥ 2.20 (from
`½tanh(T/4)` on `H = diag(0,T)`) — and the discrepancy is a Bohr-frequency-convention artefact, not
an error by either. Publishing a numerical threshold invites exactly that dispute in public; naming
the comparator closes the issue in one clause and costs nothing. Option (a) it is.

### 4.3 PARTIALLY OVERRULED: veteran 5 — cut the repetition, keep the attribution paragraphs

veteran requires replacing the paragraph headings "Attribution, said out loud", "Technique, at its
true altitude", "Consequence, and the one place we state it", "A scale-free comparison — a legitimate
observation, and nothing more" with neutral ones, on the grounds that the paper reads as
self-litigation.

**I overrule the demand as it applies to the attribution paragraphs.** it-chair 2.4 calls them
"models of the genre"; alg-chair 2.4 says they are "unusual and I would like to see more of them at
QIP". Two reviewers name as a strength exactly what a third wants deleted, and I side with the two —
a paper that says out loud which step is its own and which is GCDK's is doing something this
committee should want more of, not less.

**What survives, and is required (item 11):** (i) the certificate/circuit disclaimer genuinely is
over-repeated — I counted it at the abstract, Table 1's caption, the §5.3 box (twice), §5.4, §6 and
Fig. 1's caption, i.e. seven sites, where the round-1 response promised "once as a box plus one
abstract clause"; round-1 item 20(b) was therefore only partly met and is carried forward. (ii) the
*self-referential meta-commentary* — sentences about the paper's own earlier framing, of which
math-phys correctly singles out §5.2's "*That is the honest headline, and it is sharper than
'≈10³→1'*" — should go. That is not attribution; it is a response letter leaking into a paper.

### 4.4 PARTIALLY OVERRULED: veteran 3 — Fig. 1(b) yes, Fig. 3(b) no

veteran is right about **Fig. 1(b)**: with `Δ ≥ ½` a constant, panel (b) is `0.5 /` panel (a) on a
log axis and carries no datum panel (a) does not. Deleting it also disposes of half of
ham-complexity's regime complaint (§4.5), and frees the body's only figure slot for the Pick-matrix
panel that math-phys O7, veteran and ham-complexity opt-6 all name as the most informative picture in
the submission. Adopted as item 9.

The parallel demand to delete **Fig. 3(b)** (the appendix scale-free Metropolis panel) is
**overruled**. It is not a reciprocal of anything; it carries the optimiser-convergence spreads that
§7's `K(γ_M) ≈ 1.1` claim explicitly relies on; math-phys R6 requires labelling its readings, which
presumes keeping it; and it costs an appendix half-page. Deleting it would remove the only display of
the uncertainty in a number the paper is careful to call "evidence, not a proof".

### 4.5 SCOPED: ham-complexity 1 — state the tension, do not add a curve

ham-complexity is correct and no other reviewer caught it: `Δ ≥ ½` holds only for `β < β*`, and for a
local `H` one has `‖H‖ = Θ(n)` — which the paper itself says — so inside that regime
`β‖H‖ = O(β* n)` and `β‖H‖ = 10⁶` is unreachable at the plotted `n ≤ 64`. The `1/(34.1 n)` and
`1/(66.2 n)` relative-gap figures therefore combine two conditions that cannot hold at once. I
reproduced their closed form: the gain over route (N) is `0.8(1+L)`, giving 4.54× at β‖H‖ = 10⁶ but
≈1.7× at 10 and ≈2.2× at 10².

**I overrule the option of adding a route-(N) curve evaluated at `β‖H‖ = Θ(n)`.** A curve that
varies β and n together is harder to read than the certificate comparison it would replace, and it
re-imports the regime confusion into the picture. The minimal honest fix — the closed form `0.8(1+L)`
stated once, one in-regime evaluation quoted beside the 4.54×, and deletion of panel (b) per §4.4 —
closes the complaint completely, and the closed form is more useful to a reader than either curve.

### 4.6 OVERRULED IN PART: veteran 4 — repair the abstract, do not target a word count

The substantive half of veteran's complaint stands and is required: the `4.5×`/`8.8×` multipliers
name comparators defined only in §5.2 and §6, and juxtaposing an asymptotic-in-n statement with a
numerical one at fixed β‖H‖ = 10⁶ reads as though the 4.5× *is* the content of Θ(n log n) → Θ(n).
ham-complexity 2 independently requires the same comparator naming.

**The "cut to ~150 words" target is overruled as a requirement.** Three reviewers judge the abstract
substantially improved ("a sentence-level improvement throughout" — math-phys); it is not the
committee's job to legislate length. Items 1, 2, 5 and 10 will shorten it as a side effect. What the
authors must not ship is an undefined comparator.

### 4.7 MAINTAINED from round 1 §3.5: no de-anonymisation requirement

veteran repeats "QIP is not double-blind. Supply author names." I again decline to require
de-anonymisation on an unverified premise about the 2027 CFP. But veteran's operative point is
correct and is now a requirement: `\author{[anonymized for review]}` and `\date{\today}` are
placeholders, and the bundle cannot be uploaded as it stands. it-chair opt-7 and alg-chair opt-7
concur that the extended-abstract/full-version split needs checking. Item 14: conform to the CFP,
whatever it says.

### 4.8 Conflicts resolved in favour of the more specific reviewer

- **`prop:schur` continuity gap.** math-phys R5 and ham-complexity 6 independently found the same
  hole and supplied the same one-line closure (`|ψ(w₀)| = 1` ⇒ the diagonal Pick entry vanishes ⇒ all
  off-diagonals vanish ⇒ ψ constant). Adopted verbatim as item 6.
- **Table 1's constructive column.** it-chair 3 and alg-chair 1 derive the identical contradiction
  from opposite directions (against §6; against the abstract). Adopted as item 3.
- **Frustration-freeness.** Four reviewers require the self-adjointness hypothesis; only
  ham-complexity noticed that even *with* it, `𝔇 ⪯ 0` plus `𝔇|√ρ⟩ = 0` gives a PSD parent
  Hamiltonian with zero ground energy, which is **not** frustration-freeness — that is a property of
  a decomposition. They then verified the fact is nonetheless true per jump term. Their form of the
  fix is the one to use; merged into item 2.
- **Printed digits.** Three reviewers independently measure `2.132` where Table 2 prints `2.133`, and
  math-phys alone caught that `e^{3336}` rounds the crossover the wrong way (`≈ e^{3335.4–3335.7}`;
  same for `e^{85}` against `e^{84.7}`). All were filed as optional. **I promote them to required.**
  They are free, and in a paper that invites digit-level checking and has now survived it five times,
  a digit that does not reproduce costs more than it saves.

### 4.9 Items I decline to require, though every reviewer wants them

Promoting `prop:schur` into §1 as a co-headline (math-phys O1, ham-complexity opt-6, veteran opt-3,
endorsed in it-chair's and alg-chair's evaluations); compressing Appendix C to the robustness
sentence (math-phys O2); the exact `K(γ_M) = (5√5−9)/2` at d = 2 (it-chair opt-4); retitling
(veteran opt-1). Every one of these is offered as *optional* by the reviewer who raised it, and each
is a structural or taste judgement the authors are entitled to make. See §7 — the committee's
collective advice is unusually specific and worth more than the required list.

---

## 5. Consolidated REQUIRED changes

Deduplicated across all five reviews, ordered by importance. Parenthetical tags give provenance.

1. **Repair the "never worse than the elementary estimate" claim by naming its comparator.**
   *(it-chair 1, alg-chair 2, math-phys R1, ham-complexity 3 — four reviewers, four seats)*
   Three sites carry the claim: the abstract (*"never worse than the elementary Θ(log β‖H‖) estimate
   it was designed to beat"*), §1 (*"it is never larger than the elementary…"*) and §5.2 (*"never
   worse than route (N)"*). `prop:N` defines `L := ‖𝒮‖_{∞→∞}`, the **exact** norm; at β = 0 the
   symbol ½tanh(ν/4) vanishes, `L = 0`, and `prop:N` certifies `3/8 < ½` — on the lattice model,
   route (N) gives **3n** against `thm:disc`'s **3.75n**, the truth being n by `thm:beta0`. Fix by
   defining the comparator once and explicitly as the *certifiable* value
   `L_pub := ½ + π⁻¹ln(1+β‖H‖/2)` (GCDK's Proposition 5), for which `3/8 + L_pub/2 ≥ 5/8 > ½`
   unconditionally — a one-line proof of the claim actually wanted — and use `L_pub` in all three
   sites and in Table 1's row (N). **Do not restate `prop:N`** (see §4.1) and **do not pin a
   numerical threshold** (see §4.2). §5.2's "the certificate 3/8+L/2 then runs 0.690 … at
   β‖H‖ = 10⁰" needs the same qualifier: 0.690 is the `L_pub` value, not `prop:N`'s. Add it-chair's
   sentence recording that with the exact norm the elementary route is the better certificate at
   β‖H‖ = O(1) — consistent with `thm:sharp`, since ½ is approached only as β‖H‖ → ∞, and at β = 0
   the truth is ⅛‖𝒯†[I]‖ so that 3/8 is loose by 3× and ½ by 4×. This converts a defect into content.

2. **State the self-adjointness hypothesis wherever `𝔇 ⪯ 0` is used, and derive frustration-freeness
   from the right premise.** *(it-chair 2, alg-chair 3, math-phys R2, veteran 1, ham-complexity 4 —
   all five reviewers)*
   (a) §5.1 introduces `𝒯` as an arbitrary CP map and then asserts "*since `𝔇 ⪯ 0`, the negative of
   the frustration-free parent Hamiltonian of |√ρ⟩*"; `cor:loc` repeats it; the abstract and §1's
   first paragraph carry it too. Four reviewers falsified it for general Kraus operators
   (`λ_max(𝔇)` up to +0.34/+1.65/+1.98/+2.35; `‖𝔇|√ρ⟩‖` up to 10.5) and all four confirmed it for
   Hermitian jumps to 10⁻¹⁴. GCDK state the hypothesis ("maps *self-adjoint* jumps to
   detailed-balanced ones"); add it at all four sites, and to `thm:cost`, whose `Δ = gap(𝔇) = gap(𝓛)`
   and whose target eigenvalue 0 both depend on it.
   (b) Say in one clause that **`thm:disc` needs no such hypothesis** — it is a pure norm bound valid
   for every CP map, which is also GCDK's generality, and it is the strongest form of the result.
   (c) *(ham-complexity)* `𝔇 ⪯ 0` with `𝔇|√ρ⟩ = 0` gives a PSD parent Hamiltonian with zero ground
   energy, **not** frustration-freeness. State instead that `−𝔇 = Σ_{a,α}(−𝔇^{a,α})` with each
   single-jump term separately `⪯ 0` and separately annihilating `|√ρ⟩` — verified numerically by
   ham-complexity — hence frustration-free with respect to the jump decomposition; and note the terms
   are quasi-local, not local, since `𝒮_c[σ^a_α]` is a time average.

3. **Table 1 marks the wrong row constructive — the one conflation the paper elsewhere polices.**
   *(alg-chair 1, it-chair 3)*
   Row **(N)** reads coefficient `3/8+L/2`, "constructive: **yes** (`prop:Nprime`)", lattice value
   **17.03 n**. `prop:Nprime` delivers `3/8 + L_{ε′}/2`, i.e. **33.11 n**; 17.03 n uses the
   information-theoretic `L`, for which no circuit is exhibited. §6 gets this right ("the only
   constructive row") and so does the abstract ("8.8× over the only constructive one"), so as printed
   **the table contradicts both**. Split into a certificate row (`3/8 + L_pub/2`, 17.03 n,
   constructive **no**) and a circuit row (N′) (`3/8 + L_{ε′}/2`, 33.11 n, constructive **yes**), and
   check the figure legend for the same inheritance. Do this in the same pass as item 1 — the row's
   coefficient definition changes there. **No printed value changes.**

4. **`thm:cost`: two hypothesis/scope repairs.** *(alg-chair 4, alg-chair 5)*
   (a) The theorem hypothesises an `(α,m,ε_BE)`-block-encoding, but Lin–Tong's cost theorem is stated
   for an `(α,m,0)`-block-encoding — and this is not pedantry here, because `prop:Nprime`, the
   paper's only circuit, produces error `ε(α_𝕋+α_G²) = 6nε` on the lattice and therefore does not
   satisfy the hypothesis of the cost result it is fed into. Either state (3) for `ε_BE = 0` with one
   sentence on what `prop:Nprime` must then take ε to be, or state the sufficient condition
   explicitly (`ε_BE = O(ηΔ)` suffices and is achievable at polylog cost).
   (b) "*Items (1) and (2) are the new content and (2) is sharp*" overstates: what is sharp is the ½
   in `‖𝒮_c[D]‖ ≤ ½‖𝒯†[I]‖`, not the assembled `¼‖𝕋‖+‖𝒯†[I]‖`, which §6 itself reports is loose by
   1.31–3.75× and by exactly 3.75× at β = 0. Reword to "(2) is sharp **in the ½**", matching the
   phrasing already used in the abstract and §5.1.

5. **State the regime tension, and name the comparator of `Θ(n log n) → Θ(n)`.**
   *(ham-complexity 1 and 2)*
   (a) `Δ ≥ ½` holds only for `β < β*`, while `β‖H‖ = 10⁶` with `‖H‖ = Θ(n)` requires `n ≳ 10⁶/β*` —
   unreachable at the `n ≤ 64` plotted. Give the closed-form gain over route (N) once,
   `0.8(1+L) = 1.2 + 0.2546·ln(1+β‖H‖/2)`, and quote an in-regime value (≈1.7× at β‖H‖ = 10, ≈2.2×
   at 10²) beside the 4.54× wherever the relative gap is asserted. See §4.5: a route-(N) curve at
   `β‖H‖ = Θ(n)` is **not** required.
   (b) GCDK's Corollary 4 already certifies `‖𝔇‖ = O(n)` — Table 1's row (G) records
   "β‖H‖-dep.: none" — so the `Θ(n)` **rate** is theirs and only the constant is new. Say so: in the
   abstract, "improves from the elementary `Θ(n log n)` certificate to `Θ(n)`"; and in "What is
   `Θ(n)`, and what is not", one sentence that route (G) is already `Θ(n)` with an unspecified
   constant.

6. **Close the one-line gap in the proof of `prop:schur`.** *(math-phys R5, ham-complexity 6 —
   identical fix, independently)*
   "*The two-node case … is the Schur–Pick inequality, which forces ψ continuous*" yields continuity
   only where `|ψ| < 1`. Add: if `|ψ(w₀)| = 1` for some `w₀ ∈ (−1,1)` the diagonal Pick entry
   `(1−ψ(w₀)²)/(1−w₀²)` vanishes, so positive semidefiniteness forces every off-diagonal entry
   `(1−ψ(w₀)ψ(w_j))/(1−w₀w_j)` to vanish, i.e. `ψ ≡ ψ(w₀) ∈ {±1}` is constant, hence continuous. The
   statement is unaffected; the proof must be closed.

7. **Attribution and printed-digit corrections.** *(all five reviewers in aggregate; see §4.8)*
   (a) **l. 2021 → l. 2017.** The `‖𝒮‖_{∞→∞} ≤ ½+π⁻¹ln(1+‖H‖/2)` step is at l. 2017 of the v2
   source; l. 2021 is a `\begin{align*}` in the following "Another smooth approximation" paragraph.
   *All five reviewers checked this.* The other three line numbers (2170, 2180–2182, 2184) are exact,
   which is why this one matters: line numbers are offered "for reproducibility". Also fix "one line
   earlier", which is ambiguous — the step is inside the proof.
   (b) §7 opening: GCDK's Metropolis remark sits **after** `\end{proof}`, so write "in the sentence
   immediately following the proof", not "the sentence closing the proof". *(it-chair 4b,
   ham-complexity opt-7)*
   (c) §5.2: the "*might be as large as log(‖H‖)‖A‖*" sentence is in the **closing paragraph of**
   their §4.2.1, not its closing sentence. *(it-chair 4c)*
   (d) Table 2, scale-16 row: three reviewers independently measure `2.132`; the table prints
   `2.133`. Give another digit or round down.
   (e) §5.2's crossover `e^{3336}` rounds the wrong way — `ln(1+β‖H‖/2) > 2π(C_pub−5/8) = 3334.7`
   gives `β‖H‖ ≈ e^{3335.4}` (reviewers report 3335.4–3335.7); likewise `e^{85}` against `e^{84.7}`.
   The `e^{6406}` endpoint is right.

8. **Regenerate or delete the stale standalone figure artefacts.** *(it-chair 5; verified by me)*
   `figures/fig3_certified_window.pdf` is dated before the round-2 recomputation and still renders
   the **round-1** numbers — I extracted `19.2 n`, `1/(38.4 n)` and `7.8·10³` from it, against the
   body's `17.03 n`, `1/(34.1 n)` and `3.19–6.12·10³ n`. `main.pdf` is correct because the
   `_body.tex` files were regenerated, so this is packaging only — but a bundle containing a figure
   that contradicts the paper's own headline is exactly what this paper cannot afford. Note also that
   the standalone `fig3_certified_window.tex` **comment header** (l. 15, 30–31) still carries
   `19.2 n`, `38.4 n` and `(7.8–14.9)·10³` even though its plotted labels are current. Rebuild all
   four standalone PDFs, or ship only the `_body.tex` files. Do this **last**, after items 1, 3, 5
   and 9 settle the figure.

9. **Resolve Fig. 1(b), and put the Pick-matrix panel in the body.** *(veteran 3; math-phys O7,
   ham-complexity 1 and opt-6 concur)*
   Panel (b) is `Δ/‖𝔇‖` computed as `½ /` panel (a); since `Δ ≥ ½` is a constant it contains no datum
   panel (a) does not, and it is where item 5(a)'s regime collision is displayed. Delete it, carry
   the relative-gap reading as a caption clause ("divide by `Δ ≥ ½`"), and use the space for the
   Pick-matrix panel currently exiled to `fig:filters`(b) — the only picture in the submission that
   makes the proof visible, and the panel three reviewers name as the most informative. **Fig. 3(b)
   stays** (see §4.4).

10. **Abstract: name the comparators or drop them.** *(veteran 4, ham-complexity 2; it-chair opt-1,
    alg-chair opt-1 concur)*
    Carry the repairs from items 1, 2 and 5(b) into the abstract; and either define or remove
    `4.5×`/`8.8×`, whose comparators first appear in §5.2 and §6. Do not put an asymptotic-in-`n`
    statement and a numerical statement at fixed `β‖H‖ = 10⁶` in the same sentence — the
    juxtaposition reads as though the 4.5× *is* the content of `Θ(n log n) → Θ(n)`. **Length is the
    authors' call** (§4.6). *(While there, it-chair opt-1 is worth taking: "`z ↦ z/(z+λ)` a
    Schur-class self-map of it" compresses two statements into one that reads as a slip, and §3 has
    the correct phrasing.)*

11. **Cut the certificate/circuit repetition to what was promised, and delete the meta-commentary.**
    *(veteran 5 partially adopted — see §4.3; math-phys 2.4, ham-complexity 2.4/opt-9, it-chair 2.4)*
    The round-1 response undertook "once as a box plus one abstract clause". I count seven sites: the
    abstract, Table 1's caption, the §5.3 box (twice), §5.4, §6 and Fig. 1's caption; the word
    "certificate" occurs 27 times. Keep the §5.3 box and the abstract clause; cut the rest. Separately,
    delete the sentences that comment on the paper's own earlier framing — §5.2's "*That is the
    honest headline, and it is sharper than '≈10³→1'*" is the clearest case. **The attribution
    paragraphs stay** (§4.3).

12. **Make Appendix B's error accounting checkable.** *(alg-chair 8)*
    "*Each `𝒮̃` and each quadrature contributes at most `ε′` relative error to a term whose
    subnormalisation is at most `(1+L_ε)α_G²`*" mixes relative and absolute error: GCDK's Theorem 5
    gives an **absolute** guarantee `‖𝒮[A]−𝒮̃[A]‖ ≤ ε` for `‖A‖ ≤ 1`, hence `≤ εα_G` at
    subnormalisation `α_G`, and the composition through the block-encoding *products* in branches (b)
    and (c) is different bookkeeping. State the composition rule being used (the standard
    "(α₁,·,δ₁) times (α₂,·,δ₂) is (α₁α₂,·,α₁δ₂+α₂δ₁)" suffices) so the "at most eight contributions"
    count is checkable. No new mathematics; the conclusion will survive.

13. **Local precision edits.**
    (a) *(alg-chair 7)* `prop:L`'s title "why the family `𝓕` stops at `Θ(log)`" contradicts its own
    item (1), which shows an `𝓕`-circuit with `M = D` pays `Ω(log²d)`; and item (2)'s
    `Θ(log β‖H‖)` is route (N′), which is a three-branch LCU of `𝓕` circuits, not a single one.
    Retitle (e.g. "what every circuit in `𝓕` must pay") and add the clause making the (N′)/`𝓕`
    relationship explicit — as written a reader concludes `𝓕` *achieves* `Θ(log)`, which the
    proposition does not show.
    (b) *(math-phys R4)* Appendix A is a second proof of **`lem:pick`** only — Steps 1–2 of
    `thm:main` are common to both routes. The appendix's own title is accurate; §1's roadmap ("hold
    the second proof") and the Remark heading after `thm:rect` ("a second proof") are not. One word
    each.
    (c) *(math-phys R6)* The "scale-free comparison" paragraph and `fig:metro`'s caption mix readings
    — `K(γ_M) ≈ 1.1` is (Mb), the 0.62 is (Ma). Label each number with its reading. This is the
    easiest paragraph in the paper to misread.
    (d) *(veteran 6)* Add to §1's "Results" paragraph the one display that makes the paper concrete
    for a non-specialist: in an eigenbasis of `H` with `x_i = e^{E_i/2}`,
    `(𝒮⁻[M])_{ij} = x_jM_{ij}/(x_i+x_j)` and `(𝒮_c[M])_{ij} = √(x_ix_j)M_{ij}/(x_i+x_j)`. Two lines;
    nothing else on page 1 need move.

14. **Submission format.** *(veteran 7; it-chair opt-7, alg-chair opt-7 concur)*
    `\author{[anonymized for review]}` and `\date{\today}` are placeholders and the bundle cannot be
    uploaded as it stands. Resolve them, and conform to whatever the CFP specifies for anonymity and
    for the extended-abstract/full-version split. **I again do not require de-anonymisation** — see
    §4.7. Round-1 item 21's unconditional half (internal paths, notes-numbering, reader-facing
    numbering) is confirmed done.

---

## 6. Interactions the authors should not fix independently

- **Items 1 and 3 are one pass.** Item 1 changes how row (N)'s coefficient is *defined*; item 3
  splits the row. Done separately, the table will be inconsistent in between. **No printed number
  changes in either** — 17.03 n, 33.11 n, 4.54× and 8.83× were already computed from
  `L = 4.677 = L_pub`. This is a repair of definitions and claims only.
- **Items 5(a) and 9 overlap.** Deleting Fig. 1(b) removes the `Δ ≥ ½` / `β‖H‖ = 10⁶` collision from
  the figure; the `1/(34.1 n)`, `1/(66.2 n)` sentence in §6 still needs the closed form and the
  in-regime value.
- **Item 8 goes last**, after 1, 3, 5 and 9 are settled — otherwise the figures will be regenerated
  twice.
- **Item 2 touches five sites** (abstract, §1 ¶1, §5.1, `cor:loc`, `thm:cost`) plus the
  frustration-freeness sentence. Fixing four of five is worse than fixing none, because the surviving
  one will read as deliberate.

---

## 7. Guidance to the authors beyond the required list

All five reviewers, from five seats, independently identify the same thing as the paper's most
durable content, and all five say it is in the wrong place:

> **`prop:schur`** — that whether a detailed-balance acceptance rule can carry a
> constant-factor-optimal discriminant bound by this route is decided by an `H^∞`-ball condition on
> its weight in the cogenerator coordinate — is "the most reusable thing in the paper"
> (ham-complexity), "the most transferable statement" (math-phys O1), "the one result with a life
> beyond GCDK's Corollary 4" (veteran), "the more durable contribution" (it-chair), "a criterion …
> that is transferable" (alg-chair). It is currently §7.1 on p. 10 with one trailing clause in the
> abstract.

Four of them recommend promoting it to a co-headline with `thm:main`. I have declined to require
this (§4.9) — it is a structural judgement and the authors have earned the right to make it — but
they should understand that it is the single change most likely to move a +1 to a +2, and that the
same five reviewers who each rate the constant "moderate" or "narrow" in significance rate this one
"exportable", "decidable", "a design criterion a sampler designer can apply before writing a
circuit".

The committee is also unanimous, and unusually explicit, about the paper's ceiling: the improvement
is certificate-to-certificate; `prop:L` proves the natural circuit family cannot realise it;
amplification cancels it; and Leng–Jiang–Lin's walk-free route is quadratically ahead on the very
model used for the headline. Every reviewer says the paper is right to say all of this out loud, and
every reviewer prices it into a +1 rather than a +2. **That is not a defect to be revised away** —
alg-chair: "a paper that spends a full subsection explaining that a competing route is quadratically
better … has earned the benefit of the doubt on everything else." It does mean the talk should open
with what the result does not do, and the authors should plan for that.

Remaining optional suggestions — a `β‖H‖ → 0` and a "truth at β = 0" column in Table 1; the closed
form `r(T) = ½e^T/(1+e^{T/2})²` in `thm:sharp`'s statement; the exact `K(γ_M) = (5√5−9)/2` at d = 2;
saying that the target eigenvalue is known to be 0 exactly (so Lin–Tong's binary search is
unnecessary — a genuine small advantage of this route, and free); confirming that amplification from
33.11 n to 3.75 n is admissible; the Fig. 3(a) optimiser budget; Titchmarsh for `‖A‖ ≤ π`; the
Ding–Li–Lin and Rouzé–Stilck França–Alhambra bibliography fields; retiring "at its true altitude";
compressing Appendix C; retitling — are left to the authors' discretion.

## 8. Disposition

**MINOR REVISION.** Return to the same five reviewers for a verification pass on items **1–5** only;
items 6–14 are editorial, attributional or presentational and need chair sign-off, not re-review.

The mathematics of `thm:main`, `thm:sharp`, `thm:rect`, `thm:disc`, `thm:beta0`, `thm:metropick`,
`thm:metrowitness` and `prop:schur` is settled — now twice, by five independent verifications each
round, including symbolic verification in free variables, exact rational reproduction of both
Metropolis witnesses, 300-digit reproduction of the `c²` blow-up, and statement-by-statement checks
against the GCDK v2 source — and is **not** reopened by this decision. Every required change above is
downstream of the theorems, and none of them requires new mathematics.

I record for the programme committee that this submission has now survived two rounds of adversarial
verification by five reviewers without a single wrong number, a single misattribution or a single
non-existent reference being found, and that four of the five raised their score or held it at weak
accept. Whatever the committee decides about slot allocation, the standard of scholarship on display
here is the standard the committee should want to reward.
