# Hostile referee report — `gibbs-mixing-7` (second refutation pass)

**Target.** `campaign/attempts/gibbs-mixing-7/audition.md` (+ scripts `s1_*, s1b_*, s2_*, s3_*, s4_*, s5_*`)
**Ground truth.** `campaign/literature/gibbs-mixing/open_problems_verified.json` entry `gibbs-mixing-7`;
source `campaign/literature/gibbs-mixing/2411.04300/main.tex`; technique source
`campaign/literature/gibbs-mixing/2607.21798/Arxiv_July_23,_2026/paper_submission_7-23-26.tex`.
**Reviewer's own code.** `ref1_lmg.py`, `ref2_leak.py`, `ref3_fullsweep.py`, `ref4_lightcone.py`,
`ref5_liou.py`, `ref6_split.py`, `g2.py`, `s2ext.py`, `s2big.py` in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/`.

**Bottom line.** This is an unusually clean audition. Every arithmetic assertion I could
re-run reproduced *exactly*, including with independently written code using different
algorithms/vectorisation conventions, and every algebraic step in Claims 2–5 survived a
line-by-line check. I found no false theorem. What I did find: (i) a systematic set of
**wrong cross-reference numbers** into the GKZ source; (ii) one **genuinely incorrect
structural statement** in Claim 7a (the symmetric sector is *not* invariant under the
Davies generator, so the object whose gap is computed to `n=640` is not the Davies
generator restricted to `S`); (iii) the "`Θ(1)` gap" numerics are confined to
`h ∈ {0.3, 0.5}`, i.e. **outside the `h` window in which the report's own Claim 1 lives**
(`h < 1.1·10⁻²`), and inside that window their own script does *not* show a flat gap;
(iv) several rhetorical overstatements ("negative answer to the open problem as literally
posed", "Claim 5 is sharp so the constraint cannot be relaxed", "`t_mix = O(1)`").
The verdict PARTIAL is, if anything, generous to the *interpretation* and slightly harsh
to the *mathematics*.

---

## 0. Faithfulness of the re-derived problem statement

The §2 blockquote is a verbatim match to `2411.04300/main.tex` (the
`\paragraph{Lower bounds for dense Ising models}` block, lines ~355–365) and to
`statement_quote` in `open_problems_verified.json`. The reduction
`Σ_{i<j}Z_iZ_j = (M²−n)/2` and the collective form
`H = −(2/n)S_z² + 1/2 − 2h S_x` (eq. ★) are correct; I verified
`‖H|_S − H_s‖ ≤ 2.4·10⁻¹⁵` by brute force for `n=4,6,8` with my own code. **Faithful.**

One place where the restatement is *not* faithful, and it matters, is the report's own
paraphrase in §0/§6: *"the open problem as literally posed ('prove `t_mix = e^{Ω(n)}` for
the Davies **and** CKG samplers')"*. Neither the GKZ paragraph nor the verified
`plain_statement` quantifies over the exact Davies generator. GKZ's Theorem 1.4 /
Cor. `cor:slowtfim` deliberately quantify over **geometrically local** Lindbladians, and
their `Δ`-locality lemma `lem:chen-local` is about the CKG sampler; the exact Davies
generator of a non-commuting `H` has global Kraus operators and was never in scope. So
"the open problem has a negative answer for Davies" is a claim about an object the source
never asserted anything about. The report itself half-concedes this in the Note to
Claim 8, which makes §0 and §6 internally inconsistent.

## 0b. Citation hygiene into the source (systematic, and checkable)

The report repeatedly invokes **"GKZ Proposition 3.19"**, **"GKZ Definition 3.8"**, and
**"Lemmas 3.16, 3.17"**. None of these labels exist in the source. `main.tex` sets
`\newtheorem{theorem}{Theorem}[section]` and `\newtheorem{definition}{Definition}[section]`,
and the sectioning is 1 Introduction / 2 Preliminaries / 3 Slow mixing / 4 Systems with
slow mixing. Counting environments:

| report says | actual label in `2411.04300/main.tex` | line |
|---|---|---|
| Proposition 3.19 | **Proposition 4.6** (`\label{prop:linear}`) | 1074 |
| Definition 3.8 (`ℓ`-local) | **Definition 3.4** (`\label{def:local}`) | 588 |
| Lemma 3.16 | **Lemma 4.4** (`\label{lem:hbound}`) | 969 |
| Lemma 3.17 | **Lemma 4.5** (`\label{lem:lindecoup}`) | 1028 |

(The report *does* get "Theorem 1.4" right, which confirms the counter convention.)
The mathematical content invoked is the right content — I checked the actual statements —
so this is a hygiene failure, not a substantive one, but it is exactly the kind of thing a
referee checks first and it undermines the claim to have "read the source in full".

---

## 1. Claim 1 (THEOREM — barrier half already closed) — **CONFIRMED**

I verified each hypothesis of `prop:linear` against the source text and each step of the
report's derivation.

* **Degree normalisation.** `prop:linear` requires `|c_{i₁⋯i_k}| ≤ 1/deg(H₀)`. For
  Curie–Weiss `|c_{ij}| = 1/n`, `deg = n−1`, so `1/n < 1/(n−1)`. ✔. The `c` entering
  `lem:hbound` (which appears as `e^{2βc}` in the adversarial-flip bound) can be taken
  `c = 1`, and the report's reading of GKZ's *informal* "constant degree" prose vs. the
  formal hypothesis is correct: the formal hypothesis is the displayed normalisation only.
  I also checked that `deg` does not re-enter any constant: `lem:hbound` depends on `c`
  alone, `lem:lindecoup` on `d, δ, β` alone.
* **Norm hypotheses.** `lem:lindecoup` is stated with `‖H₀‖ = n`, `‖V‖ = n`, `V` `ℓ`-local.
  Here `‖H₀‖ = (n−1)/2 ≤ n`, `‖ΣX_i‖ = n`, `ℓ = 1`. Its proof only ever uses these as
  *upper* bounds (`e^{(1+|h|)βn/2}`, `(nβ/2)^m`), so `≤ n` suffices. ✔ (the report says
  this; correct).
* **Hamming separation.** One flip changes `M` by `±2`, so `|A−C|_H ≥ δn`. `prop:linear`
  wants strict `> dn`; take `d = δ − ε`. Harmless ε-issue. ✔
* **Free-energy barrier.** `π⁽⁰⁾(M=mn) ∝ C(n,(1+m)n/2)e^{βnm²/2−β/2}`; `φ(m)=βm²/2+H((1+m)/2)`;
  `φ'(m)=βm−artanh m` ✔ (I re-derived `dH_nat/dm = −artanh m`); `m=0` a local min for `β>1`,
  maxima at `±m*` with `m*=tanh(βm*)` ✔; `max_{|m|≤δ}φ = φ(δ)` ✔ (I checked numerically on a
  grid: `max = φ(δ)` to machine precision at `β=1.5, 2`). The two-sided
  `e^{nH}/(n+1) ≤ C(n,k) ≤ e^{nH}` sandwich and the `(n+1)²e^{C}e^{−na(δ)}` bound are correct,
  and the `ε`-slack (`a' < a(δ)` vs `a(δ)` in the `h`-threshold) is self-repairing by
  continuity of `a ↦ √a`.
* **`h`-threshold.** `min{1/2, 1/β, e^{−3β/(2δ)}, √a/(√3 β e^β)}` matches `prop:linear` verbatim. ✔
* **Numbers.** `s5_classical_barrier.py` reproduces; my independent recomputation gives
  `β=1.5, δ=0.5 → m*=0.85856, a=0.05851, h<1.111·10⁻²`; `β=2, δ=0.5 → m*=0.95750,
  a=0.20734, h<2.479·10⁻³`; binding term always `e^{−3β/(2δ)}`. ✔

**Verdict: CONFIRMED.** Two caveats that do not change the verdict:
1. Wrong label (Prop 4.6, not 3.19) — see §0b.
2. The *framing* ("the dossier omits the decisive structural fact, which I recovered by
   reading §3.4"; "the single most useful output of the audition") is overstated. GKZ's own
   open-problem paragraph says in terms: *"in the quantum case with a transverse field, we
   currently cannot bound the locality of the Gibbs sampler"*. That **is** the reframing.
   Claim 1 is a correct but essentially immediate specialisation of a proposition whose
   hypotheses the authors of the source were obviously aware apply to dense models — that is
   precisely why they phrased the obstruction as locality rather than as a barrier.

## 2. Claim 2 (THEOREM — parity obstruction) — **CONFIRMED**

`P = Π_i X_i`, `PZ_iP = −Z_i`, `PX_iP = X_i` ⇒ `[H,P] = 0`, `PMP = −M`. The trace
argument `Tr[Π_λ M] = Tr[PΠ_λP·M] = Tr[Π_λ·PMP] = −Tr[Π_λ M]` is valid (cyclicity + `P²=I`
+ `[P,Π_λ]=0`). All corollaries follow. Nothing to break. Brute-force check reproduced.

Minor factual slip: the report quotes the cross-check as `max_λ|Tr[Π_λ M]| ≤ 2.4·10⁻¹⁴`
"for `n = 4,6,8`". The script's own JSON has `2.02·10⁻¹²` at `n=6`; `2.4·10⁻¹⁴` is the
`n=8` value. Immaterial numerically, sloppy as a reported bound.

## 3. Claim 3 (THEOREM + one numerically-verified hypothesis) — **CONFIRMED**

Checked step by step:
* **Lemma 3a** (`P_S σ^z_i P_S = P_S(M/n)P_S`): correct (trivial isotypic component ⇒
  `P_S π = π P_S = P_S`); verified numerically to `3.5·10⁻¹⁸` (`n ≤ 8`, my code).
* **Lemma 3b** (`f`-sum rule): I re-derived `[H,M] = 2ihΣY_i`, `[M,[H,M]] = 4hX_tot`
  (`[X,Z]=−2iY`, `[Z,Y]=−2iX`) and `⟨0|[O,[H,O]]|0⟩ = 2Σ_k(E_k−E_0)|⟨k|O|0⟩|²`. Verified
  numerically: relative residual `≤ 4·10⁻¹³` over `h ∈ {0.3,0.5,0.7,0.9}`, `n ≤ 800`.
* **Lemma 3c** (`⟨M²⟩ ≥ n²(1−h)²`): the trial-state algebra checks out
  (`⟨M²⟩_prod = n + n(n−1)m²`, `⟨H⟩ = −m²(n−1)/2 − hn√(1−m²)`, `m²=1−h²` ⇒
  `E_0 ≤ −n(1+h²)/2 + 1/2`), and the final substitution is correct.
* **Theorem 3**: the split `Σ_{k≥2} ≤ 2hn/g₂` and the division by `n²` giving
  `(1−h)² − 2h/(n g₂)` are correct (I checked the arithmetic; the `n` vs `n²` is right).
  The parity argument killing the `σ^x` channel is correct (`|E_0⟩` even by
  Perron–Frobenius on the Jacobi matrix, `|E_1⟩` odd).
* I verified the inequality itself numerically wherever double precision resolves the
  doublet (`h=0.3,0.5,0.7,0.9`, `n=20,40,100`): slack `≥ 0.14` everywhere.

**The named hypothesis `g₂ = E_2−E_0 ≥ n^{-1/2}` is safe, and I can say more than the
report does:** `g₂ → 2√(1−h²)` numerically (`g2.py`, `n` up to 3000):

| `h` | 0.10 | 0.30 | 0.50 | 0.70 | 0.90 |
|---|---|---|---|---|---|
| `g₂` (n=3000) | 1.98929 | 1.90705 | 1.73082 | 1.42596 | 0.86330 |
| `2√(1−h²)` | 1.98997 | 1.90788 | 1.73205 | 1.42829 | 0.87178 |

so the "~1 page of standard 1D Jacobi/harmonic analysis" the report promises for the
`Ω(1)` lower bound on `g₂` is credible and the target constant is identified.

**Verdict: CONFIRMED** (as a conditional theorem, exactly as stated).

## 4. Claim 4 (THEOREM — resolution dichotomy) — **CONFIRMED (as algebra)**

Pure 2×2 algebra; I redid it. `A_{±Δ}` restricted to the doublet, the `L/R` expansions
`|E_1⟩⟨E_0| = ½(|L⟩⟨L| + |L⟩⟨R| − |R⟩⟨L| − |R⟩⟨R|)` and its adjoint, the recombination with
weights `f̂(ω∓Δ)`, and `‖f̂'‖_∞ = e^{−1/2}/σ` for `f̂ = e^{−x²/2σ²}` — all correct. The
hypothesis `⟨E_0|A|E_0⟩ = ⟨E_1|A|E_1⟩ = 0` is supplied by Claim 2. (The `A_{+Δ} =
a|E_1⟩⟨E_0|` convention is the opposite of the usual `A_ν = Σ_{E_j−E_i=ν}Π_iAΠ_j`, but
nothing depends on it.)

**Caveat on the gloss, not the theorem.** "Why this is the whole story" is too strong: the
claim controls the *doublet block only*. Well-flipping in a thermal state also proceeds by
thermal activation over the barrier through levels outside the doublet, which is exactly
where the residual difficulty lives (and is exactly what Claim 1's barrier bound is for).
Claim 4 therefore establishes a *mechanism*, not a bound on any sampler's mixing time.

## 5. Claim 5 (THEOREM — Hamming light cone) — **CONFIRMED**

The proof is correct and I could not break it:
* interaction picture, `e^{−iH₀t}` grade-`∅` and unitary ⇒ norms preserved ✔
* `X_i(s) = e^{iH₀s}X_i e^{−iH₀s}` homogeneous of grade `{i}`, `‖X_i(s)‖ = 1` ✔ (uses only
  that `H₀` is diagonal)
* grade of a product = symmetric difference = odd-multiplicity set ✔
* Dyson + triangle inequality + simplex volume `t^k/k!` ✔
* EGF `Σ_k N_k(D)x^k/k! = (sinh x)^{|D|}(cosh x)^{n−|D|}` ✔ (product formula over disjoint
  letter classes, odd ↦ `sinh`, even ↦ `cosh`)
* `Σ_{j≥d}C(n,j)sinh^j cosh^{n−j} = e^{nx}Pr[Bin(n,q)≥d]`, `q=(1−e^{−2x})/2` ✔; Chernoff ✔;
  existence/uniqueness of `x_*(δ)` ✔ (`D_KL(δ‖q(x))` strictly decreasing, `→∞` as `x→0⁺`).

**Independent numerical verification (`ref4_lightcone.py`).** I computed the exact
flip-set-graded components of `e^{−iHt}` (each is a generalised permutation matrix, so its
operator norm is `max|entry|`) for three families of diagonal `H₀` — Curie–Weiss, a dense
random 2-local `J_{ij}/√n`, and an *arbitrary* random diagonal of size `Θ(n)` — for
`n = 6,8`, `h ∈ {0.2,0.7,1.5}`, `t ∈ {0.3,1,3,8}`. The bound is **never violated**
(max ratio `0.9894`, attained at small `t`, so it is also tight there). `x_*(0.5)=0.240606`
and `x_*(0.2)=0.080771` reproduce the report's `0.2406`, `0.0808`.

**Two overstatements to record.**
1. "Sharpness". The saturating example is `H₀ = 0`. That shows the bound cannot be improved
   *uniformly over `H₀`*, not that CW transport is really this large. My own numbers show the
   CW ratio already down to `0.375` at `h=0.2, t=3` and `1.4·10⁻⁴` at `h=0.7, t=3`. So §5's
   "Claim 5 is *sharp*, so this constraint cannot be relaxed by a better light-cone bound"
   is **not established**: a CW-specific (or Gibbs-weighted) bound could well beat it. The
   report partly walks this back three paragraphs later ("the operator norm is the wrong
   functional"), which is the correct position.
2. §5's split `‖Π_{|D|≥δn}L^a_ω‖ ≤ ‖f‖₁ e^{nht₀}Pr[Bin(n,q(ht₀))≥δn] + …` applies Claim 5 to
   the *conjugated* operator `e^{iHt}σ^z_i e^{−iHt}`, whose grading is a convolution of two
   copies of the light cone: one needs `|D₁| ≥ δn/2` in one factor, i.e. `x_*(δ/2)`, not
   `x_*(δ)`. The slip is in the conservative direction (it makes the wall worse), so the
   conclusion survives; but the displayed inequality as written is not justified.

## 6. Claim 6 (NUMERICS — splitting, cat structure, mean-field cross-check) — **CONFIRMED**

I re-implemented the parity-block + mpmath Sturm bisection independently (`ref6_split.py`)
and reproduce **every printed digit**:

| `h` | `n` | report `Δ` | mine | report `−lnΔ/n` | mine | report `|A10|` | mine |
|---|---|---|---|---|---|---|---|
|0.3|40|9.55e-16|9.5488e-16|0.8646|0.86462|0.95132|0.95132|
|0.3|300|3.55e-119|3.5505e-119|0.9091|0.90914|0.95360|0.95360|
|0.5|40|1.08e-07|1.0846e-07|0.4009|0.40092|0.85673|0.85673|
|0.5|300|3.66e-58|3.6565e-58|0.4408|0.44084|0.86486|0.86486|
|0.7|40|3.30e-03|0.0032965|0.1429|0.14287|0.68284|0.68284|

I also confirmed the report's diagnosis of the `s1_lmg_spectrum.py` failure mode: a naive
double-precision `eigh` of the full tridiagonal gives `Δ = 0` and a *wrong* `|A10|`
(e.g. `0.94950` instead of `0.95132` at `h=0.3, n=40`) because the doublet is below machine
resolution relative to `‖H‖ = Θ(n)`. The parity-block construction is the right fix and the
report was right to redo it.

**Extra cross-check the report did not do (and which passes).** The report only
cross-checks `|A10| → √(1−h²)`; it leaves `c(h)` as "converging". I computed the
spin-coherent-state instanton action independently,
`c_WKB(h) = ∫₀^{√(1−h²)} arccosh[((1+h²)/2 − x²/2)/(h√(1−x²))] dx`:

| `h` | 0.3 | 0.5 | 0.7 |
|---|---|---|---|
| `c_WKB` | 0.91988 | 0.45093 | 0.18145 |
| report (`n=300`) | 0.911 | 0.443 | 0.175 |
| mine (`n=600`) | 0.91393 | 0.44531 | — |
| mine (`n=1200`) | — | 0.44783 | — |

Clean `O(1/n)` convergence to the instanton value. So `Δ = e^{−c(h)n}` is established, and
the quoted `c(h)` are finite-`n` values ~1% below the limit (the report's phrasing
"`c(h)` converging" is fine; "`c(0.3)≈0.911`" is the `n=300` number, not the limit).

**Latent robustness issue (does not affect any reported number).** `lowest_eig_mp` runs
`int(3.4·dps)+40 ≈ 1060` bisections on an interval of width `≈5`, so it can only resolve
splittings down to `≈5·2^{−1060} ≈ 10^{−319}`, *independently of* `dps`. Below that it
silently returns `Δ = 0`. At `h=0.3, n=1200` my run of their own routine returns `Δ = 0.0`
and `−lnΔ/n = inf`. There is no guard in the script. All reported points (`n ≤ 300`) are
comfortably above the threshold, so nothing published here is wrong.

## 7. Claim 7 (NUMERICS — Davies gap `Θ(1)`; finite resolution) — **GAP**

Everything *arithmetical* reproduces. What does not survive is the structural claim in 7a
and the scope of the evidence.

### 7a is incorrect as stated

> "the sector-preserving part of the Davies generator built from the `2n` single-site
> jumps `{σ^z_i, σ^x_i}` **is** the Davies generator with the two collective jumps
> `A^z = M/n`, `A^x = X_tot/n`, each counted `n` times"

The sandwich term does restrict correctly:
`P_S A_ν ρ A_ν† P_S = (P_S A_ν P_S)ρ(P_S A_ν P_S)†` for `ρ = P_SρP_S`. **But the
anticommutator term does not**:
`P_S A_ν†A_ν P_S = (P_SA_νP_S)†(P_SA_νP_S) + (QA_νP_S)†(QA_νP_S)`, `Q = I−P_S`.
The second term — leakage out of the maximal-spin sector — is strictly positive and is
dropped. `S` is *not* invariant under the Davies generator, so "the gap of the exact Davies
generator on the symmetric sector" is not a property of the Davies generator.

I quantified the leak (`ref2_leak.py`, `h=0.37, β=2`): for the global ground state
`|E_0⟩ ∈ S`,

| `n` | `Σ_i‖Qσ^z_i|E_0⟩‖²` | `Σ_i‖Qσ^x_i|E_0⟩‖²` | `Γ_0` (true, all sectors) | `Γ_0` (in-`S` only) | ratio |
|---|---|---|---|---|---|
|6|1.188|3.434|2.4911|2.3478|1.061|
|8|1.357|5.432|3.4686|3.2742|1.059|
|10|1.577|7.287|4.3997|4.1629|1.057|

So ~40% of the jump-operator weight leaves `S`; the *rate* error is only ~6% at `β=2`
because the sector-changing transitions are uphill in energy and KMS-suppressed. The
conclusion is not obviously wrong — but the object computed for `n ≤ 640` is a *different*
generator (a perfectly good Davies generator for the LMG Jacobi chain with collective
jumps), and the report's headline sentence ("the exact Davies generator on the symmetric
sector has spectral gap `Θ(1)`, uniformly in `n` up to `n = 640`") attributes its gap to
the `n`-qubit Davies generator without argument.

### 7b, 7c, 7d reproduce exactly

* `s2` reproduces to all printed digits (`0.4739 / 0.4245 / 0.4117 / 0.4095` at `h=0.3, β=2`,
  `n=20/80/320/640`; `0.5434`, `0.5783` at `h=0.5`). Detailed-balance residuals `≤ 5.6·10⁻¹⁸`.
  The population/coherence splitting formula is standard and I re-derived it
  (`ν=0` dephasing `−(γ(0)/2)(A_kk−A_ll)²`; note the code's `n*0.5/(1+1.0) = n/4 = nγ(0)/2` ✔).
  *One justification gap:* simplicity of the spectrum is enough for populations to decouple
  from coherences, but **coherence–coherence** decoupling additionally needs no two distinct
  pairs to share a Bohr frequency; the report asserts only simplicity. In practice this is
  validated: `s4`'s **full** Liouvillian spectrum at `h=0.5,β=2,n=20,tol=0` gives
  `5.770380680e-01`, identical to `s2`'s split formula. Good.
* `s3` reproduces exactly, including the full-`2ⁿ` population-chain gaps
  `0.898225/0.784259/0.722992` at `n=6/8/10`. I stress-tested the (legitimate) worry that this
  chain is basis-dependent inside the large degenerate eigenspaces of `H` (multiplicities
  `m_s = C(n,n/2−s)−C(n,n/2−s−1)`): random unitary rotations inside every degenerate block
  leave the gap unchanged to 6 digits. That objection is **retracted**.
* `s4` reproduces exactly, and I re-derived it with an independent dense Liouvillian using a
  different vectorisation convention (`ref5_liou.py`): `n=16/20/24, tol=0 → 5.85587e-01,
  5.77038e-01, 5.71309e-01`; `tol=0.05 → 6.03490e-02, 5.28378e-02, 7.54259e-03`. Identical.
  The merged-spectrum construction is a fair caricature of a resolution-limited sampler and
  the mechanism (merging a doublet turns `a(|E_1⟩⟨E_0|+h.c.) = a(|L⟩⟨L|−|R⟩⟨R|)`, i.e. no
  well flip) is exactly Claim 4.
  *Nit:* the report says the number of merged doublets "grows only logarithmically over this
  window". The data are `1,1,2,2,3,3,3` for `n=16…40` — no evidence for logarithmic, and if
  anything the honest reading (`≈ n/13`) is *more* favourable to the report's conjecture.

### The decisive scope problem: the wrong `h`

The `Θ(1)`-gap evidence is at `h = 0.3` and `h = 0.5` only. But Claim 1's own theorem — the
part of the report that carries the free-energy barrier — is valid only for
`h < e^{−3β/(2δ)}`, i.e. `h < 1.11·10⁻²` at `β=1.5, δ=0.5` and `h < 2.48·10⁻³` at `β=2`.
Claims 1 and 7 therefore live in **disjoint parameter regimes**, 30–200× apart in `h`, and
the report never says so.

I ran the report's own `s2` code in the relevant regime (`s2ext.py`, `s2big.py`, `β=2`):

| `h` | `n=40` | `n=160` | `n=640` |
|---|---|---|---|
| 0.01 | 6.80e-01 | 2.37e-01 | 8.86e-02 |
| 0.05 | 3.22e-01 | 1.65e-01 | 1.15e-01 |
| 0.3 (report) | 4.41e-01 | 4.16e-01 | 4.10e-01 |

At `h = 0.01` the gap falls by a factor `7.7` over a factor `16` in `n` (`≈ n^{−0.73}`) — not
flat at all over the accessible window. (This is presumably a `n h² ≪ 1` finite-size
crossover rather than a genuine asymptotic decay, since the mechanism of Claim 3 is
`h`-independent; but the report offers no such analysis and no data in this regime.)
Similarly, at `β = 20` (also `s2ext.py`) the `h=0.01` gaps are `1.00 / 0.400 / 0.174` for
`n=40/160/640`.

Finally, an independent full-`2ⁿ` sweep of my own (`ref3_fullsweep.py`, all `2n` single-site
jumps, `β ∈ {1,2,5,10}`, `h ∈ {0,0.02,0.05,0.1,0.2,0.37,0.6}`, `n = 6,8,10`; `n=12` completed
only at `h=0` before the machine ran out of cores) reproduces the report's
`n≤10` numbers and adds the point the report should have made explicitly: at `h = 0` the gap
is `3.80e-02 / 1.16e-05 / 5.07e-12` (`n=6`, `β=2/5/10`), `1.90e-02 / 3.19e-07 / 1.13e-15`
(`n=8`), `9.84e-03 / 8.68e-09 / 9.08e-20` (`n=10`), `5.15e-03 / 2.36e-10 / 3.03e-23` (`n=12`),
whereas at `h = 0.02` it jumps back to `0.60–0.9998`. The `h→0` limit of the exact-Davies
gap is **singular**. That is a nice confirmation of the report's mechanism *and* a strong
hint that "Davies is fast" is the well-known artefact of the infinite-energy-resolution
eigenbasis rather than a statement about the physics of the model — a reading the report's
own Claim 4 supports, but which its §0/§6 headline ("a strong negative surprise") oversells.

**Verdict: GAP.** The numbers are right and reproducible; the *named* unjustified steps are
(i) the identification in 7a of the restricted generator with the collective-jump Davies
generator (leakage term dropped), and (ii) the extrapolation of `n ≤ 640` results for that
surrogate — plus `n ≤ 10` for the true generator — to "the exact Davies generator has
`Θ(1)` gap", in a regime of `h` disjoint from the one the rest of the report needs.

## 8. Claim 8 (CONJECTURE — Davies/CKG dichotomy) — **UNVERIFIABLE** (as labelled), with one false sub-statement

Labelled a conjecture, so it cannot be confirmed. Three remarks:

* **Part 1's parenthetical is false.** "`t_mix = O(poly n)` (indeed `O(1)` on the symmetric
  sector)". A `Θ(1)` spectral gap gives `t_mix = O(gap^{-1}·log(1/λ_min(ρ_β)))`; on the
  symmetric sector `λ_min ≈ e^{−βΔE}` with `ΔE = Θ(n)`, so `t_mix = O(n)`, not `O(1)`.
* **Part 1's framing is not faithful** to the problem as verified (see §0): the exact Davies
  generator is not a sampler the source ever claims a lower bound for.
* Part 3 (crossover in `σ` at `Δ`) is the interesting statement and is supported only by the
  two-level algebra of Claim 4 plus the `tol`-merging caricature of `s4`; no sampler-level
  statement is proved.
* The "Note (independent interest)" — that the same argument makes the exact Davies
  generator of the 2D TFIM fast, outside GKZ's Theorem 1.4 which quantifies over
  geometrically local Lindbladians — is *correct* as a reading of the source
  (`cor:slowtfim` explicitly assumes `R×R` geometrically local Kraus operators). I checked.
  Whether it is "not stated anywhere" I cannot verify: my web-search budget was exhausted,
  as was the report's. Note that `2411.04454` (in the local literature set) already spells
  out the `σ_E → 0` Davies limit, that the Davies generator "requires certainty in energy"
  and is not efficiently simulable, and that it block-diagonalises into a classical
  population block plus diagonal coherences — i.e. the two ingredients of Claims 4 and 7a
  are literature, not new.

## 9. Openness

Not independently verifiable in this session: the web-search budget was already exhausted
before I started (200/200 used), so I could not repeat the citation survey. I did verify the
two source-level kill tests:
* `grep` over `2607.21798`: "Curie–Weiss" appears only at lines 84, 128, 322 as classical
  background; the paper's Hamiltonian is the mean-field **Heisenberg** model, which is the
  quadratic Casimir (`λ_s = −s(s+1)/n`), i.e. a function of `S²` alone; no transverse field
  anywhere. The report's kill test (c) analysis and its disanalogy argument (§1(a)) are
  **exactly right**, including the crucial observation that the order parameter `M` is not a
  Schur–Weyl label. This is the most valuable single paragraph in the audition.

---

## 10. Summary table

| Claim | Verdict | One-line reason |
|---|---|---|
| 1 | CONFIRMED | Hypotheses of GKZ Prop **4.6** (not 3.19) genuinely hold for CW; barrier computation correct; numbers reproduce. Novelty framing overstated. |
| 2 | CONFIRMED | Trivial and correct. |
| 3 | CONFIRMED | All four sub-results verified algebraically and numerically; the named hypothesis `g₂ ≥ n^{−1/2}` is safe (`g₂ → 2√(1−h²)`, checked to `n=3000`). |
| 4 | CONFIRMED | 2×2 algebra correct; the "whole story" gloss is not. |
| 5 | CONFIRMED | Proof correct; verified numerically on three `H₀` families, never violated, tight as `t→0`; "sharpness ⇒ cannot be improved for CW" is not established. |
| 6 | CONFIRMED | Every digit reproduced; further corroborated by an independent instanton action `c_WKB(h)`. |
| 7 | GAP | 7a's identification of the restricted generator is wrong (leakage term dropped; `S` not invariant); truly-exact evidence only `n ≤ 10`; and the flat-gap evidence sits at `h` 30–200× above the window where Claim 1 applies, where their own code does *not* show a flat gap. |
| 8 | UNVERIFIABLE | Conjecture. `t_mix = O(1)` is false (`O(n)`); "negative answer to the open problem" misstates the problem. |
| §2 restatement | CONFIRMED | Verbatim and correctly reduced to (★). |
| headline | — | Correctly self-assessed as *not* achieved. The Schur–Weyl route is convincingly killed; the CKG lower bound is untouched. |

**Recommendation to the campaign.** The report is honest and technically sound where it
claims to be. If Option A is pursued, the two things that must be fixed before anything is
written up are (a) the Claim 7a leakage statement — either prove the leakage is harmless or
state the result for the LMG collective-jump generator only, and (b) the `h`-regime mismatch
between Claim 1 and Claim 7. The citation labels must all be re-checked against the source.
