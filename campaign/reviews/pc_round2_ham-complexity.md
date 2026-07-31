# QIP 2027 — PC review, round 2

**Reviewer persona:** Hamiltonian complexity (local Hamiltonians, spectral gaps, QMA landscape)
**Submission:** *Half Measures: the sharp constant ½ in the discriminant bound for coherent quantum Glauber dynamics*
**Files read:** `campaign/paper/main.tex` (1423 lines), `main.pdf` (20 pp., body 12 pp.), `figures/`, `references.bib`, `response_round1.md`
**External material consulted:** arXiv:2405.20322 v2 LaTeX source (GCDK), arXiv:2604.22996 source (Leng–Jiang–Lin)

**Score: +1 (weak accept). Confidence: 4.**

---

## 1. Summary of the claims, in my own words

Gilyén–Chen–Doriguello–Kastoryano (GCDK) build coherent Glauber/Metropolis Gibbs samplers. The
object that converts a spectral gap into a query count for the coherent construction is not the
gap but the *discriminant matrix* `𝔇` on the doubled space — the negative of a frustration-free
parent Hamiltonian of `|√ρ⟩` — whose operator norm is exactly the smallest subnormalisation of
any block-encoding of it. GCDK bound `‖𝔇‖` through an appendix lemma (their Lemma 6) proved only
up to an unspecified constant, and conjecture in the sentence following it that the lemma holds
with constant ½.

This paper:

1. **Proves the conjecture** (Thm 1): `‖S_c[(S⁻[A])†S⁻[A]]‖ ≤ ½‖A†A‖` for every Hermitian `H`
   and every `A`, strictly for `A ≠ 0`. The proof is one page: in the coordinates `x_i = e^{E_i/2}`
   the outer multiplier is the *normalised Szegő kernel* `Γ_ij = 2√(x_i x_j)/(x_i+x_j)` of the right
   half-plane, which is PSD with unit diagonal; the inner Glauber multiplier is the Möbius
   Schur-class self-map `φ_λ(z) = z/(z+λ)`, so the Pick positivity criterion
   `diag(m)Γdiag(m) ⪯ Γ` holds (given an explicit algebraic proof `P = Δ(J+λC)Δ`); Schur's product
   theorem then converts the unit diagonal into ½.
2. **Sharpness** (Thm 2): `κ(d) = ½` for every `d ≥ 2`, not attained; `κ(1) = 1/8`, attained.
   Plus a rectangular/two-Hamiltonian form (Thm 3).
3. **Downstream** (Thm 4): `‖𝔇‖ ≤ ¼‖𝕋‖ + ‖𝒯†[I]‖`, making the constant in GCDK's Corollary 4
   explicit and optimal; on GCDK's Pauli-lattice model (`‖𝕋‖ = ‖𝒯†[I]‖ = 3n`) this is `3.75 n`,
   against `17.03 n` for the elementary term-by-term certificate at `β‖H‖ = 10⁶` and
   `≈(3.2–6.1)·10³ n` for the authors' *reconstruction* of GCDK's `O(·)`.
4. **β = 0 exactness** (Thm 10): for the lattice model at infinite temperature
   `𝔇 = ¼𝕋 − (3n/4)I` and `‖𝔇‖ = n` exactly; explicitly *no* claim is made for `β > 0` beyond
   an observation on 112 exactly-diagonalised instances (`n ≤ 4`, `β ≤ 5`).
5. **Glauber-specificity**: for Metropolis weights the Pick matrix is indefinite already at
   `d = 2` (Thm 11) and there is an exact `2×2` witness of value
   `49/128 + 3√1649/640 = 0.57316… > ½` (Thm 12); and Prop 13 characterises exactly which
   acceptance weights the argument covers — precisely those whose cogenerator-coordinate symbol
   `ψ(w) = f̃((1−w)/(1+w))` lies in the closed unit ball of `H^∞(𝔻)`.
6. **Honest scoping**: Thm 4 is a *certificate*, not a circuit; Prop 8 proves that the natural
   time-average LCU family `F` provably cannot realise the gain; the walk-free route of
   Leng–Jiang–Lin does not contain `‖𝔇‖` at all and is quadratically better in `n` under a
   stronger warm start.

---

## 2. Evaluation

### 2.1 Correctness — what I personally checked, and how

I re-derived or re-ran essentially every load-bearing computation. All scripts were mine
(numpy/mpmath); I did not use anything from the authors' `figures/src`.

**Mathematics.**

* The proof of Thm 1 is correct. I re-derived each step by hand: the rearrangement
  `⟨v,Gv⟩ = ½Σ_k⟨c^{(k)},Γc^{(k)}⟩` is a bookkeeping identity; `c^{(k)} = diag(m^{(k)})e^{(k)}`
  with `m^{(k)}` exactly Lemma 2's `m` at `λ = x_k`; `Σ_k⟨e^{(k)},Γe^{(k)}⟩ = ⟨v,((A†A)∘Γ)v⟩`
  and `(A†A)∘Γ ⪯ ‖A‖²(I∘Γ) = ‖A‖²I` by Schur with `Γ_ii = 1`. The strictness argument via the
  quotient onto distinct nodes is sound.
* Lemma 2's factorisation is an identity I verified by hand:
  `1−m_im_j = λ(x_i+x_j+λ)/((x_i+λ)(x_j+λ))`, giving `P_ij = d_i d_j(1 + λ/(x_i+x_j))`.
* Numerically, `‖S_c[(S⁻[A])†S⁻[A]]‖/‖A‖²` over 4000 random instances (`d ≤ 6`, energy spreads
  0.3/3/30) never exceeded **0.4435**; the multi-Kraus Thm 4 over 4000 random CP maps
  (`d ≤ 7`, `≤ 6` Kraus) gave `max ‖S_c[D]‖/‖𝒯†[I]‖ = 0.4368` and
  `max ‖𝔇‖/(¼‖𝕋‖+‖𝒯†[I]‖) = 0.6813`. Consistent with the paper's reported 0.458 / 0.748.
* Thm 2's extremal family: `r(T) = ½X²/(1+X)²`, `X = e^{T/2}`, with deficit
  `½(2X+1)/(1+X)² = 6.67·10⁻³` at `T = 10` — matches.
* Thm 11: exact rational arithmetic reproduces `Q = [[0,3/5],[3/5,15/8]]`, `det = −9/25` at
  `λ = 2`, and `[[0,2/5],[2/5,3/2]]`, `det = −4/25` at `λ = 1`.
* Thm 12: I reproduced `S^M[A]`, `D`, `S_c[D]`, `tr = 49/64`, `det = 353/3200`,
  discriminant/4 `= 14841/409600 = 9·1649/640²`, norm `= 0.573161942227…`. Exact.
* **Thm 10 (β = 0) verified exactly by construction**: I built `𝔇` on the doubled space for
  `n = 1,2,3` from the definition and got `‖𝔇 − (¼𝕋 − (3n/4)I)‖ = 0.0` to machine zero and
  `‖𝔇‖ = 1.000000, 2.000000, 3.000000`; `spec(𝕋_a) = {3,−1,−1,−1}`, `‖𝕋‖ = 3n`,
  `min spec 𝕋 = −n`. This theorem is right and its proof is right.
* Prop 13: the Cayley computation is correct (I re-derived
  `Γ_ij = √((1−w_i²)(1−w_j²))/(1−w_iw_j)` and `1/x = (1−w)/(1+w)`), the scaling reduction to
  `λ = 1` is correct, and the normal-families passage is standard. **One small gap**: see
  required change 6. The discriminating numerics reproduce: over 4000 random four-node sets I
  get `λ_min(Pick) = −0.463` for `ψ = 1−w²` and `−0.695` for Metropolis, while `(1−w²)/2` and
  Glauber `(1+w)/2` never go negative.
* Open Problem 1's `c² = ∞` demonstration reproduces **to every printed digit** in 300-digit
  arithmetic: `1.926, 30.68, 1.014·10⁴, 9.626·10⁶, 2.976·10¹³, 2.060·10²⁰` at
  `d = 4,8,12,16,24,32`, Glauber control `0.9619 … 0.9993`.

**Arithmetic of the certificates.** All reproduced independently:

| quantity | paper | mine |
|---|---|---|
| `L = ½+ln(1+β‖H‖/2)/π` at `10⁶` | 4.677 | 4.6770 |
| `3/8+L/2` at `10⁰…10¹²` | 0.690, 1.614, 2.713, 3.813, 4.912 | 0.6895, 1.6144, 2.7135, 3.8129, 4.9123 |
| INNER `= (1+(1+e^{1/4})/(2(1−e^{−1/4})))²` | 37.98 (vs their rounded 5.81 → 46.31) | 37.9804; geometric sum 5.16282 vs 5.80484 |
| `C_pub` R0/R1/R3/R2/R4 | 531.4 / 592.0 / 627.3 / 788.1 / 1020.1 | 531.41 / 592.04 / 627.34 / 788.13 / 1020.08 |
| coeff. of `n`, R0 / R4 | `3.19·10³` / `6.12·10³` | 3189.2 / 6121.2 |
| rel. gaps | `1/(6.38·10³n)` … `1/(1.22·10⁴n)` | 1/6378.4, 1/12242.4 |
| gain over (G) | `0.85–1.63·10³` | 850.5, 1632.3 |
| route (N) / (N′) | `17.03 n`, `33.11 n` | 17.0309, 33.105 (`L_ε = 8.651`, `ε′ = 1.295·10⁻⁸`, `L_{ε′} = 10.035`) |
| gains over (N)/(N′) | `4.54×` / `8.83×` | 4.54, 8.83 |
| crossovers | `e^{3336}`…`e^{6406}`; INNER = 1 → `C_pub ≈ 14`, `e^{85}` | 3335.6, 6406.1; OUTER = 13.99, 84.0 (+ln 2) |
| Table 2 (Kwapień) | 0.520/1.247/1.634/1.338/2.052/**2.133**; targets 0.132…0.088 | 0.520/1.247/1.634/1.338/2.052/2.132; targets identical; `‖A‖ = 3.131` at `d = 1025` |

**Attributions against the GCDK source.** I downloaded arXiv:2405.20322 v2 and checked the
numbering by counting theorem environments (separate counters per environment; four `restatable`
declarations, which is what makes `lem:ADiscBound` Lemma 6 and `thm:SImp` Theorem 5). Everything
checks:

* the conjecture is at **l. 2170**, verbatim as quoted, and it is their **Lemma 6** ✓;
* the `¼‖𝕋‖` step is at **l. 2180–2182**, verbatim as quoted; the dilation at **l. 2184** ✓;
  the corollary is their **Corollary 4** ✓;
* the Kwapień–Pełczyński `Ω(log d)` witness is their **Proposition 4**, and its statement is
  exactly the antisymmetric `Σ_{i<j}(|i⟩⟨j|−|j⟩⟨i|)/(i−j)` on the integer ladder with `‖A‖ ≤ π` ✓
  — the round-1 attribution complaint is genuinely fixed;
* their **Proposition 5** states `‖S^±‖_{∞→∞} ∈ [½, 1+π⁻¹ln(1+‖H‖/2)]` and its proof obtains
  `‖S‖_{∞→∞} ≤ ½+π⁻¹ln(1+‖H‖/2)` — **but at l. 2017, not l. 2021** (required change 5);
* `cor:concreteBounds` is their **Corollary 3** ✓, `thm:SSOStrength` their **Theorem 19** ✓;
* their **§4.2.1** is "The discriminant of the corresponding continuous-time construction" and the
  closing remark "*this suggests that the operator norm might be as large as `log(‖H‖)‖A‖`*" is
  at l. 1091 ✓;
* their **§6.2.1** is "Continuous-time construction" and contains, at l. 1472, exactly
  "`D₀[X] = Σ_a(½tr_a[X]−X)`, which is the generator of the local depolarizing channel with
  spectral gap `γ₀ = 1`" ✓;
* the gap bound is their Theorem in §6.2.1: "*there is a constant `β* > 0` independent of `|Λ|`
  such that, for all `β < β*`, the spectral gap of `D_β` is lower bounded by ½*" ✓;
* the discrete-time `s = 1 + π⁻¹ln(1+β‖H‖/2)` ✓ (l. 1505); §1.8 is indeed where the Szegedy
  question lives ✓;
* **the claim "exactly one numbered statement of GCDK depends on their Lemma 6 — their
  Corollary 4 — plus the informal remark closing their §4.2.1" is correct**: `\Cref{lem:ADiscBound}`
  occurs exactly twice in their source outside its own statement, at l. 2184 and l. 2170.
* The Leng–Jiang–Lin characterisation is accurate: their cost is `O(√(J/Δ)·log(1/ε))` queries
  under `|⟨φ|σ^{1/2}⟩|² = Ω(1)` and coherent access to `B^♯, B^♭`, with `J` the Kossakowski rank ✓.

**One structural claim I checked because the paper asserts it without proof.** The intro says
`𝔇 ⪯ 0` implies "the negative … is *the frustration-free* parent Hamiltonian". `𝔇 ⪯ 0` plus
`𝔇|√ρ⟩ = 0` gives a PSD parent Hamiltonian with zero ground energy, which is not the same as
frustration-freeness. The statement is nonetheless **true**: I verified numerically (`n = 2`,
`β = 1.3`, TFIM-type `H`) that each single-jump term `𝔇^{a,α}` is separately `⪯ 0`
(max eigenvalue `2.2·10⁻¹⁶`) and separately annihilates `|√ρ⟩` (`2.4·10⁻¹⁶`), so `−𝔇` is
frustration-free *with respect to the jump decomposition*. The paper should say that rather than
deducing it from `𝔇 ⪯ 0`.

**Bottom line on correctness: I found no mathematical error.** The theorems are right, the
constants are right, the attributions are right, and the numerics are reproducible. What I did
find are scoping/regime problems in how the certified gap is *compared* — items 1–3 below.

### 2.2 Significance

Mixed, and I want to be precise about it because the paper is unusually careful and deserves a
precise answer.

**In favour.** (i) It settles a named conjecture from a paper the Gibbs-sampling community reads,
and settles it *sharply*, with non-attainment. (ii) The object bounded is the norm of a
frustration-free parent Hamiltonian of `|√ρ⟩` — exactly the quantity that sets the relative gap
`Δ/‖𝔇‖` a Hamiltonian-complexity person cares about when running QPE, filtering, or an adiabatic
path on the doubled space. (iii) Prop 13 is, to me, the most reusable thing in the paper: it turns
"does this acceptance rule admit the constant-optimal discriminant bound?" into a decidable
`H^∞`-ball question on a one-variable symbol. That is a design criterion a sampler designer can
actually apply before writing a circuit, and it explains the Glauber/Metropolis dichotomy
structurally (`min(1,x/λ)` has a corner; corners have no bounded analytic extension).

**Against.** (i) The *asymptotic* content on the lattice model is not new: GCDK's own Corollary 4
already certifies `‖𝔇‖ = O(n)`. What is new is the constant (`~10³ → 1` against the authors'
reconstruction, `4.5×` against the elementary route). The abstract's "improves from `Θ(n log n)`
to `Θ(n)`" is therefore an improvement over the *elementary/constructive* route only, and the
paper never says so in the one paragraph where it must (§6, "What is `Θ(n)`, and what is not").
(ii) The improvement is in a certificate that **no known circuit achieves**, and the paper itself
proves (Prop 8) that the natural LCU family cannot achieve it. So the algorithmic payoff today is
zero, and the authors say so, repeatedly and honestly. (iii) Leng–Jiang–Lin (arXiv:2604.22996,
April 2026) already give `O(√(J/Δ)) = O(√n)` for this model — quadratically better than the
`α/Δ = Θ(n)` this paper optimises — under a stronger warm-start hypothesis. The paper handles
this squarely in §5.5 and does not overclaim, but the reader who wants to know "does this change
what I would run?" gets "no".

Net: a small, complete, honest result with one genuinely exportable idea (Prop 13). Not a
headline QIP result; a good one.

### 2.3 Novelty

The proof technique is, by the authors' own (correct and welcome) admission, classical:
Nevanlinna–Pick + Schur product theorem. The novelty is the *identification* of GCDK's composite
map with the normalised Szegő kernel and a Möbius Schur-class self-map, plus the observation that
the outer map *cancels* rather than damps the `Ω(log d)` inner blow-up. That identification is
genuinely non-obvious and is the paper's real contribution; Prop 13 and the Metropolis dichotomy
follow from it. I am comfortable calling this novel, at its stated altitude. The round-1
calibration demand ("say the inequality is classical") has been met — §1's "Technique, at its true
altitude" and §3 now say it plainly, which *raises* my confidence in the rest.

### 2.4 Clarity

Good, and much improved. Table 1 (the three-certificate ladder) is the right way to present this;
the `F`-family box makes Prop 8 a statement about a defined class rather than about "natural"
circuits; the certificate/circuit boundary is drawn once, in a box. The remaining problems are
(a) the load-bearing regime caveat is missing (item 1), (b) Prop 13 — the most exportable result —
is buried in §7.1 on p. 10 and gets one clause in the abstract, and (c) there is still more
hedging than a QIP talk needs: "certificate, not a circuit" or an equivalent appears in §1, §5.2,
§5.3 (box), §5.4, §6 twice, and Fig. 1's caption.

### 2.5 Fit and timing for QIP 2027

Fit: yes. Gibbs sampling is a QIP staple; parent-Hamiltonian norms, subnormalisations and relative
gaps are the common currency between the algorithms and the Hamiltonian-complexity halves of the
audience. Timing: the GCDK conjecture is ~2.5 years old and unresolved in v2 (23 Jan 2026); the
walk-free routes appeared April 2026. This is the right meeting to present it at, and the window
will not stay open — if a follow-up finds the circuit realising the cancellation, that paper,
not this one, is the QIP talk.

---

## 3. REQUIRED changes

1. **The certified relative gap mixes two incompatible regimes.** §6 reads:
   > "Its rows, with \GCDK's gap bound `Δ ≥ ½` for all `β<β*` (`β*` independent of `|Λ|`), are: …
   > the elementary certificate at `β‖H‖ = 10⁶`, `17.03 n` … i.e. `1/(34.1 n)` and `1/(66.2 n)`"

   and Fig. 1(b)'s caption: "*using `Δ ≥ ½` for `β < β*`*", with the `x`-axis running to `n = 64`.
   `Δ ≥ ½` is GCDK's high-temperature theorem, valid only for `β < β*`; for a `(k,ℓ)`-local `H` on
   `Λ` one has `‖H‖ = Θ(n)` — the paper says so itself two paragraphs later — so inside that
   regime `β‖H‖ = O(n)`, and `β‖H‖ = 10⁶` requires `n ≳ 10⁶/β*`. At every `n` actually plotted
   (`n ≤ 64`), `β‖H‖ = 10⁶` is unreachable, so the dashed route-(N) curve in Fig. 1 and the
   `1/(34.1 n)`, `1/(66.2 n)` numbers are not attainable simultaneously with the `Δ ≥ ½` used to
   produce them. The gain over route (N) in closed form is `0.8(1+L) = 1.2 + 0.2546·ln(1+β‖H‖/2)`,
   i.e. **≈ 1.7× at `β‖H‖ = 10` and ≈ 2.2× at `β‖H‖ = 10²`** — the values reachable at the plotted
   sizes — not `4.54×`. Fix (no new mathematics needed): state the tension in one sentence, give
   the closed-form gain as a function of `β‖H‖`, and either add a route-(N) curve evaluated at
   `β‖H‖ = Θ(n)` consistent with `β < β*` or extend the `x`-axis / relabel panel (b) as a
   `β`-independent certificate comparison. The `4.54×`/`8.83×` headline should be accompanied by
   the in-regime figure wherever the relative gap is asserted.

2. **`Θ(n log n) → Θ(n)` must name its comparator, and must say route (G) is already `Θ(n)`.**
   The abstract reads:
   > "On \GCDK's lattice model the certified cost factor `α/Δ` improves from `Θ(n log n)` to
   > `Θ(n)`, by `4.5×` over that elementary certificate and `8.8×` over the only constructive one"

   and §6's paragraph "What is `Θ(n)`, and what is not" discusses only routes (N) and (T).
   GCDK's Corollary 4 already gives `‖𝔇‖ = O(n)` — Table 1 records "`β‖H‖`-dep.: none" for row
   (G) but nowhere does the text say that the `Θ(n)` *rate* is GCDK's and only the constant is
   new. As written, a reader takes away an asymptotic improvement over the state of the art that
   does not exist. Fix: in the abstract, "improves from the elementary `Θ(n log n)` certificate to
   `Θ(n)`"; and in "What is `Θ(n)`, and what is not", add the sentence that route (G) is already
   `Θ(n)` with an unspecified constant, so that what Theorem 4 contributes there is the optimal
   constant and not the rate.

3. **"Never worse than the elementary estimate" is false for the exact `L`.** Three places say it:
   the abstract ("*never worse than the elementary `Θ(log β‖H‖)` estimate it was designed to
   beat*"), §1 ("*it is never larger than the elementary `Θ(log β‖H‖)` estimate that GCDK's lemma
   exists to beat*") and §5.2 ("*never worse than route (N)*"). Proposition 6 is stated with
   `L := ‖S‖_{∞→∞}` exactly. At `H = 0` the multiplier `½tanh(ν/4)` vanishes, so `L = 0` and
   route (N)'s coefficient is `3/8 < ½`: the elementary certificate *beats* Theorem 4 at high
   temperature. (Indeed at `β = 0` the truth is `‖S_c[D]‖ = ⅛‖𝒯†[I]‖`, so `3/8` is loose by 3×
   and `½` by 4×.) The claim is true only when `L` is replaced by GCDK's published bound
   `½+π⁻¹ln(1+β‖H‖/2) ≥ ½`, giving `3/8+L/2 ≥ 5/8 > ½`. Fix: add the qualifier "with `L` taken
   from their Proposition 5" (or "as the elementary certificate is actually available") in all
   three places, or state a `β‖H‖` threshold. Purely a wording change; the printed numbers are
   unaffected.

4. **Frustration-freeness is asserted from the wrong premise.** §1: "*a Hermitian matrix … 
   annihilating the purification `|√ρ⟩`, and whose negative is therefore a frustration-free parent
   Hamiltonian*"; §5.1: "*equivalently, since `𝔇 ⪯ 0`, the negative of the frustration-free parent
   Hamiltonian of `|√ρ⟩`*". `𝔇 ⪯ 0` with `𝔇|√ρ⟩ = 0` gives a PSD parent Hamiltonian with zero
   ground energy; frustration-freeness is a property of a *decomposition*. Fix (one sentence, and
   I have verified the fact numerically): say that `−𝔇 = Σ_{a,α}(−𝔇^{a,α})` with each single-jump
   term separately `⪯ 0` and separately annihilating `|√ρ⟩`, hence frustration-free with respect
   to the jump decomposition — and note that the terms are quasi-local, not local, since
   `S_c[σ^a_α]` is a time average.

5. **A line-number footnote is wrong.** Footnote in §5.2: "*its proof obtains the `‖S‖` bound one
   line earlier (l. 2021 of the v2 source)*". In the arXiv v2 source (23 Jan 2026) that step —
   "*set `ε = π/2` … so that `‖S‖_{∞→∞} ≤ ½+π⁻¹ln(1+‖H‖/2)`*" — is at **l. 2017**. The paper makes
   a point of quoting line numbers "for reproducibility", so this must be right. (I checked the
   others: l. 2170, l. 2180–2182 and l. 2184 are all correct.) Also "one line earlier" is
   ambiguous — it is inside the proof, four lines after the statement ends.

6. **Fill the one-line gap in the proof of Proposition 13.** The proof says:
   > "The two-node case of \cref{eq:pickcond} is the Schur--Pick inequality, which forces `ψ`
   > continuous"

   The two-node condition gives the pseudohyperbolic contraction
   `d(ψ(w_i),ψ(w_j)) ≤ d(w_i,w_j)`, which yields continuity only where `|ψ| < 1`. The remaining
   case is one line and should be written: if `|ψ(w_0)| = 1` for some `w_0 ∈ (−1,1)` then the
   corresponding diagonal entry `(1−ψ(w_0)²)/(1−w_0²)` vanishes, so PSD forces every off-diagonal
   entry `(1−ψ(w_0)ψ(w_j))/(1−w_0w_j)` to vanish, i.e. `ψ ≡ ψ(w_0) ∈ {±1}` — constant, hence
   continuous. I believe the proposition; I want the proof closed.

---

## 4. Optional suggestions

1. Say, where the lattice number `3.75 n` first appears, that on this model the *single-matrix*
   Theorem 1 applied per site already gives it (`Σ_{a,α} ½‖σ^a_α‖² = 1.5n`, doubled, plus
   `¼‖𝕋‖ = 0.75n`). The multi-Kraus dilation is needed for Theorem 4 in general but not for the
   headline number, and saying so makes the lattice section much easier to follow.
2. Give the closed-form gain over route (N), `0.8(1+L)`, once in §6. It lets a reader read off the
   improvement in their own `β‖H‖` regime instead of trusting a single evaluation point, and it
   would have prevented required change 1.
3. Fig. 1 caption: state that the measured circles stop at `n = 4` (the `x`-axis runs to 64). The
   caption says "24 instances of two of the four families" but not the size.
4. Better evidence for `Θ(n)` at `β > 0` than "the minimum over 112 instances never fell below
   1.000": report `‖𝔇‖/n` for a *fixed* family at several `n`. In my own runs on a TFIM chain I
   get `‖𝔇‖/n = 1.2204` at `n = 2` and `1.2204` at `n = 3` (`β = 0.2`), `1.9737`/`1.9829` at
   `β = 1` — strikingly `n`-stable, which is a much more persuasive display of the same data.
5. At `β = 0` GCDK give the exact gap `γ₀ = 1`, so the "truth" row of Fig. 1(b) is `1/n`, not
   `1/(2n)`. Either use the exact value there or say in one clause that `Δ ≥ ½` is applied
   uniformly across rows for comparability.
6. Promote Proposition 13. For this audience it is the most exportable statement in the paper —
   a decidable criterion on the acceptance rule, prior to any circuit — and it currently gets one
   clause in the abstract and a subsection on p. 10. Consider moving it (or its statement) into
   §1 alongside Theorem 1.
7. Attribution nit: GCDK's Metropolis remark ("*a similar argument shows the same result for the
   Metropolis variant*") is the sentence **immediately following** the proof of their Lemma 6, not
   "the sentence closing the proof" (§7, first line). Same for the conjecture — it follows the
   proof.
8. Theorem 10's "*Hence, with \cref{thm:disc}, `‖𝔇‖ = Θ(n)` for the model at `β = 0`*" does not
   need Theorem 4: `‖𝔇‖ = n` exactly already gives `Θ(n)`. Drop the invocation.
9. Trim the certificate/circuit disclaimer once more. It now appears in §1, §5.2, the §5.3 box,
   §5.4, §6 (twice) and Fig. 1's caption. One box plus one abstract clause is what was promised
   in the response letter; two more mentions would be plenty.
10. Move the one-sentence version of §5.5's conclusion — that a walk-free route is quadratically
    better in `n` under a stronger warm start, and that this paper's results say nothing about it
    — into §1. A reader deciding whether to keep reading deserves it on page 1, and offering it
    early costs the paper nothing since §5.5 already makes the case that `‖𝔇‖` still governs
    every route that block-encodes `𝔇`.

---

## 5. Verdict

Would I fight for this talk? **Not fight — but I would vote for it and I would not be unhappy to
see it on the programme.**

What I like: the result is *true*, it is *sharp*, it *settles a stated conjecture* of a paper
this community reads, and the proof is a genuinely pretty import — the Szegő kernel of the right
half-plane and a Möbius Schur-class map, doing in one page what an appendix of estimates did up to
a constant of order `10³`. Proposition 13 turns the Glauber/Metropolis dichotomy from an anecdote
into a criterion. And this is the most honestly written submission in my pile: the round-1
retreats are real (the `β`-threshold clause is *gone*, not weakened; the openness claim in Open
Problem 1 is replaced by a labelled numerical demonstration that I reproduced to every digit; the
`C_pub` reconstruction is out of the abstract and repeatedly labelled as the authors' own
reading). Every attribution I spot-checked against the GCDK source held, down to the theorem
numbers under a non-obvious counter scheme — including the delicate claim that exactly one
numbered GCDK statement depends on the lemma. That level of care is rare and should be rewarded.

What holds me back: the payoff is a constant. The `Θ(n)` rate is GCDK's already; the improved
certificate is achieved by no circuit and provably not by the natural family; and a walk-free
route published three months ago is quadratically better in `n` on the same model. A QIP audience
will ask "what do I do differently on Monday?" and the honest answer is "nothing yet". The paper
knows this and says so — which is exactly why it is publishable and exactly why it is not a
plenary.

The six required changes are all wording, attribution or one-sentence-of-proof fixes; none of them
touches a theorem. If they are made — in particular items 1–3, which are the difference between an
honest comparison and a flattering one — I am comfortable with acceptance.

**Score: +1. Confidence: 4.**
