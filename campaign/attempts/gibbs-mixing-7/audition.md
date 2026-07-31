# Audition report — `gibbs-mixing-7`

**Problem.** Slow mixing (`e^{Ω(n)}`) for Davies / CKG Gibbs samplers of the transverse-field
Curie–Weiss model, via Schur–Weyl instead of Lieb–Robinson
(source: arXiv:2411.04300, Gamarnik–Kiani–Zlokapa; proposed technique transfer from
arXiv:2607.21798, Basso–Bergamaschi–Lin–Ragone–Stubbs).

**Verdict: PARTIAL** (with a strong negative surprise). The dossier's attack plan is dead in
its stated form, but the audition produced (i) a complete proof that the *free-energy-barrier*
half of the problem is already settled by GKZ's own Proposition 3.19 applied to Curie–Weiss,
so that the entire residual content of the open problem is a **transport/locality bound for the
sampler**; (ii) rigorous theorems isolating exactly why the eigenbasis route cannot work; and
(iii) a numerically robust, mechanism-explained **negative answer for the exact Davies generator**:
its spectral gap on the symmetric sector is `Θ(1)`, *not* `e^{-Ω(n)}`. If that survives, the open
problem as literally posed ("prove `t_mix = e^{Ω(n)}` for the Davies **and** CKG samplers") is
false for Davies and open for CKG.

All scripts live in this directory; every number below is reproducible by running them
(no randomness is used anywhere, so no seeds are needed).

---

## 0. Openness re-check

* Semantic Scholar `GET /graph/v1/paper/arXiv:2411.04300/citations` → **17** citing papers
  (identical count to the dossier's survey). Full list dumped in the work log below. None
  addresses dense/mean-field transverse-field Ising Gibbs samplers.
* The two closest 2026 entries were read:
  * arXiv:2603.13212 *Robust symmetry breaking in gapless quantum magnets* — proves **eigenstate**
    SSB and Hamiltonian metastability for symmetric quantum perturbations of classical models
    satisfying a "quantum Peierls condition", explicitly **not requiring spatial locality of the
    classical model**. This is the technically nearest neighbour and a likely *tool*, but it is
    about `e^{-iHt}` metastability, not about Gibbs-sampler mixing times. Grep of its source for
    `Curie`, `mean-field`, `mixing time`, `Gibbs sampler`, `all-to-all`, `dense` returns only two
    generic mentions of "Gibbs sampler" in a review paragraph. Not a resolution.
  * arXiv:2601.06010 *Slow mixing and emergent one-form symmetries in 3D Z2 gauge theory* —
    classical LGT, unrelated model.
* `grep -rin "curie\|transverse\|ising"` over the full source of arXiv:**2607.21798**: the paper
  discusses Curie–Weiss only as classical background (lines 84, 128, 322) and never treats a
  transverse field. **Kill criterion (c) does not fire.**
* WebSearch was unavailable (session budget exhausted); the S2 citation graph plus the two
  targeted source reads are the openness evidence. Residual risk of a missed 2026 preprint: low
  but nonzero.

**Conclusion: the problem is open.**

---

## 1. Kill-test results

The dossier lists three ≈2 h kill criteria. Results:

**(c) "already implicit in 2607.21798" — DOES NOT FIRE.** Verified by grep over the source, above.

**(a) "the symmetric sector is not invariant for any physically reasonable jump set" — FIRES, but
for a different and more serious reason than anticipated.** The invariance is *fine*: `H` is a
polynomial in the collective spin operators (eq. (★) in §2), so it commutes with `S²` and with
`S_n`, and the sector decomposition is exact. What is **wrong is the dossier's premise that this
reproduces the situation of 2607.21798**:

* In 2607.21798 the Hamiltonian is the *mean-field Heisenberg ferromagnet*, which is
  `SU(2)×S_n`-invariant, i.e. a **function of `S²` alone**. It is therefore a *scalar* on each
  irrep block, and the Davies generator collapses to a **birth–death chain on the single label `s`**.
* The transverse-field Curie–Weiss Hamiltonian is **not** `SU(2)`-invariant. It commutes with `S²`
  but acts non-trivially *inside* each spin-`s` block, as the `(2s+1)`-dimensional
  Lipkin–Meshkov–Glick Jacobi matrix `H_s = -(2/n)S_z² + 1/2 - h(S_+ + S_-)`. Schur–Weyl gives a
  **family of tridiagonal Jacobi matrices, not a birth–death chain**.
* Worse, **the order parameter of this model is the magnetisation `M`, and `M` is not a Schur–Weyl
  label at all.** There is *no* free-energy barrier in the total-spin coordinate `s`. Steps 3 and 4
  of the dossier's attack ("free-energy barrier in the total-spin coordinate", "GKZ bottleneck
  lemma in the total-spin coordinate") are therefore **not merely hard, they are addressed to the
  wrong coordinate**.

**(b) "free-energy barrier exists for `H` but not for `L`" — FIRES, hard, and is the real story.**
Claims 2, 3 and 6 below show that in the eigenbasis of `H` there is *no* bottleneck at all for
`h>0`: every eigenstate is a parity ("cat") state with zero magnetisation, the two symmetry-broken
wells are connected by a **single** single-site jump operator with `Θ(1)` matrix element, and the
exact Davies generator consequently mixes the two wells at rate `Θ(n)`. Numerically the exact
Davies generator on the symmetric sector has spectral gap `Θ(1)`, uniformly in `n` up to `n = 640`.

---

## 2. Statement, re-derived from the source `.tex`

Verbatim from `campaign/literature/gibbs-mixing/2411.04300/main.tex`, lines 355–369
(`\paragraph{Lower bounds for dense Ising models}`):

> Another open question is whether mixing time lower bounds can be established for \emph{dense}
> Ising models with a transverse field, such as the all to all connected Curie-Weiss model, in the
> quantum setting. Here, for example, the Hamiltonian takes the form
> `H = -n^{-1}\sum_{1 \leq i < j \leq n} Z_i Z_j - h \sum_{i=1}^n X_i.`
> Without the transverse field (`h=0`), slow mixing is well-understood for these models due to the
> presence of a free energy barrier that scales linearly with the system size. However, in the
> quantum case with a transverse field, we currently cannot bound the locality of the Gibbs sampler.
> Standard tools like Lieb-Robinson bounds fail for dense Hamiltonians because the interaction
> range is not bounded geometrically in a lattice.

The dossier paraphrase is faithful. **However, the dossier omits the decisive structural fact,
which I recovered by reading §3.4 (`sec:linear`) of the same paper:** GKZ's Proposition 3.19
already covers *any* classical `H_0` with `|c_{i_1…i_k}| ≤ 1/deg(H_0)` — **including
Curie–Weiss** — and delivers `t_mix ≥ e^{Ω(n)}` for **every `ℓ`-local Gibbs sampler with `ℓ < δn`**.
The free-energy-barrier and decoupling halves of the problem are therefore *already done*. The
whole residual content of the open problem is:

> **Residual problem (as re-derived).** Show that the CKG sampler of Chen–Kastoryano–Gilyén
> (or the Davies generator) for `H = -n^{-1}Σ_{i<j}Z_iZ_j - hΣ_i X_i` is, at constant `β` and
> small constant `h`, `ℓ`-local (or approximately so, in the Hamming/magnetisation metric) with
> `ℓ = o(n)`. Equivalently: prove a magnetisation-transport bound replacing the Lieb–Robinson
> step.

This reframing is, in my judgement, the single most useful output of the audition: it converts a
vague "extend to dense models" into one sharply posed analytic lemma. It also immediately shows
that the answer *depends on which sampler* is meant — which is what Claims 4–7 exploit.

Notation used below. `M := Σ_i Z_i`, `X_tot := Σ_i X_i`, `P := Π_i X_i`,
`S_z = M/2`, `S_x = X_tot/2`. Since `Σ_{i<j} Z_iZ_j = (M²-n)/2`,

```
H = -(M² - n)/(2n) - h X_tot  =  -(2/n) S_z² + 1/2 - 2h S_x .          (★)
```

---

## 3. Work log (in order, including dead ends)

1. Read the dossier entry, the verified-JSON entry, and `2411.04300/main.tex` in full
   (§1.2 summary, §3.1–3.3 distance/range/bottleneck, §3.4 `sec:linear`, §3.5 `sec:localtfim`,
   App. A). Read the relevant parts of `2607.21798`.
2. **Kill test (c):** grep of `2607.21798` — passed (problem still open).
3. **First real discovery (unplanned):** GKZ Prop. 3.19's hypotheses are satisfied by Curie–Weiss
   (`|c_{ij}| = 1/n < 1/(n-1) = 1/deg`). The bottleneck-weight and decoupling steps that the
   dossier's attack plan allocated steps 3–4 to are therefore already in the literature. →
   Claim 1, `s5_classical_barrier.py`.
4. **Kill test (a) reframed:** worked out the Schur–Weyl structure of `(★)` and found the
   disanalogy with the Heisenberg ferromagnet (§1 above). Concluded the dossier's steps 1, 3, 4
   are addressed to the wrong coordinate.
5. Asked the obvious next question — *is there a bottleneck in the eigenbasis instead?* — and
   found the parity obstruction (Claim 2). This kills GKZ's `dist_𝒯` route for **any** `h>0`.
6. **Dead end:** tried to salvage `dist_𝒯` by looking for exact zeros in the transition graph.
   `dist_𝒯` is defined by *non-vanishing* of matrix elements, so exponentially small but nonzero
   elements collapse it to 1. `dist_𝒯` is only useful when the Hamiltonian is classical. Abandoned.
7. Computed the doublet matrix element exactly (Claim 3) using the permutation identity plus an
   `f`-sum rule; found `Θ(1)`, i.e. the *opposite* of what a bottleneck needs.
8. Wrote `s1_lmg_spectrum.py`; discovered that the tunnelling doublet underflows double precision.
   Rewrote as `s1b_parity_sectors.py` (exact parity blocks + 300-digit Sturm bisection). Confirmed
   `Δ = e^{-c(h)n}` and `|⟨E_1|M|E_0⟩|/n → √(1-h²)` (the analytic `T=0` mean-field magnetisation) —
   an independent analytic cross-check that passes to 3 digits.
9. Derived the exact population/coherence decoupling of the Davies generator on the symmetric
   sector and computed its gap for `n ≤ 640` (`s2_davies_top_sector.py`): **gap `Θ(1)`**.
   Detailed-balance residual `≤ 4·10^{-16}` throughout (sanity check on the implementation).
10. Cross-checked everything against brute-force `2^n` linear algebra for `n ≤ 10`
    (`s3_bruteforce_check.py`): the collective identities hold to `10^{-17}`, and the *full*
    `2^n`-dimensional Davies population chain also has `Θ(1)` gap.
11. Isolated the mechanism as an exact 2×2 computation (Claim 4), showing that the Davies/CKG
    dichotomy is entirely a matter of **energy resolution vs. tunnelling splitting**.
12. **Attempted the headline for CKG.** Proved an elementary "Hamming light cone" for *any*
    classical `H_0` plus transverse field (Claim 5) — a genuine Lieb–Robinson replacement that
    needs no geometry. Then found that it saturates at time `t = Θ(1/h)`, which is exactly the
    regime the CKG Gaussian filter needs, and that the trade-off closes at a *constant*, not at
    `e^{-Ω(n)}` (§5, Obstruction). This is the wall.
13. **Dead end:** tried to trade the operator-norm leakage for a Gibbs-weighted (Dirichlet-form)
    leakage. This is the right move — the states that actually transport magnetisation are
    thermally suppressed — but the estimate then needs a *real-time thermal transport bound*
    for `|t|` up to `e^{Ω(n)}`, which is a full quantum-metastability theorem, not a corollary.
14. Built the finite-resolution comparison generator (`s4_resolution_dichotomy.py`) and confirmed
    the mechanism numerically (Claim 7).

Full citation list surveyed in step 0: 2606.28750, 2606.26162, 2605.03011, 2603.13212, 2601.06010,
2510.14160, 2510.08533, 2510.08497, 2510.08446, 2510.07439, 2507.21396, 2505.22816, 2505.21308,
2503.15827, 2412.13248, 2410.04909, 2408.01516.

---

## 4. Claims

Throughout, `H` is as in `(★)`, `β > 1` and `0 < h < 1` are constants,
`ρ_β = e^{-βH}/Tr e^{-βH}`, and `ρ_β^{(0)}` is the Gibbs state of the classical part
`H_0 = -n^{-1}Σ_{i<j}Z_iZ_j`.

---

### Claim 1 (THEOREM). The barrier half of the problem is already closed; only sampler locality is open.

**Statement.** Let `β > 1`, let `m*(β) ∈ (0,1)` be the largest root of `m = tanh(βm)`, let
`0 < δ < m*`, and set

```
φ(m) := βm²/2 + Hnat((1+m)/2),   Hnat(p) = -p ln p - (1-p) ln(1-p),
a(δ) := φ(m*) - φ(δ) > 0 .
```

Let `Π_A = Σ_{σ: M(σ) ≥ δn}|σ⟩⟨σ|`, `Π_C = Σ_{σ: M(σ) ≤ -δn}|σ⟩⟨σ|`, `Π_B = I - Π_A - Π_C`.
Then for every discrete-time (or continuous-time Lindbladian) Gibbs sampler `𝒯` for `ρ_β`
that is `ℓ`-local in the sense of GKZ Definition 3.8 with `ℓ < δn`,

```
t_mix(𝒯) ≥ exp[Ω(n)]     for all   0 ≤ h < min{1/2, 1/β, e^{-3β/(2δ)}, √a(δ)/(√3 β e^β)} .
```

**Proof.** We verify each hypothesis of GKZ Proposition 3.19 and then invoke it.

*(i) Degree normalisation.* Writing `H_0 = -Σ_{i<j} c_{ij} Z_iZ_j` with `c_{ij} = 1/n`, each qubit
occurs in exactly `n-1` terms, so `deg(H_0) = n-1` and
`|c_{ij}| = 1/n < 1/(n-1) = 1/deg(H_0)`. Hypothesis satisfied. (Note: GKZ's *informal* prose
in §1.2 says "constant-degree", but the formal hypothesis of Prop. 3.19 — and of the Lemmas 3.16,
3.17 it uses — is the displayed normalisation, which dense Curie–Weiss meets.)
Also `‖H_0‖ = (n-1)/2 ≤ n` and `‖ΣX_i‖ = n`, as required by Lemma 3.17, and `ΣX_i` is `1`-local.

*(ii) Hamming separation.* Each single-spin flip changes `M` by `±2`. Moving from `M ≥ δn`
to `M ≤ -δn` changes `M` by at least `2δn`, hence requires at least `δn` flips. So
`|A - C|_H ≥ δn`, i.e. GKZ's constant is `d = δ`.

*(iii) Classical linear free-energy barrier.* Under `π^{(0)}_β`, the number of configurations with
`M(σ) = mn` is `C(n, (1+m)n/2)`, and `H_0(σ) = -(M(σ)² - n)/(2n)`, so

```
π^{(0)}_β(M = mn) = C(n,(1+m)n/2) e^{βnm²/2 - β/2} / Z .
```

With `e^{nHnat(k/n)}/(n+1) ≤ C(n,k) ≤ e^{nHnat(k/n)}` we get, for every admissible `m`,

```
e^{nφ(m)}/(n+1) ≤ C(n,(1+m)n/2) e^{βnm²/2} ≤ e^{nφ(m)} .
```

`φ'(m) = βm - artanh(m)`, so for `β>1`, `m = 0` is a local minimum of `φ` and `φ` is strictly
increasing on `(0, m*)` with maxima at `±m*`. Hence
`max_{|m| ≤ δ} φ(m) = φ(δ)`. Choosing an admissible magnetisation `m_n` with `|m_n - m*| ≤ 2/n`
(so `φ(m_n) ≥ φ(m*) - C/n` by smoothness of `φ` on `[0,1)`),

```
Tr[Π_B ρ^{(0)}_β] ≤ (n+1) e^{nφ(δ)} / (e^{nφ(m_n)}/(n+1)) ≤ (n+1)² e^{C} e^{-n a(δ)} ,
```

which is `≤ e^{-a'n}` for any `a' < a(δ)` and `n` large. By the same estimates and the `M ↔ -M`
symmetry of `π^{(0)}_β`, `Tr[Π_Aρ^{(0)}_β] = Tr[Π_Cρ^{(0)}_β] ≥ (1 - e^{-a'n})/2 = Ω(1)`.

*(iv) Conclusion.* All hypotheses of GKZ Proposition 3.19 hold with `d = δ` and barrier constant
`a = a(δ)`; its conclusion is exactly the displayed bound. ∎

**Numerical instantiation** (`s5_classical_barrier.py`): `β = 1.5, δ = 0.5` gives
`m* = 0.85856`, `a = 0.05851`, threshold `h < 1.11·10⁻²`; `β = 2, δ = 0.5` gives
`m* = 0.95750`, `a = 0.20734`, `h < 2.48·10⁻³`. The binding constraint is always `e^{-3β/(2δ)}`.

**What this does and does not say.** It is *not* a solution of the open problem: no known
Gibbs sampler for a dense `H` is `ℓ`-local with `ℓ = o(n)`. Its value is that it isolates the
residual problem exactly (§2).

---

### Claim 2 (THEOREM). Parity obstruction: no `H`-invariant region can be magnetised.

**Statement.** Let `P = Π_i X_i`. Then `[H,P] = 0`, `P M P = -M`, and consequently:
for every spectral projector `Π_λ` of `H`, and for every projector `Π` commuting with `H`,

```
Tr[Π_λ M] = 0 ,      Tr[Π ρ_β M] = 0 ,
```

and every eigenvector of `H` lying in a one-dimensional eigenspace satisfies `⟨ψ|M|ψ⟩ = 0`,
with an exactly `M ↔ -M` symmetric magnetisation distribution.

**Proof.** `P` is Hermitian and unitary with `P² = I`. `P Z_i P = X_iZ_iX_i = -Z_i` and
`P X_i P = X_i`, so `P Z_iZ_j P = Z_iZ_j` and `PHP = H`, i.e. `[H,P]=0`; also `PMP = -M`.
Since `P` commutes with `H`, it commutes with every spectral projector `Π_λ` and with `ρ_β`.
Therefore

```
Tr[Π_λ M] = Tr[P Π_λ P M] = Tr[Π_λ P M P] = -Tr[Π_λ M]  ⇒  Tr[Π_λ M] = 0 ,
```

using `P²=I` and cyclicity. The same computation with `Π_λ` replaced by `Πρ_β` (which commutes
with `P`) gives `Tr[Πρ_βM] = 0`. If `|ψ⟩` spans a one-dimensional eigenspace then `Π_λ = |ψ⟩⟨ψ|`
and `Tr[Π_λ M] = ⟨ψ|M|ψ⟩ = 0`. Finally, `P|ψ⟩ = ±|ψ⟩` and `P` maps the `M = m` eigenspace onto
the `M = -m` eigenspace, so `‖Π_{M=m}|ψ⟩‖ = ‖Π_{M=-m}|ψ⟩‖`. ∎

**Consequence for the attack.** GKZ's bottleneck lemma has a decoupling hypothesis
`Tr[Π_C e^{-βH/2}Π_A e^{-βH/2}]/Tr[Π_A e^{-βH}] = o(1)` which they note is "trivially satisfied if
`[Π_A,H] = [Π_C,H] = 0`". Claim 2 says that this convenient choice is **incompatible with a
magnetisation bottleneck**: any `H`-invariant `A` is unpolarised. The bottleneck must be built in
the computational basis, where the decoupling condition is a genuine (Feynman–Kac) theorem — and
then the sampler must be controlled in the computational basis, i.e. one is back to locality.

**Cross-check.** `s3_bruteforce_check.py` verifies `max_λ |Tr[Π_λ M]| ≤ 2.4·10^{-14}` by brute
force over the full `2^n` Hilbert space for `n = 4,6,8` at `h = 0.37`.

---

### Claim 3 (THEOREM, one weak numerically-verified hypothesis). The two wells are joined by a *single* single-site jump with `Θ(1)` amplitude.

**Lemma 3a (exact, permutation symmetry).** Let `𝒮` be the fully symmetric (`s = n/2`) subspace and
`P_𝒮` its projector. Then for every site `i`,

```
P_𝒮 σ^z_i P_𝒮 = P_𝒮 (M/n) P_𝒮 ,     P_𝒮 σ^x_i P_𝒮 = P_𝒮 (X_tot/n) P_𝒮 .
```

*Proof.* `𝒮` is the trivial isotypic component of the `S_n` action, so `P_𝒮 π = π P_𝒮 = P_𝒮` for
every permutation unitary `π`. For any `i,j` pick `π` with `π(i)=j`; then
`P_𝒮 σ^z_i P_𝒮 = P_𝒮 π σ^z_i π^† P_𝒮 = P_𝒮 σ^z_j P_𝒮`. Averaging over `j` gives the claim;
identically for `σ^x`. ∎ (Verified numerically to `3.5·10^{-18}` for `n ≤ 8`.)

**Lemma 3b (exact `f`-sum rule).** `H` preserves `𝒮` (by `(★)`, `H` is a polynomial in `S_z, S_x`).
Let `E_0 < E_1 ≤ E_2 ≤ …` be its eigenvalues on `𝒮` with eigenvectors `|E_k⟩`. Then

```
Σ_k (E_k - E_0) |⟨E_k|M|E_0⟩|² = 2h ⟨E_0|X_tot|E_0⟩ ≤ 2hn .
```

*Proof.* For Hermitian `O`, `⟨E_0|[O,[H,O]]|E_0⟩ = 2Σ_k (E_k-E_0)|⟨E_k|O|E_0⟩|²` (expand and
insert a resolution of the identity). With `O = M`: `[X,Z] = -2iY`, so
`[H,M] = -h Σ_i [X_i,Z_i] = 2ih Σ_i Y_i`; and `[Z,Y] = -2iX`, so
`[M,[H,M]] = 2ih Σ_i [Z_i,Y_i] = 4h X_tot`. Hence the sum equals `½·4h⟨X_tot⟩ = 2h⟨X_tot⟩`. ∎

**Lemma 3c (variational, exact).** `⟨E_0|M²|E_0⟩ ≥ n²(1-h)²` for `0 ≤ h < 1`.

*Proof.* From `(★)`, `E_0 = ⟨E_0|H|E_0⟩ = -(⟨M²⟩ - n)/(2n) - h⟨X_tot⟩`, i.e.
`⟨M²⟩ = n - 2nh⟨X_tot⟩ - 2nE_0`. Since `‖X_tot‖ = n`, `⟨X_tot⟩ ≤ n`. For the upper bound on `E_0`
use the product trial state `|θ⟩^{⊗n}` with `⟨Z⟩ = m`, `⟨X⟩ = √(1-m²)`:
`⟨H⟩ = -m²(n-1)/2 - hn√(1-m²)`. Taking `m² = 1-h²` gives
`⟨H⟩ = -(1-h²)(n-1)/2 - h²n ≤ -n(1+h²)/2 + 1/2`. Hence `E_0 ≤ -n(1+h²)/2 + 1/2` and

```
⟨M²⟩ ≥ n - 2hn² + n²(1+h²) - n = n²(1 - 2h + h²) = n²(1-h)² .  ∎
```

**Theorem 3.** With `Δ := E_1 - E_0` and `g₂ := E_2 - E_0`,

```
|⟨E_1| σ^z_i |E_0⟩|²  =  |⟨E_1|M|E_0⟩|² / n²  ≥  (1-h)² - 2h/(n g₂)          for every site i,
```

and hence the Davies transition rate between the two lowest levels, for the standard Davies
generator with the `2n` single-site jumps `{σ^z_i, σ^x_i}` and bath function `γ`, satisfies

```
R(E_0 → E_1) = Σ_i γ(Δ) |⟨E_1|σ^z_i|E_0⟩|²  ≥  γ(Δ) n [ (1-h)² - 2h/(n g₂) ]  =  Ω(n)
```

whenever `g₂ ≥ n^{-1/2}` (a hypothesis verified numerically below; in fact `g₂ = Θ(1)`).

*Proof.* `|E_0⟩,|E_1⟩ ∈ 𝒮`, so Lemma 3a gives `⟨E_1|σ^z_i|E_0⟩ = ⟨E_1|M|E_0⟩/n`. By Claim 2,
`⟨E_0|M|E_0⟩ = 0`, so `Σ_{k≥1}|⟨E_k|M|E_0⟩|² = ⟨E_0|M²|E_0⟩`. By Lemma 3b, all terms being
non-negative, `Σ_{k≥2}|⟨E_k|M|E_0⟩|² ≤ (E_2-E_0)^{-1} Σ_{k≥2}(E_k-E_0)|⟨E_k|M|E_0⟩|² ≤ 2hn/g₂`.
Subtracting and using Lemma 3c,
`|⟨E_1|M|E_0⟩|² ≥ ⟨E_0|M²|E_0⟩ - 2hn/g₂ ≥ n²(1-h)² - 2hn/g₂`. Divide by `n²`. The rate statement
follows because `σ^x_i` is parity-even and `|E_0⟩,|E_1⟩` have opposite parity (Claim 2), so
`⟨E_1|σ^x_i|E_0⟩ = 0` and only the `σ^z` channel contributes; summing over the `n` sites gives the
factor `n`. ∎

**Interpretation.** `|E_0⟩ ± |E_1⟩` are the two symmetry-broken ("well") states. Theorem 3 says the
Davies generator connects them **in one jump, with `Θ(1)` amplitude per site**. GKZ's
jump-operator distance `dist_𝒯(A,C)` — which is defined by *non-vanishing* of matrix elements —
is therefore `1`, and their Davies-distance bottleneck route is unusable for **any** `h > 0`.
This is the sharp form of kill criterion (b).

---

### Claim 4 (THEOREM). Resolution dichotomy: the well-flip amplitude of a filtered jump is `O(Δ/σ)`.

**Statement.** Let `A` be Hermitian with `⟨E_0|A|E_0⟩ = ⟨E_1|A|E_1⟩ = 0` and
`a := ⟨E_1|A|E_0⟩ ∈ ℝ` (Claim 2 guarantees the hypothesis for `A = σ^z_i`). Put
`|L⟩ = (|E_0⟩+|E_1⟩)/√2`, `|R⟩ = (|E_0⟩-|E_1⟩)/√2`, `Δ = E_1 - E_0`, and let
`Π_D` be the projector onto `span{|L⟩,|R⟩}`. Then, with `A_ν` the Bohr components of `A`:

1. **(exact Davies)** `Π_D A_{+Δ} Π_D = a|E_1⟩⟨E_0| = (a/2)(|L⟩⟨L| - |R⟩⟨R| + |L⟩⟨R| - |R⟩⟨L|)`.
   Its well-flipping part `(a/2)(|L⟩⟨R| - |R⟩⟨L|)` has operator norm `|a|/2 = Θ(1)`.
2. **(filtered / CKG)** For `L_ω := Σ_ν \hat f(ω - ν) A_ν`,

```
Π_D L_ω Π_D = (a/2)[ \hat f(ω-Δ) + \hat f(ω+Δ) ] (|L⟩⟨L| - |R⟩⟨R|)
            + (a/2)[ \hat f(ω-Δ) - \hat f(ω+Δ) ] (|L⟩⟨R| - |R⟩⟨L|) ,
```

so the **well-flipping** part has norm `(|a|/2)|\hat f(ω-Δ) - \hat f(ω+Δ)| ≤ |a| Δ ‖\hat f'‖_∞`.
For the Gaussian `\hat f(x) = e^{-x²/2σ²}` this is `≤ |a| Δ /(σ√e)`.

**Proof.** Direct 2×2 computation. `A_{+Δ} = |E_1⟩⟨E_1|A|E_0⟩⟨E_0| = a|E_1⟩⟨E_0|` and
`A_{-Δ} = a|E_0⟩⟨E_1|` are the only Bohr components inside the doublet (the `ν=0` component
vanishes on the doublet by the hypothesis on the diagonal elements). Substituting
`|E_0⟩ = (|L⟩+|R⟩)/√2`, `|E_1⟩ = (|L⟩-|R⟩)/√2`:
`|E_1⟩⟨E_0| = ½(|L⟩⟨L| + |L⟩⟨R| - |R⟩⟨L| - |R⟩⟨R|)`, and
`|E_0⟩⟨E_1| = ½(|L⟩⟨L| - |L⟩⟨R| + |R⟩⟨L| - |R⟩⟨R|)`. Adding with the weights
`\hat f(ω∓Δ)` gives the display; the last bound is the mean value theorem plus
`max_x |\hat f'(x)| = e^{-1/2}/σ`. ∎

**Why this is the whole story.** Combining Claims 3 and 4: `a = ±m*(1+o(1))` and
`Δ = e^{-c(h)n}` (Claim 6), so

* **exact Davies** (infinite energy resolution) flips the well at rate `Θ(n)`;
* **any sampler with energy resolution `σ ≫ Δ`** flips the well with amplitude
  `O(m* Δ/σ) = e^{-Ω(n)}`.

The transverse-field Curie–Weiss slow-mixing question is therefore **not** a question about the
Hamiltonian's free-energy landscape (that part is Claim 1). It is a question about the **energy
resolution of the sampler**, and the answers for Davies and CKG are opposite.

---

### Claim 5 (THEOREM). A Hamming-metric light cone for *any* classical Hamiltonian in a transverse field (Lieb–Robinson replacement, no geometry).

**Statement.** Let `H = H_0 + V` on `n` qubits with `H_0` diagonal in the computational basis
(arbitrary — dense, all-to-all, `k`-body, disordered) and `V = -h Σ_i X_i`. For `D ⊆ [n]` define
the *flip-set grading* of an operator `O` by
`O_D := Σ_{z∈{0,1}^n} ⟨z ⊕ 1_D| O |z⟩ · |z ⊕ 1_D⟩⟨z|`. Then for all `t ∈ ℝ`,

```
‖ (e^{-iHt})_D ‖  ≤  sinh(h|t|)^{|D|} · cosh(h|t|)^{n-|D|} ,
```

and consequently, with `q(x) := (1 - e^{-2x})/2`,

```
Σ_{|D| ≥ d} ‖ (e^{-iHt})_D ‖  ≤  e^{n h|t|} · Pr[ Bin(n, q(h|t|)) ≥ d ] .
```

In particular, for `d = δn` the right-hand side is `exp(n[x - D_KL(δ‖q(x))])` with `x = h|t|`,
which is `e^{-Ω(n)}` for all `x < x_*(δ)`, where `x_*(δ) > 0` is the unique positive root of
`x = D_KL(δ‖q(x))` (`D_KL(δ‖q) = δ ln(δ/q) + (1-δ)ln((1-δ)/(1-q))`).

**Proof.** Pass to the interaction picture: `e^{-iHt} = e^{-iH_0 t} U_I(t)`,
`U_I(t) = 𝒯 exp(-i∫_0^t V_I(s)ds)` with `V_I(s) = e^{iH_0 s}Ve^{-iH_0 s} = -h Σ_i X_i(s)`,
`X_i(s) := e^{iH_0 s}X_i e^{-iH_0 s}`. Because `H_0` is diagonal, `e^{-iH_0t}` is grade-`∅`, so
`(e^{-iHt})_D = e^{-iH_0t}(U_I(t))_D` and the two have equal norms. Each `X_i(s)` maps
`|z⟩ ↦ (phase)·|z ⊕ e_i⟩`, hence is homogeneous of grade `{i}` with `‖X_i(s)‖ = 1`; a product
`X_{i_1}(s_1)⋯X_{i_k}(s_k)` has grade equal to the set of indices occurring an **odd** number of
times in `(i_1,…,i_k)`. Dyson expansion (`t ≥ 0` w.l.o.g.):

```
(U_I(t))_D = Σ_{k≥0} (-i)^k(-h)^k ∫_{t≥s_1≥…≥s_k≥0} Σ_{(i_1..i_k): odd-set = D} X_{i_1}(s_1)⋯X_{i_k}(s_k) ds .
```

Triangle inequality, `‖X_i(s)‖=1`, and the simplex volume `t^k/k!` give
`‖(U_I(t))_D‖ ≤ Σ_k N_k(D) (ht)^k/k!` where `N_k(D)` counts sequences in `[n]^k` whose
odd-multiplicity set is exactly `D`. By the exponential formula for words over a labelled
alphabet with prescribed multiplicity parities,

```
Σ_k N_k(D) x^k/k!  =  (sinh x)^{|D|} (cosh x)^{n-|D|} ,
```

since the EGF for one letter appearing an odd (resp. even) number of times is `sinh x`
(resp. `cosh x`). Evaluating at `x = ht` gives the first display. Summing over `|D| = j` with
multiplicity `C(n,j)`,

```
Σ_{|D|≥d}‖·‖ ≤ Σ_{j≥d} C(n,j)(sinh x)^j(cosh x)^{n-j} = (sinh x + cosh x)^n Pr[Bin(n,q)≥d]
```

with `q = sinh x/(sinh x + cosh x) = (1-e^{-2x})/2`, and `sinh x + cosh x = e^x`. The Chernoff
bound `Pr[Bin(n,q) ≥ δn] ≤ e^{-n D_KL(δ‖q)}` (for `δ > q`) gives the last display. ∎

**Sharpness.** For `H_0 = 0` the bound is saturated up to `sin ↔ sinh`: `e^{ihtΣX_i} = Π_i(\cos ht + i\sin ht\,X_i)`
gives `‖U_D‖ = |\sin ht|^{|D|}|\cos ht|^{n-|D|}` exactly. So the `t = Θ(1/h)` breakdown is real,
not an artefact — under a transverse field acting on all `n` sites, a *macroscopic* Hamming
displacement genuinely occurs in time `Θ(1/h)`.

**Numerical values of `x_*`** (solving `x = D_KL(δ‖q(x))` by bisection): `x_*(0.5) = 0.2406`, `x_*(0.2) = 0.0808`.

---

### Claim 6 (NUMERICS). Tunnelling splitting, cat structure, and the mean-field cross-check.

Script `s1b_parity_sectors.py` (300-digit Sturm bisection in the exact parity blocks;
`s1_lmg_spectrum.py` is the naive double-precision version kept as a record of the failure mode).

| `h` | `n` | `Δ = E_1-E_0` | `-ln Δ / n` | `|⟨E_1|M|E_0⟩|/n` | `√(1-h²)` |
|---|---|---|---|---|---|
|0.3| 40 | 9.55e-16 | 0.8646 | 0.95132 | 0.95394 |
|0.3| 300| 3.55e-119| 0.9091 | 0.95360 | 0.95394 |
|0.5| 40 | 1.08e-07 | 0.4009 | 0.85673 | 0.86603 |
|0.5| 300| 3.66e-58 | 0.4408 | 0.86486 | 0.86603 |
|0.7| 40 | 3.30e-03 | 0.1429 | 0.68284 | 0.71414 |
|0.7| 300| 3.15e-23 | 0.1727 | 0.71060 | 0.71414 |

**Establishes:** `Δ = e^{-c(h)n}` with `c(h)` converging (`c(0.3)≈0.911, c(0.5)≈0.443, c(0.7)≈0.175`),
and `|⟨E_1|M|E_0⟩|/n → m*(h) = √(1-h²)`, the independently-derived `T=0` mean-field magnetisation
(`m_z = √(1-h²)`, `m_x = h`, from minimising `-m_z²/2 - h m_x` on `m_z²+m_x²=1`). This is the
independent second computation demanded for a load-bearing number, and it agrees to 3 digits.
**Does not establish:** anything about `s < n/2` sectors, or about finite `β`.

---

### Claim 7 (NUMERICS). The exact Davies generator of the transverse-field Curie–Weiss model has `Θ(1)` gap; a finite-resolution generator does not.

**7a. Exact structure used** (`s2_davies_top_sector.py`). On `𝒮`, by Lemma 3a the sector-preserving
part of the Davies generator built from the `2n` jumps `{σ^z_i, σ^x_i}` is the Davies generator with
the two collective jumps `A^z = M/n`, `A^x = X_tot/n`, each counted `n` times. Since the spectrum
of `H` on `𝒮` is simple for `h>0`, the Davies generator splits exactly:

```
populations:  Ṙ p,  R(j→i) = n Σ_a γ(E_i-E_j)|A^a_{ij}|²   (reversible w.r.t. e^{-βE_i})
coherences :  ρ̇_kl = -Γ_kl ρ_kl ,  Γ_kl = ½(Γ_k+Γ_l) + (nγ(0)/2)Σ_a (A^a_kk - A^a_ll)²
gap(𝓛|_𝒮) = min( gap(population chain), min_{k<l} Γ_kl ) .
```

**7b. Results**, `γ(ν) = 1/(1+e^{βν})` (KMS: `γ(-ν) = e^{βν}γ(ν)`); detailed-balance residual
`≤ 4·10^{-16}` in every run.

| `h` | `β` | `n` | population gap | min coherence rate | **GAP** | `Γ_01` |
|---|---|---|---|---|---|---|
|0.3|2| 20 |4.739e-01|8.697e-01|**4.739e-01**|9.02|
|0.3|2| 80 |4.245e-01|7.317e-01|**4.245e-01**|36.3|
|0.3|2|320 |4.117e-01|6.961e-01|**4.117e-01**|145.5|
|0.3|2|640 |4.095e-01|6.901e-01|**4.095e-01**|291.1|
|0.5|2|640 |5.434e-01|8.522e-01|**5.434e-01**|239.7|
|0.5|5|640 |5.783e-01|8.697e-01|**5.783e-01**|239.7|

The gap is **flat in `n`** over a 32-fold range of `n`. The doublet decoherence rate `Γ_01` is
exactly linear in `n`: at `h=0.5, n=640`, `Γ_01 = 239.7` versus the analytic prediction
`n γ(0) m*² = 640·0.5·0.75 = 240` from Claims 3–4 — a second, independent confirmation of the
mechanism.

**7c. Independent brute-force cross-check** (`s3_bruteforce_check.py`, full `2^n` space,
all `2n` single-site jumps, `h=0.37, β=2`): population-chain gap `= 0.898 (n=6), 0.784 (n=8),
0.723 (n=10)` — `Θ(1)`, no exponential collapse. Also verifies
`‖P_𝒮σ^z_iP_𝒮 - P_𝒮 M P_𝒮/n‖ ≤ 3.5·10^{-18}`, `‖H - H_collective‖ = 0`,
`‖H|_𝒮 - H_s‖ ≤ 2.4·10^{-15}`, `max_λ|Tr[Π_λ M]| ≤ 2.4·10^{-14}`.

**7d. Finite-resolution comparison** (`s4_resolution_dichotomy.py`). Same jumps, but the Bohr
frequencies are taken from `H̃`, the Hamiltonian obtained by collapsing every pair of levels closer
than `tol` — the spectrum a sampler of energy resolution `σ ∈ (Δ, tol)` actually sees. (`H̃`'s Gibbs
state is `e^{-Ω(n)}`-close to `ρ_β` in trace norm.) The Davies generator of `H̃` is exactly
detailed balanced w.r.t. `e^{-βH̃}`. Full Liouvillian spectrum, `h=0.5, β=2`:

| `n` | `tol = 0` (exact Davies) | `tol = 0.05` (finite resolution) | #doublets merged |
|---|---|---|---|
|16| 5.856e-01 | 6.035e-02 | 1 |
|20| 5.770e-01 | 5.284e-02 | 1 |
|24| 5.713e-01 | 7.543e-03 | 2 |
|28| 5.672e-01 | 5.802e-03 | 2 |
|32| 5.641e-01 | 9.842e-04 | 3 |
|36| 5.617e-01 | 6.588e-04 | 3 |
|40| 5.598e-01 | (see `s4_out.txt`) | |

The exact-Davies gap is flat in `n` (0.586 → 0.560 over `n = 16…40`); the finite-resolution gap
falls by a factor `91.5` over the same range, i.e. `≈ e^{-0.226 n}`, in a clean staircase in which
each newly unresolved doublet costs about one order of magnitude. **Does not establish** an
`e^{-Ω(n)}` law asymptotically (`tol` is a fixed proxy for the resolution `σ`, and the number of
merged doublets grows only logarithmically over this window); it confirms the *mechanism* of
Claim 4 inside a full Liouvillian spectrum, with exact detailed balance w.r.t. `e^{-βH̃}`.

---

### Claim 8 (CONJECTURE). The Davies/CKG dichotomy.

For `H = -n^{-1}Σ_{i<j}Z_iZ_j - hΣ_iX_i` with constants `β > 1` and `h` small:

1. the exact Davies generator with single-site jumps has `t_mix = O(poly n)` (indeed `O(1)`
   on the symmetric sector) — so **the open problem as literally stated has a negative answer for
   Davies**;
2. the CKG sampler of Chen–Kastoryano–Gilyén, whose energy resolution `σ = Θ(1/β) ≫ Δ = e^{-cn}`,
   has `t_mix = e^{Ω(n)}`;
3. more generally, `t_mix` of a filtered sampler of resolution `σ` crosses over from
   `poly(n)` to `e^{Ω(n)}` as `σ` crosses the tunnelling splitting `Δ = e^{-c(h)n}`.

Motivation: Claims 3, 4, 6, 7. Part 1 is supported by two independent numerical routes;
part 2 is the physically expected statement and is what a paper would have to prove.

**Note (independent interest).** Claims 3–4 are not special to mean field. The same argument
applies verbatim to the 2D transverse-field Ising model (there `Δ = e^{-c√n}` and the cat
matrix elements are again `Θ(1)`), so the exact Davies generator is *not* covered by GKZ's
2D theorem either — their Theorem 1.4 correctly quantifies over **geometrically local**
Lindbladians. That the exact Davies generator can be exponentially faster than every local sampler
in a symmetry-broken phase deserves to be stated explicitly somewhere; it is not, as far as I found.

---

## 5. Obstructions — the precise mathematical wall

The residual problem (§2) is: bound the magnetisation transport of the CKG jump operator

```
L^a_ω = ∫ f(t) e^{iHt} σ^z_i e^{-iHt} e^{-iωt} dt ,   f Gaussian of time-width σ_t = 1/σ_E , σ_E = Θ(1/β).
```

The bottleneck lemma needs *zero* (or `e^{-Ω(n)}`) leakage across the cut `M = 0`.
Split the time integral at `t_0`:

```
‖ Π_{|D| ≥ δn} L^a_ω ‖  ≤  ‖f‖_1 · e^{n h t_0} Pr[Bin(n, q(h t_0)) ≥ δn]   +   2∫_{|t|>t_0}|f(t)|dt .
```

* The **first** term is `e^{-Ω(n)}` iff `h t_0 < x_*(δ)`, i.e. `t_0 < x_*(δ)/h = O(1)` (Claim 5),
  and Claim 5 is *sharp*, so this constraint cannot be relaxed by a better light-cone bound.
* The **second** term is `≍ e^{-t_0²σ_E²/2}`, which is `e^{-Ω(n)}` only if `t_0 = Ω(√n/σ_E)`.

**These two requirements are incompatible for any constant `h`.** With `t_0 = x_*(δ)/h` the
truncation error is a **constant** `e^{-Θ(σ_E²/h²)}`, giving `t_mix = Ω(1)` and nothing more. The
two windows only overlap when `h = O(σ_E/√n) → 0`. This is the wall, and it is exactly the wall
GKZ describe as "we cannot bound the locality of the Gibbs sampler" — Claim 5 makes it quantitative
and shows it is not a defect of the proof technique but of the operator-norm formulation.

**Why the natural fix is a research programme, not a lemma.** The operator norm is the wrong
functional: the states that actually transport magnetisation macroscopically in time `Θ(1/h)`
are the *above-barrier* states, which carry Gibbs weight `e^{-Ω(n)}`. The correct quantity is the
thermally weighted leakage

```
‖ ρ_β^{1/4} Π_{M ≤ -δn} · e^{iHt}σ^z_i e^{-iHt} · Π_{M ≥ δn} ρ_β^{1/4} ‖_2   ≤ ?   e^{-Ω(n)}   for |t| ≤ e^{c'n},
```

which then feeds a Dirichlet-form (rather than support-based) bottleneck bound:
with `Π = 1_{M>0}` one has, for `Y = [L, Π]` decomposed by magnetisation transport `k`,
`Tr[ρ Y_{near}^†Y_{near}] ≤ ‖Y_{near}‖² Tr[ρ 1_{|M| ≤ K}] = e^{-Ω(n)}` (the barrier), and the far part
needs precisely the display above. Proving that display is a **quantum metastability theorem**:
it requires (i) `e^{-Ω(n)}` Gibbs weight above the barrier (available — Claim 1 / Feynman–Kac),
(ii) rigorous Agmon/discrete-WKB localisation for the sub-barrier eigenvectors of the Jacobi
matrices `H_s`, and (iii) `e^{-Ω(n)}` inter-well matrix elements of local observables for all
thermally relevant levels and all `s`. Items (ii)–(iii) are exactly the content of arXiv:2603.13212
in a different (eigenstate-SSB) formulation, and the mean-field case is favourable because
`H_s` is *tridiagonal*: 1D Jacobi-matrix Agmon estimates are classical technology.

**Second obstruction (smaller but real).** Everything above is for the maximal-spin sector.
At constant `β` the Gibbs state has weight spread over `s = Θ(n)` sectors; a complete proof must
handle sector-changing jumps (`σ^α_i` changes `s` by `±½`) and the `S_n`-multiplicity spaces.
2607.21798's "group mixer comparison" is the right tool for that step and is genuinely transferable
— it is the *one* part of the dossier's Schur–Weyl plan that survives.

---

## 6. Verdict

**PARTIAL.** Not DEAD: the problem is open, kill criterion (c) does not fire, and Claim 1 shows the
statistical-mechanics half is already in hand. Not STUCK: five theorems were proved, a
misconception in the dossier (and, arguably, in the folklore reading of the open question) was
corrected, the residual problem was reduced to one sharply posed analytic lemma, and a genuine
surprise — the exact Davies generator is *fast* — was established numerically with an exact
mechanism. Not STRONG: the headline `e^{Ω(n)}` for the CKG sampler is **not** proved, and the wall
between here and there is a real one (§5).

Honest summary of what a hostile referee would grant: Claims 1–5 as stated (Claim 3 modulo the
hypothesis `E_2-E_0 ≥ n^{-1/2}`, which is numerically overwhelming but not proved here);
Claims 6–7 as numerics; Claim 8 as a conjecture.

---

## 7. Path to 10 pages

**Option A — "The transverse-field Curie–Weiss Gibbs sampler: resolution, not locality"
(recommended; ~10 pages; difficulty: medium, mostly already done).**

| § | Content | Status | Remaining difficulty |
|---|---|---|---|
|1| Reframing: Prop. 3.19 ⇒ barrier settled; residual = transport | Claim 1 ✔ | none |
|2| Parity obstruction to eigenbasis bottlenecks | Claim 2 ✔ | none |
|3| Cat matrix elements via `f`-sum rule; `dist_𝒯 = 1` | Claim 3 ✔ | prove `E_2-E_0 = Ω(1)` for `H_s` (1D Jacobi, standard; ~1 page) |
|4| Resolution dichotomy (2×2 algebra) | Claim 4 ✔ | none |
|5| Davies is fast: `Θ(1)` gap on `𝒮` | Claim 7 numerics | **turn into a theorem**: need a Θ(1) lower bound on the gap of the eigenbasis population chain. Feasible via a Cheeger/canonical-paths argument on the LMG level ladder. ~3 pages, medium-hard |
|6| Hamming light cone for dense stoquastic models | Claim 5 ✔ | none (it is short, sharp, and reusable) |
|7| Statement of the CKG conjecture + the metastability lemma it needs | §5 ✔ | none |

That is a complete, self-contained, correct 10-page paper whose headline is
*"For dense transverse-field Ising models the obstruction to slow mixing is the sampler's energy
resolution, not its locality; in particular the exact Davies generator of the transverse-field
Curie–Weiss model mixes in `O(1)` time despite a `Θ(n)` free-energy barrier."*
It is a **negative/structural** result with a clean surprise, which is a real QIP genre, but it is
not the predicted headline.

**Option B — the predicted headline (`e^{Ω(n)}` for CKG).** Requires the thermal transport bound of
§5. Ingredients: Agmon estimates for the Jacobi matrices `H_s` uniformly in `s` (hard but standard
in 1D), inter-well matrix element decay for all thermally relevant levels (hard), a Dirichlet-form
bottleneck lemma for KMS-detailed-balanced Lindbladians (probably needs to be written from
scratch), plus the `S_n`-multiplicity/group-mixer step from 2607.21798. Realistic estimate:
**25–35 pages and 3–6 months**, with a genuine risk that the uniform-in-`s` Agmon step fails.
I would not bet a QIP deadline on it.

**Recommendation:** if this problem is kept in the campaign, retarget to Option A and re-title.
The Schur–Weyl framing survives, but as "Jacobi matrices per spin sector", not "birth–death chain
on `s`", and the enemy is resolution, not Lieb–Robinson.
