# Provenance table — QIP 2027 primary submission bibliography

**Scope.** Every entry in `campaign/paper/references.bib` appears here exactly once.
Column *Verification (this session)* records the record actually fetched on **2026-07-31**
that confirms title / author list / year / identifier. Column *Content evidence* records
`file:line` in a locally held source that supports the specific characterisation the paper
makes of that work; it is filled only for works whose **content** the paper characterises
(as opposed to works it merely cites for context).

**Verification channels used, all exercised this session.**

| tag | channel | endpoint |
|---|---|---|
| `arXiv-API` | arXiv Atom API, `id_list` query | `http://export.arxiv.org/api/query?id_list=...` |
| `Crossref` | Crossref REST API, DOI lookup or bibliographic query | `https://api.crossref.org/works/<DOI>` |
| `e-print` | arXiv TeX source, downloaded at ≥3 s spacing into `campaign/literature/gibbs-mixing/<id>/` | `https://export.arxiv.org/e-print/<id>` |
| `corpus` | TeX source already present in `campaign/literature/gibbs-mixing/` from Phase 1 | — |

All `file:line` references below are relative to `campaign/literature/gibbs-mixing/`.
Raw API dumps for the metadata sweep are in the session scratchpad
(`meta1.json`–`meta4.json`, `verify.py`, `crossref.py`).

---

## §A The source paper

| bib key | id | Verification (this session) | Content evidence (`file:line`) |
|---|---|---|---|
| `gilyen2024GlauberMetropolis` | arXiv:2405.20322 | `arXiv-API`: *Quantum generalizations of Glauber and Metropolis dynamics*; Gilyén, Chen, Doriguello, Kastoryano; published 2024-05-30, **v2** 2026-01-23; no DOI, no journal-ref | **the conjecture**: `2405.20322/main.tex:2170` — *"We conjecture that \Cref{lem:ADiscBound} holds with the tight bound $\norm{\CS_c[(\CS^-[\vA])^\dagger\CS^-[\vA]]}\leq\frac{1}{2}\|\vA^\dagger\vA\|$."* · **the published lemma (only $O(\cdot)$)**: `:2066–2070` · **the corollary that carries the constant**: `:2172–2175` (`\norm{\vCD}=\mathcal{O}(\nrm{\vCT}+\|\CT^\dagger[\vI]\|)`) · **the dilation used in our Thm 5**: `:2184` · **informal "$\|\vCD\|=\|\vA\|$, $\CS_c$ regularizes the norm"**: `:1091` · **`eq:ScD` (basis of our Prop. N)**: `:1076–1083` · **`cor:concreteBounds` ($\|\CS^{[\hat f]}\|_{\infty\to\infty}\le 1+\min(\ln(1+\|\vH\|)/\pi,\lceil\log_2 d\rceil)$)**: `:1881–1890` · **`prop:TruncatedIntegral` ($\|\CS^\pm\|_{\infty\to\infty}\in[\tfrac12,1+\tfrac1\pi\ln(1+\tfrac{\|\vH\|}{2})]$)**: `:1971–1980` · **`thm:SSOStrength`**: `:1949` · **the $\Omega(\log d)$ Kwapień witness**: `:1934–1940` · **Metropolis remark**: `:2168` · **Szegedy open problem / "without any subnormalization factor"**: `:690–695` · **`thm:SImp`, block-encoding of $\CS$**: `:588–605` · **parent Hamiltonian / $\sqrt{\vrho}$ top eigenvector**: `:847` · **stability route (Michalakis–Zwolak), i.e. what does *not* carry the constant**: `:1409, :1414` |

---

## §B The exact-detailed-balance sampler line

| bib key | id | Verification (this session) | Content evidence (`file:line`) |
|---|---|---|---|
| `chen2023ExactGibbsSampler` | arXiv:2311.09207 | `arXiv-API`: *An efficient and exact noncommutative quantum Gibbs sampler*; Chen, Kastoryano, Gilyén; 2023-11-15 (v2) | `e-print`. Title `2311.09207/main.tex:277`; abstract `:289` — *"first efficiently implementable and exactly detailed-balanced Lindbladian for Gibbs states of arbitrary noncommutative Hamiltonians… purifying our Lindbladians yields a temperature-dependent family of frustration-free 'parent Hamiltonians', prescribing an adiabatic path for the canonical purified Gibbs state"*; KMS detailed-balance definition `:528`; purified Gibbs state as zero-eigenvector of the discriminant `:456` |
| `chen2023ThermalStatePrep` | arXiv:2303.18224 | `arXiv-API`: *Quantum Thermal State Preparation*; Chen, Kastoryano, Brandão, Gilyén; 2023-03-31 (v2) | `e-print`. Title `2303.18224/main.tex:263`; abstract `:279–285`; *approximate* detailed balance `:381`; the coherent route — *"implements block-encoding for discriminants and prepares the purified Gibbs state via quantum simulated annealing. The number of discriminant calls is $\tilde{\CO}(\beta\norm{\vH}\sqrt{\lambda^{-1}_{gap}})$"* `:428` |
| `ding2025KMSGibbsSamplers` | arXiv:2404.05998 | `arXiv-API`: *Efficient quantum Gibbs samplers with Kubo–Martin–Schwinger detailed balance condition*; Ding, Li, Lin; 2024-04-09 (v5); DOI `10.1007/s00220-025-05235-3` (CMP) | `e-print`. Abstract `2404.05998/arxiv.tex:74–86` — finite jump set, *"encompasses the construction of Chen, Kastoryano, and Gilyén as a special instance"* |
| `ding2024SingleAncilla` | arXiv:2308.15676 | `arXiv-API`: Ding, Chen, Lin; 2023-08-30 (v4); DOI `10.1103/PhysRevResearch.6.033147` | — (cited for context only) |
| `leng2026AcceleratingWithoutWalks` | arXiv:2604.22996 | `arXiv-API`: *Accelerating quantum Gibbs sampling without quantum walks*; Leng, Jiang, Lin; 2026-04-24 (v1); no DOI | `corpus`. Title `2604.22996/main.tex:206`; abstract `:223` (walk-free, quadratic gap improvement, explicit factorisation of the parent Hamiltonian, QSVT); Szegedy obstruction `:288–289`, `:235`; **main cost theorem** `:412–421` — $\Or(\sqrt{J/\Delta}\log(1/\epsilon))$ queries; **cites GCDK**: `main.tex:232` and `:235` (key `gilyen2024quantum`), entry at `2604.22996/refs.bib:211–216`; **discusses subnormalisation**: `appendix.tex:311, 409–410, 525, 574, 611, 619`. *This row corrects the dossier's §0 claim that 2604.22996 neither cites GCDK nor discusses subnormalisation — it does both.* |
| `fang2026DetectabilityGibbs` | arXiv:2604.07214 | `arXiv-API`: *Quantum Gibbs sampling through the detectability lemma*; Fang, Lu, Tong, Zhao; 2026-04-08 | `corpus`. Abstract `2604.07214/main.tex:139` — avoids Lindbladian simulation; QSVT + detectability-lemma operator gives *"a quadratic speedup in the spectral gap"* for frustration-free ground-state projection |
| `becker2026InfiniteDimensions` | arXiv:2604.01192 | `arXiv-API`: *Quantum Gibbs Sampling in Infinite Dimensions: Generation, Mixing Times and Circuit Implementation*; Becker, Rouzé, Salzmann; 2026-04-01 | `corpus`. Abstract `2604.01192/main.tex:190` — KMS-symmetric semigroups on separable Hilbert spaces; implementability-vs-convergence trade-off |

---

## §C Older quantum-MCMC / Davies / Szegedy lineage

| bib key | id | Verification (this session) | Content evidence (`file:line`) |
|---|---|---|---|
| `davies1974MarkovianMasterEquations` | DOI `10.1007/BF01608389` | `Crossref`: *Markovian master equations*, E. B. Davies, Comm. Math. Phys. **39**(2) 91–110 (1974) | — (classic; cited as the origin of the Davies generator) |
| `davies1976MarkovianMasterEquationsII` | DOI `10.1007/BF01351898` | `Crossref`: *Markovian master equations. II*, E. B. Davies, Math. Ann. **219**(2) 147–158 (1976) | — |
| `glauber1963IsingDynamics` | DOI `10.1063/1.1703954` | `Crossref`: *Time-Dependent Statistics of the Ising Model*, Roy J. Glauber, J. Math. Phys. **4**(2) 294–307 (1963) | — |
| `metropolis1953EquationOfState` | DOI `10.1063/1.1699114` | `Crossref`: Metropolis, Rosenbluth, Rosenbluth, Teller, Teller, J. Chem. Phys. **21**(6) 1087–1092 (1953) | — |
| `hastings1970MonteCarlo` | DOI `10.1093/biomet/57.1.97` | `Crossref`: W. K. Hastings, Biometrika **57**(1) 97–109 (1970) | — |
| `szegedy2004QuantumSpeedUp` | DOI `10.1109/FOCS.2004.53` | `Crossref`: *Quantum Speed-Up of Markov Chain Based Algorithms*, M. Szegedy, 45th FOCS, 32–41 | — (proceedings version) |
| `szegedy2004SpectraQuantizedWalks` | arXiv:quant-ph/0401053 | `arXiv-API`: *Spectra of Quantized Walks and a $\sqrt{\delta\epsilon}$ rule*, Mario Szegedy, 2004-01-10 | `e-print`. Title `quant-ph_0401053/quantph.tex:59`; §*The Discriminant Matrix* `:394`; definition `:401–411` ($M=\sqrt{P\circ P^{T}}$ block form); generalised definition `:500`; discriminant of a reversible chain `:619–629` |
| `temme2011QuantumMetropolis` | arXiv:0911.3635, DOI `10.1038/nature09770` | `arXiv-API`: *Quantum Metropolis Sampling*; Temme, Osborne, Vollbrecht, Poulin, Verstraete; 2009-11-18 (v2); Nature **471**:87 (2011) | `e-print`. Title `0911.3635/Metropolis_eps.tex:25`; author list `:28`; abstract `:46–60` — *"we demonstrate how to implement a quantum version of the Metropolis algorithm on a quantum computer… samples directly from the eigenstates of the Hamiltonian"* |
| `yung2012QuantumQuantumMetropolis` | arXiv:1011.1468, DOI `10.1073/pnas.1111758109` | `arXiv-API`: Yung, Aspuru-Guzik; PNAS **109** 754–759 (2012) | — |
| `jiang2024MetropolisWeakMeasurement` | arXiv:2406.16023 | `arXiv-API`: *Quantum Metropolis Sampling via Weak Measurement*; Jiang, Irani; 2024-06-23 | — (cited alongside GCDK `main.tex:1142`) |
| `wocjan2023SzegedyWalkUnitaries` | arXiv:2107.07365, DOI `10.1007/s00220-023-04797-4` | `arXiv-API`: *Szegedy Walk Unitaries for Quantum Maps*; Wocjan, Temme; CMP (2023) | — (cited via GCDK `main.tex:695` as the only route giving Szegedy-type speed-ups) |
| `rall2023RoundingPromises` | arXiv:2210.01670, DOI `10.22331/q-2023-10-10-1132` | `arXiv-API`: Rall, Wang, Wocjan; Quantum **7**, 1132 (2023) | — |
| `kastoryano2016CommutingGibbsSamplers` | arXiv:1409.3435, DOI `10.1007/s00220-016-2641-8` | `arXiv-API` + `Crossref`: *Quantum Gibbs Samplers: The Commuting Case*; Kastoryano, Brandão; CMP **344**(3) 915–957 (2016) | — |
| `chen2021ETHThermalization` | arXiv:2112.07646 | `arXiv-API`: *Fast Thermalization from the Eigenstate Thermalization Hypothesis*; Chen, Brandão; 2021-12-14 (v3) | — |

---

## §D Mixing times, spectral gaps, functional inequalities

| bib key | id | Verification (this session) | Content evidence (`file:line`) |
|---|---|---|---|
| `michalakis2013StabilityFrustrationFree` | arXiv:1109.1588, DOI `10.1007/s00220-013-1762-6` | `Crossref` (**published record, authoritative for the author names**): *Stability of Frustration-Free Hamiltonians*, **Spyridon Michalakis and Justyna P. Zwolak**, CMP **322**(2) 277–302 (2013). `arXiv-API` for the same id returns the earlier name **Justyna Pytel** — recorded in the bib `note` field. | `e-print`. Title `1109.1588/1109.1588v4.tex:71`; abstract `:91`; frustration-freeness `:117`; **main theorem** `:135` — under Local-TQO and Local-Gap, the gap of $H_0+V$ is $\ge\gamma/2$. This is the route GCDK's spectral-gap theorems run through (`2405.20322/main.tex:1409, :1414`), i.e. the route that does **not** carry the discriminant-norm constant. |
| `temme2010Chi2Divergence` | arXiv:1005.2358, DOI `10.1063/1.3511335` | `arXiv-API`: Temme, Kastoryano, Ruskai, Wolf, Verstraete; J. Math. Phys. (2010) | — |
| `kastoryano2013LogSobolev` | arXiv:1207.3261, DOI `10.1063/1.4804995` | `arXiv-API`: Kastoryano, Temme; J. Math. Phys. **54**, 052202 (2013) | — |
| `capel2020MLSISpinSystems` | arXiv:2009.11817 | `arXiv-API`: Capel, Rouzé, Stilck França; 2020-09-24 (v2) | — |
| `bardet2023RapidThermalizationSpinChains` | arXiv:2112.00593, DOI `10.1103/PhysRevLett.130.060401` | `arXiv-API`: Bardet, Capel, Gao, Lucia, Pérez-García, Rouzé; PRL **130**, 060401 (2023) | — |
| `bardet2023EntropyDecayDavies` | arXiv:2112.00601, DOI `10.1007/s00220-023-04869-5` | `arXiv-API`: same author list; CMP (2023) | — |
| `kochanowski2025RapidThermalizationCommuting` | arXiv:2404.16780, DOI `10.1007/s00220-025-05353-y` | `arXiv-API`: Kochanowski, Alhambra, Capel, Rouzé; CMP (2025) | `corpus` (`2404.16780/RapidThermalization.tex`) |
| `levin2017MarkovChainsMixingTimes` | DOI `10.1090/mbk/107` | `Crossref`: *Markov Chains and Mixing Times*, Levin & Peres, AMS, 2nd ed., 2017 | — |

---

## §E The 2024–2026 wave

Phase-1 SciRate data (`campaign/data/scirate/top_2026ytd.json`) is a partial, honestly-flagged
sample and carries no arXiv ids; the single Gibbs-relevant row in it (*"Quantum Gibbs Sampling in
Infinite Dimensions…"*, 20 scites) is `becker2026InfiniteDimensions` above. The rest of this
section comes from the local corpus and from `open_problems_verified.json`, each re-verified
against the arXiv API this session.

| bib key | id | Verification (this session) | Content evidence (`file:line`) |
|---|---|---|---|
| `rouze2026EfficientThermalization` | arXiv:2403.12691, DOI `10.1038/s41567-026-03246-y` | `arXiv-API` + `Crossref`: Rouzé, Stilck França, Alhambra; Nature Physics **22**(7) 1123–1127 (2026) | `corpus`. Abstract `2403.12691/arXiv_final.tex:142` — polynomial-time thermalisation at high temperature under a Lieb-Robinson bound; adiabatic preparation of the thermofield-double purification |
| `rouze2026OptimalGibbsAlgorithm` | arXiv:2411.04885, DOI `10.1103/lhht-svmn` | `arXiv-API` + `Crossref`: same authors; PRL **136**, 060601 (2026) | `corpus`. Abstract `2411.04885/reply_PRL__blue_final.tex:230` — mixing time logarithmic in system size at high temperature |
| `bergamaschi2024ConstantTemperatureAdvantage` | arXiv:2404.14639, DOI `10.1109/FOCS61266.2024.00071` | `arXiv-API`: Bergamaschi, Chen, Liu; FOCS 2024 | — |
| `gamarnik2024SlowMixing` | arXiv:2411.04300 | `arXiv-API`: *Slow Mixing of Quantum Gibbs Samplers*; Gamarnik, Kiani, Zlokapa; 2024-11-06 (v2) | `corpus`. Abstract `2411.04300/main.tex:119–133` — a quantum bottleneck lemma giving unconditional $T_{\mathrm{mix}}$ lower bounds ($2^{\Omega(n)}$ for good stabilizer codes; $2^{n^{1/2-o(1)}}$ for 2D TFIM) for exactly these samplers, citing `chen2023efficient, gilyen2024quantum, ding2024efficient` |
| `ramkumar2024RandomSparse` | arXiv:2411.04454 | `arXiv-API`: Ramkumar, Soleimanifar; 2024-11-07 | `corpus`. Abstract `2411.04454/main.tex:301` — $\mathrm{polylog}(n)$ mixing-time upper bound for random sparse Hamiltonians |
| `bergamaschi2025SpinChains` | arXiv:2510.08533 | `arXiv-API`: *Fast Mixing of Quantum Spin Chains at All Temperatures*; Bergamaschi, Chen; 2025-10-09 (v2) | `corpus`. Abstract `2510.08533/main.tex:311` — system-size-independent spectral gap for the CKG sampler in 1D at all finite temperatures |
| `bergamaschi2025Metastability` | arXiv:2510.08538 | `arXiv-API`: Bergamaschi, Chen, Vazirani; 2025-10-09 | `corpus` |
| `bergamaschi2026AllToAll` | arXiv:2606.26090 | `arXiv-API`: *Fast mixing of all-to-all quantum systems at high temperatures*; Bergamaschi; 2026-06-24 | `corpus`. Abstract `2606.26090/main.tex:23` — system-size-independent gap for arbitrary $k$-local bounded-strength Hamiltonians at high temperature |
| `basso2026MeanFieldHeisenberg` | arXiv:2607.21798 | `arXiv-API`: *Spectral Gap of the Davies Generator for the Mean-Field Heisenberg Model*; Basso, Bergamaschi, Lin, Ragone, Stubbs; 2026-07-23 | `corpus`. Abstract `2607.21798/Arxiv_July_23,_2026/paper_submission_7-23-26.tex:43` — $\Theta(1)$ gap for $\beta<2$, $\Theta(n^{-1})$ for $\beta>2$ |
| `smid2025FermiHubbard` | arXiv:2501.01412, DOI `10.1038/s41467-025-65765-1` | `arXiv-API`: Šmíd, Meister, Berta, Bondesan; Nature Communications (2025) | `corpus` |
| `smid2025RapidMixingWeaklyInteracting` | arXiv:2510.04954 | `arXiv-API`: same authors; 2025-10-06 (v2) | `corpus`. Abstract `2510.04954/paper_v0.tex:97` — rapid mixing for algorithmic detailed-balance Lindbladians |
| `slezak2026SystemBathThermalization` | arXiv:2601.16154 | `arXiv-API`: Slezak, Scandi, Alhambra, Stilck França; 2026-01-22 | `corpus`. Abstract `2601.16154/Arxiv-submission.tex:305` |

---

## §F QSVT, block-encodings, query cost

| bib key | id | Verification (this session) | Content evidence (`file:line`) |
|---|---|---|---|
| `gilyen2019QSVT` | arXiv:1806.01838, DOI `10.1145/3313276.3316366` | `arXiv-API`: Gilyén, Su, Low, Wiebe; STOC 2019, 193–204 | `e-print`. Projected unitary encoding `1806.01838/BlockHam.tex:204`; **block-encoding definition** `:234`; singular value transformation `:279`, `:755`; **uniform singular value amplification, Thm `thm:singularValAmp`** `:1374–1392` — amplifying by a factor $\gamma$ costs $m=\bigO{(\gamma/\delta)\log(\gamma/\eps)}$ uses of $U,U^\dagger$. *This is the citation for "amplification cannot recover the gain: $\Theta(\alpha'/\alpha)$ queries exactly cancel it."* |
| `low2019Qubitization` | arXiv:1610.06546, DOI `10.22331/q-2019-07-12-163` | `arXiv-API`: Low, Chuang; Quantum **3**, 163 (2019) | — |
| `low2017UniformSpectralAmplification` | arXiv:1707.05391 | `arXiv-API`: *Hamiltonian Simulation by Uniform Spectral Amplification*; Low, Chuang; 2017-07-17; no DOI | `e-print`. Title `1707.05391/AmpHamiltonianSimulation.tex:100`; abstract `:115`; the amplification problem stated as *minimising the normalisation $\alpha$ of the encoded Hamiltonian* `:155–157` |
| `lin2020NearOptimalGroundState` | arXiv:2002.12508, DOI `10.22331/q-2020-12-14-372` | `arXiv-API`: Lin, Tong; Quantum **4**, 372 (2020) | `e-print`. Title `2002.12508/ground_state.tex:89`; **query complexity** `:432` — $\Or\!\big(\tfrac{\alpha}{\gamma\Delta}\log\tfrac{1}{\gamma\epsilon}\big)$ queries to the block-encoding $U_H$, with $\gamma$ the initial-state overlap. *This is the exact statement behind our Theorem 7(3): the cost is **linear in the subnormalisation $\alpha$**.* Related bounds `:548, :564` |
| `lin2020EigenstateFiltering` | arXiv:1910.14596, DOI `10.22331/q-2020-11-11-361` | `arXiv-API`: Lin, Tong; Quantum **4**, 361 (2020) | `e-print`. Title `1910.14596/optimal_eigenstate_flter.tex:180`; abstract `:194`; eigenstate-filtering problem `:214`; **optimality of the filtering polynomial** `:220` — *"our choice yields the optimal compression ratio among all polynomials"*. Supports "the degree $\Theta((\alpha/\Delta)\log(1/\epsilon))$ is optimal in the polynomial-approximation sense". |
| `berry2015TruncatedTaylor` | arXiv:1412.4687, DOI `10.1103/PhysRevLett.114.090502` | `arXiv-API`: Berry, Childs, Cleve, Kothari, Somma; PRL **114**, 090502 (2015) | — (cited for LCU) |
| `martyn2021GrandUnification` | arXiv:2105.02859, DOI `10.1103/PRXQuantum.2.040203` | `arXiv-API`: Martyn, Rossi, Tan, Chuang; PRX Quantum **2**, 040203 (2021) | — |

---

## §G Imported tools (Schur multipliers, triangular truncation, Cauchy/Pick)

No arXiv record exists for these; all are verified against the publisher record via the
Crossref DOI registry, fetched this session. The mark **[Crossref]** below is the
verification source in each case.

| bib key | identifier | Verification (this session) | Content evidence |
|---|---|---|---|
| `schur1911Bemerkungen` | DOI `10.1515/crll.1911.140.1` | **[Crossref]** *Bemerkungen zur Theorie der beschränkten Bilinearformen mit unendlich vielen Veränderlichen*, J. Schur, J. reine angew. Math. **140**, 1–28 (1911) | The Schur product theorem — used at step (2.3) of Theorem 2. Standard modern statement: `hornJohnson1991TopicsMatrixAnalysis` Ch. 5. |
| `pick1915Beschraenkungen` | DOI `10.1007/BF01456817` | **[Crossref]** *Über die Beschränkungen analytischer Funktionen, welche durch vorgegebene Funktionswerte bewirkt werden*, Georg Pick, Math. Ann. **77**, 7–23 (1915) | Origin of the Pick matrix; our Lemma 2 exhibits $[(1-m_im_j)\Gamma_{ij}]$ in exactly that form. |
| `aglerMcCarthy2002PickInterpolation` | DOI `10.1090/gsm/044` | **[Crossref]** *Pick Interpolation and Hilbert Function Spaces*, Agler & McCarthy, AMS GSM **44** (2002) | Modern reference for the Pick criterion and Nevanlinna–Pick interpolation; cited for the §8 open problem "which detailed-balance weights admit ½". |
| `szNagy2010HarmonicAnalysisOperators` | DOI `10.1007/978-1-4419-6094-8` | **[Crossref]** Sz.-Nagy, Foias, Bercovici, Kérchy, 2nd ed., Springer (2010) | The cogenerator remark in the second ($L^2(0,\infty)$) proof, §2.4. |
| `kwapien1970MainTriangleProjection` | DOI `10.4064/sm-34-1-43-67` | **[Crossref]** *The main triangle projection in matrix spaces and its applications*, Kwapień & Pełczyński, Studia Math. **34**(1), 43–67 (1970) | GCDK build their $\Omega(\log d)$ tightness witness from this example — `2405.20322/main.tex:1934–1940`; that witness is the one our Theorem 2 survives (dossier §3, `kwapien.py`). |
| `bhatia1989OffDiagonalPart` | DOI `10.1007/978-3-0348-9276-6_6` | **[Crossref]** *Comparing a Matrix to its Off-Diagonal Part*, Bhatia, Choi, Davis, in *The Gohberg Anniversary Collection*, OT **40**, 151–164, Birkhäuser (1989) | The triangular-truncation / off-diagonal-norm lineage that explains why the naive bound on $\CS^\pm$ carries a $\log$. |
| `bhatia1997MatrixAnalysis` | DOI `10.1007/978-1-4612-0653-8` | **[Crossref]** Bhatia, *Matrix Analysis*, GTM **169**, Springer (1997) | Schur multipliers, positive-definite kernels, the Cauchy matrix. |
| `hornJohnson1991TopicsMatrixAnalysis` | DOI `10.1017/CBO9780511840371` | **[Crossref]** Horn & Johnson, *Topics in Matrix Analysis*, CUP (1991) | Hadamard products and the Schur product theorem (Ch. 5). |
| `hornJohnson1985MatrixAnalysis` | DOI `10.1017/CBO9780511810817` | **[Crossref]** Horn & Johnson, *Matrix Analysis*, CUP (1985) | Sylvester's criterion; the version GCDK cite (`2405.20322/main.bbl:301`, "HJ90"). |
| `bennett1977SchurMultipliers` | DOI `10.1215/S0012-7094-77-04426-X` | **[Crossref]** *Schur multipliers*, G. Bennett, Duke Math. J. **44**(3) (1977) | The $\|\cdot\|_{\infty\to\infty}=\|\cdot\|^{cb}_{\infty\to\infty}$ (Grothendieck/Haagerup) characterisation used in Proposition N via GCDK's `thm:SSOStrength`. |
| `paulsen2003CompletelyBoundedMaps` | DOI `10.1017/CBO9780511546631` | **[Crossref]** Paulsen, CUP, Cambridge Studies in Adv. Math. **78** (2003) | Completely bounded Schur multipliers. |
| `pisier1996SimilarityProblems` | DOI `10.1007/978-3-662-21537-1` | **[Crossref]** Pisier, LNM **1618**, Springer (1996) | The reference GCDK themselves use for the cb-norm identity (`2405.20322/main.bbl:394`). |
| `krattenthaler1999AdvancedDeterminantCalculus` | arXiv:math/9902004 | `arXiv-API`: *Advanced Determinant Calculus*, C. Krattenthaler; Sém. Lothar. Combin. **42** (1999), paper B42q | Verifiable modern source for the Cauchy double-alternant determinant $\det[1/(x_i+y_j)]$ used in Lemma 1. |

---

## Summary

* **62 bibliography entries, 62 verification rows.** No entry lacks one.
* **23 entries carry `file:line` content evidence** — the 14 works whose TeX source was
  downloaded this session or was already local *and* which the paper characterises
  substantively (`2405.20322`, `2604.22996`, `2311.09207`, `2303.18224`, `2404.05998`,
  `2604.01192`, `2411.04300`, `1806.01838`, `2002.12508`, `1910.14596`, `1109.1588`,
  `0911.3635`, `quant-ph/0401053`, `1707.05391`), plus 9 corpus papers characterised by a
  single clause each in the related-work paragraphs.
* **10 new e-print downloads** this session, at ≥3 s spacing, into
  `campaign/literature/gibbs-mixing/`: `2311.09207`, `2303.18224`, `1806.01838`,
  `1910.14596`, `2002.12508`, `1109.1588`, `0911.3635`, `quant-ph_0401053`, `1707.05391`,
  `2404.05998`.

### Corrections forced by verification (carry these into the paper)

1. **`arXiv:1109.1588` author name.** `final_selection.md` §3.5 item 8 says "Michalakis, Zwolak";
   the arXiv API returns **Michalakis, Pytel**. Crossref confirms the *published* CMP version is
   **Michalakis & Zwolak** (name change). The bib uses the published names with a `note`.
   Cite the CMP version, not the arXiv v1 byline.
2. **`arXiv:2604.22996` (Leng–Jiang–Lin).** The dossier's §0 openness row asserts it does not
   cite 2405.20322 and does not discuss subnormalisation. **Both are false**:
   `2604.22996/main.tex:232, :235` cite it (bib key `gilyen2024quantum`, `refs.bib:211`), and
   subnormalisation is discussed at `appendix.tex:311, 409, 410, 525, 574, 611, 619`.
   `final_selection.md` §4 item 1(iii) already flags this; the fix is now evidenced.
3. **`arXiv:2002.12508` is the right Lin–Tong citation for the cost statement**, not
   `1910.14596`. The $\Or(\tfrac{\alpha}{\gamma\Delta}\log\tfrac{1}{\gamma\epsilon})$ bound is
   `ground_state.tex:432`. Cite `1910.14596` only for the *optimality* of the filtering
   polynomial (`optimal_eigenstate_flter.tex:220`). `final_selection.md` §3.5 item 7 left this
   open; it is now resolved — cite **both**, for different claims.
4. **`quant-ph/0401053` is *"Spectra of Quantized Walks and a $\sqrt{\delta\epsilon}$ rule"***,
   not the FOCS paper. The FOCS 2004 paper *"Quantum speed-up of Markov chain based algorithms"*
   (DOI `10.1109/FOCS.2004.53`) is a separate record. GCDK cite them as one entry
   (`main.bbl:428`); we give both, as the discriminant matrix is defined in the arXiv version
   (`quantph.tex:394–411`).
5. **`arXiv:2009.07602` is not the Capel–Rouzé–Stilck França MLSI paper** (it is an NLP paper).
   The correct id is **`arXiv:2009.11817`**, verified.
6. **SciRate Phase-1 data is not usable as a ranking.** `top_2026ytd.json` self-documents that
   it is a union of two archived weekly snapshots with no arXiv ids. Its only Gibbs-relevant row
   maps to `2604.01192`. All §E entries were sourced from the local corpus and
   `open_problems_verified.json` instead, each re-verified against the arXiv API.
