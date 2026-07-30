# Open problems: Gibbs state preparation, quantum Markov semigroup mixing times, log-Sobolev constants

Harvested from arXiv **TeX sources** (2023-2026) downloaded under `campaign/literature/gibbs-mixing/<arxiv_id>/`.
Every `statement_quote` below is copy-pasted verbatim from the extracted `.tex` file named in its provenance line.
Machine-readable version: `open_problems.json`.

| # | short title | source | tract. | 10-pg fit |
|---|---|---|---|---|
| 1 | Davies gap of mean-field Heisenberg at criticality (beta = 2 +- o(1)) | [2607.21798](https://arxiv.org/abs/2607.21798) (2026) | 8/10 | 9/10 |
| 2 | Sharp power-law exponent threshold alpha for rapid mixing of long-range Gibbs samplers | [2606.28054](https://arxiv.org/abs/2606.28054) (2026) | 7/10 | 8/10 |
| 3 | Sharp constant 1/2 in the coherent-discriminant operator inequality | [2405.20322](https://arxiv.org/abs/2405.20322) (2024) | 7/10 | 9/10 |
| 4 | Is rapid mixing stable within a gapped Lindbladian phase? | [2510.04954](https://arxiv.org/abs/2510.04954) (2025) | 6/10 | 8/10 |
| 5 | MLSI for the CKG (non-commuting) Lindbladian, even in 1D | [2510.08533](https://arxiv.org/abs/2510.08533) (2025) | 4/10 | 6/10 |
| 6 | MLSI / rapid mixing for non-Abelian 2D quantum double models | [2605.19640](https://arxiv.org/abs/2605.19640) (2026) | 6/10 | 8/10 |
| 7 | Slow-mixing lower bound for the transverse-field Curie-Weiss Gibbs sampler | [2411.04300](https://arxiv.org/abs/2411.04300) (2024) | 8/10 | 9/10 |
| 8 | Shell decomposition of the operator Fourier transform for all-to-all Hamiltonians | [2606.26090](https://arxiv.org/abs/2606.26090) (2026) | 7/10 | 9/10 |
| 9 | Separate the entanglement-death temperature from the rapid-mixing temperature | [2411.04885](https://arxiv.org/abs/2411.04885) (2024) | 7/10 | 8/10 |
| 10 | Poly-depth Clifford dualities of commuting-Pauli models to classical Ising models | [2508.00126](https://arxiv.org/abs/2508.00126) (2025) | 8/10 | 9/10 |

---

## gibbs-mixing-1: Davies gap of mean-field Heisenberg at criticality (beta = 2 +- o(1))

**Source:** arXiv:2607.21798 - *Spectral Gap of the Davies Generator for the Mean-Field Heisenberg Model*  
**Asked by:** João Basso, Thiago Bergamaschi, Lin Lin, Michael Ragone, Kevin Stubbs (UC Berkeley) (2026)  
**Provenance:** `2607.21798/Arxiv_July_23,_2026/paper_submission_7-23-26.tex`, ~line 114  
**Tractability:** 8/10 &nbsp;&nbsp; **Ten-page fit:** 9/10

### Verbatim TeX quote

```tex
\cref{theorem:main_davies_gap} is optimal in its dependence on the system size $n$ for fixed $\beta$ everywhere away from the critical point of $\beta=2$, and  we leave open a complete characterization of when $\beta=2\pm o(1)$ asymptotically approaches criticality. The observable which witnesses the tightness of these bounds is the total magnetization $\mathbf{S}_{\tot}$, the same order parameter that detects the static symmetry breaking transition.
```

### Restatement

For the n-qubit mean-field (complete-graph) quantum Heisenberg ferromagnet with the Davies generator L_loc built from single-site Pauli jumps, Basso-Bergamaschi-Lin-Ragone-Stubbs prove gap(L_loc)=Theta(1) for beta<2 and Theta(1/n) for beta>2, but at the critical point beta=2 they only have Omega(n^{-1}) <= gap <= O(n^{-1/2}). OPEN: (a) determine the true exponent of the spectral gap exactly at beta=2 (is it n^{-1/2}, n^{-2/3}, n^{-1}, or something else?), and (b) characterise the critical window, i.e. for which sequences beta_n = 2 + c_n with c_n = o(1) the gap crosses over from Theta(1) to Theta(1/n) - find the scaling function gap(L_loc) ~ n^{-a} F(c_n n^{b}).

### Why it matters

This is the first non-perturbative, sharp spectral-gap characterisation of a Davies generator for a NON-commuting Hamiltonian across a genuine thermodynamic phase transition. The critical window is exactly where the dynamical and static phase diagrams are supposed to meet, and it is the only remaining hole in an otherwise complete theorem. It is also the quantum analogue of the classical Curie-Weiss/Ginzburg-Landau critical-slowing-down results (Levin-Luczak-Peres n^{3/2} at criticality for Glauber on Curie-Weiss), so there is a very precise classical target to aim at.

### Tractability reasoning

8 - The whole model is reduced by Schur-Weyl duality to a tridiagonal (birth-death) Pauli master equation on SU(2)xS_n irrep labels plus a 'group mixer comparison'. At beta=2 the tridiagonal chain becomes a critical birth-death chain whose gap is a classical, fully explicit spectral problem (Clebsch-Gordan / Wigner 3j coefficients). The classical analogue (Levin-Luczak-Peres, Ding-Lubetzky-Peres for Curie-Weiss; Becker-Menegaki for O(d) Ginzburg-Landau) shows exactly how such critical windows are resolved. The authors already did all the representation theory; what is missing is a careful saddle-point/Laplace analysis of the critical birth-death chain and a matching test observable. Risk: the upper bound n^{-1/2} may come from a suboptimal test function, so one may first have to guess the right critical order parameter.

### Attack ideas

- Reduce to the coarse-grained tridiagonal birth-death chain in the total-spin quantum number and apply the classical Chen-Sheu / Miclo criteria (Hardy-type weights) for exact birth-death spectral gaps - these give matching upper and lower bounds, not just orders
- Laplace/saddle-point asymptotics of the equilibrium weights at beta=2: the stationary measure degenerates from Gaussian to quartic (fourth-order) at criticality, exactly as in mean-field Ising; the n^{-1/2} vs n^{-1} discrepancy is a signature of the quartic scaling limit
- Match against Becker-Menegaki's Ginzburg-Landau O(d) mean-field spectral gap and against the Glauber-Curie-Weiss critical exponent n^{3/2} for mixing time - importing the classical critical-window technology (Ding-Lubetzky-Peres cutoff analysis) is the obvious transfer
- Wigner 3j/6j asymptotics (Ponzano-Regge / semiclassical limit of Clebsch-Gordan coefficients) to get uniform control of the L_loc matrix elements in the critical regime
- Random-matrix / Jacobi-operator perturbation theory: the restriction of L_loc to each spherical-tensor sector is a Jacobi matrix; use Sturm oscillation / transfer matrix methods to locate the bottom eigenvalue
- Test-observable optimisation via a variational ansatz that interpolates between total magnetisation S_tot (which gives n^{-1/2}) and higher spherical tensors

### Openness-check search terms

- `mean-field Heisenberg Davies generator spectral gap critical`
- `spectral gap Davies generator beta=2 criticality mean field`
- `critical window Davies generator quantum Curie-Weiss`
- `Basso Bergamaschi Ragone Stubbs Davies gap Heisenberg`

---

## gibbs-mixing-2: Sharp power-law exponent threshold alpha for rapid mixing of long-range Gibbs samplers

**Source:** arXiv:2606.28054 - *Static features from mixing in short- and long-range Lindbladians: Markov property and correlations*  
**Asked by:** Paul Rosa-Ruiz, Matteo Scandi, Ángela Capel, Álvaro M. Alhambra (2026)  
**Provenance:** `2606.28054/decay-cmi-final.tex`, ~line 2369  
**Tractability:** 7/10 &nbsp;&nbsp; **Ten-page fit:** 8/10

### Verbatim TeX quote

```tex
\begin{enumerate}
\item \emph{Sharp threshold for rapid mixing.}
The condition $\alpha>3D+1$ for CKG rapid mixing is set by the method of
\cite{rouze_efficient_2025} and is likely not tight, due to overheads related to the Lieb-Robinson bound and other proof steps. In 1D specifically, the classical long-range Ising
model thermalizes rapidly for all $\alpha>1$. Closing this gap
would immediately improve the thermal CMI result, both in the decay with distance and in the dependence with the size of $\vert A \vert, \vert C \vert$. A similar situation occurs for the MI in Theorem \ref{thm:MutualInfoDecay}, where we believe that a decay rate of just $\alpha$ is possible \cite{kim_thermal_2025}.
```

### Restatement

For power-law (long-range) interactions with decay exponent alpha on a D-dimensional lattice, the best known sufficient condition for rapid mixing of the Chen-Kastoryano-Gilyen (CKG) Gibbs sampler at high temperature is alpha > 3D+1 (Rouze-Stilck Franca-Alhambra). Classically, the 1D long-range Ising model has rapid Glauber mixing for all alpha > 1. OPEN: lower the threshold alpha_c(D) for which high-temperature rapid mixing of the CKG Lindbladian can be proved - ideally to alpha > D (the absolute summability threshold) or alpha > D+1 - and determine whether alpha > 3D+1 is an artefact of the long-range Lieb-Robinson bound used in the proof.

### Why it matters

This is a pure 'improve the exponent' problem with a hard classical benchmark (alpha>1 in 1D). The threshold propagates directly into the best known decay rates for thermal conditional mutual information and mutual information, hence into which long-range Gibbs states admit low-depth preparation circuits and which thermal phases can be classified. It also decides for which alpha rapid mixing rules out strong-to-weak spontaneous symmetry breaking. The 3D+1 is explicitly flagged by the authors as loose.

### Tractability reasoning

7 - The chain of losses is identifiable: (i) the long-range Lieb-Robinson bound of Tran et al. costs a factor D in the exponent, (ii) the operator-Fourier-transform quasi-locality argument costs another, (iii) the Dobrushin/oscillator-norm step costs a third. Each is separately improvable, and improving even one gives a publishable sharpening. A 10-page paper could plausibly get alpha>2D+1 or alpha>D+2 by replacing the crude LR bound with the sharper Tran-Guo-Baldwin-... light-cone or by a direct cluster-expansion argument at high temperature that avoids LR entirely. Getting all the way to alpha>D is likely much harder.

### Attack ideas

- Replace the long-range Lieb-Robinson input by a direct high-temperature cluster/polymer expansion for the operator Fourier transform Ahat(omega) - at high temperature the complex-time evolution converges unconditionally and LR bounds are wasteful
- Import the classical technology: Dobrushin-Shlosman uniqueness for long-range Ising gives alpha>D directly; the quantum Dobrushin condition of Bakshi et al. is the right vehicle
- Use the 'shell decomposition' of Ahat(omega) with polynomially-decaying rather than exponentially-decaying shells, and optimise the shell radius against the omega-tail - this is where the +1 and the factor 3 come from
- Optimal-transport / Wasserstein comparison: long-range models often behave better in a transport metric than in an L_infty operator norm (cf. Capel-Rouzé quasi-optimal transport)
- Track the alpha-dependence through an interpolation/comparison of Dirichlet forms between the long-range Lindbladian and a truncated finite-range one, quantifying the truncation error in the KMS norm rather than the operator norm

### Openness-check search terms

- `long-range Hamiltonian rapid mixing threshold alpha 3D+1`
- `power-law interactions quantum Gibbs sampler rapid mixing exponent`
- `CKG Lindbladian long range rapid mixing alpha`
- `long-range Lieb-Robinson mixing time Gibbs sampler`

---

## gibbs-mixing-3: Sharp constant 1/2 in the coherent-discriminant operator inequality

**Source:** arXiv:2405.20322 - *Quantum generalizations of Glauber and Metropolis dynamics*  
**Asked by:** András Gilyén, Chi-Fang Chen, Joao F. Doriguello, Michael J. Kastoryano (2024)  
**Provenance:** `2405.20322/main.tex`, ~line 2170  
**Tractability:** 7/10 &nbsp;&nbsp; **Ten-page fit:** 9/10

### Verbatim TeX quote

```tex
\begin{lemma}\label{lem:ADiscBound}
For every matrix $\vA\in\mathbb{C}^{d\times d}$ it holds that
    $\nrm{\CS_c[(\CS^-[\vA])^\dagger\CS^-[\vA]]}=\mathcal{O}(\|\vA^\dagger\vA\|)$.
\end{lemma}
[...]
We conjecture that \Cref{lem:ADiscBound} holds with the tight bound $\norm{\CS_c[(\CS^-[\vA])^\dagger\CS^-[\vA]]}\leq\frac{1}{2}\|\vA^\dagger\vA\|$.
```

### Restatement

Let rho = e^{-H}/Z be a Gibbs state, let S^-[A] = sum_{nu<0} A_nu be the negative-Bohr-frequency part of A and let S_c[A] = sum_nu A_nu / (2 cosh(nu/4)) = int_R A(t)/cosh(2 pi t) dt be the 'coherent' (cosh-filtered) superoperator. Gilyén-Chen-Doriguello-Kastoryano prove ||S_c[(S^-[A])^dagger S^-[A]]|| = O(||A^dagger A||) with an explicit but crude constant (their proof yields roughly (1+5.81)^2 ~ 46). CONJECTURE: the sharp inequality is ||S_c[(S^-[A])^dagger S^-[A]]|| <= (1/2)||A^dagger A|| for every matrix A.

### Why it matters

The constant directly bounds the norm of the discriminant matrix of the coherent (Metropolis/Glauber-type) quantum MCMC construction, i.e. it is the constant that controls the simulation cost and the block-encoding subnormalisation of the whole discrete-time quantum Metropolis-Hastings algorithm. It is a completely self-contained operator inequality with an explicitly conjectured sharp constant 1/2 - the purest possible 'improve the constant' target, and one that also decides whether a Szegedy-type quadratic speed-up is obstructed by subnormalisation.

### Tractability reasoning

7 - Purely a matrix-analysis question: no physics, no lattice, no temperature. The objects are explicit Fourier/Bohr-frequency filters and a cosh^{-1} kernel; the conjectured constant 1/2 strongly suggests an exact operator-convexity or completely-bounded-norm argument (S^- is a triangular truncation, whose cb-norm behaviour is classical - Kwapien-Pelczynski, Bhatia-Choi-Davis - and the cosh kernel is exactly what tames the log(d) triangular-truncation blow-up). A 10-page paper proving the sharp constant, or exhibiting a counterexample with constant >1/2, is very plausible. Risk: triangular truncation norms are notoriously delicate and the sharp constant may require a clever extremal-matrix construction.

### Attack ideas

- Recognise S^- as a (Bohr-frequency) triangular truncation and S_c as convolution with the Poisson-type kernel 1/cosh(2 pi t); combine the classical theory of triangular truncation norms (Kwapien-Pelczynski, Bhatia-Choi-Davis, Angelos-Cowen-Narayan) with the smoothing effect of the cosh kernel
- Complex interpolation / Stein interpolation on the strip: S_c[X] = int X(t)/cosh(2 pi t) dt is exactly the boundary-value average of an analytic family, so Hadamard three-lines should give the constant 1/2 cleanly
- Schur multiplier formulation: in the Bohr-frequency basis the map is a Schur multiplier with symbol 1/(2 cosh((nu_i-nu_j)/4)) times an indicator; compute its exact Schur-multiplier norm (Haagerup tensor / Peller criteria)
- Test the conjecture numerically on random A and small Bohr spectra to locate the extremal configuration - the extremiser is likely a 2- or 3-level system, which would then be checked analytically
- Free-probability / random-matrix heuristics: for A a large random matrix the constant should concentrate, giving a lower bound on the sharp constant

### Openness-check search terms

- `Gilyen Chen Doriguello Kastoryano discriminant norm conjecture tight bound`
- `quantum Metropolis discriminant matrix norm bound one half`
- `coherent Gibbs sampler discriminant subnormalisation constant`
- `S_c S^- operator norm conjecture Glauber Metropolis quantum`

---

## gibbs-mixing-4: Is rapid mixing stable within a gapped Lindbladian phase?

**Source:** arXiv:2510.04954 - *Rapid Mixing of Quantum Gibbs Samplers for Weakly-Interacting Quantum Systems*  
**Asked by:** Štěpán Šmíd, Richard Meister, Mario Berta, Roberto Bondesan (2025)  
**Provenance:** `2510.04954/paper_v0.tex`, ~line 2124  
**Tractability:** 6/10 &nbsp;&nbsp; **Ten-page fit:** 8/10

### Verbatim TeX quote

```tex
Nevertheless, from \cite{smid2025polynomial,Tong_2025Fast} we already know that the perturbed Lindbladian for weakly interacting fermionic systems remains gapped. Moreover, denoting the Hamiltonian with interaction strength $s\lambda$ by $H(s) = H_0 + s\lambda \cdot V$, and $\mathcal{L}(s)$ its corresponding Lindbladian, then $\{\mathcal{L}(s):s \in [0,1]\}$ represents a sufficiently smooth\,---\,say, with a derivative $\frac{\dd \mathcal{L}(s)}{\dd s}$ bounded uniformly in $s$\,---\,path of quasi-local and detailed-balanced Lindbladians connecting the non-interacting Lindbladian $\mathcal{L}_0 = \mathcal{L}(0)$ to the interacting Lindbladian $\mathcal{L} = \mathcal{L}(1)$, along which the Lindbladians remain uniformly gapped with spectral gaps lower bounded by $\Delta$, which is independent of $s$ and $n$. This then immediately begs the intriguing question:

\begin{tcolorbox}[colback=yellow!15,colframe=yellow!15, boxrule=0pt, left=2pt, right=2pt, top=2pt, bottom=2pt]
\noindent Can we use this knowledge together with rapid mixing of $\mathcal{L}_0$ to prove rapid mixing of $\mathcal{L}$? That is, can we argue that rapid mixing is stable within a {\it topological phase} of Lindbladians?
\end{tcolorbox}
```

### Restatement

Let {L(s)}_{s in [0,1]} be a smooth path of quasi-local, KMS-detailed-balanced Lindbladians (e.g. L(s) the CKG sampler for H(s)=H_0+s lambda V) with a uniform spectral gap lower bound Delta > 0 independent of s and of system size n, and suppose L(0) is rapid-mixing (t_mix = O(polylog n), equivalently has a system-size-independent MLSI constant). OPEN: does L(1) also mix rapidly? I.e. is rapid mixing / a positive MLSI constant STABLE along a uniformly gapped path of quasi-local detailed-balanced Lindbladians, in the same way that Cubitt-Lucia-Michalakis-Perez-Garcia stability holds for local observables?

### Why it matters

A positive answer would be a general-purpose machine converting the (much easier) gap stability results into rapid-mixing results, immediately upgrading known gapped-but-not-rapid results for weakly interacting fermions (Fermi-Hubbard at small U) from poly(n) to polylog(n) mixing, i.e. from poly-depth to polylog-depth Gibbs preparation circuits. It is the quantum-dissipative analogue of the classical fact that the log-Sobolev constant is stable under bounded perturbations of the Dirichlet form (Holley-Stroock), and would give a 'Lindbladian phases' classification with rapid mixing as a phase invariant.

### Tractability reasoning

6 - The classical Holley-Stroock perturbation lemma gives MLSI stability under bounded multiplicative perturbations of the Gibbs measure, but the constant degrades exponentially in ||perturbation||_infty times system size, which is exactly useless here; the whole difficulty is getting a size-independent version. A realistic 10-page contribution is a conditional theorem: uniform gap + quasi-locality + a size-independent approximate-tensorisation (weak AT) along the path implies stability of MLSI. Alternatively, a counterexample - a uniformly gapped path along which the MLSI constant decays like 1/n - would also be a clean 10-page result and is arguably easier (commuting models with a slowly-decaying conditional expectation are good candidates).

### Attack ideas

- Holley-Stroock perturbation of the MLSI, but applied LOCALLY (site by site) and then re-assembled by approximate tensorisation, so the exponential factor is per-site and size-independent
- Quasi-adiabatic continuation (spectral flow) for Lindbladians: differentiate the MLSI constant along s and bound d alpha/ds using the uniform gap plus Cubitt-Lucia-Michalakis-Perez-Garcia stability of local observables
- Dirichlet form comparison: show E_{L(1)} >= c E_{L(0)} with c independent of n using quasi-locality of the difference L(1)-L(0) - this is precisely the technique used in the all-to-all and 1D papers, transplanted to a perturbative setting
- Non-commutative optimal transport / Wasserstein contraction: transport-cost inequalities are often more robust to perturbation than MLSI and imply mixing (Capel-Rouzé quasi-optimal transport)
- Counterexample search: take a commuting model whose Davies generator is gapped uniformly but whose MLSI constant provably decays (e.g. 2D commuting models where only Omega(|Gamma|^{-1/2}) is known), and perturb

### Openness-check search terms

- `stability rapid mixing gapped Lindbladian phase perturbation`
- `MLSI stability perturbation Lindbladian uniform gap`
- `Holley-Stroock quantum modified log-Sobolev perturbation`
- `rapid mixing invariant of Lindbladian phase`

---

## gibbs-mixing-5: MLSI for the CKG (non-commuting) Lindbladian, even in 1D

**Source:** arXiv:2510.08533 - *Quantum Spin Chains Thermalize at All Temperatures*  
**Asked by:** Thiago Bergamaschi & Chi-Fang Chen (also raised by Kochanowski-Alhambra-Capel-Rouzé 2024 and by Rouzé-Stilck França-Alhambra et al. 2026) (2025)  
**Provenance:** `2510.08533/main.tex`, ~line 680  
**Tractability:** 4/10 &nbsp;&nbsp; **Ten-page fit:** 6/10

### Verbatim TeX quote

```tex
\noindent \textit{Mixing times beyond spectral gaps.} In commuting Gibbs samplers, several works have studied more fine-grained approaches to mixing time bounds beyond spectral gaps, e.g., log-Sobolev inequalities \cite{Bardet_2021, capel2021modified, Bardet2024, BCL24}, optimal transport metrics \cite{capel2024quasi}, coupling arguments \cite{BGL25, páezvelasco2025efficientsimplegibbsstate, Hwang24}, etc. Most relevant to our work are the results of \cite{Bardet2024,kochanowski2024rapid}, who established that if the Davies generator of a 1D commuting Hamiltonian is gapped, then it also admits a (modified) log-Sobolev inequality, and thus is \textit{rapid-mixing.} An intriguing open question is to identify if the \cite{chen2023efficient} Lindbladian family similarly admits such an implication. Unfortunately, it remains unclear to what extent the techniques of \cite{Bardet2024,kochanowski2024rapid} are applicable in our context, since our spectral conditional expectation is not completely positive. \\
```

### Restatement

Bardet-Capel-Gao-Lucia-Perez-Garcia-Rouze and Kochanowski-Alhambra-Capel-Rouze proved: for a 1D commuting local Hamiltonian, a positive spectral gap of the Davies generator IMPLIES a system-size-independent modified log-Sobolev (MLSI) constant, hence rapid (polylog) mixing. Bergamaschi-Chen proved the CKG (Chen-Kastoryano-Gilyen) Lindbladian for arbitrary (non-commuting) 1D chains has a system-size-independent spectral gap at all temperatures. OPEN: does gap => MLSI also hold for the CKG Lindbladian family? Concretely, prove alpha(L_CKG) = Omega(1) for 1D non-commuting local Hamiltonians at any fixed beta, i.e. upgrade 'fast mixing' O(n) to 'rapid mixing' O(polylog n). The stated obstruction is that the relevant spectral conditional expectation is NOT completely positive.

### Why it matters

This is THE central missing functional inequality of the whole area: there is currently no example of a positive MLSI constant for any non-commuting system. Settling it in 1D would (i) reduce the Gibbs-preparation circuit depth from poly(n) to polylog(n) for all 1D chains at all temperatures, (ii) give the first entropic (as opposed to L2) convergence statement for the algorithmic Lindbladians actually used in quantum Gibbs sampling, and (iii) unlock the whole approximate-tensorisation machinery for non-commuting models. It is asked independently in at least three papers (Kochanowski et al. 2024, Bergamaschi-Chen 2025, Rouze-Stilck Franca-Alhambra et al. 2026).

### Tractability reasoning

4 - Genuinely hard and much bigger than 10 pages in full generality: the non-complete-positivity of the spectral conditional expectation breaks the standard approximate-tensorisation chain, and no non-commuting MLSI is known at all. However, a 10-page paper could realistically do a restricted version: prove Omega(1) MLSI for the CKG Lindbladian on a 1D chain at HIGH temperature (where cluster expansions converge and one can compare to a product conditional expectation), or prove the weaker 'weak MLSI' / entropy-decay with a log(n) loss, or isolate exactly which property of the spectral conditional expectation (positivity ordering? Schwarz map property?) is needed and show that the CKG conditional expectation satisfies a usable surrogate.

### Attack ideas

- Replace complete positivity by the weaker 'Schwarz map' or 'positivity ordering' property (Gao-Junge-Li complete positivity order) which is what approximate tensorisation actually consumes
- Prove a WEAK MLSI / weak approximate tensorisation with a log|Gamma| loss first (as Bardet et al. did in 1D commuting) - this alone already gives polylog mixing
- Non-commutative optimal transport: Capel-Rouzé's quasi-optimal transport-cost inequality route bypasses conditional expectations and may be more forgiving
- Use the auxiliary generator K of Bergamaschi-Chen (which is strictly local and whose kernel is local) to prove the MLSI for K, then transfer by a Dirichlet-form comparison at the ENTROPY level (this is the hard step: entropy production does not obey the same comparison as the Dirichlet form)
- Hypercontractivity / interpolation: prove a quantum log-Sobolev inequality for the CKG semigroup via Riesz-Thorin-type interpolation between the L2 gap and an L1-L_infty bound (Beigi-King reverse hypercontractivity)
- Restrict to high temperature where a cluster expansion gives a genuinely completely positive approximate conditional expectation

### Openness-check search terms

- `modified logarithmic Sobolev inequality non-commuting Hamiltonian CKG Lindbladian`
- `MLSI Chen Kastoryano Gilyen Lindbladian 1D rapid mixing`
- `gap implies MLSI quantum Gibbs sampler non-commuting`
- `entropy decay algorithmic Lindbladian quantum spin chain`

---

## gibbs-mixing-6: MLSI / rapid mixing for non-Abelian 2D quantum double models

**Source:** arXiv:2605.19640 - *Modified logarithmic Sobolev inequalities for Abelian quantum double models*  
**Asked by:** Sebastian Stengele, Ángela Capel, Li Gao, Angelo Lucia, David Pérez-García, Antonio Pérez-Hernández, Cambyse Rouzé, Simone Warzel (2026)  
**Provenance:** `2605.19640/main.tex`, ~line 438  
**Tractability:** 6/10 &nbsp;&nbsp; **Ten-page fit:** 8/10

### Verbatim TeX quote

```tex
Generalizing this result to non-Abelian quantum double models, even in two dimensions, is not straightforward. 
A key difficulty is that the methods used here rely heavily on the commutativity of the Gibbs state marginals and on the special structure of the dual group in the Abelian case. In the absence of these properties, deriving a tractable expression for the conditional expectations becomes challenging.
\\
```

### Restatement

Stengele-Capel-Gao-Lucia-Perez-Garcia-Perez-Hernandez-Rouze-Warzel proved that the Davies Lindbladian of every 2D ABELIAN quantum double model D(G), G abelian, satisfies a system-size-independent MLSI at every positive temperature, hence rapid (polylog) mixing. OPEN: prove the same for 2D NON-ABELIAN quantum double models D(G) (e.g. G = S_3), for which only a positive spectral gap / fast (poly) mixing is known (Lucia-Perez-Garcia-Perez-Hernandez). The stated obstruction: the proof needs commutativity of the Gibbs-state marginals and the structure of the dual group to write the Davies conditional expectations E_R as explicit pinchings.

### Why it matters

Non-abelian quantum doubles are the standard models of non-abelian topological order and the substrate for universal topological quantum computation; whether their thermal dynamics is rapid-mixing decides both the achievable Gibbs-preparation depth (n polylog n vs n^2 polylog n) and, via the associated conditional expectations, the precise sense in which they fail to be self-correcting memories. It is a concrete, bounded question with a fully worked abelian template to imitate - the only missing ingredient is a tractable expression for the conditional expectation onto the kernel of the local Davies generator in the non-abelian case.

### Tractability reasoning

6 - The multiscale/strong-martingale machinery is off-the-shelf; the entire problem localises to one step: an explicit formula for the Davies conditional expectation E_R for D(G) with G non-abelian, and a Dobrushin-Shlosman-type positivity ordering for the Gibbs marginals. Representation theory of D(G) (irreps labelled by conjugacy class + centraliser irrep) is completely explicit, so this is a finite, checkable computation for a fixed small group like S_3 - a 10-page paper doing G=S_3 (or all G with abelian-by-cyclic structure) would already be a genuine advance. Risk: the marginals genuinely fail to commute and one may need a completely different conditional expectation.

### Attack ideas

- Explicit harmonic analysis on the quantum double D(G): use the Ocneanu/Drinfeld irrep labels (conjugacy class, centraliser irrep) to diagonalise the local Davies generator and read off its kernel
- Replace the pinching formula by a Gao-Junge-Li complete-positivity-order argument that only needs an operator inequality between marginals, not commutativity
- Handle the simplest non-abelian case G=S_3 by brute force (the star/plaquette algebra is finite dimensional per site) as a proof of concept, then look for the general pattern
- Import classical non-abelian lattice-gauge-theory results: the Gibbs state of D(G) is a G-lattice-gauge-theory partition function, and Dobrushin-Shlosman uniqueness for non-abelian lattice gauge theories at all temperatures in 2D is classically known
- Use the Kitaev quantum-double-to-anyon-condensation duality to reduce non-abelian D(G) to a stack of abelian pieces plus a controlled correction

### Openness-check search terms

- `modified logarithmic Sobolev non-abelian quantum double model`
- `rapid mixing non-abelian quantum double Davies generator`
- `MLSI Kitaev quantum double S_3 thermalization`
- `non-abelian anyon thermal rapid mixing polylog`

---

## gibbs-mixing-7: Slow-mixing lower bound for the transverse-field Curie-Weiss Gibbs sampler

**Source:** arXiv:2411.04300 - *Slow Mixing of Quantum Gibbs Samplers*  
**Asked by:** David Gamarnik, Bobak T. Kiani, Alexander Zlokapa (2024)  
**Provenance:** `2411.04300/main.tex`, ~line 357  
**Tractability:** 8/10 &nbsp;&nbsp; **Ten-page fit:** 9/10

### Verbatim TeX quote

```tex
\paragraph{Lower bounds for dense Ising models}

Another open question is whether mixing time lower bounds can be established for \emph{dense} Ising models with a transverse field, such as the all to all connected Curie-Weiss model, in the quantum setting. Here, for example, the Hamiltonian takes the form
\begin{equation}
    H = -n^{-1}\sum_{1 \leq i < j \leq n} Z_i Z_j - h \sum_{i=1}^n X_i.
\end{equation}
Without the transverse field ($h=0$), slow mixing is well-understood for these models due to the presence of a free energy barrier that scales linearly with the system size~\cite{levin2017markov}. However, in the quantum case with a transverse field, we currently cannot bound the locality of the Gibbs sampler. Standard tools like Lieb-Robinson bounds fail for dense Hamiltonians because the interaction range is not bounded geometrically in a lattice.
```

### Restatement

Gamarnik-Kiani-Zlokapa prove superpolynomial mixing-time LOWER bounds for quantum Gibbs samplers (Davies and CKG) at low temperature via a quantum bottleneck lemma, but their distance/bottleneck construction needs geometric locality (Lieb-Robinson) and so fails for DENSE models. OPEN: prove a mixing-time lower bound for the quantum Gibbs sampler of the transverse-field Curie-Weiss model H = -n^{-1} sum_{i<j} Z_i Z_j - h sum_i X_i at low temperature and small constant h. Classically (h=0) slow mixing is immediate from a linear free-energy barrier; quantum-mechanically one currently cannot bound the locality of the Gibbs sampler.

### Why it matters

This is the sharpest remaining gap in the rapid-vs-slow mixing boundary: the mean-field transverse-field Ising model is the simplest possible non-commuting model with a genuine first-order/symmetry-breaking transition, and it is exactly the regime where the companion positive results live (2607.21798 proves a POLYNOMIAL n^{-1} gap for the mean-field Heisenberg ferromagnet at low temperature - continuous symmetry, no exponential barrier). Deciding whether the transverse-field Curie-Weiss sampler is exponentially slow or merely polynomially slow would pin down whether discrete symmetry breaking is an unconditional obstruction to quantum Gibbs sampling in mean-field models.

### Tractability reasoning

8 - The mean-field structure is a gift: the transverse-field Curie-Weiss model has SU(2)-permutation symmetry, so by Schur-Weyl the Gibbs sampler restricts to a low-dimensional Jacobi/birth-death chain exactly as in 2607.21798. Once there, a free-energy-barrier bottleneck argument is a one-page computation, and the Lieb-Robinson obstruction the authors cite is circumvented entirely by symmetry rather than by locality. A 10-page paper combining the Bergamaschi-et-al. Schur-Weyl reduction with the Gamarnik-Kiani-Zlokapa bottleneck lemma looks very feasible. Risk: for the CKG sampler the jump operators are not permutation-symmetric unless chosen to be, so one may have to fix the jump set.

### Attack ideas

- Schur-Weyl / permutation symmetry: restrict the Lindbladian to the SU(2)xS_n commutant to get a tridiagonal chain on total spin, then apply the classical Cheeger/bottleneck bound to the induced birth-death chain
- Quantum bottleneck lemma of Gamarnik-Kiani-Zlokapa applied to the SPECTRAL (total-spin) coordinate rather than a Hamming-type coordinate - the required 'distance' is number of jump operators, which is small in the symmetric sector
- Free-energy barrier for the transverse-field Curie-Weiss model from the exactly solvable mean-field free energy (spin-coherent-state / Holstein-Primakoff path integral)
- Overlap-gap property (OGP) adapted to the coherent-state manifold rather than the hypercube, replacing Hamming distance by Bures or Fubini-Study distance on spin-coherent states
- Large-deviation / Laplace analysis of the stationary measure of the induced birth-death chain, which gives the bottleneck ratio directly

### Openness-check search terms

- `slow mixing quantum Gibbs sampler Curie-Weiss transverse field`
- `mixing time lower bound dense Ising transverse field quantum`
- `bottleneck lemma quantum Gibbs sampler mean field`
- `transverse field Curie-Weiss Lindbladian exponential mixing time`

---

## gibbs-mixing-8: Shell decomposition of the operator Fourier transform for all-to-all Hamiltonians

**Source:** arXiv:2606.26090 - *Fast mixing of all-to-all quantum systems at high temperatures*  
**Asked by:** Thiago Bergamaschi (2026)  
**Provenance:** `2606.26090/sections/intro.tex`, ~line 233  
**Tractability:** 7/10 &nbsp;&nbsp; **Ten-page fit:** 9/10

### Verbatim TeX quote

```tex
\begin{align}
    \hat{\vA}(\omega):=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^\infty f_\sigma(t)\cdot e^{-i\omega t}\cdot e^{i\vH t}\vA e^{-i\vH t} \rd t
\end{align}
where $f_\sigma(t)$ is a Gaussian filter function, see \cref{section:prelim} for further background. These operators are the ``updates'' or transitions of the Lindbladian $\CL$ \eqref{eq:lind-eq-intro}, and in prior work for lattice systems, Lieb-Robinson bounds were used to argue that they can be written as a linear combination of Pauli operators whose norm decays with the distance of said operators to the support of $\vA$.

\begin{question}\label{question:ahat}
    Can one establish such a ``shell decomposition'' for $\hat{\vA}(\omega)$ in all-to-all systems?
\end{question}
```

### Restatement

For the CKG Lindbladian, the jump operators are the operator Fourier transform Ahat(omega) = (2 pi)^{-1/2} int f_sigma(t) e^{-i omega t} e^{iHt} A e^{-iHt} dt of a single-site operator A. On lattices, Lieb-Robinson bounds give a 'shell decomposition': Ahat(omega) = sum_r B_r with B_r supported in a ball of radius r around supp(A) and ||B_r|| decaying in r (and in omega). OPEN: establish an analogous shell decomposition for Ahat(omega) when H is an ALL-TO-ALL (dense / expander-graph) Hamiltonian, where no geometric Lieb-Robinson bound exists. Bergamaschi notes this is open even at high temperature and even allowing the Gaussian filter width sigma to depend on beta.

### Why it matters

Every existing proof of fast or rapid mixing for the CKG Lindbladian - 1D chains, weakly interacting fermions, high-temperature lattices - runs through quasi-locality of Ahat(omega). Its absence for dense Hamiltonians forces a lossy detour through an auxiliary generator K and a delicate Dirichlet-form comparison, which is the single most technical part of Bergamaschi's all-to-all paper and which caps the result at high temperature only. A clean shell decomposition would immediately simplify and strengthen that whole line, and is the identified prerequisite for attacking quantum spin glasses and SYK.

### Tractability reasoning

7 - This is a concrete, self-contained operator-analysis question: bound ||Ahat(omega) - E_S[Ahat(omega)]|| where E_S is a partial trace over the complement of a vertex subset S, for H a dense/all-to-all Hamiltonian. The right notion of 'shell' is a sparsity shell (number of sites touched) rather than a geometric ball, and the cluster-expansion bound for complex-time evolution already in the paper (||A_F(z)|| <= prod_{e in F} (e^{2|z| ||h_e||} - 1)) is exactly the sort of input needed. Combining it with a Gaussian-filter contour deformation to move from real to complex time is a plausible 10-page programme. Risk: it may be FALSE for all-to-all systems, in which case a counterexample (e.g. a dense Hamiltonian whose Ahat(omega) is genuinely global) would be an equally good 10-page result.

### Attack ideas

- Define 'shells' by sparsity (Pauli weight) rather than geometric radius, and prove decay via the cluster expansion for complex-time evolution already proved in the same paper
- Contour deformation / analytic continuation of the Gaussian filter into the strip |Im z| <= beta/4 to convert real-time (no LR bound) into complex-time (cluster expansion converges at high temperature)
- Combinatorial control of connected subgraphs of a dense graph via the Kotecky-Preiss / Mann-Helmuth cluster-expansion criterion for all-to-all interactions
- Bound the omega-tail and the spatial tail jointly by an interpolation, i.e. prove an L2(gamma(omega) d omega) shell bound rather than a uniform-in-omega one - the Dirichlet form only needs the weighted version
- Look for a counterexample among dense Hamiltonians with degenerate Bohr spectra (e.g. mean-field models where Ahat(omega) is a global collective operator by symmetry)

### Openness-check search terms

- `shell decomposition operator Fourier transform all-to-all Hamiltonian`
- `quasi-locality operator Fourier transform dense Hamiltonian Gibbs sampler`
- `Bergamaschi all-to-all fast mixing high temperature Ahat`
- `Lieb-Robinson free quasi-locality jump operators quantum Gibbs sampler`

---

## gibbs-mixing-9: Separate the entanglement-death temperature from the rapid-mixing temperature

**Source:** arXiv:2411.04885 - *Optimal quantum algorithm for Gibbs state preparation*  
**Asked by:** Cambyse Rouzé, Daniel Stilck França, Álvaro M. Alhambra (also asked in their arXiv:2403.12691) (2024)  
**Provenance:** `2411.04885/reply_PRL__blue_final.tex`, ~line 407  
**Tractability:** 7/10 &nbsp;&nbsp; **Ten-page fit:** 8/10

### Verbatim TeX quote

```tex
Crucially, the result of \cite{tang_efficient} makes use of the fact that high-temperature Gibbs states are separable, a phenomenon previously anticipated and known as ``sudden death of entanglement'' \cite{Sherman_2016}. It remains an intriguing  problem to show a separation between the temperature at which the Gibbs state becomes unentangled and that at which dissipative preparation becomes inefficient. Another open question is whether that sudden death of entanglement occurs for long-range Hamiltonians.
```

### Restatement

There are two temperature thresholds for a family of local Hamiltonians H on a lattice: beta_sep, below which the Gibbs state e^{-beta H}/Z is fully separable ('sudden death of entanglement', Bakshi-Liu-Moitra-Tang), and beta_mix, below which the CKG/Davies Gibbs sampler provably mixes rapidly. All current rapid-mixing proofs live in a regime contained in the separable regime, so they do not certify preparation of any entangled state. OPEN: exhibit a family of local Hamiltonians and a temperature range with beta_sep < beta < beta_mix, i.e. prove a strict separation between the entanglement-death temperature and the efficient-dissipative-preparation temperature. Secondary question in the same passage: does sudden death of entanglement occur at all for long-range Hamiltonians?

### Why it matters

This is the crux of whether quantum Gibbs sampling can give a genuine quantum advantage: if every provably rapidly-mixing regime is a separable regime, then a classical algorithm (Bakshi-Liu-Moitra-Tang's high-temperature sampler) can match it, and the whole rapid-mixing programme certifies nothing quantum. A single explicit family with a provable gap between the two thresholds - e.g. a model where separability provably fails at beta_0 while a Dobrushin/cluster-expansion rapid-mixing proof still runs at beta_0 - would settle it. It is a sharp-vs-loose threshold comparison with both sides given by explicit, improvable constants.

### Tractability reasoning

7 - Both thresholds are given by explicit constants that nobody has tried to optimise against each other for a single fixed model. The separability threshold of Bakshi-Liu-Moitra-Tang scales like beta <~ 1/(c d ||h||) with a large constant c; the rapid-mixing thresholds of Rouze-Stilck Franca-Alhambra and of the quantum Dobrushin condition scale the same way but with a different constant. A 10-page paper that (i) picks one concrete family (e.g. 1D or 2D transverse-field Ising, or a two-qubit-interaction model where entanglement of the Gibbs state can be certified exactly), (ii) computes an upper bound on beta_sep by exhibiting entanglement (PPT violation / entanglement witness), and (iii) pushes a rapid-mixing proof past that beta, is a realistic target. Note the recent 1D all-temperature results (2510.08533) may already imply the separation in 1D - verifying that carefully is itself a good short paper.

### Attack ideas

- Certify entanglement of the Gibbs state at an explicit beta by an entanglement witness / PPT violation on a small subsystem, then compare with the explicit beta of a rapid-mixing theorem for the same model
- Use the 1D all-temperature spectral gap of Bergamaschi-Chen (2510.08533) - in 1D the CKG sampler is gapped at ALL beta, so any beta at which a 1D Gibbs state is entangled already gives the separation for the fast-mixing (poly) version; the remaining work is the rapid (polylog) version
- Optimise the constants in the quantum Dobrushin condition (Bakshi et al.) against the separability threshold constants for a fixed lattice and fixed interaction
- For the long-range sub-question: study whether power-law Ising/Heisenberg Gibbs states have a size-independent separability temperature, using entanglement-of-formation lower bounds from long-range correlation decay
- Optimal-transport / de Finetti arguments to sharpen the separability threshold from above (making it easier to beat)

### Openness-check search terms

- `separation temperature separable Gibbs state rapid mixing quantum advantage`
- `sudden death of entanglement threshold Gibbs sampler efficient preparation`
- `entangled Gibbs states high temperature rapid mixing separation`
- `long-range Hamiltonian Gibbs state separability threshold`

---

## gibbs-mixing-10: Poly-depth Clifford dualities of commuting-Pauli models to classical Ising models

**Source:** arXiv:2508.00126 - *Efficient and simple Gibbs state preparation of the 2D toric code via duality to classical Ising chains*  
**Asked by:** Pablo Páez-Velasco, Niclas Schilling, Samuel O. Scalet, Frank Verstraete, Álvaro M. Alhambra (2025)  
**Provenance:** `2508.00126/PRL.tex`, ~line 513  
**Tractability:** 8/10 &nbsp;&nbsp; **Ten-page fit:** 9/10

### Verbatim TeX quote

```tex
While the procedure, described in more detail in \cref{sec:appendixtableaus}, provably diagonalizes every given input Hamiltonian by performing operations that correspond to gates on a tableau containing the Hamiltonian coefficients, the locality of the final Hamiltonian cannot be predetermined. However, with a suitable design of \cref{alg:gaussian}, we were able to identify patterns in the algorithmic output corresponding to the eight interaction models given in the left column of \cref{tab:diagonalizationresults}. Tracing back these patterns allowed us to empirically establish poly-depth dualities in the sense of \cref{def:dual} between the initial lattice models and well-understood interaction terms such as the 1D Ising model. This results in the following conjecture. 

\begin{conj}\label{conj:dualities}
The poly-depth dualities listed in \cref{tab:diagonalizationresults} hold in the sense of \cref{def:dual}.
\end{conj}
Our evidence consists of computing the output of the above algorithm for system sizes up to $L=90$ (2D models) or $L=20$ (3D models), which constitutes a proof for such systems sizes and leaves us with little doubt about its correctness in arbitrary sizes.
If the claimed structure of the output is correct, the polynomial asymptotic circuit size provably follows from runtime bounds on the algorithm.
However, we omit a formal proof that would involve a similar analysis to the one in the previous section, as it involves a separate tedious description for each model.
```

### Restatement

Paez-Velasco, Schilling, Scalet, Verstraete, Alhambra (et al.) prove, by an explicit poly-depth Clifford circuit, that the 2D toric code is dual to two decoupled classical 1D Ising chains for every system size, which yields an O(n^{3/2})-depth, beta-independent Gibbs sampler. A tableau-based Gaussian-elimination algorithm produces analogous poly-depth dualities for eight further commuting-Pauli lattice models (listed in their Table), verified computationally up to L=90 (2D) and L=20 (3D). CONJECTURE: those poly-depth dualities hold at all system sizes. Consequence (their Thm.): polynomial-time Gibbs sampling for all those models at every beta, except the 3D toric code where it holds for beta below some beta_0.

### Why it matters

The conjecture is the only thing standing between a computer-verified table and a theorem giving beta-independent efficient Gibbs samplers for a whole family of topologically ordered commuting-Pauli models - completely bypassing MLSI/spectral-gap machinery. Proving even one row of the table by an explicit circuit construction (the toric-code row is already proved and the proof is short) is a self-contained, finite, essentially combinatorial task. It also connects Gibbs-sampling complexity to the classification of commuting Pauli Hamiltonians up to Clifford circuits, which is an algebraic-geometry / module-theory question (Haah's polynomial formalism).

### Tractability reasoning

8 - The authors themselves say they 'expect [it] to be achievable by a proof analogous to the case of the toric code' and omit it only because it is tedious per-model. This is an ideal 10-page paper: take the models in the table one at a time, use Haah's polynomial (Laurent-module) formalism for translation-invariant commuting Pauli Hamiltonians to describe the tableau reduction algebraically, and prove the dualities uniformly in L. The 3D toric code row, with its critical beta_0 and the open question of whether the thermodynamic critical temperature coincides with the computational one, is a nice bonus target. Risk: mostly bookkeeping, low conceptual novelty - but the algebraic-geometry reformulation would give it teeth.

### Attack ideas

- Haah's polynomial formalism: represent translation-invariant commuting Pauli Hamiltonians as modules over the Laurent polynomial ring F_2[x^{+-1},y^{+-1},z^{+-1}]; poly-depth Clifford duality becomes an explicit Smith-normal-form / module-isomorphism statement, provable for all L at once
- Symplectic/Clifford tableau linear algebra over F_2 with translation structure: prove the Gaussian elimination pattern is eventually periodic in L, which upgrades finite verification to all L
- Algebraic geometry of the associated variety (Haah's 'algebraic set') to classify which commuting Pauli models are Clifford-dual to 1D Ising chains - a classification theorem would subsume all rows of the table
- For the 3D toric code row: compare the duality-implied computational threshold beta_0 with the known thermodynamic critical temperature of the 3D Z_2 gauge theory (Castelnovo-Chamon) - the paper explicitly flags that it is unclear whether they coincide
- Combinatorics of the tableau algorithm output: identify the invariant (e.g. a transfer-matrix / cellular-automaton rule) that governs the pattern, then prove it by induction on L

### Openness-check search terms

- `poly-depth duality commuting Pauli Hamiltonian classical Ising Gibbs sampling`
- `toric code duality classical Ising chains efficient Gibbs sampling conjecture`
- `Clifford circuit duality commuting Pauli models Gibbs state preparation`
- `Paez-Velasco Schilling Scalet Verstraete Alhambra duality conjecture`

---

## Corpus

25 arXiv TeX sources extracted (all yielded `.tex`; no PDF-only papers encountered):

- `2604.01192` - SEED - Quantum Gibbs Sampling in Infinite Dimensions (Becker, Rouze, Salzmann)
- `2604.01157` - SEED - Thermal Entanglement in 1D Bose gases (off-theme, retained for completeness)
- `2602.05912` - SEED - Thermal-Drift Sampling (weakly on-theme)
- `2602.05828` - SEED - Adjoints and Petz Recovery Maps (off-theme, retained for completeness)
- `2604.00306` - Localised Davies generators for unbounded operators
- `2607.21798` - Spectral Gap of the Davies Generator for the Mean-Field Heisenberg Model
- `2510.08533` - Quantum Spin Chains Thermalize at All Temperatures
- `2510.04954` - Rapid Mixing of Quantum Gibbs Samplers for Weakly-Interacting Quantum Systems
- `2510.03090` - Modified logarithmic Sobolev inequalities for CSS codes
- `2605.19640` - Modified logarithmic Sobolev inequalities for Abelian quantum double models
- `2411.04300` - Slow Mixing of Quantum Gibbs Samplers
- `2404.16780` - Rapid thermalization of dissipative many-body dynamics of commuting Hamiltonians
- `2403.12691` - Efficient thermalization and universal quantum computing with quantum Gibbs samplers
- `2601.16154` - Polynomial-time thermalization and Gibbs sampling from system-bath couplings
- `2606.26090` - Fast mixing of all-to-all quantum systems at high temperatures
- `2604.07214` - Quantum Gibbs sampling through the detectability lemma
- `2405.20322` - Quantum generalizations of Glauber and Metropolis dynamics
- `2411.04454` - Mixing time of quantum Gibbs sampling for random sparse Hamiltonians
- `2505.22816` - Towards Efficient Quantum Thermal State Preparation via Local Driving
- `2508.05703` - End-to-End Efficient Quantum Thermal and Ground State Preparation Made Simple
- `2510.08538` - A Structural Theory of Quantum Metastability
- `2606.28054` - Static features from mixing in short- and long-range Lindbladians
- `2411.04885` - Optimal quantum algorithm for Gibbs state preparation
- `2501.01412` - Polynomial Time Quantum Gibbs Sampling for the Fermi-Hubbard Model
- `2508.00126` - Efficient and simple Gibbs state preparation of the 2D toric code via duality

## Items harvested but NOT promoted (with reasons)

- **2604.07214** (detectability lemma), l.768: *"it would be very interesting to understand whether the detectability lemma can be used as a tool for analyzing the mixing times of Lindbladians"* - too diffuse to be a 10-page target; also flags "achieving the same spacetime-volume scaling for Lindbladian simulation as ... for Hamiltonian simulation remains a major open problem", which is simulation-theoretic rather than functional-inequality work.
- **2404.16780** (Kochanowski-Alhambra-Capel-Rouze), l.2125/2131: the 2D commuting Davies MLSI is only Omega(|Gamma|^{-1/2}) whereas Omega(1) is expected, and they ask to extend high-D results to geometrically-k-local Hamiltonians. Strong candidate; folded conceptually into gibbs-mixing-5/6 since the 2D-toric-code and Abelian-quantum-double instances have since been settled (2510.03090, 2605.19640) and the residual general-2D question is close to a research programme rather than a 10-page item.
- **2601.16154** (Rouze-Stilck Franca-Alhambra et al.), l.502: *"Interesting open problems are thus proving MLSI constants for quasi-local Lindbladians and seeing if a similar monotonicity result can be derived for the oscillator norm method."* - a 2026 independent restatement of gibbs-mixing-5; kept as corroboration rather than a separate entry.
- **2411.04454** (Ramkumar-Soleimanifar), l.478 and l.807: unbounded-degree sparse Hamiltonians, and unconditional fast mixing for SYK. The SYK item is attractive but is a large open problem (and was partly addressed by later work); the degree question was mostly answered in the same paper by the spectral-profile theorem.
- **2606.28054**, l.2364: *"We leave the question of the optimal decay exponent depending on parameters such as $D,v$ as an open problem."* - a second, narrower constant-improvement item from the same paper; overlaps heavily with gibbs-mixing-2 (both are driven by the same Lieb-Robinson overhead) so it is not double-counted.
- **2505.22816** and **2508.05703**: several "remains an open question" items about fixed-point error of approximate samplers. Real, but they are numerics-motivated engineering questions about a specific protocol rather than functional-inequality mathematics.
- **2510.08538** (quantum metastability), l.1952: *"The precise exponent $4\labs{\mathsf{A}}$ can likely be improved by multiplicative constants."* - a genuine improvable constant, but low stakes and thinly motivated on its own.

## Exclusion compliance

None of the ten entries is the quantum PCP conjecture, SIC-POVM existence, NPT bound entanglement, a monolithic "big problem" (Holevo additivity, QMA vs QCMA, MIP*, quantum Max-Cut UGC), or cryptography/security adjacent. Entry 9 touches quantum *advantage* for Gibbs sampling but as a concrete two-threshold comparison, not as a complexity-class separation.