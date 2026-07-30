# Open problems and conjectures: Lieb-Robinson bounds, locality, open & long-range dynamics

Harvested from tex source of 29 arXiv papers (2023-2026) downloaded into `campaign/literature/lieb-robinson/<arxiv_id>/`.
Every `statement_quote` below is copy-pasted verbatim from a downloaded `.tex` file and machine-verified against it.

Machine-readable version: `open_problems.json`.

## Summary table

| id | one-line | source | year | tract. | 10-pg fit |
|---|---|---|---|---|---|
| `lieb-robinson-1` | Frobenius light cone: is the linear/algebraic threshold alpha_c = d+1 in d>=2? | [2303.07386](https://arxiv.org/abs/2303.07386) | 2023 | 6 | 9 |
| `lieb-robinson-2` | Bose-Hubbard: do all moments obey <n_x^p>_t <~ t^d (=> near-ballistic LR velocity)? | [2511.07558](https://arxiv.org/abs/2511.07558) | 2025 | 7 | 8 |
| `lieb-robinson-3` | Non-Markovian LR: linear light cone for memory kernels ~ t^{-alpha}, alpha in (0,1)? | [2410.15481](https://arxiv.org/abs/2410.15481) | 2024 | 6 | 8 |
| `lieb-robinson-4` | High-T Gibbs clustering with |X|^n|Y|^n (not exp(|X|+|Y|)) prefactor for short-range interactions | [2310.09182](https://arxiv.org/abs/2310.09182) | 2023 | 7 | 9 |
| `lieb-robinson-5` | Quantum Dobrushin: is alpha_c = 2 the no-phase-transition threshold for 1D long-range quantum chains? | [2403.11431](https://arxiv.org/abs/2403.11431) | 2024 | 4 | 6 |
| `lieb-robinson-6` | Sharp clustering prefactor |X||Y| J(R) instead of R^2 J(R) for small regions | [2403.11431](https://arxiv.org/abs/2403.11431) | 2024 | 7 | 9 |
| `lieb-robinson-7` | Do enhanced commuting-Hamiltonian LR bounds survive approximate commutativity? | [2411.19241](https://arxiv.org/abs/2411.19241) | 2024 | 7 | 9 |
| `lieb-robinson-8` | Can autocorrelations decay as exp(-t^2)? (lower bound on relaxation) | [2303.07386](https://arxiv.org/abs/2303.07386) | 2023 | 5 | 8 |
| `lieb-robinson-9` | Microscopic vs macroscopic power-law thresholds for bosons: 2d+1 or d+1? | [2310.14896](https://arxiv.org/abs/2310.14896) | 2023 | 5 | 7 |

---

## `lieb-robinson-1` — Frobenius light cone: is the linear/algebraic threshold alpha_c = d+1 in d>=2?

**Asked by:** Chi-Fang (Anthony) Chen, Andrew Lucas, Chao Yin (review 'Speed limits and locality in many-body quantum dynamics', Rep. Prog. Phys.), 2023  
**Source:** arXiv:2303.07386 — `campaign/literature/lieb-robinson/2303.07386/main_ACv1.tex`, ~line 2405

**Verbatim tex quote:**

```tex
Concretely, we see the transition to the algebraic light cone $(\alpha =2)$ is distinct from the Lieb-Robinson bounds $(\alpha= 3)$. In higher-dimension ($d\ge 2$), the critical value for this transition remains unknown, but is conjectured to be $d+1$.
```

<details><summary>Corroborating quote (arXiv:2303.07386, ~line 2392)</summary>

```tex
So far, the algebraic-to-linear transition is known in 1d~\cite{Chen2021OptimalFL} at exactly $\alpha = 1+1$, but the higher dimensional case remains open with a conjectured value $\alpha = d+1$.
```
</details>

<details><summary>Corroborating quote (arXiv:2303.07386, ~line 2710)</summary>

```tex
(\emph{8}) The linear-to-algebraic transition in the Frobenius light cone for power-law interactions (Section~\ref{sec:power-law}) remains open for $d\ge 2$ dimensions.
```
</details>

**Precise restatement.** For a spin system on Z^d with two-body couplings obeying |h_{xy}| <= |x-y|^{-alpha}, consider the *Frobenius* (normalised-Hilbert-Schmidt / average-case) light cone, i.e. the shape of the region in which ||[A_0, B_r]||_F can be Omega(1). In d=1 the transition from an algebraic light cone (t ~ r^{alpha-1}) to a linear light cone (t ~ r/log r) is known to occur exactly at alpha = 2 = d+1 (Chen-Lucas, 'Optimal Frobenius light cone'). CONJECTURE: in every dimension d >= 2 the same transition occurs at the critical exponent alpha_c = d+1. Concretely: (a) for alpha > d+1 prove ||[A_0,B_r]||_F >= delta forces |t| >= c(delta) r / polylog(r); (b) for d < alpha < d+1 exhibit a protocol achieving an algebraic Frobenius light cone t ~ r^{alpha-d}. Note the Frobenius threshold d+1 is strictly smaller than the operator-norm Lieb-Robinson threshold 2d+1, so this is an average-case-vs-worst-case separation statement, not a restatement of the known spectral-norm phase diagram.

**Why it matters.** The operator-norm power-law phase diagram (Foss-Feig et al., Tran et al., Chen-Lucas, Kuwahara-Saito) is completely classified with matching protocols; the Frobenius/average-case diagram is the last unclassified piece of the power-law locality picture and is the one that actually governs typical-state dynamics, hence what quantum simulators, Gibbs samplers and dissipative state-preparation protocols see. Settling even one direction in d=2 would close the headline gap flagged as item (8) in the standard review of the field. It is a pure exponent-threshold statement with an explicit conjectured constant - the archetype of an improvable-constant result.

**Tractability (6/10).** the upper-bound direction (alpha > d+1 implies near-linear Frobenius cone) is a many-body-quantum-walk / operator-hopping argument that in d=1 fit in a few pages; the obstruction in d>=2 is that the 1d proof uses a total-ordering of sites to sum path weights. A clean combinatorial replacement (e.g. summing over monotone lattice paths, or a fractional-Sobolev / Hardy-Littlewood-Sobolev estimate on the hopping kernel |x-y|^{-alpha} whose critical exponent is exactly d+1) is plausible in 10 pages. The matching protocol side for alpha slightly below d+1 is easier: adapt the d=1 Frobenius protocol dimension by dimension.

**Ten-page fit:** 9/10

**Attack ideas.**

- Functional inequalities: the exponent d+1 is exactly the critical exponent for which the hopping kernel |x|^{-alpha} on Z^d has a finite first moment; recast the many-body quantum walk as an L^2 flow and apply a Hardy-Littlewood-Sobolev / fractional-Sobolev inequality whose sharp constant reproduces alpha_c = d+1.
- Optimal transport: treat the Frobenius weight distribution of A(t) over Pauli strings as a probability measure on Z^d and bound the Wasserstein-1 growth rate; the linear light cone is a statement that d/dt W_1 is bounded, and long-range tails contribute a convergent integral precisely when alpha > d+1.
- Combinatorics of lattice paths: replace the 1d ordering argument by counting self-avoiding/monotone paths with power-law weights in d dimensions; generating-function or transfer-operator methods on the d-dimensional path algebra.
- Random matrix theory / free probability: the Frobenius growth of A(t) is an average over a random-walk-like process; concentration for sums of free random variables gives the typical-case rather than worst-case velocity.
- Second-quantised / single-particle reduction: prove the d>=2 single-particle power-law quantum walk bound with sharp exponent first (Prop. 'Single particle quantum walk with power-law interactions' in the review) and then bootstrap to many-body via the operator-Hilbert-space embedding.

**Openness-check search terms:** `Frobenius light cone power-law d dimensions`; `optimal Frobenius light cone higher dimensions alpha = d+1`; `average-case Lieb-Robinson bound power law exponent threshold`; `algebraic to linear transition Frobenius norm operator growth`

---

## `lieb-robinson-2` — Bose-Hubbard: do all moments obey <n_x^p>_t <~ t^d (=> near-ballistic LR velocity)?

**Asked by:** Tomotaka Kuwahara, Marius Lemm, Carla Rubiliani ('A ballistic upper bound on the accumulation of bosonic on-site energies'), 2025  
**Source:** arXiv:2511.07558 — `campaign/literature/lieb-robinson/2511.07558/bosoncorrelation.tex`, ~line 393

**Verbatim tex quote:**

```tex
If an improved $t$-scaling persists for higher moments of $n_x$, then this would have powerful implications for the Lieb-Robinson velocity of Bose-Hubbard Hamiltonians for controlled-density initial states in translation-invariant  settings.
```

<details><summary>Corroborating quote (arXiv:2511.07558, ~line 401)</summary>

```tex
We emphasize that it is presently not clear under what circumstances one would physically expected a bound such as $\qmexp{n_x^p}_t\lesssim t^d$ for all moments.
```
</details>

<details><summary>Corroborating quote (arXiv:2511.07558, ~line 404)</summary>

```tex
Finally, another interesting open question is whether the bound on the second moment proved here extends to non-translation-invariant settings.
```
</details>

<details><summary>Corroborating quote (arXiv:2511.07558, ~line 273)</summary>

```tex
It would be extremely interesting to extend an improvement of the form \eqref{improve sclaing} to higher moments, as this  
 would improve the time scaling of the Lieb-Robinson velocity $\sim t^{d-1}$ found in \cite{KVS} and would thus shed light on the open question of when information acceleration can occur in bosonic systems.
```
</details>

**Precise restatement.** Let H be a Bose-Hubbard Hamiltonian on a discrete torus in Z^d, translation-invariant, with initial state of controlled density. Kuwahara-Vu-Saito prove a Lieb-Robinson bound with time-dependent velocity v(t) ~ t^{d-1}; the bottleneck is the bound <n_x^p>_t <~ t^{pd} on local boson-number moments. This paper proves the improvement <n_x^2>_t <~ t^d (p=2). OPEN: does <n_x^p>_t <~ t^d (i.e. p-independent exponent d, not pd) hold for all p >= 1? If yes, Markov's inequality truncates local occupation at q ~ t^{eps} for arbitrarily small eps, yielding v(t) ~ t^{eps} - essentially ballistic - and thereby proving that lattice bosons at controlled density do NOT exhibit information acceleration. Sub-question flagged by the same authors: does even the p=2 bound survive without translation invariance?

**Why it matters.** This is *the* remaining quantitative gap in the Bose-Hubbard Lieb-Robinson programme: the community currently cannot decide whether the physically expected ballistic light cone or the provable super-ballistic v ~ t^{d-1} is correct for finite-density bosonic lattices. Bosonic modes appear in essentially every near-term hardware platform, and a ballistic LR velocity for Bose-Hubbard would immediately tighten digital-simulation gate-count bounds, bosonic Gibbs-sampler mixing estimates, and area-law/clustering results for bosons. Even the p=3 case, or the non-translation-invariant p=2 case, is a self-contained publishable increment.

**Tractability (7/10).** the authors supply the exact mechanism: the p=2 case works because local on-site energy is a particle-particle correlation that is approximately closed under commutators, giving a *quartic* ASTLO with a recursive structure. Extending to p=3 requires a sextic ASTLO and one new closure lemma; this is a concrete, bounded technical task well suited to ~10 pages. The non-translation-invariant p=2 extension is arguably easier and is explicitly flagged.

**Ten-page fit:** 8/10

**Attack ideas.**

- ASTLO (adiabatic space-time localisation observables) of order 2p, i.e. degree-2p polynomials in a*, a, with an algebraic closure lemma showing the commutator with H stays inside the span of lower-order ASTLOs - essentially a filtration/associated-graded argument on the CCR algebra.
- Representation theory / Wick ordering: organise the 2p-th order ASTLO by Young diagrams of the symmetric group acting on the p creation labels; the recursive inequality then becomes a statement about a partial order on partitions.
- Differential inequalities / semiclassical commutator expansions with t and distance as large parameters (Sigal-Soffer propagation observables, Bony-Faupin-Sigal); the induction is over both moment order p (upward) and length scale (downward).
- Functional inequalities: a Gagliardo-Nirenberg-type interpolation between the known <n_x>_t and <n_x^2>_t bounds might yield <n_x^p>_t <~ t^{d(2-2/p)} - already strictly better than t^{pd} and enough to lower the LR velocity exponent below d-1.
- Probabilistic route: interpret <n_x^p>_t as the p-th moment of an occupation random variable and prove a sub-exponential concentration (Bernstein/Bennett) statement directly rather than moment by moment.

**Openness-check search terms:** `Bose-Hubbard higher moments local particle number ballistic bound`; `Lieb-Robinson velocity Bose-Hubbard bounded density t^{d-1}`; `information acceleration bosonic lattice systems`; `ASTLO quartic higher moments boson accumulation`

---

## `lieb-robinson-3` — Non-Markovian LR: linear light cone for memory kernels ~ t^{-alpha}, alpha in (0,1)?

**Asked by:** Rahul Trivedi, Xiehang Yu, Mark Rudner ('A Lieb-Robinson bound for open quantum systems with memory'), 2024  
**Source:** arXiv:2410.15481 — `campaign/literature/lieb-robinson/2410.15481/main.tex`, ~line 375

**Verbatim tex quote:**

```tex
The first open question is to more sharply understand propagation of information in non-Markovian models where the kernels decay slowly and algebraically and thus have an infinite total variation (e.g., if the kernels $\sim t^{-\alpha}$ for $\alpha \in (0, 1)$). These models are time-local in the sense that the memory kernels go to 0 at large time differences, albeit slowly. Our analysis does not conclusively provide an answer to the existence of a linear light cone for these models.
```

**Precise restatement.** Consider a lattice of spins each coupled to its own bosonic bath, with the reduced dynamics described by a time-non-local (memory-kernel) master equation whose kernel K(t) decays as t^{-alpha}. Trivedi-Yu-Rudner prove a Lieb-Robinson bound with a linear light cone under the assumption that the memory kernel has finite total variation, i.e. ||K||_{L^1} < infinity (which forces alpha > 1). OPEN: for alpha in (0,1), where ||K||_{L^1} = infinity but K(t) -> 0, does a linear light cone still hold, or does the light cone open up (e.g. becoming t ~ r^{alpha} or logarithmic)? Determine the critical memory exponent alpha_c separating linear from super-linear light cones for non-Markovian spatially-local open dynamics, and in the combined case where the *spatial* interaction also decays as a power law r^{-beta}, determine the joint (alpha, beta) phase diagram.

**Why it matters.** Every existing open-system Lieb-Robinson bound (Poulin; Kliesch et al.; Barthel-Kliesch; Sweke et al.) assumes Markovianity. Real hardware baths (1/f noise, Ohmic and sub-Ohmic spectral densities) are precisely the alpha < 1 regime, so this determines whether locality-based error bounds for analog quantum simulators and dissipative state preparation apply at all in the physically relevant noise regime. A memory-exponent threshold is directly analogous to the spatial power-law threshold alpha = 2d+1, so the answer is likely a clean number - exactly the kind of quantitative locality statement that seeds follow-on work.

**Tractability (6/10).** the Dyson-series/Volterra-kernel machinery is already set up in the paper; the whole difficulty is that the geometric-series resummation used to close the bound diverges when ||K||_1 = infinity. Replacing it by a renewal-theory / fractional-calculus resummation (Mittag-Leffler functions are the natural resolvent for a t^{-alpha} kernel) is a well-defined 10-page task, and the resulting light-cone shape would come out of the asymptotics of E_{1-alpha}. Risk: the answer may be model-dependent, in which case a counterexample construction (a solvable star-to-chain model with sub-Ohmic bath) is the deliverable instead.

**Ten-page fit:** 8/10

**Attack ideas.**

- Fractional calculus / renewal theory: a t^{-alpha} memory kernel makes the Volterra equation a fractional differential equation; the resolvent is a Mittag-Leffler function E_{1-alpha}, whose asymptotics directly give the light-cone shape. Replace the geometric resummation by a Tauberian argument on the Laplace transform hat K(s) ~ s^{alpha-1}.
- Star-to-chain / chain-mapping: an explicit sub-Ohmic (alpha < 1) bath mapped to a semi-infinite chain becomes a *Hamiltonian* long-range problem, so import the known spatial power-law LR phase diagram through the mapping and read off the memory-exponent threshold.
- Optimal transport on the (space x memory-time) product lattice: treat memory depth as an extra dimension and apply the standard higher-dimensional linear-light-cone machinery to the enlarged geometry.
- Counterexample engineering: adapt the Eisert-Gross supersonic-propagation construction to a non-Markovian setting, using a heavy-tailed kernel to store and later release information, to establish a lower bound on alpha_c.
- Combinatorics of nested time-ordered integrals: the Dyson expansion for a memory kernel yields weighted simplex integrals; bounding these by Beta-function identities (rather than by ||K||_1^n) may already close the gap for alpha close to 1.

**Openness-check search terms:** `non-Markovian Lieb-Robinson bound algebraic memory kernel`; `light cone infinite total variation memory kernel open quantum system`; `sub-Ohmic bath locality many-body light cone`; `memory exponent threshold linear light cone non-Markovian lattice`

---

## `lieb-robinson-4` — High-T Gibbs clustering with |X|^n|Y|^n (not exp(|X|+|Y|)) prefactor for short-range interactions

**Asked by:** Angela Capel, Massimo Moscolari, Stefan Teufel, Tom Wessel ('From decay of correlations to locality and stability of the Gibbs state'), 2023  
**Source:** arXiv:2310.09182 — `campaign/literature/lieb-robinson/2310.09182/DC-LPPL-LI.tex`, ~line 1026

**Verbatim tex quote:**

```tex
\begin{conjecture}
    \label{conj:DC}
    Let~\(C_\interaction\), \(b>0\) and \(\nu\in \N\), then there exists \(\beta^*\), \(C_\DC\), \(c_\DC>0\) and \(n\in \N\) such that the following holds:
    Let~\(\Psi\) be an interaction on~\(\Z^\nu\) such that \(\norm{\Psi}\sr{b}<C_\interaction\).
    Then, for every \(\beta<\beta^*\) and \(\Lambda \Subset \Z^\nu\), the Gibbs state~\(\rho^{\Lambda}_\beta\) satisfies decay of correlations in the sense of Definition~\ref{def:decay-of-correlations} with constants such that
    \begin{equation*}
        \Cov_{\rho^\Lambda_\beta}(X;Y)
        \leq
        C_\DC
        \, \abs{X}^n
        \, \abs{Y}^n
        \, \e^{-c_\DC \dist{X,Y}}
    \end{equation*}
    for all \(X\), \(Y \subset \Lambda\).
\end{conjecture}
```

<details><summary>Corroborating quote (arXiv:2310.09182, ~line 1094)</summary>

```tex
Conjecture~\ref{conj:DC} is known to be true for finite-range interactions, as it has been shown in~\cite{KGK2014}, which is also one of the very few previous results on LPPL and local indistinguishability for finite-range interactions.
```
</details>

<details><summary>Corroborating quote (arXiv:2310.09182, ~line 1108)</summary>

```tex
Theorem~3.2 in~\cite{FU2015} implies Conjecture~\ref{conj:DC}.
            However, after finishing this manuscript, it was pointed out to us~\cite{Bluhm2024} that the proof presented in~\cite{FU2015} only proves a scaling \(\exp\paren{\abs{X}+\abs{Y}}\)~\cite{FU2024} instead of the claimed~\(\abs{X}\,\abs{Y}\).
```
</details>

**Precise restatement.** For interactions Psi on Z^nu with *exponentially decaying* (short-range, ||Psi||_b < C) rather than strictly finite range, conjecture that at sufficiently high temperature (beta < beta*, with beta* depending only on nu, b, C) the finite-volume Gibbs states satisfy uniform exponential decay of correlations with a prefactor that is only POLYNOMIAL in the region sizes: Cov(X;Y) <= C |X|^n |Y|^n exp(-c dist(X,Y)). The finite-range case is Kliesch-Gogolin-Kastoryano-Riera-Eisert (2014). The claimed proof for short-range interactions in Frohlich-Ueltschi is now known to give only the useless prefactor exp(|X|+|Y|). Task: replace exp(|X|+|Y|) by |X|^n |Y|^n for exponentially decaying interactions. By the authors' Theorems, this immediately yields uniform local-perturbations-perturb-locally (LPPL) and local indistinguishability for such Gibbs states.

**Why it matters.** The gap is purely a *prefactor* gap - exp(|X|+|Y|) vs |X|^n |Y|^n - yet it is the only thing blocking stability and local-indistinguishability of high-temperature Gibbs states from being known for the natural class of exponentially-decaying interactions (as opposed to strictly finite-range). Those two properties are the input assumptions of essentially all modern Gibbs-sampler mixing-time and Gibbs-state-learning arguments, so closing it upgrades a whole downstream literature from 'finite-range' to 'short-range' at zero cost to the consumers. This is the single most surgically-scoped item in this list.

**Tractability (7/10).** the finite-range proof is a cluster/polymer expansion; the obstruction for exponential tails is that the naive polymer weight picks up a factor per site of X and Y. Standard remedies exist (Kotecky-Preiss criterion with a tuned weight, or a coarse-graining that absorbs the tails into an effective finite-range interaction on blocks of size log(1/eps)). The risk is that beta* degrades; but beta* is allowed to depend on b and C, so that is permitted. A careful 10-page cluster-expansion argument looks like a realistic complete solution.

**Ten-page fit:** 9/10

**Attack ideas.**

- Cluster/polymer expansion with Kotecky-Preiss convergence criterion, using a weight function that charges the exponential tail geometrically so that connected clusters touching X contribute |X| rather than 2^{|X|}.
- Quantum belief propagation (Hastings; Kim; Kuwahara et al.) to interpolate the interaction from finite-range to exponentially-decaying, tracking the prefactor through the interpolation rather than through the covariance directly.
- Complex-analytic / Lee-Yang: prove a zero-free strip for Z_{beta+iz} with |z| <= Delta = Omega(1) via Barvinok-Patel-Regts interpolation, then read off exponential clustering with polynomial prefactor from the analyticity (this route is explicitly suggested in the neighbouring Kimura-Kuwahara paper).
- Coarse-graining / renormalisation: block the lattice at scale L ~ (1/b) log(|X||Y|), turning the exponentially-decaying interaction into a finite-range one up to error exp(-bL), and apply KGK2014 on blocks; the polynomial prefactor then comes from the block count.
- Combinatorics of connected subgraphs: sharp counting bounds for connected subsets of Z^nu containing a fixed set X (Penrose-tree / Cayley-formula estimates) to control the entropy factor.

**Openness-check search terms:** `high temperature Gibbs state exponential decay of correlations short-range interactions polynomial prefactor`; `Kliesch Gogolin Kastoryano Riera Eisert locality of temperature short range`; `local indistinguishability Gibbs state exponentially decaying interaction`; `Frohlich Ueltschi decay of correlations prefactor |X||Y|`

---

## `lieb-robinson-5` — Quantum Dobrushin: is alpha_c = 2 the no-phase-transition threshold for 1D long-range quantum chains?

**Asked by:** Yusuke Kimura, Tomotaka Kuwahara ('Clustering theorem in 1D long-range interacting systems at arbitrary temperatures'), 2024  
**Source:** arXiv:2403.11431 — `campaign/literature/lieb-robinson/2403.11431/manuscript_revision3.tex`, ~line 2134

**Verbatim tex quote:**

```tex
We speculate that the critical condition for the power-law decay rate $\alpha$ might also be $2$ in quantum scenarios, yet this remains a significant open question.
```

<details><summary>Corroborating quote (arXiv:2403.11431, ~line 2133)</summary>

```tex
So far, there are no quantum analogs to the classical no-go theorem~\cite{Dobrushin1973} for the phase transition in long-range interacting systems.
```
</details>

<details><summary>Corroborating quote (arXiv:2403.11431, ~line 2131)</summary>

```tex
The current clustering theorem does not exclude the possibility of a phase transition in systems with power-law decaying interaction since the correlation decay is polynomial in both critical and non-critical phases. A zero-free region for $|z| \le \Delta=\Omega(1)$ leads to the partition function's analyticity in the thermodynamic limit, suggesting the absence of phase transition in long-range interacting systems.
```
</details>

**Precise restatement.** Classical no-go theorem (Dobrushin 1968/1973, Ruelle): a one-dimensional classical lattice system with pair interactions decaying as r^{-alpha} has no phase transition at any positive temperature when alpha > 2. CONJECTURE (Kimura-Kuwahara): the same threshold alpha_c = 2 holds for 1D *quantum* spin chains, i.e. for alpha > 2 the free energy of a 1D long-range quantum spin chain is analytic in beta throughout (0, infinity) and correlations cluster non-critically at every temperature. Concrete quantitative route proposed by the authors: establish a zero-free region Z_{beta + iz} != 0 for all |z| <= Delta with Delta = Omega(1), which by Harrow-Mehraban-Soleimanifar implies exponential clustering and analyticity. Sub-problem also open: improve the current clustering rate exp(-Omega(sqrt(R_beta))) for exponentially decaying interactions to genuine exponential decay exp(-Omega(R)).

**Why it matters.** 1D long-range quantum spin chains (trapped ions, Rydberg arrays, cavity-QED) are the workhorse experimental platform, and whether they can have a finite-temperature transition at a given alpha determines whether polynomial-time classical simulation / Gibbs sampling is possible there. The classical answer has been known for 50+ years and the quantum answer is completely open, which is unusual and makes it a clean, well-motivated target with a stated conjectured constant (alpha_c = 2). Kimura-Kuwahara already proved clustering for all alpha at all temperatures; the remaining step is upgrading polynomial to exponential clustering / analyticity in a window.

**Tractability (4/10).** the full conjecture (a quantum Dobrushin theorem) is hard and probably not a 10-page result. But the authors hand over a bootstrapping *strategy*: use the existing loose clustering theorem to establish a zero-free region and then re-apply Harrow-Mehraban-Soleimanifar. Executing that bootstrap for the sub-case of exponentially decaying (kappa=1) interactions - which is the case they explicitly say their result is 'far from optimal' for - is a plausible 10-page deliverable and would be a genuine advance, without needing the full alpha=2 threshold.

**Ten-page fit:** 6/10

**Attack ideas.**

- Polynomial-interpolation / zero-free-region method (Barvinok; Patel-Regts; Harrow-Mehraban-Soleimanifar) bootstrapped from the existing loose clustering bound - the authors' own suggested route.
- Lee-Yang / Asano-Ruelle contraction adapted to non-commuting local terms via a Trotterised polymer representation.
- Quantum belief propagation as a quasi-local conditional expectation, combined with a Dobrushin-Shlosman uniqueness condition on the resulting effective classical field.
- Transfer-operator / renormalisation-group hierarchical approximation (Dyson hierarchical model) to isolate exactly where alpha = 2 enters: it is the exponent at which sum_r r * r^{-alpha} diverges, i.e. the interaction energy across a cut stops being O(1).
- Reflection positivity / infrared bounds to produce a matching *lower* bound (existence of a transition for alpha < 2) so that the threshold is sandwiched.

**Openness-check search terms:** `quantum Dobrushin no-go theorem one dimensional long-range phase transition`; `1D quantum spin chain power law alpha > 2 no phase transition`; `zero-free region partition function long-range quantum spin chain`; `absence of finite temperature phase transition long-range quantum 1D`

---

## `lieb-robinson-6` — Sharp clustering prefactor |X||Y| J(R) instead of R^2 J(R) for small regions

**Asked by:** Yusuke Kimura, Tomotaka Kuwahara ('Clustering theorem in 1D long-range interacting systems at arbitrary temperatures'), 2024  
**Source:** arXiv:2403.11431 — `campaign/literature/lieb-robinson/2403.11431/manuscript_revision3.tex`, ~line 571

**Verbatim tex quote:**

```tex
In this context, the optimal clustering theorem for such $|X|$ and $|Y|$ remains open, even for power-law interaction decays.
```

<details><summary>Corroborating quote (arXiv:2403.11431, ~line 566)</summary>

```tex
On the other hand, when there exist small positive constants $n_1$ and $n_2$, such that $|X|\le n_1$ and $|Y|\le n_2$ hold, the upper bound may be improved to the following form: 
\begin{align}
&\Cor_{\rho_\beta}(O_X,O_Y)  \lesssim \norm{V_{X,Y}(\Lambda)} \propto |X| \cdot |Y| \bar{J}(R) . 
\end{align}
At this stage, our current analyses cannot be straightforwardly extended to derive this upper bound.
```
</details>

**Precise restatement.** For a 1D quantum spin chain with pair interactions of strength bar J(r) (e.g. r^{-alpha}) at inverse temperature beta, Kimura-Kuwahara prove a clustering theorem Cor_{rho_beta}(O_X, O_Y) <~ R^2 bar J(R), which they argue is qualitatively optimal in the limit |X|, |Y| -> infinity because the interaction energy across the cut is itself of that order. OPEN: for *bounded* regions |X| <= n_1, |Y| <= n_2 (in particular single sites), prove the sharp bound Cor_{rho_beta}(O_X, O_Y) <~ |X| |Y| bar J(R), i.e. remove the R^2 volume factor and replace it by the region sizes. This is a factor R^2/(|X||Y|) improvement in the constant/prefactor and is expected to be tight, matching the trivial lower bound from the direct interaction term ||V_{X,Y}||.

**Why it matters.** Single-site and small-region correlation decay is what actually enters (i) area-law/MPO-approximation arguments for 1D long-range Gibbs states, (ii) the sample complexity of Hamiltonian learning from thermal states, and (iii) mixing-time bounds for long-range Gibbs samplers, where an R^2 prefactor propagates into a polynomial overhead. The gap is explicitly flagged as loose by the authors, the conjectured sharp form is written down, and the matching lower bound is trivial - a textbook 'improvable constant' target where the answer is already known and only the proof is missing.

**Tractability (7/10).** the loss of the R^2 factor comes from the block-decomposition in the quantum-belief-propagation step, where the whole interval between X and Y is treated as a single interacting region. A localised version - e.g. conditioning on the boundary algebra of X and Y only, or a multi-scale/Kadanoff decomposition with geometrically growing blocks - plausibly recovers |X||Y| without touching the rest of the argument. Ten pages of careful re-bookkeeping is a realistic scope.

**Ten-page fit:** 9/10

**Attack ideas.**

- Multi-scale block decomposition with geometrically growing block sizes so that the volume factor telescopes into a boundary factor - a Kadanoff/Calderon-Zygmund decomposition of the interaction.
- Conditional-expectation / Petz-recovery viewpoint: bound Cov(X;Y) by the recoverability error of rho_beta on the region between X and Y, and use conditional-mutual-information subadditivity to make the prefactor extensive in |X|,|Y| only.
- Functional inequalities: a modified logarithmic-Sobolev or Poincare inequality for the quantum belief-propagation semigroup would give a covariance bound whose prefactor is the *support size* of the observables, which is exactly the desired |X||Y|.
- Duhamel / interpolation in the coupling V_{X,Y}: expand the Gibbs state to first order in the direct X-Y interaction and show the remainder is higher order in bar J(R), which is precisely the conjectured form.
- Cluster expansion with per-site activity: rewrite the correlation as a sum over connected polymers linking X and Y; the number of polymers touching X grows like |X| rather than R when the activity is charged per site.

**Openness-check search terms:** `optimal clustering theorem long-range quantum Gibbs state small regions`; `correlation decay bound |X||Y| J(R) power law interaction thermal state`; `sharp clustering prefactor 1D long-range Gibbs state`; `Kimura Kuwahara clustering theorem improvement`

---

## `lieb-robinson-7` — Do enhanced commuting-Hamiltonian LR bounds survive approximate commutativity?

**Asked by:** Marius Lemm, Tom Wessel ('Enhanced Lieb-Robinson bounds for commuting long-range interactions'), 2024  
**Source:** arXiv:2411.19241 — `campaign/literature/lieb-robinson/2411.19241/LR-bounds-commuting-Hamiltonian.tex`, ~line 2472

**Verbatim tex quote:**

```tex
Finally, it would be interesting to probe the robustness of the methods by assuming only power-law decay of the commutators, in the spirit of~\cite{PHKM2010} and~\cite{HHKL2021}, which treated such a question for finite-range and short-range interactions, respectively.
```

<details><summary>Corroborating quote (arXiv:2411.19241, ~line 2470)</summary>

```tex
The results also imply that commuting long-range Hamiltonians with \(\alpha>1\) have anomalously slow dynamics and could therefore provide simple test beds for mathematical physics conjectures surrounding many-body localization~\cite{AABS2019}.
```
</details>

**Precise restatement.** Lemm-Wessel prove that a long-range Hamiltonian H = sum_Z Phi(Z) whose terms MUTUALLY COMMUTE, with ||Phi(Z)|| decaying as a power law with exponent alpha, obeys a Lieb-Robinson bound that is qualitatively stronger than the general long-range bound: the light cone is much narrower and, for alpha > 1, the dynamics is anomalously slow. Their proof uses exact commutativity [Phi(Z), Phi(Z')] = 0. OPEN: does the enhancement survive if commutativity is only APPROXIMATE, i.e. if ||[Phi(Z), Phi(Z')]|| <= epsilon * ||Phi(Z)|| ||Phi(Z')|| * dist(Z,Z')^{-gamma} for some gamma? Determine the (alpha, gamma) region and the epsilon-dependence for which the enhanced light cone persists, interpolating between the enhanced commuting bound and the generic long-range bound. Compare Premont-Schwarz-Hamma-Klich-Markopoulou (finite range) and Haah-Hastings-Kothari-Low (short range), which did the analogous perturbation analysis in their settings.

**Why it matters.** The commuting-Hamiltonian enhancement is directly about quantum LDPC and long-range stabilizer codes, where the Hamiltonian is a sum of commuting checks; the enhanced bound gives sharper limits on entanglement generation rate and on quantum messaging through such codes. But real code Hamiltonians are perturbed (gauge terms, coherent errors, non-commuting logical operations), so an approximate-commutativity version is what a code-theoretic application actually needs. It also connects to MBL test beds, which the authors flag. Perturbative-stability-of-a-locality-bound is a compact, self-contained result type.

**Tractability (7/10).** the target theorem and the two precedent papers are named, and the proof strategy is clear: track the commutator defect as an extra vertex weight in the interaction-picture / Duhamel expansion. The main risk is a proliferation of terms; a clean bookkeeping via a two-parameter (alpha, gamma) weighted norm on the interaction space would resolve it. This is a well-scoped 10-page increment with a definite answer.

**Ten-page fit:** 9/10

**Attack ideas.**

- Two-parameter weighted interaction norms (F-functions in the Nachtergaele-Sims sense) that separately charge the interaction decay alpha and the commutator-defect decay gamma; the theorem then becomes convolution-stability of the product weight.
- Interaction-picture / Duhamel expansion with the commuting part as the free dynamics, so that only the commutator defect enters the perturbative series - this makes epsilon appear as the small parameter multiplying every vertex.
- Algebraic geometry / deformation theory of commuting varieties: the set of tuples of mutually commuting local terms is an algebraic variety; approximate commutativity is a neighbourhood of it, and one may ask whether nearby tuples are close to exactly commuting ones (a Lin-type almost-commuting-matrices theorem) so the enhanced bound transfers.
- Lie-algebra / free-probability filtration: the commutator defects generate a graded Lie algebra; enhanced light cones correspond to the lower central series terminating quickly.
- Import from qLDPC: use the stabilizer/CSS structure of concrete long-range codes to get sharp constants in a model class first, then abstract.

**Openness-check search terms:** `Lieb-Robinson bound approximately commuting long-range interactions`; `enhanced light cone commuting Hamiltonian perturbation power-law commutators`; `Premont-Schwarz Hamma Klich Markopoulou Lieb-Robinson commuting`; `long-range stabilizer code entanglement rate light cone`

---

## `lieb-robinson-8` — Can autocorrelations decay as exp(-t^2)? (lower bound on relaxation)

**Asked by:** Chi-Fang (Anthony) Chen, Andrew Lucas, Chao Yin (review 'Speed limits and locality in many-body quantum dynamics'), 2023  
**Source:** arXiv:2303.07386 — `campaign/literature/lieb-robinson/2303.07386/main_ACv1.tex`, ~line 1719

**Verbatim tex quote:**

```tex
For example, it seems reasonable that if one takes the thermodynamic limit of $N\rightarrow\infty$ interacting degrees of freedom, we might expect that for any local operator $A$,\begin{equation}
    \sup_{t\ge t_0} \lim_{N\rightarrow\infty}\langle A(t)A(0)\rangle \ge  C \mathrm{e}^{-\gamma t_0}
\end{equation}
for some non-negative constants $C$ and $\gamma$.  This would rule out in particular that correlation functions can decay as $\mathrm{e}^{-t^2}$. ... However, a proof of the finiteness of $\gamma$ (in the thermodynamic limit $N\rightarrow\infty$) and a constraint on $\gamma$ in terms of local coupling constants remains an open problem, as far as we know.
```

**Precise restatement.** Let H be a translation-invariant local lattice Hamiltonian on N sites and A a local operator, and let <.> denote a thermal (or infinite-temperature) state. CONJECTURE: there exist constants C > 0 and gamma < infinity, depending only on the local coupling strengths and the lattice geometry, such that sup_{t >= t_0} lim_{N -> infinity} <A(t) A(0)> >= C exp(-gamma t_0). Equivalently: autocorrelation functions in the thermodynamic limit cannot decay super-exponentially in time - Gaussian decay exp(-t^2) is impossible. The quantitative form of the conjecture asks for an explicit bound on gamma in terms of ||h_local||, coordination number and dimension. Physical rationale: the Green's function of A must have a pole (not an essential singularity) in the lower half plane, forcing at worst exponential decay.

**Why it matters.** This is the *lower*-bound counterpart to the whole Lieb-Robinson programme - the field has many upper bounds on how fast information can spread and almost no theorems saying dynamics cannot be too fast at decaying. It is the missing input for rigorous bounds on transport coefficients, Thouless times and thermalisation rates, and it is the kind of statement that, once available, immediately certifies that local-observable-based classical simulation cannot be beaten by fine-tuned super-exponential dephasing. It is also exactly the sort of small, sharply-posed structural question - 'exp(-t^2) is impossible' - that fits a 10-page paper.

**Tractability (5/10).** the statement has a clean complex-analytic reformulation: the spectral function of A is a positive measure whose Fourier transform is <A(t)A(0)>; super-exponential decay in t means the measure has an analytic density with super-exponentially small tails, and a Paley-Wiener / Krein-type argument plus the finite bandwidth of a local Hamiltonian may force a contradiction. Bandwidth of a local H is only O(N), which is the obstruction; the N -> infinity limit is where the difficulty lies. A partial result (e.g. no exp(-t^2) decay for any finite-range H with a bounded local Hilbert space, or for the infinite-temperature state) looks reachable in ten pages.

**Ten-page fit:** 8/10

**Attack ideas.**

- Complex analysis / Paley-Wiener and Krein's theorem: <A(t)A(0)> is the Fourier transform of a positive spectral measure; super-exponential decay would force the measure to be quasi-analytic, and the Denjoy-Carleman quasi-analyticity criterion supplies the obstruction.
- Lanczos / recursion-method (Krylov complexity) theory: the operator-growth hypothesis says the Lanczos coefficients b_n grow linearly, which is exactly equivalent to exponential (not Gaussian) decay of the autocorrelation; import the rigorous bounds on b_n from Parker-Cao-Avdoshkin-Scaffidi-Huse and the recent rigorous universal-operator-growth literature.
- Moment problem / orthogonal polynomials: bound the Hamburger moments <A ad_H^{2n} A> from below using positivity, then use Carleman's condition to exclude Gaussian decay.
- Random matrix theory: for the free-probability / large-coordination-number limit, the spectral density is semicircular and the decay is algebraic; use this as a solvable anchor and perturb.
- Explicit counterexample hunt: search for engineered local Hamiltonians (e.g. dual-unitary or Clifford circuits with designed spectral gaps) achieving faster-than-exponential decay, which would refute the conjecture - equally publishable.

**Openness-check search terms:** `autocorrelation function cannot decay faster than exponential many-body`; `Gaussian decay of correlation functions impossible lattice Hamiltonian`; `lower bound relaxation rate local observable thermodynamic limit`; `operator growth hypothesis Lanczos coefficients exponential decay autocorrelation`

---

## `lieb-robinson-9` — Microscopic vs macroscopic power-law thresholds for bosons: 2d+1 or d+1?

**Asked by:** Marius Lemm, Carla Rubiliani, Israel Michael Sigal, Jingxuan Zhang ('On the microscopic propagation speed of long-range quantum many-body systems'); restated by Lemm-Rubiliani-Zhang (2505.01786), 2023  
**Source:** arXiv:2310.14896 — `campaign/literature/lieb-robinson/2310.14896/arXiv_version_2.tex`, ~line 708

**Verbatim tex quote:**

```tex
Noticee that the condition on the power-law decay exponent $\alpha$ for which we obtain a bounded speed for the first moment is $\alpha>2d+1$. The threshold $\alpha>2d+1$ appears in the context of quantum information transport of long-range interacting systems: it has been identified as the sharp threshold for having a Lieb-Robinson bound with linear light cone (which is another way to say bounded speed) in \cites{KS1,KS2,EldredgeEtAl,TranEtal4,TranEtal5}. It is notably different from the threshold $\alpha>d+1$ for bounded speed that has been recently identified for \textit{macroscopic} particle transport \cite{MR4419446,vanvu2023optimal} (which we recall is a rougher way to track transport more in the context of statistical physics) and in \cite{MR4470244}. These results suggest that there could be fundamental qualitative differences between transport on microscopic versus macroscopic length scales in long-range quantum many-body systems and we plan to investigate this in future work.
```

<details><summary>Corroborating quote (arXiv:2310.14896, ~line 610)</summary>

```tex
{The condition \eqref{alCond} on $\alpha$ can probably be improved, but this will require new ideas.}
```
</details>

<details><summary>Corroborating quote (arXiv:2505.01786, ~line 595)</summary>

```tex
It is a separate problem to derive LRBs for bounded-density initial states under the power-law condition $\alpha>d+1$, since these LRBs will almost certainly be super-ballistic (i.e., involve speeds that grow in time) as in \cite{kuwahara2024effective,kuwahara2024enhanced}.
```
</details>

**Precise restatement.** For long-range Bose-Hubbard Hamiltonians on Z^d with hopping J_{xy} ~ |x-y|^{-alpha}, two distinct power-law thresholds are known for 'bounded propagation speed': alpha > d+1 for MACROSCOPIC particle transport (Faupin-Lemm-Sigal; Van Vu-Saito, and known sharp from the non-interacting case) and alpha > 2d+1 for MICROSCOPIC particle propagation / linear-light-cone Lieb-Robinson bounds (Kuwahara-Saito; Tran et al.). OPEN: is 2d+1 actually sharp for microscopic transport of interacting lattice bosons, or is the true threshold d+1 with the gap being an artefact of proof technique? Equivalently, exhibit either (i) a proof of bounded microscopic propagation speed for d+1 < alpha <= 2d+1, or (ii) a protocol/state in a long-range Bose-Hubbard model with d+1 < alpha < 2d+1 that transports a single particle super-ballistically on microscopic scales. Establishing a genuine microscopic-vs-macroscopic separation would be the first such phenomenon in locality theory.

**Why it matters.** The whole power-law locality programme is organised around sharp exponent thresholds, and this is a claimed *new kind* of threshold - a separation between length scales rather than between norms - which if real would be a conceptually new entry in the phase diagram. Practically, alpha between d+1 and 2d+1 is the physically relevant regime for dipolar (alpha=3, d=2 or 3) and van der Waals (alpha=6) platforms, so which threshold governs decides whether ballistic bounds apply to actual Rydberg/polar-molecule simulators. Either direction is a clean, bounded result.

**Tractability (5/10).** the lower-bound (protocol) direction is the more tractable half: adapt the Eldredge-Gong-Young-Moosavian-Foss-Feig-Gorshkov and Tran et al. state-transfer protocols, which saturate the 2d+1 threshold for spin systems, to a bosonic setting where the extra Hilbert-space room may make things easier. The upper-bound direction requires new ASTLO ideas, as the authors themselves say. A 10-page paper settling the *non-interacting* long-range boson case sharply, or giving the protocol in d=1 with 2 < alpha < 3, is realistic.

**Ten-page fit:** 7/10

**Attack ideas.**

- Protocol engineering: import the optimal power-law state-transfer protocols of Tran-Guo-Baldwin-Ehrenberg-Gorshkov-Lucas (which are tight for spins at alpha = 2d+1) into the bosonic setting, exploiting bosonic enhancement sqrt(n) to accelerate transfer.
- Single-particle (V=0) sharpness first: for the free long-range hopping matrix J on Z^d the question is a purely spectral one about e^{itJ} and the decay of matrix elements; sharp thresholds here follow from the smoothness of the Fourier symbol |k|^{alpha-d}, a classical Fourier-analysis/Besov-space computation.
- Multi-scale ASTLO with anisotropic scales: separate the length scale at which 'microscopic' and 'macroscopic' are defined and run the induction with two scale parameters; the two thresholds should then appear as two different convergence conditions on the same sum.
- Optimal transport / Wasserstein-p separation: macroscopic transport is a W_1 statement, microscopic is a W_infinity statement; making that precise may itself explain the d+1 vs 2d+1 gap as a Holder-duality exponent shift.
- Combinatorics of long-range paths: count weighted paths on Z^d with power-law step weights; the convergence of sum_r r^d * r^{-alpha} * r gives d+1 and of sum_r r^d * r^{-alpha} * r^{d+1} gives 2d+1 - identify which combinatorial object each corresponds to.

**Openness-check search terms:** `microscopic versus macroscopic propagation speed long-range bosons threshold`; `long-range Bose-Hubbard alpha > 2d+1 sharp Lieb-Robinson linear light cone`; `sharp power-law exponent particle transport lattice bosons d+1`; `super-ballistic transport long-range Bose-Hubbard bounded density`

---
