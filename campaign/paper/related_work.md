# Related work and context — draft prose

Draft for the paper's §1 context paragraphs and the standalone related-work section.
Target: 1.5–2 pages set. Every sentence is keyed to entries in `references.bib`; every
characterisation of a prior work is backed by a `file:line` row in `provenance_table.md`.

Editorial constraints already applied (from `final_selection.md` §4 and the two referee
reports): no "every QSVT/QPE/adiabatic route"; no bare "$1.5\cdot10^{3}$"; the published
constant is described as *our reconstruction* of an $O(\cdot)$; Metropolis is "does not
transfer verbatim", never "is false"; the downstream statement is a *certificate*, not a
circuit.

---

## 1. Quantum Gibbs sampling: the line the result sits in

Preparing the Gibbs state $\rho_\beta = e^{-\beta H}/\mathrm{Tr}\,e^{-\beta H}$ is one of the
few quantum-simulation primitives with a genuinely classical ancestor: the Metropolis
algorithm [`metropolis1953EquationOfState`], its Hastings generalisation
[`hastings1970MonteCarlo`], and Glauber's continuous-time heat-bath dynamics for the Ising
model [`glauber1963IsingDynamics`]. Two quantum lineages descend from it. The *physical*
one starts from Davies' weak-coupling derivation of a Markovian master equation
[`davies1974MarkovianMasterEquations`, `davies1976MarkovianMasterEquationsII`], whose
generator is detailed balanced with respect to $\rho_\beta$ but is defined only
asymptotically. The *algorithmic* one starts from Quantum Metropolis Sampling
[`temme2011QuantumMetropolis`], which samples directly from eigenstates of $H$ using phase
estimation and a Marriott–Watrous-style rewinding step, and its variants
[`yung2012QuantumQuantumMetropolis`, `jiang2024MetropolisWeakMeasurement`,
`rall2023RoundingPromises`]. Both lineages inherit the same obstruction: energy–time
uncertainty makes exact detailed balance and efficient implementability pull in opposite
directions [`chen2023ThermalStatePrep`].

Running underneath is Szegedy's quantum walk [`szegedy2004QuantumSpeedUp`,
`szegedy2004SpectraQuantizedWalks`], which lifts a $\pi$-reversible chain $P$ to a unitary
whose phase gap is $\sqrt{\Delta}$. The object that makes this work is the *discriminant
matrix* $\mathrm{diag}(\pi^{-1/2})P\,\mathrm{diag}(\pi^{1/2})$, defined in
[`szegedy2004SpectraQuantizedWalks`] as the entrywise square root $\sqrt{P\circ P^{T}}$, and
the quadratic speed-up is available precisely when that matrix can be block-encoded *without
a subnormalisation factor*. Wocjan and Temme extended the construction to quantum maps
[`wocjan2023SzegedyWalkUnitaries`], but only for *approximately* detailed-balanced dynamics
[`chen2023ThermalStatePrep`].

The modern wave resolved the exact-detailed-balance problem. Chen, Kastoryano, Brandão and
Gilyén gave the first continuous-time samplers with provable finite-time thermalisation
guarantees, via a nonasymptotic secular approximation and a notion of approximate detailed
balance [`chen2023ThermalStatePrep`]; Chen, Kastoryano and Gilyén then gave the first
efficiently implementable Lindbladian satisfying *exact* KMS detailed balance for arbitrary
noncommuting $H$, whose purification yields a temperature-dependent family of
frustration-free parent Hamiltonians for the purified Gibbs state $|\sqrt{\rho}\rangle$
[`chen2023ExactGibbsSampler`]. Ding, Li and Lin generalised this to a finite — possibly
singleton — set of jump operators, recovering [`chen2023ExactGibbsSampler`] as a special
case [`ding2025KMSGibbsSamplers`]; see also [`ding2024SingleAncilla`]. Gilyén, Chen,
Doriguello and Kastoryano [`gilyen2024GlauberMetropolis`] — henceforth GCDK — placed the
whole family in a single framework, exhibiting quantum analogues of Glauber and
Metropolis weights and a fully coherent reweighing scheme that turns *any* jump into an
exactly detailed-balanced completely positive map. **It is their discriminant estimate that
this paper sharpens.**

## 2. Why the constant in the discriminant bound matters

GCDK's coherent construction produces a discriminant matrix $\mathbf{D}$ which is, up to
sign, the frustration-free parent Hamiltonian of $|\sqrt{\rho}\rangle$
[`gilyen2024GlauberMetropolis`; also `chen2023ExactGibbsSampler`]. Every coherent route to
$|\sqrt{\rho}\rangle$ that consumes a block-encoding of $\mathbf{D}$ pays a cost linear in
that block-encoding's subnormalisation $\alpha$: QSVT eigenstate filtering prepares an
$\epsilon$-approximation of the top eigenvector using
$O\!\big(\tfrac{\alpha}{\eta\Delta}\log\tfrac{1}{\eta\epsilon}\big)$ queries, where $\Delta$
is the gap and $\eta$ the initial overlap [`lin2020NearOptimalGroundState`], and the degree
of the filtering polynomial is optimal among polynomials
[`lin2020EigenstateFiltering`]; the general machinery is [`gilyen2019QSVT`,
`low2019Qubitization`, `martyn2021GrandUnification`]. Since $\alpha \ge \|\mathbf{D}\|$ for
any exact block-encoding, and since uniform singular value amplification from $\alpha'$ down
to $\alpha$ costs $\Theta(\alpha'/\alpha)$ queries [`gilyen2019QSVT` Thm. 30;
`low2017UniformSpectralAmplification`] and therefore cannot recover a lost factor, the
*constant* in a bound on $\|\mathbf{D}\|$ is not cosmetic: it is the certified query cost.

That is the sense in which the gap literature makes the question worth asking. Spectral
gaps and mixing times for these samplers are now known in a growing list of regimes:
polynomial-time thermalisation at high temperature under a Lieb–Robinson bound
[`rouze2026EfficientThermalization`], a logarithmic mixing time
[`rouze2026OptimalGibbsAlgorithm`], a system-size-independent gap for one-dimensional
short-range chains at *all* temperatures [`bergamaschi2025SpinChains`] and for arbitrary
$k$-local bounded-strength interactions at high temperature [`bergamaschi2026AllToAll`],
$\mathrm{polylog}$ mixing for random sparse Hamiltonians [`ramkumar2024RandomSparse`], rapid
mixing for weakly-interacting systems [`smid2025RapidMixingWeaklyInteracting`], polynomial
time for the Fermi–Hubbard model [`smid2025FermiHubbard`], convergence from explicit
system-bath couplings [`slezak2026SystemBathThermalization`], and sharp Davies-generator
asymptotics for the mean-field Heisenberg ferromagnet [`basso2026MeanFieldHeisenberg`].
Complementing these, Gamarnik, Kiani and Zlokapa proved unconditional *slow*-mixing lower
bounds for exactly these constructions [`gamarnik2024SlowMixing`], and
[`bergamaschi2024ConstantTemperatureAdvantage`] shows constant-temperature Gibbs sampling is
already classically hard. The classical-side toolkit these results quantise —
$\chi^2$-mixing [`temme2010Chi2Divergence`], logarithmic Sobolev inequalities
[`kastoryano2013LogSobolev`, `capel2020MLSISpinSystems`,
`bardet2023RapidThermalizationSpinChains`, `bardet2023EntropyDecayDavies`,
`kochanowski2025RapidThermalizationCommuting`], and the commuting-case analysis
[`kastoryano2016CommutingGibbsSamplers`] — is by now standard [`levin2017MarkovChainsMixingTimes`].
In every one of these results the *gap* $\Delta$ is the object being bounded; the
*normalisation* $\|\mathbf{D}\|$ that converts a gap into a query count has received no
comparable attention. Ours is a bound on the second factor, and it is optimal.

We stress what our result does **not** touch. GCDK's own spectral-gap and mixing-time
theorems do not invoke the discriminant-norm lemma at all; they run through
Michalakis–Zwolak stability of frustration-free Hamiltonians
[`michalakis2013StabilityFrustrationFree`]. Exactly one numbered statement of
[`gilyen2024GlauberMetropolis`] carries the constant, together with two informal algorithmic
remarks.

## 3. Positioning against the walk-free route

Leng, Jiang and Lin [`leng2026AcceleratingWithoutWalks`] recently gave a *walk-free* route to
$|\sqrt{\rho}\rangle$: they factor the parent Hamiltonian into noncommutative first-order
operators, turning preparation into singular-value filtering, and obtain
$O(\sqrt{J/\Delta}\,\log(1/\epsilon))$ queries for exactly KMS-detailed-balanced samplers,
including [`gilyen2024GlauberMetropolis`, `chen2023ExactGibbsSampler`,
`ding2025KMSGibbsSamplers`] — a *quadratic* improvement in the gap dependence that never
block-encodes $\mathbf{D}$ at all. A second walk-free route, via the detectability lemma,
appears in [`fang2026DetectabilityGibbs`]. Consequently our downstream statement is scoped:
it concerns *routes that consume a given block-encoding of $\mathbf{D}$*, and we make no
claim about routes that avoid one. What remains open in GCDK's literal formulation — a
block-encoding of the discriminant with *no* subnormalisation, which is what Szegedy-type
fast-forwarding needs [`szegedy2004QuantumSpeedUp`, `wocjan2023SzegedyWalkUnitaries`] — is
untouched by our theorem: we reduce the subnormalisation to its optimal value, we do not
remove it. Conversely, [`leng2026AcceleratingWithoutWalks`] *raises* the value of a sharp
norm bound on the parent Hamiltonian, since that operator is precisely what they factor.

## 4. The imported machinery

The proof is not from the quantum-algorithms toolbox. It rests on three classical facts:
positivity of the Cauchy kernel $[1/(x_i+x_j)]$, whose determinant evaluation is the Cauchy
double alternant [`krattenthaler1999AdvancedDeterminantCalculus`]; a single algebraic
identity exhibiting $[(1-m_im_j)\Gamma_{ij}]$ as a congruence $\Delta(J+\lambda C)\Delta$ —
i.e. as a **Pick matrix** in the sense of [`pick1915Beschraenkungen`], the positivity
condition at the heart of Nevanlinna–Pick interpolation [`aglerMcCarthy2002PickInterpolation`];
and the **Schur product theorem** [`schur1911Bemerkungen`, `hornJohnson1991TopicsMatrixAnalysis`,
`bhatia1997MatrixAnalysis`]. A second, independent proof runs through the resolvent of left
translation on $L^2(0,\infty)$ and the Sz.-Nagy–Foiaş cogenerator
[`szNagy2010HarmonicAnalysisOperators`]; the algebraic route makes it logically redundant,
and we keep it only for intuition.

This choice of tools is not accidental. The quantity GCDK's lemma exists to control is a
Schur multiplier of a Hermitian matrix, and the reason the naive estimate carries a
logarithm is the classical fact that the triangular-truncation projection on $n\times n$
matrices has norm $\Theta(\log n)$ [`kwapien1970MainTriangleProjection`; see also
`bhatia1989OffDiagonalPart`] — indeed GCDK build their own $\Omega(\log d)$ tightness
witness for the inner map $\mathcal{S}^{-}$ directly from Kwapień–Pełczyński's example
[`gilyen2024GlauberMetropolis`, `kwapien1970MainTriangleProjection`]. The Grothendieck /
Haagerup identification of the Schur-multiplier norm with its completely bounded counterpart
[`bennett1977SchurMultipliers`, `pisier1996SimilarityProblems`,
`paulsen2003CompletelyBoundedMaps`] is what lets that logarithm be pushed through the
Stinespring dilation in our elementary baseline. Our theorem says that the *outer* map
$\mathcal{S}_c$ kills the logarithm exactly, with constant $1/2$ and no worse — and that
this is a Pick-positivity phenomenon specific to the Glauber weight: for Metropolis weights
the same Pick criterion fails, exactly, already at $d=2$, so the conjectured constant does
not transfer verbatim to the Metropolis variant that [`gilyen2024GlauberMetropolis`] remarks
on in passing.

## 5. Scope note for the infinite-dimensional and adjacent settings

Our statement is finite-dimensional and makes no continuity or genericity assumption on $H$;
the multipliers depend on the index pair only through the pair of energies, so degenerate
spectra are covered. The infinite-dimensional theory of these samplers — where the generator
may fail to be well defined and the spectral gap may vanish on the natural Banach space — is
developed in [`becker2026InfiniteDimensions`], and metastability obstructions in
[`bergamaschi2025Metastability`, `chen2021ETHThermalization`]; extending a sharp constant to
those settings is not attempted here.

---

### Sentence-to-evidence index (for the writing lead)

| claim in the prose | bib key | evidence row in `provenance_table.md` |
|---|---|---|
| "samples directly from eigenstates of $H$" | `temme2011QuantumMetropolis` | §C, `0911.3635/Metropolis_eps.tex:46–60` |
| "discriminant matrix … entrywise square root" | `szegedy2004SpectraQuantizedWalks` | §C, `quantph.tex:394–411` |
| "quadratic speed-up needs no subnormalisation" | `gilyen2024GlauberMetropolis` | §A, `main.tex:690–695` |
| "first exactly KMS-detailed-balanced Lindbladian; parent Hamiltonians" | `chen2023ExactGibbsSampler` | §B, `main.tex:289`, `:456` |
| "approximate detailed balance; block-encodes discriminants" | `chen2023ThermalStatePrep` | §B, `main.tex:381`, `:428` |
| "encompasses CKG as a special instance" | `ding2025KMSGibbsSamplers` | §B, `arxiv.tex:74–86` |
| "$O(\alpha/(\eta\Delta)\log(1/\eta\epsilon))$ queries" | `lin2020NearOptimalGroundState` | §F, `ground_state.tex:432` |
| "optimal among polynomials" | `lin2020EigenstateFiltering` | §F, `optimal_eigenstate_flter.tex:220` |
| "amplification costs $\Theta(\alpha'/\alpha)$" | `gilyen2019QSVT` | §F, `BlockHam.tex:1374–1392` |
| "minimising the normalisation $\alpha$" | `low2017UniformSpectralAmplification` | §F, `AmpHamiltonianSimulation.tex:155–157` |
| "gap theorems run through stability, not the lemma" | `michalakis2013StabilityFrustrationFree` | §D, `1109.1588v4.tex:135`; §A, `main.tex:1409, :1414` |
| "$O(\sqrt{J/\Delta}\log(1/\epsilon))$, never block-encodes $\mathbf{D}$" | `leng2026AcceleratingWithoutWalks` | §B, `main.tex:412–421`, `:288–289` |
| "walk-free via detectability lemma" | `fang2026DetectabilityGibbs` | §B, `main.tex:139` |
| "unconditional slow-mixing lower bounds for these samplers" | `gamarnik2024SlowMixing` | §E, `main.tex:119–133` |
| "size-independent gap, 1D, all temperatures" | `bergamaschi2025SpinChains` | §E, `main.tex:311` |
| "size-independent gap, $k$-local, high temperature" | `bergamaschi2026AllToAll` | §E, `main.tex:23` |
| "$\Theta(1)$ vs $\Theta(n^{-1})$ across $\beta=2$" | `basso2026MeanFieldHeisenberg` | §E, `paper_submission_7-23-26.tex:43` |
| "triangular truncation has norm $\Theta(\log n)$; GCDK's own witness" | `kwapien1970MainTriangleProjection` | §G + §A, `main.tex:1934–1940` |
| "infinite-dimensional generation and mixing" | `becker2026InfiniteDimensions` | §E, `main.tex:190` |

**Two verified bib entries are deliberately not cited in this section**, because they belong
to the paper body rather than to related work: `hornJohnson1985MatrixAnalysis` (Sylvester's
criterion, Lemma 1) and `berry2015TruncatedTaylor` (LCU, the constructive baseline of §4.4).
Both have verification rows in `provenance_table.md`.

### Open drafting flags

1. `gilyen2019QSVT` Thm. 30 is the numbering in the **STOC** version; the downloaded full
   arXiv version calls it `thm:singularValAmp` at `BlockHam.tex:1376`. Fix the theorem number
   against whichever version is cited before submission.
2. The word "optimal" in §2 refers to the constant $1/2$ inside $\|\mathcal{S}_c[D]\|$
   (Theorem 3), **not** to the combined bound $\tfrac14\|\mathbf{T}\|+\|\mathcal{T}^\dagger[I]\|$,
   whose optimality is open (`final.md` §8 item 4). Keep that distinction in every sentence.
3. §3 must state, in the same paragraph as the improvement claim, that Theorem 5 is a
   *certificate* and does not exhibit a block-encoding at that subnormalisation
   (`final.md` §4.7(1)).
