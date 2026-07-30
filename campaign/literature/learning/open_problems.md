# Open problems: learning theory, shadow tomography, Hamiltonian & Lindbladian learning

Area mined for the QIP 2027 campaign. Every `statement_quote` below is copy-pasted verbatim
from a `.tex` source downloaded into `campaign/literature/learning/<arxiv_id>/` and
machine-verified to be an exact substring of the cited file (see `open_problems.json`).
Seeds: 2602.04952, 2604.01197, 2602.05058, 2604.00711. 22 papers downloaded as tex source.

---
## learning-1 — arXiv:2602.05058, Learning fermionic linear optics with Heisenberg scaling and physical operations (Christensen, Zhao)

**Source:** `2602.05058/introduction.tex` line ~225 · **Asked by:** Aria Christensen and Andrew Zhao (Ohio State / Sandia National Laboratories) (2026)

**Tractability:** 7/10 · **Ten-page fit:** 8/10

**Verbatim tex quote:**

```tex
What is the optimal query complexity for learning FLOs? By a simple parameter counting argument plus the optimality of Heisenberg scaling, we conjecture that $\Theta(n^2/\varepsilon)$ queries are necessary and sufficient, analogous to the bounds of \cite{haah2023query} for generic unitary tomography.
```
**Restatement.** For fermionic linear optics (fermionic Gaussian unitaries) on n modes, given black-box query access to an unknown FLO U, let Q(n,eps) be the minimum number of queries needed to output a classical description U-hat with diamond distance ||U-hat - U||_diamond <= eps with constant success probability. Christensen and Zhao conjecture Q(n,eps) = Theta(n^2/eps). Their paper achieves O~(n^3/eps) for passive FLO and O~(n^3/eps + n^4) (roughly) for active FLO with <=1 ancilla; the conjectured lower bound Omega(n^2/eps) and a matching O(n^2/eps) upper bound are both open. The n^2 comes from parameter counting (dim so(2n) ~ 2n^2 - n, dim u(n) = n^2), the 1/eps from Heisenberg-limited (rather than shot-noise 1/eps^2) scaling.

**Why it matters.** This is the exact FLO analogue of Haah-Kothari-O'Donnell-Tang's Theta(d^2/eps) for generic unitary tomography. Settling it would give the first fully tight query complexity for a natural non-generic (Lie-group-structured) unitary class at the Heisenberg limit, and would pin down the constant-in-the-exponent question 'does structure buy you n^2 or n^3?'. It also directly tests whether Heisenberg-limited unitary learning is governed purely by parameter counting, which is folklore but unproven.

**Tractability reasoning.** 7 - The lower bound half (Omega(n^2/eps)) looks genuinely reachable in ~10 pages: one wants a fermionic version of the Haah-Kothari-O'Donnell-Tang packing/`hybrid + phase-estimation' argument on the compact group SO(2n) (resp. the quotient SO(2n)/U(n)), where volume/packing estimates are explicit. The upper bound half (O(n^2/eps)) is harder because the paper's own algorithm loses a factor of n from estimating 2n covariance-matrix rows separately; beating that needs a genuinely multi-parameter Heisenberg protocol. Recommend attacking the lower bound and the passive (U(n)) upper bound only.

**Attack ideas.**

- Haar/volume packing on the compact Lie group SO(2n) and on the symmetric space SO(2n)/U(n): metric entropy of eps-balls in the bi-invariant metric gives the parameter count directly
- Adapt the Haah-Kothari-O'Donnell-Tang 'inverse-free hybrid argument' + Gram matrix / Holevo information bound to the Majorana one-body representation
- Multiparameter quantum Cramer-Rao / Holevo bound on the Lie algebra so(2n) with the Killing form as cost matrix: the incompatibility of the n^2 generators is exactly what would obstruct the n^2 upper bound
- Random matrix theory for the fermionic classical-shadow estimator (the paper already needs Haar moments over O(2n)); Weingarten calculus on the orthogonal group to compute the exact variance and see whether the n^3 is intrinsic
- Optimal transport / Wasserstein-type continuity of the map (covariance matrix) -> (diamond distance) to convert a covariance-estimation lower bound into a channel-learning lower bound

**Openness-check search terms:** `optimal query complexity fermionic linear optics`; `Theta(n^2/epsilon) fermionic Gaussian unitary learning`; `Heisenberg-limited fermionic Gaussian unitary tomography lower bound`; `matchgate circuit learning query complexity`

---
## learning-2 — arXiv:2407.13874, Optimal high-precision shadow estimation (S. Chen, J. Li, A. Liu)

**Source:** `2407.13874/arxiv.tex` line ~276 · **Asked by:** Sitan Chen (Harvard), Jerry Li (Microsoft Research), Allen Liu (MIT) (2024)

**Tractability:** 6/10 · **Ten-page fit:** 7/10

**Verbatim tex quote:**

```tex
In fact, we conjecture that the correct rate for classical shadows is
\begin{equation}
\label{eq:conjecture}
\Theta \left( \left( \frac{d}{\eps} + \frac{1}{\eps^2} 
\right) \cdot \log m \right) \; ,
\end{equation}
as we conjecture that (1) the reduction holds up to the threshold of $\eps \geq \Omega (d^{-1})$, and (2) our rate of $O(\log m / \eps^2)$ holds as long as $\eps \leq O(d^{-1})$.
However, it seems that improving the thresholds on both fronts requires additional ideas, and we leave establishing this rate as interesting future work.
```
**Restatement.** Classical shadows / oblivious shadow estimation: given n copies of an unknown d-dimensional state rho and m known observables O_1..O_m with ||O_i||_inf <= 1, estimate all tr(O_i rho) to additive error eps with constant success probability, where the measurement is chosen before seeing the observables. Chen, Li and Liu conjecture the optimal sample complexity is exactly Theta((d/eps + 1/eps^2) log m). They prove the O(log m / eps^2) branch only for eps <= O(d^{-12}) and prove a dimension-reduction giving the d/eps branch only for eps >= Omega(d^{-1/2}). The two sub-conjectures they isolate are: (1) the Johnson-Lindenstrauss-type reduction extends down to eps >= Omega(d^{-1}); (2) the O(log m/eps^2) rate holds for all eps <= O(d^{-1}).

**Why it matters.** This is the sharpest quantitative statement of the shadow-tomography sample-complexity landscape and the last remaining gap in the parameter regime eps in [d^{-12}, d^{-1/2}]. Either sub-conjecture is a self-contained, quantitative statement with a well-defined target exponent; closing the exponent 12 -> 1 is a bounded, technique-driven task (the paper says explicitly the obstruction is that the 'linearization trick' breaks). Progress here is directly of QIP interest and is orbiting (but is not) the big Aaronson shadow-tomography question.

**Tractability reasoning.** 6 - Pushing the threshold from eps <= d^{-12} to eps <= d^{-c} for some smaller explicit c (say c=4 or c=2) looks like a genuinely 10-page win: the bottleneck is the error analysis of the linearization of Keyl's estimator around I/d, i.e. a second-order operator-perturbation estimate. Getting all the way to d^{-1}, or the dimension-reduction half, is likely harder. A very attractive 10-page target is: improve the exponent and state the improved threshold as a theorem.

**Attack ideas.**

- Sharper operator-perturbation / matrix-Taylor bounds for Keyl's POVM near the maximally mixed state (replace the crude linearization by a second-order expansion with explicit remainder)
- Representation theory of the Schur-Weyl duality: exact Clebsch-Gordan-coefficient asymptotics (as in the debiased Keyl work 2510.07788) instead of the crude bounds used here
- Johnson-Lindenstrauss and restricted-isometry machinery over the space of Hermitian matrices with the Schatten-1/Schatten-inf duality; random-matrix concentration for the Gaussian-projected observable set
- Free probability / asymptotic freeness to control the spectrum of the projected state in the reduction step
- Log-Sobolev / hypercontractivity for the Schur-Weyl measure to obtain the log m union bound without extra log d factors

**Openness-check search terms:** `classical shadows optimal rate d/epsilon + 1/epsilon^2 log m`; `shadow estimation high accuracy regime threshold d^{-12}`; `optimal high-precision shadow estimation improved threshold`; `oblivious shadow tomography sample complexity tight`

---
## learning-3 — arXiv:2602.04952, Instance-optimal high-precision shadow tomography with few-copy measurements (S. Chen, Gong, Zhou)

**Source:** `2602.04952/arxiv_v1.tex` line ~706 · **Asked by:** Senrui Chen, Weiyuan Gong, Sisi Zhou (2026)

**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim tex quote:**

```tex
As we have explicitly computed for the case of Pauli observables, the threshold for the high precision regime scales as $\poly(d)^{-1}$. It is natural to ask if we can identify the conditions on the set of observables and the index $p$ such that the threshold for the high precision regime scales as $\polylog(d)^{-1}$.
```
**Restatement.** Chen, Gong and Zhou show that for a family of observables {O_i}_{i=1}^m and L_p error, the sample complexity of shadow tomography with polylog(d)-copy measurements is Theta~(Gamma_p/eps^2) provided eps is below an instance-dependent threshold eps_*({O_i},p,d). For the Pauli family they compute eps_* = poly(d)^{-1}. Open: characterise (necessary and sufficient conditions on the observable set and on p) when eps_* can be taken as large as polylog(d)^{-1} rather than poly(d)^{-1}; equivalently, when does the Fisher-information (local-metrology) answer govern the sample complexity already at only quasi-polynomially small precision?

**Why it matters.** The threshold is exactly the boundary between 'instance-optimal metrological answer' and 'unknown regime'. A polylog(d)^{-1} threshold would make the instance-optimal characterisation apply at experimentally meaningful precisions, not just at astronomically small eps. It is a concrete, geometric question about the observable set (its Fisher-information geometry / commutation structure), and the authors flag it as one of three concrete open questions. Small structural question with a clean quantitative answer -- an ideal 10-page target.

**Tractability reasoning.** 7 - The threshold arises from requiring the higher-order terms in a local expansion of the sample complexity around the true state to be negligible; the question is essentially a quantitative condition on the third-order remainder of the Fisher-information functional Gamma_p. Identifying a sufficient condition (e.g. an 'incoherence'/flatness condition on the observable set, or bounded local dimension of span{O_i}) is plausible in 10 pages. Proving necessity is harder. Strong candidate because a partial answer (a clean sufficient condition + an example showing it is needed) is already publishable.

**Attack ideas.**

- Information geometry: express the threshold as the radius of the region where the Fisher metric is a uniformly good approximation to the Bures/Hellinger metric; use curvature bounds of the Bures manifold
- Functional inequalities: quantitative reverse data-processing / chi^2-vs-Hellinger comparison to bound the higher-order remainder uniformly over the observable set
- Convex geometry of the SDP defining Gamma_p (the paper defines Gamma_p by an optimisation); dual certificates and stability of the optimiser control the threshold
- Random matrix theory: for random/generic observable families compute eps_* explicitly and see whether polylog thresholds are generic or exceptional
- Combinatorics of commutation graphs of the observable set (Pauli case is a symplectic space over F_2); conjecture that the threshold degrades with the chromatic/clique structure of the anticommutation graph

**Openness-check search terms:** `instance-optimal shadow tomography threshold high precision regime`; `Gamma_p Fisher information shadow tomography closed form threshold`; `polylog threshold high-precision regime shadow tomography observables`

---
## learning-4 — arXiv:2510.07788, The debiased Keyl's algorithm (Pelecanos, Spilecki, Wright)

**Source:** `2510.07788/1-1-introduction.tex` line ~1132 · **Asked by:** Angelos Pelecanos, Jack Spilecki, John Wright (UC Berkeley) (2025)

**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim tex quote:**

```tex
Let us note that this question also appears to be open in the case of tomography algorithms which use independent measurements, even for learning in trace distance. It follows from \cite[Theorem~2]{GKKT20} that $n = O(d^3/\epsilon^2 + d^2 \log(1/\delta)/\epsilon^2)$ copies are sufficient to learn in trace distance with independent measurements (in fact, the uniform POVM tomography algorithm achieves this bound); on the other hand, it appears to follow from the argument of~\cite{CHL+23} that $n = \Omega(d^3/\epsilon^2 + d \log(1/\delta)/\epsilon^2)$ copies are necessary in this setting~\cite{CL24}. We believe that closing this gap, and  determining the bound for Bures distance, is also an interesting open problem.
```
**Restatement.** Full-state tomography with independent (unentangled) measurements, in the very-high-probability regime. Let n(d,eps,delta) be the number of copies needed to output rho-hat with ||rho-hat - rho||_1 <= eps with probability >= 1-delta, using measurements on one copy at a time. Known: n = O(d^3/eps^2 + d^2 log(1/delta)/eps^2) suffices (Guta-Kahn-Kueng-Tropp), and n = Omega(d^3/eps^2 + d log(1/delta)/eps^2) is necessary (following Chen-Huang-Li-Liu-Sellke / Chen-Li). Open: close the d^2 vs d gap in the log(1/delta) term, and determine the analogous bound for Bures distance.

**Why it matters.** This is a pure constants/exponents gap of a single factor of d, explicitly flagged by the authors, in the single most-studied quantum learning problem. It matters beyond bookkeeping: Pelecanos-Tan-Tang-Wright's o(d^3)-copy spectrum-estimation algorithm with unentangled measurements crucially used high-probability tomography guarantees, so the exponent in the log(1/delta) term directly controls what is achievable for spectrum estimation. Extremely well-posed and self-contained.

**Tractability reasoning.** 7 - Both directions are attackable in ~10 pages. The upper bound route: sharpen the uniform-POVM (Guta-Kahn-Kueng-Tropp) analysis with matrix-Bernstein/Rosenthal-type moment bounds rather than a union bound, aiming for a d + log(1/delta) rather than d*log(1/delta) tail. The lower bound route: the learning-tree / chi^2 arguments of Chen et al. already give the d^3/eps^2 term; adding a delta-dependent packing (Fano with list-decoding) may push d -> d^2. A clean answer in either direction is a solid short paper.

**Attack ideas.**

- Matrix concentration: Rosenthal / matrix-Bernstein inequalities with intrinsic-dimension refinement applied to the uniform-POVM empirical estimator; the intrinsic dimension is exactly what would replace d^2 by d
- Classical analogue transfer: Canonne's O(d/eps^2 + log(1/delta)/eps^2) bound for discrete distributions is proved by a Poissonisation + DKW-type argument; find the noncommutative Poissonisation
- Median-of-means / robust aggregation in the Bures or trace-norm geometry (geometric median in a nonpositively-curved metric) to boost constant-probability tomography without a union bound
- Learning-tree lower bound framework of Chen-Cotler-Huang-Li with a delta-dependent packing / Fano with list-decoding, or a Assouad-type argument at scale log(1/delta)
- Random matrix theory for the uniform POVM: exact moments of the Haar-random rank-one shadow estimator give the true tail exponent

**Openness-check search terms:** `tomography high probability unentangled measurements d^3/epsilon^2 log(1/delta)`; `quantum state tomography failure probability dependence independent measurements`; `Bures distance tomography high probability copy complexity`

---
## learning-5 — arXiv:2510.07788, The debiased Keyl's algorithm (Pelecanos, Spilecki, Wright)

**Source:** `2510.07788/1-1-introduction.tex` line ~1149 · **Asked by:** Angelos Pelecanos, Jack Spilecki, John Wright (UC Berkeley), building on Flammia and O'Donnell (2025)

**Tractability:** 8/10 · **Ten-page fit:** 9/10

**Verbatim tex quote:**

```tex
There are even more stringent divergences than Bures which are commonly studied in the quantum information literature, namely the quantum relative entropy and the Bures $\chi^2$-divergence. How many copies are needed to learn a state $\rho$ for either of these two divergences?
    This question was studied by Flammia and O'Donnell~\cite{FO24}, who were motivated by the application of testing whether a bipartite quantum state has zero quantum mutual information.
    In fact, combining our \Cref{thm:bures-dist-tomography-intro} with their Theorem~2.34 produces a tomography algorithm on rank $r$ states $\rho \in \C^{d \times d}$ which learns in quantum relative distance error $\epsilon$ using only $n = O(rd/\epsilon) \cdot \log(d/\epsilon)$ copies,
    improving on the bound in their Corollary 1.8 by a factor of $\log(d/\epsilon)$ (see their Page 12 for a computation of their precise bound).
    But the best lower bound we know for this problem is $n = \Omega(rd/\epsilon)$ (which follows from the Bures distance lower bound of~\cite{Yue23}), 
    suggesting that $n = O(rd/\epsilon)$ might be the optimal upper bound.
```
**Restatement.** Tomography in quantum relative entropy (and in the Bures chi^2-divergence). For rank-r states rho in C^{d x d}, combining the debiased Keyl Bures-distance result with Flammia-O'Donnell gives an algorithm using n = O(rd/eps) log(d/eps) copies achieving relative-entropy error eps with entangled measurements; the best known lower bound is n = Omega(rd/eps). Open: remove the log(d/eps) factor (i.e. prove n = Theta(rd/eps)), or show a matching lower bound with the log. Same question for the Bures chi^2-divergence.

**Why it matters.** A single logarithmic factor in the most information-theoretically natural distance measure. Relative-entropy tomography is what one needs for testing zero quantum mutual information and for entropy-estimation applications, and the QIP 2027 chair's area (quantum Shannon theory / entropies) makes a sharp relative-entropy tomography rate an especially good fit. It is exactly the 'sharp-vs-loose bound gap the authors themselves flag' that the campaign wants.

**Tractability reasoning.** 8 - The log comes from a black-box Bures-to-relative-entropy conversion (Flammia-O'Donnell Thm 2.34) which is lossy. A direct analysis of the debiased Keyl estimator (or of the mixed-to-pure purification channel of 2511.15806) in relative entropy, using the explicit first- and second-moment formulas already proved, could remove the log. This is precisely a 10-page technical improvement with an explicit target statement.

**Attack ideas.**

- Direct relative-entropy risk analysis of Keyl's estimator via the exact second-moment formula; use the integral representation D(rho||sigma) = int_0^inf chi^2-type terms
- Functional inequalities: quantum log-Sobolev / modified log-Sobolev and the Bures chi^2 divergence as the relevant Riemannian metric (Carlen-Maas gradient flow structure) to convert Bures control into relative-entropy control without a union bound
- Reverse Pinsker / quantum Bretagnolle-Huber inequalities with explicit rank-r dependence
- Optimal transport: the Bures metric is the Wasserstein-2 metric on Gaussian-like objects; use displacement convexity of relative entropy along Bures geodesics to get a sharp comparison
- Representation theory: work directly in the Schur-Weyl basis where the relative entropy between rho^{otimes n} and its estimate factorises into spectrum and eigenbasis parts

**Openness-check search terms:** `quantum relative entropy tomography rd/epsilon copies`; `Bures chi-squared divergence state tomography sample complexity`; `Flammia O'Donnell quantum chi-squared tomography optimal`; `tomography in relative entropy optimal copy complexity`

---
## learning-6 — arXiv:2509.24000, Exponential advantage from one more replica (Ye, Z. Liu, et al.)

**Source:** `2509.24000/replica05.tex` line ~481 · **Asked by:** Qi Ye, Zhenhuan Liu and coauthors (restating a gap left by Gong, Zhou et al.) (2025)

**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim tex quote:**

```tex
Our lower bound for estimating $\tr(\rho^{k+1}O)$ exhibits a poor error dependence of $\epsilon^{-1/(k+1)}$. Can this be improved? We note that the optimal dependence is unclear even for purity estimation (i.e., $\tr(\rho^2)$). In fact, it is only known that with 1-replica protocols the sample complexity is $\mathcal{O}(\max\{\tfrac{\sqrt{d}}{\epsilon},\tfrac{1}{\epsilon^2}\})$ and $\Omega(\max\{\tfrac{\sqrt{d}}{\sqrt{\epsilon}},\tfrac{1}{\epsilon^2}\})$ \cite{gongSampleComplexityPurity2024}.
```
**Restatement.** Purity estimation with single-copy (1-replica) measurements: estimate tr(rho^2) for an unknown d-dimensional rho to additive error eps using measurements on one copy at a time (adaptive allowed). Known (Gong-Zhou-... / Gong et al.): O(max{sqrt(d)/eps, 1/eps^2}) copies suffice and Omega(max{sqrt(d)/sqrt(eps), 1/eps^2}) are necessary. Open: determine the true eps-dependence of the sqrt(d) term -- is it sqrt(d)/eps, sqrt(d)/sqrt(eps), or something in between? Ye, Liu et al. flag this as the basic obstruction to improving the eps^{-1/(k+1)} dependence in their k-replica lower bounds.

**Why it matters.** Purity estimation is the canonical example of a nonlinear property and the base case of the whole replica hierarchy; every lower bound for tr(rho^k O) with restricted replicas inherits this loose eps-dependence. The gap is a single, isolated exponent (1 vs 1/2) on eps in a problem with a two-line statement. Resolving it would immediately sharpen a family of downstream bounds.

**Tractability reasoning.** 6 - Two clean routes. Upper bound: show a sqrt(d)/sqrt(eps) algorithm exists (would need a genuinely adaptive/importance-sampling scheme exploiting that hard instances are near-maximally-mixed). Lower bound: strengthen the learning-tree/chi^2 argument by using a better prior ensemble with eps-dependent spectral spread. Risk: this has been looked at by strong groups. But even a resolution in the restricted nonadaptive or Pauli-measurement setting is a real contribution.

**Attack ideas.**

- Learning-tree / likelihood-ratio framework of Chen-Cotler-Huang-Li with an eps-dependent Wishart-type prior; compute the chi^2 divergence exactly via Weingarten calculus
- Random matrix theory: hard ensembles are I/d + eps^{alpha} * GUE; the optimal alpha is exactly the exponent in question, so compute the Fisher information of the resulting single-copy measurement distributions as a function of alpha
- Low-degree likelihood ratio (see arXiv 2505.22743) applied to purity estimation to predict the correct exponent before proving it
- Fisher information / Cramer-Rao with the constraint of separable (single-copy) POVMs: the Holevo bound restricted to LOCC is the natural obstruction
- Combinatorial/moment-method: express the single-copy estimator's variance as a sum over pair partitions and identify which partition class dominates at each eps scale

**Openness-check search terms:** `purity estimation single copy measurements optimal epsilon dependence`; `sample complexity of purity estimation sqrt(d)/epsilon lower bound`; `tr(rho^2) estimation nonadaptive single-copy tight bound`

---
## learning-7 — arXiv:2509.24000, Exponential advantage from one more replica (Ye, Z. Liu, et al.)

**Source:** `2509.24000/replica05.tex` line ~484 · **Asked by:** Qi Ye, Zhenhuan Liu and coauthors (2025)

**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim tex quote:**

```tex
\Cref{thm: main theorem} shows that estimating $\tr(\rho^{k+1})$ is hard when $\epsilon=\mathcal{O}((2(k+1))^{-k})$, while \cite{shinResourceefficientAlgorithmEstimating2025a} shows that it becomes easy when $\epsilon>2(k+1)e^{-k}$. 
A nontrivial gap therefore remains. Pinpointing the precise threshold of this phase transition is an interesting open problem.
```
**Restatement.** Sharp constant in the replica phase transition for estimating tr(rho^{k+1}). Ye-Liu et al. prove that estimating tr(rho^{k+1}) to additive error eps is exponentially hard for protocols using fewer than k+1 replicas when eps = O((2(k+1))^{-k}); Shin et al. give an efficient few-replica algorithm when eps > 2(k+1) e^{-k}. Open: determine the exact threshold function eps_c(k) at which the transition from easy to hard occurs (currently bracketed between ~ (2(k+1))^{-k} and ~ 2(k+1)e^{-k}, i.e. between roughly (2k)^{-k} and e^{-k} up to polynomial factors).

**Why it matters.** This is exactly the campaign's favourite shape: an explicitly-stated gap between two constants/rate functions, in a currently hot topic (replica hierarchies, k-copy vs (k-1)-copy separations). Both bounds are non-asymptotic and explicit, so a sharp threshold is a well-defined mathematical object. Determining eps_c(k) would also settle how much of the 'replica advantage' is an artefact of the accuracy regime.

**Tractability reasoning.** 7 - The two sides are separated by a factor of roughly (2k/e)^k, i.e. by a Stirling-type factor, which strongly suggests one of the two analyses is off by exactly a Stirling approximation. Both bounds come from explicit spectral estimates (the hard-instance ensemble's moments vs a Chebyshev/Newton-identity-based algorithm). A careful large-deviations analysis of tr(rho^k) for the relevant ensembles is a plausible 10-page project.

**Attack ideas.**

- Large deviations / Stirling asymptotics for the moments tr(rho^k) of the hard-instance ensemble; the (2k)^{-k} vs e^{-k} gap smells like a Stirling factor k! ~ (k/e)^k
- Polynomial approximation theory: the algorithmic side estimates tr(rho^{k+1}) via a low-degree polynomial in tr(rho^j); Chebyshev/Remez extremal-polynomial bounds should give the true threshold
- Symmetric function combinatorics: power sums vs elementary symmetric polynomials (Newton's identities) and the associated Schur-positivity constraints on achievable spectra
- Free probability: for the natural ensembles the spectrum has a limiting measure; the threshold is where the free-cumulant expansion stops converging
- Weingarten calculus to evaluate the exact indistinguishability radius of the k-replica reduced ensembles

**Openness-check search terms:** `replica hierarchy threshold epsilon tr(rho^k) hard easy transition`; `exponential advantage one more replica error regime threshold`; `k-replica protocols nonlinear property estimation sharp accuracy threshold`

---
## learning-8 — arXiv:2606.20535, Near-Optimal Learning of Local Lindbladians (Arad, Chen, Guo, Rebentrost, Yu)

**Source:** `2606.20535/main.tex` line ~231 · **Asked by:** Itai Arad, Zhili Chen, Naixu Guo, Patrick Rebentrost, Zhan Yu (CQT / NUS) (2026)

**Tractability:** 7/10 · **Ten-page fit:** 8/10

**Verbatim tex quote:**

```tex
\textbf{Learning generic $k$-local Lindbladians.} Our algorithm assumes that the dissipative site degree $\Ddeg$ is known. Without knowledge of this parameter, it uses a total evolution time of $\widetilde{O}(n^{2k-2}\Lambda/\eps^2)$; similar guarantees were obtained in concurrent work~\cite{mobus2026robust,lewis2026learning}. In this regime, a polynomial gap remains between this upper bound and our lower bound of $\Omega(\Lambda/\eps^2)$. It is unclear which side is loose: whether an improved algorithm can avoid the $n^{2k-2}$ overhead, or whether a stronger lower bound with explicit dependence on $n$ and $k$ holds.
```
**Restatement.** Learning a generic k-local Lindbladian on n qubits with local strength Lambda to error eps, when the dissipative site degree D is unknown. Arad, Chen, Guo, Rebentrost and Yu give an algorithm with total evolution time O~(n^{2k-2} Lambda / eps^2) and prove a lower bound Omega(Lambda/eps^2) with no n-dependence. Open: close the polynomial-in-n gap -- either give an algorithm with total evolution time poly(k) * Lambda/eps^2 independent of n (or with a smaller power of n), or prove a lower bound with explicit n and k dependence, e.g. Omega(n^{c(k)} Lambda/eps^2).

**Why it matters.** Lindbladian learning is the fastest-moving sub-area (five papers in 2026 alone) and the n-dependence of the total evolution time is the single quantity experimentalists care about. The authors explicitly say 'It is unclear which side is loose', which is an invitation. A lower bound with n-dependence would be the first such result and would be a genuinely new obstruction (locality + dissipation) rather than a rehash of metrology bounds.

**Tractability reasoning.** 7 - The lower-bound side is the attractive 10-page target: one needs a family of k-local Lindbladians whose dissipative site degrees are large and which are pairwise hard to distinguish, and a chain-rule/data-processing argument (the paper's own lower bound machinery) applied to a packing of size exponential in n^{something}. The upper-bound side (removing n^{2k-2}) probably requires a new degree-estimation subroutine and is riskier.

**Attack ideas.**

- Lieb-Robinson bounds for Lindbladian dynamics to localise the information available per unit evolution time, converting locality into an explicit n-dependence in the Fisher information
- Data-processing / chain-rule accumulation of relative entropy over adaptive protocols (the paper's own Theorem structure) applied to a Gilbert-Varshamov packing of dissipator supports
- Combinatorics of hypergraph degree: the site-degree D is a combinatorial parameter; construct extremal hypergraphs (designs) where D is maximal but the dynamics are nearly indistinguishable
- Quantum metrology with noise: Escher / Demkowicz-Dobrzanski-Kolodynski-Guta channel-extension (purification) bounds give upper bounds on Fisher information per channel use, adapted to many-body dissipators
- Random matrix theory / free probability for the spectrum of the Lindbladian superoperator to show that generic instances saturate the bound

**Openness-check search terms:** `local Lindbladian learning total evolution time n dependence lower bound`; `k-local Lindbladian learning dissipative site degree unknown`; `Lindbladian learning standard quantum limit optimal n scaling`

---
## learning-9 — arXiv:2604.27838, Heisenberg-limited Hamiltonian learning without short-time control (Shin, Lee, Oh)

**Source:** `2604.27838/arxiv.tex` line ~1447 · **Asked by:** Myeongjin Shin (KAIST), Junseo Lee (SNU), Changhun Oh (2026)

**Tractability:** 6/10 · **Ten-page fit:** 7/10

**Verbatim tex quote:**

```tex
We highlight the fundamental open problem of characterizing the optimal tradeoff between the total evolution time $t_{\mathrm{tot}}$ and the minimum evolution time $t_{\min}$. 
Can one design algorithms that achieve $t_{\mathrm{tot}} = \mathrm{poly}(m,T)/\varepsilon$ while maintaining $t_{\min}=T$? 
More broadly, what is the optimal dependence of $t_{\mathrm{tot}}$ on the sparsity $m$ and the minimum evolution time $T$? 
Resolving these questions would provide a complete understanding of the role of temporal resources in Hamiltonian learning.
```
**Restatement.** Heisenberg-limited Hamiltonian learning under a floor on the accessible evolution time. Given real-time-evolution access exp(-iHt) to an m-sparse Hamiltonian H, with the constraint that every evolution time used satisfies t >= t_min = T (no ultra-short-time control), let t_tot(m,T,eps) be the minimum total evolution time to learn all coefficients to error eps. Shin, Lee and Oh prove t_tot = O~(m^{2+log m}/eps + m^{log m}/eps^2)-type quasipolynomial bounds for constant T, and t_tot = O~(log(n)/eps) for logarithmically sparse H. Open: (a) does there exist an algorithm with t_tot = poly(m,T)/eps at t_min = T for arbitrary fixed constant T? (b) what is the optimal dependence of t_tot on m and T -- i.e. what is the exact resource tradeoff curve between minimum and total evolution time?

**Why it matters.** This is the central quantitative question of the Heisenberg-limited Hamiltonian learning line (2405.00082, 2502.11900, 2604.27838, 2606.19486 all revolve around it). It is exactly a 'Heisenberg-limited scaling constants' question in the campaign's sense, it has a crisp yes/no formulation (poly vs quasipoly in m), and both a positive algorithmic answer for a restricted class and a negative information-theoretic answer for the general class are ~10-page-sized.

**Tractability reasoning.** 6 - The quasipolynomial m^{log m} smells like a recursive/divide-and-conquer artefact (depth log m, branching m) rather than a real barrier, which makes (a) attractive: a smarter decoupling schedule or a Prony/ESPRIT-style spectral estimator applied to long-time signals could collapse the recursion. Alternatively, a lower bound showing an m^{Omega(log m)} barrier under t_min = Omega(1) would be striking. Risk: several groups are actively on it.

**Attack ideas.**

- Spectral estimation: Prony's method / matrix pencil / ESPRIT on the long-time signal tr(O e^{-iHt} rho e^{iHt}); the conditioning of the associated Vandermonde/Hankel matrix is exactly the t_min-vs-t_tot tradeoff, and Vandermonde condition numbers with separated nodes are classical (Moitra, Batenkov)
- Number theory / Diophantine approximation: with t_min = T fixed, accessible times form a lattice-like set and identifiability is a simultaneous-Diophantine-approximation question about the eigenvalue gaps modulo 2 pi / T
- Randomised decoupling / twirling schedules (Pauli randomised compiling) analysed with matrix concentration to suppress unwanted terms without short-time control
- Compressed sensing / restricted isometry over the m-sparse Pauli coefficient space, with the measurement operator induced by long-time evolutions
- Lieb-Robinson and light-cone arguments to reduce the global problem to O(log n) independent local problems, controlling the recursion depth

**Openness-check search terms:** `Hamiltonian learning minimum evolution time total evolution time tradeoff`; `Heisenberg-limited Hamiltonian learning without short-time control open problem`; `time resolution barrier Hamiltonian learning sparse polynomial total evolution time`

---
## learning-10 — arXiv:2510.00168, Efficient Learning of Structured Quantum Circuits via Pauli Dimensionality and Sparsity (Grewal et al.)

**Source:** `2510.00168/sparse.tex` line ~123 · **Asked by:** Sabee Grewal and coauthors (UT Austin) (2025)

**Tractability:** 8/10 · **Ten-page fit:** 10/10

**Verbatim tex quote:**

```tex
We note that for Fourier sparsity $s$, the Fourier dimensionality is bounded above by $O(\sqrt{s}\log s)$~\cite{sanyal2019fourier}. It is an open problem if a similar non-trivial bound exists for Pauli sparsity and Pauli dimensionality.
```
**Restatement.** Let U be a 2^n x 2^n matrix expanded in the Weyl/Pauli basis, U = sum_{P} a_P P. Its Pauli sparsity s is the number of nonzero a_P; its Pauli dimensionality k is the dimension (over F_2) of the subgroup/subspace of F_2^{2n} generated by supp(a). Trivially k <= s. The classical analogue (Sanyal 2019) says that a Boolean function with Fourier sparsity s has Fourier dimension O(sqrt(s) log s). Open: does a non-trivial bound k = o(s), ideally k = O(sqrt(s) polylog s), hold for Pauli sparsity vs Pauli dimensionality?

**Why it matters.** Grewal et al. need exactly this to turn their improper learner for Pauli-sparse unitaries into a proper one in polynomial time (their rounding step costs exp(k)); a sqrt(s)-type bound would make rounding quasi-polynomial for polynomially sparse unitaries. Independently, this is a clean, purely combinatorial/additive-combinatorics statement about subsets of the symplectic space F_2^{2n} -- no quantum machinery needed to state or attack it -- and it is the type of small structural question with an immediate learning-theoretic payoff that the campaign wants.

**Tractability reasoning.** 8 - Sanyal's proof for the Boolean case uses the structure of F_2-polynomials and a rank/degree argument via the Fourier-support-generated subspace; the Pauli case has the extra symplectic phase structure but also extra rigidity from unitarity (sum |a_P|^2 = 1 and the group-commutator phases). A 10-page paper proving either a sqrt(s) polylog bound for unitary (or Hermitian, or Clifford-conjugated) matrices, or exhibiting a family with k = Omega(s), is very plausible. This is the single most self-contained item in this list.

**Attack ideas.**

- Additive combinatorics over F_2^{2n}: Freiman-Ruzsa / polynomial Freiman-Ruzsa (now a theorem, Gowers-Green-Manners-Tao 2023) applied to the Pauli support set, which is closed under an approximate group operation because products of Weyl operators are Weyl operators
- Sanyal's original argument (rank of the Fourier-support matrix / span of the support) transplanted to the symplectic form on F_2^{2n}, using that unitarity forces cancellation in the convolution a * a-bar
- Uncertainty principles for the Weyl transform: |supp(a)| * |supp(a-hat)| >= 2^{2n} type bounds and their refinements (Meshulam, Donoho-Stark over groups)
- Coding theory: view supp(a) as a code in F_2^{2n} with the symplectic form; the dimension of the span vs the size is a covering/rank question with Griesmer-type constraints
- Explicit constructions from Clifford orbits / stabilizer codes to produce candidate counterexamples with k = Theta(s)

**Openness-check search terms:** `Pauli sparsity Pauli dimensionality bound sqrt(s)`; `Fourier dimension Fourier sparsity Sanyal quantum analogue`; `Weyl operator support span symplectic F_2 dimension sparsity`

---
## Runners-up (verbatim-sourced, not promoted to entries)

- **arXiv:2606.20706** (`sinha_savar_2026.tex` ~L1175, SPAM-robust ansatz-free Lindbladian learning):
  "*it remains an open question whether the Hamiltonian terms can be learned more efficiently in the presence of Lindbladian noise*" —
  the 1/eps^4 (and 1/eps^8 SPAM-robust) evolution-time bottleneck for Hamiltonian support learning under dissipation. Strong
  "learning under noise" fit; overlaps heavily with learning-8, so folded in there.
- **arXiv:2602.04952** (`arxiv_v1.tex` ~L486): "*it is unknown whether the same property holds for general $p \in [1,\infty]$ and general observables*"
  — whether the distinguishing-task lower bound is tight for all eps (not just below the threshold) beyond infinity-norm Pauli estimation.
- **arXiv:2606.19486** (`control_free_ham_learning.tex` ~L777): whether control-free Hamiltonian learning can be relaxed to
  *constant* time resolution, or whether a resolution barrier is fundamental; and whether a lower bound with explicit sparsity-M
  dependence exists. Close cousin of learning-9.
- **arXiv:2510.00168** (`Pauli_dimension_learning.tex` ~L265): "*We conjecture that a $\widetilde{O}(\sqrt{k}/\eps)$-query property
  tester for $k$-Pauli dimensionality should also be possible.*" A crisp quadratic-improvement conjecture; sibling of learning-10.
- **arXiv:2511.15806** (`main.tex` ~L760 ff.): the purification-channel questions (elementary implementation without Schur transforms;
  whether entanglement is only ever needed to produce consistent purifications). Structural and appealing, but less quantitative.
- **arXiv:2510.08070** (`arxiv_version.tex` ~L498): whether the $(d-1)$-copy hardness of the Weyl-hierarchy learning task extends to
  composite $d$. Narrow, but a genuine yes/no.
- **arXiv:2505.22743**: the quantum planted-biclique conjecture (information-theoretic impossibility with local measurements for
  $d = \omega(n^{2/3})$). Excluded from the main list as it is a hardness *conjecture* of the planted-clique family rather than a
  gap-closing target, and its natural framing drifts toward computational hardness assumptions.

## Notes on method

- Expansion used the seed bibliographies (titles + arXiv ids parsed straight out of the downloaded `.bbl`/`.bib`) plus
  arXiv API searches on `abs:"Hamiltonian learning" AND abs:"Heisenberg-limited"` and `abs:"Lindbladian learning"`.
  The Semantic Scholar reference/citation graph returned **empty** `data` arrays for all four seeds (too recent to be indexed),
  so it contributed nothing; this is a data-availability fact, not a skipped step.
- No paper in the download set was PDF-only; all 22 yielded tex.
- The directory `campaign/literature/learning/` also contains ~15 sub-directories downloaded by a concurrently running
  sibling agent (e.g. 2604.01157 on BEC Otto cycles, 2606.28054 on CMI decay). Those are **not** part of this area's
  mining set and were not used.
