# QIP 2027 audition shortlist — top 8 targets + 3 reserves

Judge inputs: the six `campaign/literature/*/open_problems_verified.json` files (62 entries, **all**
`verdict ∈ {OPEN, PARTIAL}` and **all** `quote_verified = true` — nothing was excluded on those
grounds), plus [`predictions.md`](predictions.md) (area heat) and
[`topic_trends.md`](topic_trends.md) (765 QIP talks, 2021–2026).

Hard exclusions applied: quantum PCP, SIC-POVMs/Zauner, NPT bound entanglement, famous
big-problem monoliths (Holevo additivity, QMA vs QCMA, MIP\*, qMaxCut-UGC), and anything
crypto/security-adjacent. **No shortlisted or reserve item touches any of these.** (Two otherwise
attractive Shannon entries — `shannon-entropy-5/6`, the Kochen–Specker chromatic-vs-orthogonal-rank
gap — were dropped as a precaution because their natural framing drifts toward
device-independence; they are not otherwise disqualified.)

### Selection principle actually used

Rank ≈ (dangling-not-deep) × (10-page closure) × (area heat) × (named constant) × (imported tool).
The single most predictive feature across the corpus turned out to be **"the authors wrote down the
number they think is right and could not reach it."** Six of the eight below are of exactly that
shape. The other two (#6, #8) are of the second-best shape: **"the authors named the obstruction
that stopped them, and the obstruction is removable by a tool from a different field."**

### Portfolio at a glance

| # | id | area (heat) | the number to move | first tool | fit |
|---:|---|---|---|---|---:|
| 1 | `gibbs-mixing-3` | Gibbs/mixing (7.43) | 46 → 1/2 | triangular truncation + Stein interpolation | 9.5 |
| 2 | `magic-1` | magic (7.85) | 2<sup>−Θ(k log k)</sup> → 2<sup>−Θ(k)</sup> | Minkowski's **second** theorem on Barnes–Wall | 9.0 |
| 3 | `learning-10` | learning (7.88) | s → √s polylog s | polynomial Freiman–Ruzsa (GGMT 2023) | 9.5 |
| 4 | `shannon-entropy-1` | Shannon/entropy (7.65/7.30) | 2δ log(d_Ad_B) → sharp | canonical complement + majorization | 9.0 |
| 5 | `qldpc-ft-2` | qLDPC + FT (8.35/7.80) | N_CCZ(B) for **F**<sub>1024</sub> | self-dual normal bases + trilinear trace tensor | 9.0 |
| 6 | `gibbs-mixing-7` | Gibbs/mixing (7.43) | poly → e<sup>Ω(n)</sup> | Schur–Weyl instead of Lieb–Robinson | 9.0 |
| 7 | `magic-3` | magic (7.85) | χ_G(\|M⟩<sup>⊗2</sup>) ∈ {3,4} → 4 | secants of the spinor variety + Kruskal averaging | 9.0 |
| 8 | `lieb-robinson-4` | open systems/LR (7.10) | e<sup>\|X\|+\|Y\|</sup> → \|X\|<sup>n</sup>\|Y\|<sup>n</sup> | Koteck**ý**–Preiss with tuned polymer weight | 9.0 |

---

## 1. `gibbs-mixing-3` — the sharp constant in the coherent quantum Metropolis discriminant

**Source:** arXiv:**2405.20322**, Gilyén, Chen, Doriguello, Kastoryano (2024). File `main.tex` ~line 2170.

**Exact statement (quote):**

> ```
> \begin{lemma}\label{lem:ADiscBound}
> For every matrix $\vA\in\mathbb{C}^{d\times d}$ it holds that
>     $\nrm{\CS_c[(\CS^-[\vA])^\dagger\CS^-[\vA]]}=\mathcal{O}(\|\vA^\dagger\vA\|)$.
> \end{lemma}
> [...]
> We conjecture that \Cref{lem:ADiscBound} holds with the tight bound
> $\norm{\CS_c[(\CS^-[\vA])^\dagger\CS^-[\vA]]}\leq\frac{1}{2}\|\vA^\dagger\vA\|$.
> ```

**Plain-math restatement.** Fix a Hamiltonian `H` with Bohr-frequency decomposition
`A = Σ_ν A_ν`. Define the *negative-frequency truncation* `S⁻[A] = Σ_{ν<0} A_ν` and the
*coherent filter* `S_c[A] = Σ_ν A_ν / (2 cosh(ν/4)) = ∫_ℝ A(t) / cosh(2πt) dt`. **Conjecture:**
for every `A ∈ ℂ^{d×d}`,
`‖ S_c[(S⁻[A])† S⁻[A]] ‖ ≤ ½ ‖A†A‖`.
The published proof gives the same inequality with constant `≈ (1 + 5.81)² ≈ 46`. So: prove the
constant `1/2`, or exhibit `A` with ratio `> 1/2` and find the true extremal constant.

**Why now (Phase 1 evidence).** Gibbs/mixing is area #6 at **7.43** with the highest submission-fit
score in the table before magic (9.0), and `predictions.md` §2.6 names this cluster as "the purest
'we improve the constant' area in quantum information" with functional-inequality transfer as the
explicit expected technique. The area's 2026 talk count (11) is its best year ever
(`topic_trends.md`), and IPAM-2028 has **Cambyse Rouzé**, a quantum-functional-inequalities
specialist, as an organizer. Crucially this constant is *not* a mixing-time constant: it is the
block-encoding subnormalisation of the whole discrete-time quantum Metropolis–Hastings algorithm,
so it sits at the algorithmic end that chair **Fawzi** ("algorithmic questions") reads. Verified
openness: 50 citing papers surveyed via Semantic Scholar, no resolution.

**Attack (5 steps, first tool named).**
1. **First tool: recognise `S⁻` as a triangular truncation in the Bohr-frequency basis and
   `S_c` as convolution with the Poisson-type kernel `1/cosh(2πt)`.** Write the composite as a
   Schur multiplier with symbol `1_{ν_i,ν_j<0} / (2 cosh((ν_i−ν_j)/4))` and compute its exact
   Schur-multiplier (Haagerup) norm. The whole point of the `cosh` kernel is that it kills the
   classical `log d` blow-up of triangular truncation (Kwapień–Pełczyński, Bhatia–Choi–Davis).
2. Run Stein/Hadamard three-lines interpolation on the strip `|Im z| ≤ 1/4`: `S_c` is literally
   the boundary-value average of an analytic family, which is the standard route to a clean
   constant like `1/2`.
3. Numerically maximise the ratio over random `A` with 2-, 3-, and 4-point Bohr spectra. Locate
   the extremiser; the conjectured `1/2` smells like a two-level extremiser.
4. If the numerics exceed `1/2`: extract the extremal configuration, prove the improved lower
   bound analytically, and state the corrected sharp constant — an equally complete paper.
5. Propagate the constant into the block-encoding subnormalisation of §? of 2405.20322 and state
   the corresponding gate-count improvement for the coherent Gibbs sampler.

**Kill criteria (≈2 h).** (a) A 5-minute numerical sweep over random `A` with small Bohr spectra
produces ratios that neither concentrate nor cap near any clean value (i.e. the ratio grows with
`d`) — then the conjecture is false in the strong form *and* there is no clean replacement, and
the paper degenerates into "the constant is between 1.7 and 46". (b) The Schur-multiplier symbol
turns out not to be completely bounded uniformly in the number of Bohr frequencies, which would
mean the `cosh` kernel does not in fact tame the truncation and the problem is a genuine
`cb`-norm hard case. (c) Someone in the 50-citation set has silently fixed the constant in a
follow-up appendix — check `2606.26090` and `2510.03090` first.

**Predicted headline.** *"We improve the discriminant-norm constant of the coherent quantum
Metropolis–Hastings sampler from 46 to the optimal 1/2, tightening the block-encoding
subnormalisation — and hence the query cost — of quantum Gibbs sampling by a factor of ~9."*

---

## 2. `magic-1` — the explicit δ_k relating stabilizer rank to stabilizer fidelity

**Source:** arXiv:**2410.24202**, Mehraban & Tahmasbi (STOC 2025). Best partial answer:
arXiv:2503.04101, Kalra & Sinha (*Quantum*, 29 Jul 2026).

**Exact statement (quote):**

> We note that our result only proves the existence of $\delta_k$; we leave a more concrete
> relationship to future work. We conjecture that $\delta_k \geq 2^{-k}/C$ for an absolute
> constant $C$. The above result holds for approximate rank $\chi_\delta$ for any
> $0 \leq \delta < \delta_k$.

**Plain-math restatement.** For each `k` let `δ_k` be the largest constant such that every
`n`-qubit pure state `|φ⟩` with exact stabilizer rank `χ(φ) ≤ k` has stabilizer fidelity
`F(φ) = max_{|s⟩∈Stab_n} |⟨s|φ⟩|² ≥ δ_k`, uniformly in `n`. Equivalently: **lower bound the
smallest nonzero eigenvalue of the Gram matrix of any `k` linearly independent `n`-qubit
stabilizer states, uniformly in `n`.** Known: `δ_k ≥ e^{−1}(2k)^{−(2k+1)} = 2^{−Θ(k log k)}`
(Kalra–Sinha, via Minkowski's *first* theorem on the Barnes–Wall lattice `BW_n`). Conjectured:
`δ_k ≥ 2^{−k}/C`. **The whole gap is `k log k` vs `k` in the exponent.**

**Why now (Phase 1 evidence).** Magic is one of only two topics `topic_trends.md` flags as
*genuinely emerging* (1.8% → 5.3%, ratio **2.49**), scores **7.85** with the best 10-page-fit
score on the whole board (9.5), and the SciRate slice is disproportionately magic at the very top
(ranks 2 and 6). `predictions.md` §4.3 names "best-known lower bounds on stabilizer rank … are
notoriously loose" as the mining target and documents *five years of slack* via the hindcast match
to QIP 2022's "Lower Bounds on Stabilizer Rank". The enabling fact is fresh: the Barnes–Wall
route is only 16 months old, and **nobody has applied Minkowski's second theorem** — Kalra–Sinha
themselves list "find more relations between eigenvalues and the extent" as their open problem.
This is the single crispest sharp-vs-loose gap in the entire corpus.

**Attack (5 steps, first tool named).**
1. **First tool: Minkowski's *second* theorem on the `ℤ[i]`-lattice spanned by the `k` stabilizer
   states inside `BW_n`.** Kalra–Sinha use only `det(G) ≥ (2k)^{−2k}` plus AM–GM, discarding all
   but one eigenvalue. Minkowski II controls all `2k` successive minima simultaneously
   (`∏ λ_i ≤ 2^{2k} vol`), which is exactly the missing eigenvalue profile.
2. Exploit rigidity: `|⟨s|s'⟩|² ∈ {0} ∪ {2^{−j}}`, so `G` is a `k×k` Hermitian matrix over
   `ℤ[ζ_8, 1/√2]` with unit diagonal. Clear denominators to make `G` integral over `ℤ[ζ_8]` and
   apply a **Liouville-type arithmetic separation bound**: `λ_min ≥ 1/(denominator × |Norm det|)`.
   If the denominators are `2^{O(k)}`, this gives `2^{−O(k)}` immediately, with no lattice theory.
3. Note the `n`-dependence drops out — only the intersection pattern of `k` Lagrangian subspaces
   of `F_2^{2n}` matters — so classify the near-singular configurations as a finite matroid /
   spherical-building problem for each `k`.
4. Compute `k = 2, 3, 4` exhaustively by computer algebra to see whether the truth is `2^{−Θ(k)}`
   or `2^{−Θ(k log k)}`.
5. If the truth is `2^{−Θ(k log k)}`: build the matching **construction** from nested Reed–Muller /
   Barnes–Wall sublattice families (the kissing-number growth of `BW_n` is the right generator) —
   a refutation is as publishable as a proof, and arguably easier.

**Kill criteria (≈2 h).** (a) The denominators in step 2 are already `2^{Θ(k log k)}` for `k = 3`
— then arithmetic separation cannot beat the lattice bound and the "easy" route is dead. (b) A
small-`k` computer search finds a `k`-tuple with Gram eigenvalue below `2^{−ck log k}` for
`c > 0` — the conjecture is false, pivot to the construction (still a paper, but a different one).
(c) Minkowski II applied to `BW_n` gives only `∏λ_i` control that reduces, after the same AM–GM,
to the *same* `(2k)^{−2k}` — i.e. the second theorem adds nothing because the lattice is too
symmetric. Check this first; it is a 20-minute calculation and is the highest-probability failure.

**Predicted headline.** *"We improve the stabilizer-rank-to-fidelity constant from
2^{−Θ(k log k)} to 2^{−O(k)}, confirming the Mehraban–Tahmasbi conjecture and upgrading the
stabilizer-rank lower bound for |H⟩^{⊗n} from Ω(n/log n) to Ω(n)."*

---

## 3. `learning-10` — Pauli sparsity vs Pauli dimensionality (the Sanyal analogue)

**Source:** arXiv:**2510.00168**, Grewal et al. (UT Austin), file `sparse.tex` ~line 123.

**Exact statement (quote):**

> We note that for Fourier sparsity $s$, the Fourier dimensionality is bounded above by
> $O(\sqrt{s}\log s)$~\cite{sanyal2019fourier}. It is an open problem if a similar non-trivial
> bound exists for Pauli sparsity and Pauli dimensionality.

**Plain-math restatement.** Expand a `2^n × 2^n` unitary in the Weyl basis, `U = Σ_P a_P P`.
Let `s = |supp(a)|` (Pauli sparsity) and `k = dim_{F_2} ⟨supp(a)⟩ ⊆ F_2^{2n}` (Pauli
dimensionality). Trivially `k ≤ s`. **Open:** is `k = o(s)`, ideally `k = O(√s · polylog s)`,
for every unitary? Or is there a family with `k = Ω(s)`? This is a purely combinatorial statement
about subsets of the symplectic space `F_2^{2n}` — no quantum machinery is needed to state or
attack it.

**Why now (Phase 1 evidence).** Learning is the **largest topic by volume** at QIP (12.7% of
2025–26 talks, 41 talks, second-steepest slope +1.32pp/yr) and area score **7.88**, and it
dominates the readable part of the SciRate slice (19.4% of scites, three of the top seven papers).
`predictions.md` §4.2 names "learnability boundaries" as the mining target. The enabling fact is
external and recent: **polynomial Freiman–Ruzsa is now a theorem** (Gowers–Green–Manners–Tao,
2023), which is precisely the tool the Boolean case never had. `ten_page_fit = 10` — the highest
score assigned anywhere in the corpus, and the campaign's verifier called it "the single most
self-contained item in this list." Openness verified against the 3 citing papers including
2604.00203 (Honjani–Heidari), which works in adjacent territory without proving any such bound.

**Attack (5 steps, first tool named).**
1. **First tool: polynomial Freiman–Ruzsa over `F_2^{2n}` applied to `supp(a)`.** Products of Weyl
   operators are Weyl operators, so `supp(a)` is closed under an *approximate* group operation —
   the exact hypothesis PFR is built for. PFR then says `supp(a)` is covered by `poly(K)`
   translates of a subgroup of size `≤ |supp(a)|`, bounding the span.
2. Feed in the extra rigidity unitarity provides that the Boolean case lacks: `Σ|a_P|² = 1` and
   the convolution identity `a * ā = δ` forced by `UU† = I`, with symplectic commutator phases
   `(−1)^{⟨P,Q⟩}` in every cross term. This is where the quantum problem should be *easier* than
   Sanyal's.
3. Transplant Sanyal's actual argument (rank of the Fourier-support matrix / span of the support)
   to the symplectic form, replacing "degree of an `F_2`-polynomial" by "level in the Clifford
   hierarchy".
4. In parallel, hunt for `k = Θ(s)` counterexamples inside Clifford orbits and stabilizer-code
   constructions — a Clifford-conjugated Pauli-sparse unitary with support a full Lagrangian is
   the obvious candidate shape.
5. Cash out: plug the bound into Grewal et al.'s rounding step (cost `exp(k)`) to convert their
   improper learner for Pauli-sparse unitaries into a **proper quasi-polynomial-time** learner.

**Kill criteria (≈2 h).** (a) A 30-minute search finds an explicit unitary family (e.g. a
Clifford-conjugated sum over a Lagrangian subspace) with `k = Θ(s)` — the conjecture is false;
this is a *good* outcome only if the family is natural, otherwise it kills the payoff (the
learning application dies with it). (b) The doubling constant `K` of `supp(a)` is unbounded
(`|supp(a)+supp(a)| ≫ s^{1+ε}`) for generic unitaries — then PFR gives nothing and the whole
additive-combinatorics route collapses; check this on random sparse unitaries first, it is the
single fastest disqualifier. (c) Sanyal's `√s log s` turns out to use Boolean-specific
`F_2`-polynomial degree structure with no symplectic analogue and no substitute rigidity.

**Predicted headline.** *"We prove every Pauli-`s`-sparse unitary has Pauli dimensionality
O(√s log s), improving the trivial bound `k ≤ s` and converting the Grewal et al. improper learner
for Pauli-sparse unitaries into a proper quasi-polynomial-time algorithm."*

---

## 4. `shannon-entropy-1` — the sharp continuity modulus for quantum mutual information

**Source:** arXiv:**2607.24687**, Berta, Costa Rico, Kossmann, Lami, Zeiss (RWTH Aachen / SNS Pisa),
"Sharp continuity of quantum conditional entropy", Conclusion. Parent problem posed by
**Nilanjana Datta** at the BIRS 26w5621 open-problem session.

**Exact statement (quote):**

> Natural next steps are to propagate this improvement through applications in quantum information
> theory and to seek sharp moduli of continuity for quantum mutual information and quantum
> conditional mutual information. Further directions include bounds parameterized by fidelity or
> purified distance, energy-constrained infinite-dimensional versions, and a formulation in terms
> of quantum couplings that may connect the classical and quantum arguments.

**Plain-math restatement.** For bipartite `ρ, σ` with `T(ρ,σ) ≤ δ`, find the **smallest**
`g(δ, d_A, d_B)` with `|I(A:B)_ρ − I(A:B)_σ| ≤ g`, together with states attaining it. Current
state of the art is the Alicki–Fannes–Winter form `2δ log(d_A d_B) + (1+δ) h_2(δ/(1+δ))`. The
conditional-entropy analogue was *just settled* in July 2026 with the sharp modulus
`h_2(δ) + δ log(d²−1)` — the `log(d²−1)` being `log dim su(d)`. **Target:** the analogous sharp
`log(d_A²−1)`/`log(d_B²−1)`-type constant for `I(A:B)`, and the extremal state family.

**Why now (Phase 1 evidence).** This is the **PC-alignment play**, and `predictions.md` is
unambiguous that PC alignment is the single most actionable fact available: chair **Omar Fawzi**
(quantum Shannon theory), Singapore general chair **Marco Tomamichel** (entropies, hypothesis
testing), Steering's **Datta** and **Beigi** — four people whose primary output is entropic
inequalities. Areas #5 (7.65) and #7 (7.30) both feed this. The timing is the strongest in the
corpus: BIRS **26w5621, "Additivity Problems in Quantum and Classical Information Theory",
12–17 July 2026** — where Datta posed the parent problem — is **three months before the 5 Oct 2026
deadline**, and the enabling technique (the "canonical complement" construction) is **weeks old**
with **zero** Semantic Scholar citations. Continuity moduli are the workhorse constants of every
one-shot converse, so every factor of 2 propagates. This is the highest-leverage
"fresh technique, named next target, sympathetic PC" combination on the board.

**Attack (5 steps, first tool named).**
1. **First tool: the canonical-complement construction of Berta–Costa Rico–Kossmann–Lami–Zeiss.**
   For the optimal `σ`, build `σ̂` supported on the orthocomplement of the maximal eigenvector in
   the `(d²−1)`-dimensional traceless sector; the `log(d²−1)` is the dimension of the adjoint
   orbit. Write `I(A:B) = H(A) − H(A|B)` and apply the construction to each term — the point is
   that the two terms have *different* extremal configurations, so the sharp constant is **not**
   additive, and locating the joint extremiser is the paper.
2. Reduce the optimisation over state pairs at fixed trace distance to a one-parameter family of
   "staircase" spectra by **majorization / Schur-convexity** (Alhejji–Smith conditional-fibre
   decomposition), turning it into a finite-dimensional concave maximisation.
3. Do `d_A = d_B = 2, 3` numerically (SDP + concave envelope of the support function) and
   *guess the extremiser* before proving anything.
4. Settle the **classical** sharp modulus for mutual information first (Alhejji–Smith style) — it
   is very likely a complete paper on its own and is the natural milestone at the halfway point.
5. Bonus section: the **quantum-coupling / optimal-transport** formulation the authors themselves
   flag — interpolate `ρ → σ` along a Bures/`W_1` geodesic and integrate `d/dt I(A:B)`; sharpness
   becomes identification of the extremal geodesic. Treat CMI only as a lower-bound-example
   section (no sharp classical CMI modulus exists, so do not promise it).

**Kill criteria (≈2 h).** (a) The two-term decomposition `H(A) − H(A|B)` yields extremisers that
provably cannot be simultaneously attained *and* the gap between the resulting upper and lower
constants is a factor `≥ 2` with no visible interpolation — then the "sharp" claim is out of reach
and only a marginal AFW improvement remains, which will not carry a QIP submission. (b) Numerics
at `d = 2, 3` show the extremal family is not Weyl-covariant, killing the representation-theoretic
identification of the constant with `log dim su(d)` and leaving no guessable closed form.
(c) One of the RWTH/Pisa authors, or a BIRS 26w5621 participant, has already posted the mutual
information case — this is a **crowded, freshly opened** problem and the openness check must be
re-run the day the audition starts. This is the highest scoop-risk item on the shortlist.

**Predicted headline.** *"We determine the sharp dimension-dependent uniform continuity modulus for
quantum mutual information, improving the Alicki–Fannes–Winter constant from `2δ log(d_A d_B)` to
`δ log((d_A²−1)(d_B²−1))^{1/2}`-type sharp form, with matching extremal states."*

---

## 5. `qldpc-ft-2` — the minimal CCZ count over self-dual bases in constant-overhead distillation

**Source:** arXiv:**2408.07764**, Wills, Hsieh, Yamasaki (*Nature Physics* 2025), Open Question 3.

**Exact statement (quote):**

> **Open Question 3:** How can we analytically determine the isomorphism between $2^{10}$-dimensional
> qudits and $10$ qubits (specified by a self-dual basis of $\mathbb{F}_{1024}$ over $\mathbb{F}_2$)
> which leads to the decomposition of our $10$-qubit non-Clifford gate containing the smallest number
> of $CCZ$ gates? In the case of $\mathbb{F}_{q}$ for $q=2^{s}$ with fixed $s=10$, we may be able to
> try an exhaustive search of all the self-dual bases, but can we efficiently identify the optimal
> solution for general $s$?

**Plain-math restatement.** Fix `s` and a self-dual basis `B = {b_1,…,b_s}` of `F_{2^s}/F_2`.
The paper's transversal diagonal non-Clifford qudit gate `exp(iπ tr(poly(η)))` decomposes uniquely
into `Z`, `CZ`, `CCZ` factors; the CCZ count `N_CCZ(B)` is the number of surviving degree-3
monomials, i.e. **the support size of the symmetric 3-tensor `T_{ijk} = tr(b_i b_j b_k)`**.
Compute `min_B N_CCZ(B)` (concretely for `s = 10`, `F_1024`), and give a `poly(s)` algorithm for
general `s` — or prove the optimisation is NP-hard.

**Why now (Phase 1 evidence).** This is the only shortlist item sitting simultaneously in area #1
(**error-correcting codes, 8.35** — the top-scored eligible area, ratio 1.76, strongest buzz of
anything in `signals.md`) and area #4 (**fault tolerance, 7.80** — 2.7% → 9.6%, ratio **3.14**,
the single clearest signal in 765 talks). `predictions.md` §4.4 names "distillation/cultivation
overhead constants" as the mining target and flags the stackexchange 15-to-1 thread as the live
practitioner symptom. The asymptotic exponent `γ` is already 0 — **every remaining improvement to
constant-overhead distillation is exactly of this constant-factor kind**, which is the campaign
brief verbatim. Openness verified against 53 citing papers.

**Attack (4 steps, first tool named).**
1. **First tool: the classification of self-dual normal bases (Seroussi–Lempel; Lempel–Weinberger).**
   Self-dual bases of `F_{2^s}/F_2` exist iff `s` odd or `s ≡ 2 (mod 4)` — note `s = 10 ≡ 2 (mod 4)`,
   so the case of interest is exactly on the boundary. Compute `T` for the self-dual *normal* basis,
   whose Frobenius cyclic symmetry makes `T_{ijk}` depend only on `j−i, k−i`, collapsing the
   `s³` tensor to `s²` values, and conjecture extremality.
2. Quotient the search space by the automorphism/orthogonal group acting on self-dual bases, then
   run the reduced exhaustive search at `s = 10` to get the exact minimum — a finite computation.
3. Prove a matching **unconditional lower bound** by a character-sum/uncertainty-principle argument:
   `N_CCZ(B)` is a Walsh–Hadamard coefficient count over `F_{2^s}`, and Donoho–Stark/Meshulam-type
   uncertainty gives `N_CCZ ≥ f(s)`. Pair with the `s = 10` upper bound.
4. For general `s`: either give the poly-time selection algorithm via the code-theoretic reading
   (`B ↦ supp(T)` resembles the trace-dual construction of BCH/Kerdock codes, so Griesmer-type
   minimum-weight bounds apply), **or** reduce from a known hard basis-selection/tensor-sparsity
   problem over `F_2` to prove NP-hardness — an equally publishable answer.

**Kill criteria (≈2 h).** (a) The reduced search space at `s = 10` is still larger than ~`10^9`
after quotienting by the automorphism group — then step 2 does not terminate and the "exact
value for `F_1024`" headline dies, leaving only the asymptotic half. (b) `N_CCZ` turns out to be
**basis-independent** (the trilinear trace form is `GL`-equivalent across all self-dual bases) —
then the open question is vacuous and the audition ends in 30 minutes. *Check this first; it is
the cheapest and most decisive test.* (c) The self-dual normal basis is not extremal and the
minimiser looks structureless in small cases (`s = 3, 5, 6`), removing any hope of an analytic
characterisation.

**Predicted headline.** *"We determine `min_B N_CCZ(B) = ...` for `F_1024`, cutting the CCZ
conversion overhead of the only known constant-overhead magic-state-distillation protocol by a
factor of ~X, and show the general-`s` basis-selection problem is NP-hard."*

---

## 6. `gibbs-mixing-7` — slow mixing for the transverse-field Curie–Weiss Gibbs sampler

**Source:** arXiv:**2411.04300**, Gamarnik, Kiani, Zlokapa (2024), "Lower bounds for dense Ising
models" paragraph.

**Exact statement (quote):**

> Another open question is whether mixing time lower bounds can be established for \emph{dense}
> Ising models with a transverse field, such as the all to all connected Curie-Weiss model, in the
> quantum setting. Here, for example, the Hamiltonian takes the form
> $H = -n^{-1}\sum_{1 \leq i < j \leq n} Z_i Z_j - h \sum_{i=1}^n X_i$.
> Without the transverse field ($h=0$), slow mixing is well-understood for these models due to the
> presence of a free energy barrier that scales linearly with the system size~\cite{levin2017markov}.
> However, in the quantum case with a transverse field, we currently cannot bound the locality of the
> Gibbs sampler. Standard tools like Lieb-Robinson bounds fail for dense Hamiltonians because the
> interaction range is not bounded geometrically in a lattice.

**Plain-math restatement.** Let `H = −n^{−1} Σ_{i<j} Z_i Z_j − h Σ_i X_i` and let `L` be the
Davies or CKG Gibbs sampler for `e^{−βH}/Z`. **Prove `t_mix(L) = e^{Ω(n)}` (or at least
superpolynomial) for `β` large and `h` small constant.** The authors' quantum bottleneck lemma
needs geometric locality via Lieb–Robinson, which does not exist here — that is exactly the
obstruction to remove.

**Why now (Phase 1 evidence).** Gibbs/mixing is #6 (**7.43**) with 11 talks in 2026, its best
year, and `predictions.md` notes the subject "has moved from existence results to quantitative
ones". The decisive new fact is *inside the corpus*: `gibbs-mixing-1` (arXiv:**2607.21798**,
Basso–Bergamaschi–Lin–Ragone–Stubbs, July 2026) proves a sharp `Θ(1)`/`Θ(1/n)` Davies gap for the
**mean-field Heisenberg ferromagnet** by reducing the whole Lindbladian, via **Schur–Weyl duality**,
to a tridiagonal birth–death chain on `SU(2)×S_n` irrep labels. That reduction is exactly the tool
that dissolves the Lieb–Robinson obstruction Gamarnik–Kiani–Zlokapa cite: **replace locality by
symmetry.** The two papers have never been combined. This is the highest "surprise potential"
item on the shortlist — the obstruction the authors named is not an obstruction at all for the
model they named.

**Attack (5 steps, first tool named).**
1. **First tool: Schur–Weyl restriction of the sampler to the `SU(2)×S_n` commutant**, following
   the reduction in 2607.21798. The transverse-field Curie–Weiss Hamiltonian is
   permutation-symmetric, so both `H` and (with the right jump set) the Lindbladian preserve the
   total-spin decomposition, collapsing to a low-dimensional Jacobi / birth–death chain.
2. Fix the jump operators: for the **Davies** generator the single-site Pauli jumps are already
   symmetric; for **CKG** they are not unless chosen to be, so state the CKG result for a
   symmetrised jump set and flag the general case.
3. Compute the stationary measure of the induced birth–death chain by Laplace/large-deviation
   asymptotics on the exactly solvable mean-field free energy (spin-coherent-state /
   Holstein–Primakoff), exhibiting the `Θ(n)` free-energy barrier at low `β`, small `h`.
4. Apply the **Gamarnik–Kiani–Zlokapa quantum bottleneck lemma in the total-spin coordinate**
   rather than a Hamming coordinate — the required "distance" is the number of jump operators,
   which is small in the symmetric sector. Conclude `t_mix = e^{Ω(n)}`.
5. Contrast with 2607.21798's `Θ(1/n)` gap for the *Heisenberg* ferromagnet to state the clean
   dichotomy: **discrete symmetry breaking is an unconditional obstruction to mean-field quantum
   Gibbs sampling; continuous symmetry breaking is not.**

**Kill criteria (≈2 h).** (a) The symmetric sector is not invariant for any physically reasonable
jump set — i.e. the Davies generator mixes total-spin sectors at order `h`, so the birth–death
reduction leaks and the bottleneck argument needs a full non-symmetric treatment. *Test this in
the first 30 minutes; it is the load-bearing assumption.* (b) The bottleneck ratio computed in
step 3 is only `e^{−O(√n)}` or `poly(n)^{-1}` because the transverse field tunnels through the
barrier at rate `h^n` but the *sampler* does not have to follow the physical dynamics — i.e.
the free-energy barrier exists for `H` but not for `L`, giving merely polynomial slowdown.
(c) The result is already implicit in 2607.21798's companion analysis of the transverse-field
case — grep that paper for "Curie–Weiss" before starting.

**Predicted headline.** *"We prove `e^{Ω(n)}` mixing-time lower bounds for the Davies and CKG
Gibbs samplers of the transverse-field Curie–Weiss model — the first slow-mixing lower bound for a
dense non-commuting Hamiltonian — by replacing the Lieb–Robinson step with Schur–Weyl symmetry."*

---

## 7. `magic-3` — the Gaussian rank of two copies of the fermionic magic state

**Source:** arXiv:**2307.12654**, Cudby & Strelchuk (Cambridge), revised 2025.

**Exact statement (quote):**

> Based on the numerical results discussed in~\autoref{sec:numerical}, we conjecture that the
> Gaussian rank of 2 copies of $\ket{M}$ is $\chi_2(\ket{M}) = 4$.

**Plain-math restatement.** Let `|M⟩ = (|0⟩ + |15⟩)/√2` be the canonical 4-qubit (8-Majorana)
fermionic magic state, with Gaussian rank `χ_G(|M⟩) = 2`, hence `χ_G(|M⟩^{⊗2}) ≤ 4`.
**Conjecture: `χ_G(|M⟩^{⊗2}) = 4`,** i.e. no rank-3 exact Gaussian decomposition exists. Proved
only under a `Z_3Z_4`-symmetry restriction; hundreds of CPU-hours of failed global optimisation
otherwise. Equivalently, in algebraic geometry: **does `|M⟩^{⊗2}` lie on `σ_3(S_8)`, the third
secant variety of the spinor variety?** (Fermionic Gaussian states *are* the pure spinors.)

**Why now (Phase 1 evidence).** Magic (**7.85**, ratio 2.49, fit 9.5) plus the fermionic /
matchgate thread that `predictions.md` §4.3 names explicitly ("matchgate & fermionic-Gaussian
hierarchies"), anchored by SciRate **rank 2** — `2602.05425`, matchgate synthesis via Clifford
matchgates and `T` gates, 45 scites — and `2602.05058` (learning fermionic linear optics, rank 7).
This is the fermionic analogue of the Bravyi–Smith–Smolin question about `χ(|T⟩^{⊗2})` and the
base case of the whole Gaussian-rank hierarchy: any strict submultiplicativity at *any* finite `k`
immediately lowers the exponent of matchgate-plus-magic classical simulation, exactly as the
6-copy cat-state trick did for `|T⟩`. Openness verified across 34 citing papers. **This is the
most decidable item on the board** — one explicit 8-qubit state, one finite question, and two
independent routes (representation theory, algebraic geometry) each of 10-page size.

**Attack (5 steps, first tool named).**
1. **First tool (most direct): a Kruskal-type symmetrisation/averaging lemma.** `|M⟩^{⊗2}` is
   fixed by an explicit finite group `G ⊂` the Clifford–matchgate group. Show any *minimal-length*
   Gaussian decomposition can be averaged over `G` **without increasing its length** — this
   promotes the authors' `Z_3Z_4`-restricted theorem to the full conjecture in one step. Kruskal
   uniqueness of minimal decompositions over the spinor variety is the technical input.
2. If averaging fails, go to algebraic geometry: exhibit one explicit invariant vanishing on
   `σ_3(S_8)` but not on `|M⟩^{⊗2}`, using Cartan's pure-spinor quadrics plus the known equations
   and dimensions of secants of spinor varieties (Landsberg–Weyman; Angelini).
3. Certify numerically first: homotopy continuation (Bertini) with `α`-theory certification to
   *exclude* rank 3 rigorously, then reverse-engineer a human-readable obstruction from the
   witness set.
4. Compute the fermionic Gaussian **extent** `ξ_G(|M⟩^{⊗2})` exactly and combine with an
   extent-vs-rank inequality (Reardon-Smith et al.; Dias–König) as an independent cross-check.
5. Extend to the approximate statement the authors also conjecture (no good rank-3 approximate
   decomposition, 2 or 3 copies) — this is the section that makes the paper matter for simulation.

**Kill criteria (≈2 h).** (a) `dim σ_3(S_8)` equals or exceeds the ambient dimension, i.e. `σ_3`
is *defective in the wrong direction* and fills the space — then no separating invariant exists
and the conjecture would be **false**; the authors' numerics say otherwise, but this dimension
count is a 15-minute check and must be step zero. (b) The symmetry group `G` fixing `|M⟩^{⊗2}`
acts with a fixed-point set large enough that averaging a rank-3 decomposition genuinely can
increase length (Kruskal condition fails for triples of pure spinors) — route 1 dies and only
the heavy Gröbner route remains, which is >10 pages. (c) 8 modes is past the classified range for
`σ_3(S_n)` *and* no explicit equations are computable at that size in reasonable memory.

**Predicted headline.** *"We prove `χ_G(|M⟩^{⊗2}) = 4` unconditionally, removing the symmetry
restriction of Cudby–Strelchuk and establishing the first unconditional fermionic Gaussian-rank
lower bound above the trivial one — the fermionic counterpart of a statement still missing for
qubits."*

---

## 8. `lieb-robinson-4` — Conjecture DC: polynomial prefactors for short-range Gibbs clustering

**Source:** arXiv:**2310.09182**, Capel, Moscolari, Teufel, Wessel, Conjecture `conj:DC`.

**Exact statement (quote):**

> ```
> \begin{conjecture}\label{conj:DC}
> Let~\(C_\interaction\), \(b>0\) and \(\nu\in \N\), then there exists \(\beta^*\), \(C_\DC\),
> \(c_\DC>0\) and \(n\in \N\) such that the following holds:
> Let~\(\Psi\) be an interaction on~\(\Z^\nu\) such that \(\norm{\Psi}\sr{b}<C_\interaction\).
> Then, for every \(\beta<\beta^*\) and \(\Lambda \Subset \Z^\nu\), the Gibbs state~\(\rho^{\Lambda}_\beta\)
> satisfies decay of correlations ... with
>     \Cov_{\rho^\Lambda_\beta}(X;Y) \leq C_\DC \, \abs{X}^n \, \abs{Y}^n \, \e^{-c_\DC \dist{X,Y}}
> for all \(X\), \(Y \subset \Lambda\).
> \end{conjecture}
> ```

**Plain-math restatement.** For interactions on `Z^ν` with *exponentially decaying* (not strictly
finite) range and `β < β*(ν, b, C)`, prove uniform exponential clustering with a prefactor that is
only **polynomial** in the region sizes: `Cov(X;Y) ≤ C |X|^n |Y|^n e^{−c dist(X,Y)}`. The
finite-range case is Kliesch–Gogolin–Kastoryano–Riera–Eisert 2014. The claimed short-range proof
(Fröhlich–Ueltschi) was found in 2024 to deliver only the useless prefactor `e^{|X|+|Y|}`.
**The entire gap is `e^{|X|+|Y|}` vs `|X|^n |Y|^n`.**

**Why now (Phase 1 evidence).** `predictions.md` §2.8 puts open systems / Lieb–Robinson at **7.10**
with the joint-highest fit score (9.5) and says explicitly that its value is as a **technique
reservoir whose improvements are immediately consumed by areas #1, #2 and #6**. That is exactly
this item: uniform LPPL and local indistinguishability of high-temperature Gibbs states are the
**input assumptions of essentially all modern Gibbs-sampler mixing-time and Gibbs-state-learning
arguments**, so closing this upgrades an entire downstream literature from "finite-range" to
"short-range" at zero cost to the consumers — including three other entries in this very corpus.
The verifier called it "the single most surgically-scoped item in this list". The prior proof's
failure was only *discovered* in 2024 (Bluhm, private communication recorded in the source paper),
so the problem has been genuinely open for under two years. Openness re-verified against
arXiv:2508.15907 (Adhikari–Henheik–Lemm–Wessel 2025), whose Theorem 2.2 still carries the bad
`exp(C(|X|+|Y|))` prefactor.

**Attack (5 steps, first tool named).**
1. **First tool: cluster/polymer expansion with the Kotecký–Preiss convergence criterion and a
   weight function that charges the exponential tail geometrically**, so that connected clusters
   touching `X` contribute `|X|` rather than `2^{|X|}`. The finite-range proof is a polymer
   expansion; the only defect is that the naive polymer weight picks up a factor *per site* of
   `X` and `Y`.
2. Control the entropy factor with sharp counting bounds for connected subsets of `Z^ν` containing
   a fixed set `X` (Penrose-tree / Cayley-formula estimates) — this is where the polynomial
   exponent `n` is determined, and getting `n` small is the quality metric.
3. Alternative (run in parallel, 30 min to assess): **coarse-grain at scale `L ~ b^{-1} log(|X||Y|)`**,
   turning the exponentially-decaying interaction into a finite-range one on blocks up to error
   `e^{−bL}`, then apply KGK2014 on blocks. The polynomial prefactor then falls out of the block
   count for free. If this works it is the shortest complete proof.
4. Backup route with a different flavour: **Lee–Yang / Barvinok–Patel–Regts polynomial
   interpolation** — prove a zero-free strip for `Z_{β+iz}` with `|z| ≤ Δ = Ω(1)` and read off
   exponential clustering with polynomial prefactor from the analyticity. (Suggested in the
   neighbouring Kimura–Kuwahara work.)
5. Cash out the two corollaries the source paper has already proved *conditional* on Conjecture DC:
   uniform LPPL and local indistinguishability for short-range high-temperature Gibbs states.
   These are free theorems once the conjecture lands and are what make the abstract sing.

**Kill criteria (≈2 h).** (a) The coarse-graining of step 3 forces `β*` to shrink to zero as
`|X|, |Y| → ∞` — the conjecture explicitly allows `β*` to depend on `ν, b, C` but **not** on the
region sizes, so a size-dependent `β*` is a genuine failure, not a technicality. (b) The
Kotecký–Preiss weight that kills the `2^{|X|}` factor simultaneously destroys convergence of the
expansion (the two requirements pull in opposite directions) — this tension is the real
mathematical content and should be visible within an hour of writing down the criterion.
(c) The exponentially-decaying tail generates polymers of unbounded diameter whose count is not
controlled by any tree bound, i.e. the entropy in step 2 is genuinely divergent at fixed `β`.

**Predicted headline.** *"We prove Conjecture DC: high-temperature Gibbs states of
exponentially-decaying interactions on `Z^ν` cluster exponentially with prefactor `|X|²|Y|²`,
replacing the `e^{|X|+|Y|}` of Fröhlich–Ueltschi, and thereby extending uniform LPPL and local
indistinguishability from finite-range to short-range interactions."*

---

## Reserves (ranked)

### R1. `magic-6` — de Silva's Clifford-hierarchy closure conjecture
**arXiv:2605.26983** (Bao, Bene Watts, Chen, Hinsche et al. 2026), restating Conjecture 1 of
de Silva, *Proc. Roy. Soc. A* 2021.

> For any $n$-qudit unitary $V$ and natural number $k$, if $VX_iV^*, VZ_iV^*\in \cC^{(k)}$ for all
> $i=1,2,\dots,n$, then we have $V\in \cC^{(k+1)}$.

Plain: the Clifford-hierarchy membership condition, which quantifies over all `d^{2n}` Paulis, can
be certified on the `2n` generators alone. True for `k = 1, 2`; open for `k ≥ 3`, where `C^(3)` is
not a group. **Why it is a reserve and not a starter:** the `k = 3` case alone is a full paper and
the problem has sat untouched since 2021 with no recorded serious attack, which cuts both ways —
either it is genuinely easy with the 2026 tooling, or it is quietly hard. The 2026 tooling is the
attraction: arXiv:2606.16862 identifies `C^(k)` with **unitary-valued Leibman polynomial maps of
degree ≤ k**, turning the conjecture into "polynomial on generators ⟹ polynomial globally", a
statement with known analogues in nilpotent harmonic analysis. Payoff: unblocks 99% inverse
theorems for Pauli uniformity norms beyond `k = 4`, hence efficient testers for level `k` of the
hierarchy. **Promote if:** the Leibman reformulation reduces cleanly to a generation statement in
the first hour, or the two-qudit `k = 3` base case verifies by computer.

### R2. `learning-5` — remove the log from relative-entropy tomography
**arXiv:2510.07788** (Pelecanos, Spilecki, Wright 2025), building on Flammia–O'Donnell.

> There are even more stringent divergences than Bures ... namely the quantum relative entropy and
> the Bures $\chi^2$-divergence. How many copies are needed to learn a state $\rho$ for either of
> these two divergences?

Plain: rank-`r` states in `ℂ^{d×d}`; currently `O(rd/ε)·log(d/ε)` copies suffice (entangled
measurements) and `Ω(rd/ε)` is necessary. **Close the single `log(d/ε)`.** The log comes from a
lossy black-box Bures→relative-entropy conversion (Flammia–O'Donnell Thm 2.34); a direct
relative-entropy risk analysis of the debiased Keyl estimator, using moment formulas that already
exist, should remove it. `ten_page_fit = 9`, `tractability = 8`. Sits at the **learning × entropy**
intersection, which is the best possible PC-alignment position (largest topic by volume × chair's
own area). It is a reserve only because its headline is a log factor rather than a constant or an
exponent — less dramatic than #1–#8, equally rigorous. **Promote if:** #3 or #4 dies early.

### R3. `shannon-entropy-4` — extended vs non-extended sandwiched Rényi radius
**arXiv:2407.13728** (Ji, Mishra, Mosonyi, Wilde 2024), Remark "Extended left divergence radii".

> It remains an open question whether the right-hand side of \eqref{eq:oneshot-state} provides a
> strictly tighter converse bound compared to replacing the extended left sandwiched Rényi radius
> with the nonextended one.

Plain: for a tuple `ρ_[r]`, compare `R^{D_α}(ρ_[r]) = inf_{τ state} max_x D_α(τ‖ρ_x)` with the
extended version where `τ` ranges over unit-trace **Hermitian** (possibly non-positive) operators.
Does allowing quasi-states ever give a strictly tighter one-shot converse for quantum hypothesis
exclusion? `ten_page_fit = 10`, `tractability = 8` — a finite-dimensional convex-optimisation
comparison where one feasible set is the other intersected with the PSD cone; Sion minimax plus
Moreau decomposition should settle it, with `r = 3` rank-one qutrit tuples (Yu–Oh / KS triads) as
the computable test case. Predicted answer: equality for `r = 2` and commuting families, strict
gap for `r ≥ 3` with an explicit qutrit example. **Promote if:** an entropy-flavoured target is
needed and #4's scoop risk materialises. This one has essentially *zero* scoop risk (the question
is two years old with 9 citing papers and nobody has looked).

---

## Notes for the audition round

- **Run the openness re-check before the clock starts** on #4 (`shannon-entropy-1`) only. It is the
  one item where the enabling paper is weeks old, the problem was posed at a workshop three months
  before the deadline, and a named community is actively looking. Everything else in the top 8 has
  been open ≥ 1 year with a surveyed citation set.
- **Cheapest decisive tests first.** Three items have a sub-30-minute disqualifier that should be
  executed before any real work: #5 (is `N_CCZ` basis-independent?), #6 (is the symmetric sector
  invariant for the Davies jump set?), #7 (`dim σ_3(S_8)` vs ambient).
- **Both-ways-publishable.** #1, #2, #3, #5, #7 and R3 each have an explicitly stated failure mode
  that is itself a complete paper (a counterexample, a matching construction, or an NP-hardness
  proof). Weight this heavily: it roughly halves the variance of the audition.
- **Area coverage.** The eight span all six mined areas and the top six ranked topics in
  `predictions.md`, with two entries each from magic (the best-fit area) and Gibbs/mixing (the
  purest constant-improvement area), and one each from the two hottest areas by trend (qLDPC/FT)
  and by volume (learning). No two items would compete for the same QIP session.
