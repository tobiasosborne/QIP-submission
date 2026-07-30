# Open problems: Quantum Shannon theory, capacity bounds, entropic inequalities, recoverability

Harvested from arXiv **tex sources** downloaded into `campaign/literature/shannon-entropy/<arxiv_id>/`.
Every `statement_quote` below is copy-pasted verbatim from the extracted `.tex` file named in its provenance line (machine-verified).

Area seeds: 2604.01217, 2604.01048, 2602.05521, 2604.00089, 2602.05870, 2602.05821. 28 papers downloaded, 0 pdf-only.

Campaign exclusions respected: no Holevo-additivity-as-a-whole, no qPCP/SIC/NPT, and **no cryptography-adjacent targets** (2605.29787 and 2502.01611 were downloaded and read but rejected as targets because their open questions are device-independent-QKD security questions; 2602.05870 likewise, its open item is a QKD key-rate constant).

---

## Ranked shortlist

| id | one-line problem | source | tract. | 10p fit |
|---|---|---|---|---|
| `shannon-entropy-4` | Is the *extended* left sandwiched Renyi radius ever strictly smaller than the nonextended one? | arXiv:2407.13728 (2024) | 8 | 10 |
| `shannon-entropy-2` | Characterize states with zero mutual-information variance; does I_{1/2}^{down-down} != I imply V != 0? | arXiv:2406.03213 (2024) | 8 | 9 |
| `shannon-entropy-3` | Conditional channel min-entropy of white-noise-mixed unitaries equals its Choi-state value in all dimensions | arXiv:2604.01217 (2026) | 8 | 9 |
| `shannon-entropy-9` | Data-processing inequality for the cumulant-based relative quantumness under commutativity-preserving channels | arXiv:2606.31205 (2026) | 8 | 9 |
| `shannon-entropy-1` | Sharp (optimal) uniform continuity modulus for quantum mutual information / CMI | arXiv:2607.24687 (2026) | 7 | 9 |
| `shannon-entropy-6` | Is the conclusive-identification quantum advantage exactly multiplicative, QA(N^{x m}) = QA(N)^m? | arXiv:2604.00089 (2026) | 7 | 9 |
| `shannon-entropy-5` | Maximum achievable gap chi(S_N) - xi(S_N) (chromatic number vs orthogonal rank) for |X| symbols | arXiv:2604.00089 (2026) | 7 | 8 |
| `shannon-entropy-11` | When does almost-i.i.d. behaviour leave the reliability function unchanged? | arXiv:2605.18726 (2026) | 7 | 8 |
| `shannon-entropy-12` | Can a divergence relative expansion coefficient vanish while the Riemannian one stays positive? | arXiv:2510.06183 (2025) | 6 | 8 |
| `shannon-entropy-8` | Are the EA, NS and meta-converse *error* exponents equal (below capacity)? | arXiv:2410.21124 (2024) | 6 | 7 |
| `shannon-entropy-10` | Second-order / small-deviation constant for channel interconversion | arXiv:2509.15200 (2025) | 6 | 7 |
| `shannon-entropy-7` | No critical rate in the error exponent for general quantum channel simulation | arXiv:2410.10770 (2024) | 5 | 6 |

---

## shannon-entropy-1 — Sharp (optimal) uniform continuity modulus for quantum mutual information / CMI

**Source:** arXiv:2607.24687, `2607.24687/theorem_1_1_state_only.tex`, ~line 416  
**Asked by:** Mario Berta, Pablo Costa Rico, Gereon Kossmann, Ludovico Lami, Julius A. Zeiss (RWTH Aachen / SNS Pisa), in the Conclusion of 'Sharp continuity of quantum conditional entropy'; the parent problem was posed by Nilanjana Datta at the BIRS 26w5621 open-problem session (2026)

**Verbatim tex quote:**

```tex
Natural next steps are to propagate this improvement
through applications in quantum information theory and to seek sharp
moduli of continuity for quantum mutual information and quantum conditional mutual
information.  Further directions include bounds parameterized by
fidelity or purified distance, energy-constrained infinite-dimensional
versions, and a formulation in terms of quantum couplings that may
connect the classical and quantum arguments.
```

**Precise restatement.** Determine the exact (optimal) dimension-only uniform continuity modulus for quantum mutual information I(A:B) and for quantum conditional mutual information I(A:B|C). Concretely: for bipartite (resp. tripartite) states rho, sigma with trace distance T(rho,sigma) <= delta and d_A = dim A, d_B = dim B, find the smallest function g(delta, d_A, d_B) such that |I(A:B)_rho - I(A:B)_sigma| <= g, and exhibit states attaining it. The state-of-the-art bounds are the Alicki-Fannes-Winter-type estimates 2 delta log(d_A d_B) + (1+delta) h_2(delta/(1+delta)); the analogue of the newly settled sharp conditional-entropy modulus h_2(delta) + delta log(d^2-1) is unknown. A closely related sub-question, also flagged: sharp continuity moduli parameterized by fidelity/purified distance rather than trace distance.

**Why it matters.** Uniform continuity bounds for entropies are the workhorse constants in one-shot and finite-blocklength converse proofs (smoothing arguments, approximate error correction, capacity continuity, resource-theory monotone estimates). Every factor-of-2 in this modulus propagates into every application. The conditional-entropy case was a named open problem for ~6 years (Wilde's conjecture, 2020) and was raised by Nilanjana Datta at the open-problem session of the Banff/BIRS workshop 26w5621 'Additivity Problems in Quantum and Classical Information Theory' (12-17 July 2026); it was settled in July 2026. Mutual information and CMI are the natural, explicitly-named next targets, and they are still open with a fresh, elementary technique (the 'canonical complement' construction) now available.

**Tractability 7 - The conditional-entropy proof is elementary and self-contained (one construction: the canonical complement state sigma-hat plus a Weyl-covariance/majorization argument). Mutual information is I(A:B) = H(A) - H(A|B), and the two terms have *different* extremal configurations, so the sharp constant is not simply additive; but the same canonical-complement + Schmidt-number-hierarchy machinery plausibly transfers. Classical sharp analogue (Alhejji-Smith style) for mutual information would be the first milestone and may already be a paper. CMI is harder (no known classical sharp modulus), so a 10-page paper should target mutual information first and treat CMI as a bonus / lower-bound-example section.**

**Ten-page fit:** 9/10

**Attack ideas:**

- Adapt the 'canonical complement' construction of Berta-Costa Rico-Kossmann-Lami-Zeiss: for the optimal sigma, build sigma-hat supported on the orthocomplement of the maximal eigenvector in the (d^2-1)-dimensional traceless sector; the log(d^2-1) arises as the dimension of the adjoint representation orbit.
- Majorization / Schur-convexity: reduce the optimisation over state pairs at fixed trace distance to a one-parameter family of 'staircase' spectra, as in Alhejji-Smith's conditional-fibre decomposition; then the extremal problem is a finite-dimensional concave maximisation.
- Optimal transport / quantum couplings: the paper itself flags a coupling formulation. Use the quantum Wasserstein-of-order-1 or the Bures/purified-distance coupling to interpolate rho -> sigma along a geodesic and integrate the derivative of I(A:B); sharpness then reduces to identifying the extremal geodesic.
- Representation theory: the log(d^2-1) constant is exactly log dim su(d); for mutual information one expects log(d_A^2-1) + log(d_B^2-1)-type or log(d_A d_B)^2-1 constants. Compute the extremal orbits under the U(d_A) x U(d_B) action and use Schur-Weyl to identify the maximiser.
- Convex-geometry: the modulus is the support function of the set {(I(A:B)_rho - I(A:B)_sigma) : T <= delta}; compute its concave envelope via a Lagrangian/SDP hierarchy and guess-and-verify the extremiser numerically for d=2,3 before proving.
- Lieb-Ruskai SSA remainder terms: CMI continuity is bounded below by the known Fawzi-Renner recoverability lower bound; matching upper and lower constructions may pin the constant.

**Openness-check search terms:** `sharp continuity bound quantum mutual information`; `optimal uniform continuity bound conditional mutual information`; `Alhejji Smith sharp modulus mutual information`; `tight continuity bound quantum mutual information trace distance`; `continuity bound conditional mutual information log(d^2-1)`

---

## shannon-entropy-2 — Characterize states with zero mutual-information variance; does I_{1/2}^{down-down} != I imply V != 0?

**Source:** arXiv:2406.03213, `2406.03213/operational.tex`, ~line 663  
**Asked by:** Laura Burri (ETH Zurich), 'Doubly minimized Petz and sandwiched Renyi mutual information: Operational interpretation from binary quantum state discrimination', Remarks 'Direct exponent' and 'Strong converse exponent' (2024)

**Verbatim tex quote:**

```tex
Characterizing the class of states whose mutual information variance is zero is left as an open problem. 
In particular, we leave open the question of whether any $\rho_{AB}\in \mathcal{S}(AB)$ such that 
$I_{1/2}^{\downarrow\downarrow}(A:B)_\rho\neq I(A:B)_\rho$ has non-zero mutual information variance.
```

**Precise restatement.** The mutual information variance V(A:B)_rho is the second derivative at alpha=1 of the doubly minimized sandwiched Renyi mutual information (equivalently the variance of the 'mutual information operator' log rho_AB - log rho_A - log rho_B under rho_AB, suitably defined). Known examples with V=0: product states, pure states with flat Schmidt spectrum, copy-CC states with flat marginal. Open: (a) characterize exactly the set {rho_AB : V(A:B)_rho = 0}; (b) prove or refute the implication V(A:B)_rho = 0 => I_{1/2}^{down-down}(A:B)_rho = I(A:B)_rho, i.e. that the doubly minimized sandwiched Renyi mutual information is constant on [1/2,1] exactly on the zero-variance states. The dual statement at alpha=infinity, V(A:B)_rho = 0 => I(A:B)_rho = tilde-I_infinity^{down-down}(A:B)_rho, is also left open (same paper, line 836).

**Why it matters.** The variance V(A:B) is precisely the second-order (dispersion) constant in the finite-blocklength expansion of the mutual-information-based hypothesis-testing problem, and it is the degenerate case that forces the awkward 'assuming non-zero variance' hypothesis in the direct-exponent and strong-converse-exponent theorems of the paper. Removing that hypothesis - or characterizing when it fails - cleans up the operational interpretation of doubly minimized Renyi mutual information and makes the second-order/moderate-deviation expansions unconditional. This is exactly the 'improvable constant / degenerate-case' style of question the campaign wants.

**Tractability 8 - This is a concrete rigidity/equality-case question about a smooth one-parameter family of variational quantities. The variance vanishes iff the map alpha -> I_alpha^{down-down} is affine near alpha=1, which by strict convexity arguments should force an operator equation of the form log rho_AB - log(sigma_A ⊗ sigma_B) = const on supp(rho). Equality conditions in Golden-Thompson / Araki-Lieb-Thirring, or in the variational (Hayashi-Tomamichel) formula, are the natural technical tool. The class of examples given (product, flat-Schmidt pure, flat copy-CC) strongly suggests the answer is 'rho_AB is a uniform mixture over a maximally-correlated / flat structure', which is guessable and then provable.**

**Ten-page fit:** 9/10

**Attack ideas:**

- Equality-case analysis in the variational formula for the sandwiched Renyi divergence (Frenkel's integral representation, or the Hayashi-Tomamichel dual): V=0 forces a.e. equality in a Cauchy-Schwarz / Jensen step, giving an operator identity.
- Differential geometry of the quantum information manifold: V(A:B) is a Fisher-information-type quantity (BKM metric) of the curve alpha -> minimizing sigma_A ⊗ sigma_B; V=0 means the curve is a geodesic degenerate point. Use the Amari-Nagaoka e-/m-geodesic duality.
- Reduce to the commutative case by pinching: if V(A:B)_rho=0 then V must vanish for every pinched version; classical characterization of zero mutual-information variance (log p(x,y)/p(x)p(y) is a.s. constant) then lifts, modulo noncommutative corrections.
- Algebraic-geometry / real-algebraic characterization: the zero-variance locus is a real algebraic subvariety of the state space defined by tr[rho (L)^2] = (tr[rho L])^2 with L the mutual-information operator; compute its irreducible components for qubit-qubit by Groebner basis and conjecture the general pattern.
- Check the implication direction by searching for a counterexample among rank-deficient / boundary states, where the doubly-minimized quantity can be flat for support reasons (an SDP scan over low-dimensional states).

**Openness-check search terms:** `mutual information variance zero characterization quantum`; `doubly minimized sandwiched Renyi mutual information variance`; `quantum mutual information dispersion vanishes`; `Burri doubly minimized Renyi mutual information open problem`

---

## shannon-entropy-3 — Conditional channel min-entropy of white-noise-mixed unitaries equals its Choi-state value in all dimensions

**Source:** arXiv:2604.01217, `2604.01217/paper_corrected.tex`, ~line 1177  
**Asked by:** Himanshu Badhani and Siddhartha Das (IIIT Hyderabad), 'Conditional channel entropy sets fundamental limits on thermodynamic quantum information processing' (2026)

**Verbatim tex quote:**

```tex
Based on numerical results, we observe that the \autoref{prop:two-qubit-un} will hold for a broad class of channels that can be represented as noisy unitaries on $\mathbbm{C}^2\times\mathbbm{C}^2$: let $\n_p:=p\mathcal{R}^{\pi}+(1-p)\U$ for $p\in[0,1]$, then $S_\infty[A|B]_{\n_p}=S_{\infty} (R_AA|R_BB)_{\Phi^{\n_p}}-\log|A'|$. We plot these instances for some special two-qubit unitaries in \autoref{fig:plots}. We conjecture that \autoref{prop:two-qubit-un} can be extended to all unitaries with added white noise. We leave this as an open problem.
```

**Precise restatement.** For a bipartite channel N: A'B' -> AB, the conditional channel min-entropy is S_inf[A|B]_N = -inf over channels Q: B'->B of D_inf(Phi^N || 1_{R_A A} ⊗ Phi^Q) - log|A'|, whereas the Choi-state conditional min-entropy optimizes over arbitrary states sigma_{R_B B}. Proposition (proved) : the two coincide for every unitary channel U with |B'|=|B|=2, because the optimal sigma, namely sqrt(Phi^U_{R_B B}) / tr sqrt(Phi^U_{R_B B}), is itself the Choi state of a CPTP map in that case. Conjecture: the same identity S_inf[A|B]_{N_p} = S_inf(R_A A | R_B B)_{Phi^{N_p}} - log|A'| holds for every white-noise-mixed unitary N_p = p R^pi + (1-p) U (R^pi the completely randomizing/replacer channel), in all dimensions, not just for two qubits. Equivalently: for such N_p the normalized square root of the B-marginal of the Choi state is always (proportional to) a Choi state of a channel, i.e. it has the correct partial trace.

**Why it matters.** It says exactly when the channel-conditional min-entropy (an operationally meaningful quantity: it controls one-shot distillation of the identity gate and the simulation cost under conditional Gibbs-preserving superchannels, and detects signaling) collapses to the much easier state-conditional min-entropy of the Choi state. That collapse turns an optimization over channels into an SDP-free closed form and makes the conditional-athermality rates computable for a whole physically natural family (noisy gates). It is a small, self-contained structural lemma about square roots of Choi states - exactly a 10-page theorem.

**Tractability 8 - The problem reduces to a concrete matrix question: is tr_A sqrt(Phi^{N_p}_{R_B B}) proportional to the identity (equivalently is the normalized square root a valid Choi state)? For N_p = p R^pi + (1-p) U the Choi state is an explicit rank-structured operator (a convex combination of a maximally mixed piece and a pure maximally entangled piece after the unitary), so its square root can be computed in closed form via the operator-Schmidt / Pauli decomposition of U. The two-qubit proof already exists (Lemma on Choi states of two-qubit unitary channels); the obstruction in higher dimension is that sqrt of a sum is not the sum of sqrts, but for a rank-one-plus-multiple-of-identity operator the square root is explicit by the Sherman-Morrison-type formula for functions of rank-one perturbations.**

**Ten-page fit:** 9/10

**Attack ideas:**

- Explicit spectral calculus for rank-one perturbations of the identity: Phi^{N_p}_{R_B B} = p*(1/|B|^2) 1 + (1-p) * (partial trace of a maximally entangled state through U); use the Sherman-Morrison / Cauchy interlacing formula for f(A + c vv*) to compute sqrt in closed form and evaluate tr_{R_B}.
- Operator-Schmidt decomposition of the unitary U in the Pauli/Weyl basis; white noise acts as a uniform damping of all nontrivial Weyl coefficients, so the Choi state is 'Weyl-diagonalizable' and the square root is computable coefficient-wise for Clifford U.
- Convex-analysis: show the optimizer of the channel-constrained problem always lies on the boundary shared with the unconstrained one by a KKT/complementary-slackness argument for the min-entropy SDP; the constraint 'sigma is a Choi state' is a linear (partial-trace) constraint, so the question is whether the unconstrained optimizer already satisfies it.
- Random matrix theory / free probability for the large-dimension limit: for Haar-random U the marginal of the Choi state concentrates around the maximally mixed state, so the conjecture should hold asymptotically; use concentration to handle |A'| -> infinity and treat small dimensions by hand.
- Counterexample hunt: parametrize U by its two-qutrit Cartan/KAK invariants and evaluate both sides numerically over a grid before attempting a proof.

**Openness-check search terms:** `conditional channel min-entropy Choi state equality`; `conditional channel entropy noisy unitary white noise`; `channel min-entropy equals Choi min-entropy unitary`; `Badhani Das conditional channel entropy conjecture`

---

## shannon-entropy-4 — Is the *extended* left sandwiched Renyi radius ever strictly smaller than the nonextended one?

**Source:** arXiv:2407.13728, `2407.13728/Exclusion_v4.tex`, ~line 830  
**Asked by:** Kaiyuan Ji, Hemant K. Mishra, Milan Mosonyi, Mark M. Wilde, 'Barycentric bounds on the error exponents of quantum hypothesis exclusion' (Remark: Extended left divergence radii) (2024)

**Verbatim tex quote:**

```tex
Following the same reasoning as \eqref{eq:DPI-radius-1}--\eqref{eq:DPI-radius-2}, the extended left $\gd{D}$-radius can also be shown to obey the DPI as long as the extension of $\gd{D}$ does.  It remains an open question whether the right-hand side of \eqref{eq:oneshot-state} provides a strictly tighter converse bound compared to replacing the extended left sandwiched Rényi radius with the nonextended one.  More generally, we leave for future work to investigate the quantitative difference between the extended and nonextended left $\gd{D}$-radii.
```

**Precise restatement.** For a tuple rho_[r] of positive semidefinite operators, the left sandwiched Renyi radius is R^{D_alpha}(rho_[r]) = inf over states tau of max_x D_alpha(tau || rho_x). The 'extended' radius R^{D,ext}(rho_[r]) = inf over unit-trace Hermitian (not necessarily positive) operators tau in aff(D_A) of max_x D_alpha(tau || rho_x), where D_alpha is extended to Hermitian first arguments. Question: is R^{D,ext} ever strictly smaller than R^{D}, i.e. does allowing non-positive 'quasi-states' tau give a strictly tighter one-shot converse bound for quantum state exclusion? More generally, quantify sup over rho_[r] of R^{D} - R^{D,ext} (is the gap bounded? does it vanish for r=2? for classical/commuting tuples?).

**Why it matters.** The extended radius is the exact one-shot converse for quantum hypothesis exclusion; the nonextended one is the computable, better-understood object with known DPI, additivity and asymptotic (log-Euclidean Chernoff) behaviour. If they coincide - or differ by a controlled amount - the whole exclusion converse theory collapses onto standard multivariate Renyi radii, and the log-Euclidean Chernoff upper bound on the exclusion error exponent becomes provably the best achievable from this route. If they differ strictly, that pinpoints exactly where a genuinely new 'inherently multivariate' divergence is needed. Either answer is a clean, self-contained theorem about a convex optimization over the affine hull of the state space.

**Tractability 8 - This is a finite-dimensional convex-optimization comparison. Both objects are inf-max of a jointly convex function over convex sets, one of which (states) is the intersection of the other (affine hull, unit trace) with the PSD cone. A minimax/duality argument plus analysis of when the unconstrained minimizer is automatically PSD should settle it; small cases (r=2, qubits, commuting tuples) are directly computable. Likely outcome: equality for r=2 and for commuting families, strict gap for r>=3 with an explicit qutrit example.**

**Ten-page fit:** 10/10

**Attack ideas:**

- Sion minimax + Lagrangian duality: dualize the unit-trace constraint and show the dual of the extended problem drops the PSD dual cone; compare the two duals directly.
- Convex geometry of the affine hull: characterize when the minimizer of max_x D_alpha(tau||rho_x) over aff(D_A) lands in the PSD cone; this is a 'projection onto a cone' question amenable to Moreau decomposition.
- Perturbation/second-order analysis: expand D_alpha(tau||rho_x) around tau = the nonextended optimizer in a traceless Hermitian direction and check whether a descent direction exists that necessarily leaves the PSD cone.
- Explicit small examples: r=3 rank-one qutrit tuples (e.g. the three Yo-Oh / Kochen-Specker triads), where the barycentric problem is a 3-point Chebyshev-center problem and can be solved in closed form.
- Analogy with classical Chebyshev centers / Bregman-divergence barycenters: for classical distributions the extended radius corresponds to signed measures; the classical answer (probably equality by a rearrangement argument) is a warm-up and a source of the right technique.
- Numerical SDP/geodesically-convex optimization scan (alpha in [1/2,1], r up to 4, dim up to 4) to decide the answer before proving.

**Openness-check search terms:** `extended sandwiched Renyi radius nonextended gap`; `left divergence radius Hermitian unit trace exclusion`; `quantum hypothesis exclusion converse extended radius`; `barycentric Chernoff divergence exclusion open`

---

## shannon-entropy-5 — Maximum achievable gap chi(S_N) - xi(S_N) (chromatic number vs orthogonal rank) for |X| symbols

**Source:** arXiv:2604.00089, `2604.00089/arXiv.tex`, ~line 1171  
**Asked by:** Anushko Chattopadhyay, Ambuj, Rakesh Das, Smritikana Patra, Chitrak Roychowdhury, Manik Banik, Amit Mukherjee, 'Conclusive Identification Via Noisy Classical Channel: Superactivation and Quantum Advantage' (Open Problems, item 2) (2026)

**Verbatim tex quote:**

```tex
\item[2)] \textbf{Larger quantum advantage gaps.} All three explicit examples achieve a gap of $\chi(\mathtt{S}_N) - \xi(\mathtt{S}_N) = 1$. Can larger gaps be achieved by other KS systems or contextuality constructions, and what is the maximum achievable gap for a given $|X|$?
```

**Precise restatement.** For a symmetric not-fully-corrupted classical channel N: X -> X, the paper shows that the minimum amount of noiseless classical side-channel needed to superactivate conclusive identification is the chromatic number chi(S_N) of the support graph S_N, while the minimum noiseless *quantum* side-channel dimension is the orthogonal rank (minimum orthogonal representation dimension) xi(S_N). The quantum advantage is the gap chi(S_N) - xi(S_N). All three exhibited examples (KS_18^4, YO_13^3, YO_14^4) give gap exactly 1. Open: what is the maximum of chi(G) - xi(G) over graphs G of order |X| that arise as support graphs of such channels (equivalently, over orthogonality graphs of vector systems in C^d), and can it be made to grow with |X|?

**Why it matters.** This is the quantitative content of a brand-new superactivation phenomenon in zero-error information theory: it converts 'quantum contextuality helps' from a qualitative statement into a separation constant. A construction giving an unbounded (or polynomially growing) gap would be a genuinely new zero-error quantum advantage, and it is pure combinatorics/algebraic geometry (orthogonal representations of graphs) rather than heavy quantum machinery. The literature on orthogonal rank vs chromatic number (Lovasz theta, quantum chromatic number, Kochen-Specker sets) gives ready-made tools, so a 10-page paper can plausibly settle the growth rate.

**Tractability 7 - The graph-theoretic core (separating orthogonal rank xi from chromatic number chi) has a substantial existing literature: random graphs, Kneser-type constructions and the Cameron-Montanaro-Newman-Severini-Winter quantum chromatic number give large chi/xi ratios. The real work is checking which graphs are realizable as support graphs S_N of a symmetric not-fully-corrupted channel with the required diameter-two/no-isolated-vertex conditions, and translating the graph separations back into channel families. That realizability check is the novel, paper-sized contribution. Risk: the graph separation may already be known and the paper reduces to a translation - openness check is essential.**

**Ten-page fit:** 8/10

**Attack ideas:**

- Import known separations between orthogonal rank xi(G) and chromatic number chi(G): Kneser graphs, Hadamard/quadratic-residue graphs, and the Frankl-Rodl style constructions used for the quantum chromatic number (Cameron-Montanaro-Newman-Severini-Winter).
- Random graph / probabilistic method: for G(n,1/2), chi ~ n/(2 log n) while xi is bounded below only by clique-type quantities; establish xi = O(sqrt(n)) or similar via random orthogonal representations to force a large gap, then realize G as a support graph.
- Algebraic geometry: orthogonal representations of a graph in C^d form a real algebraic variety; use dimension counting (the 'Lovasz-Saks-Schrijver' variety) to bound the minimum d, giving upper bounds on xi.
- Lovasz theta sandwich: xi >= theta-bar-type lower bounds and chi <= (fractional chromatic) upper bounds; find graphs where the sandwich is wide.
- Kochen-Specker set combinatorics: chains/products of KS sets multiply the gap; check whether the tensor/lexicographic product of support graphs corresponds to a product of channels, giving gap amplification for free.
- Ramsey-type upper bound: prove chi(G) - xi(G) = O(f(|X|)) using the fact that a d-dimensional orthogonal representation yields a colouring with at most g(d) colours for graphs of bounded diameter.

**Openness-check search terms:** `orthogonal rank chromatic number gap maximum`; `quantum chromatic number separation orthogonal representation`; `zero-error superactivation chromatic number orthogonal rank channel`; `conclusive identification index quantum advantage gap`

---

## shannon-entropy-6 — Is the conclusive-identification quantum advantage exactly multiplicative, QA(N^{x m}) = QA(N)^m?

**Source:** arXiv:2604.00089, `2604.00089/arXiv.tex`, ~line 1172  
**Asked by:** Anushko Chattopadhyay, Ambuj, Rakesh Das, Smritikana Patra, Chitrak Roychowdhury, Manik Banik, Amit Mukherjee, 'Conclusive Identification Via Noisy Classical Channel: Superactivation and Quantum Advantage' (Open Problems, item 3) (2026)

**Verbatim tex quote:**

```tex
\item[3)] \textbf{Tight characterization of quantum advantage.} Theorem~\ref{theo8} gives a lower bound on $\mathtt{QA}(N^{\times m})$. Is $\mathtt{QA}(N^{\times m}) = \mathtt{QA}(N)^m$ exactly, or can the bound be improved?
```

**Precise restatement.** QA(N) denotes the quantum advantage factor of a channel N in the conclusive identification task (the ratio by which quantum side-assistance beats classical side-assistance, governed by chi(S_N)/xi(S_N)). The paper proves QA(N^{x m}) >= QA(N)^m for the m-fold (parallel) product of the channel. Open: is this multiplicativity exact, i.e. QA(N^{x m}) = QA(N)^m, or is the quantum advantage strictly supermultiplicative (which would be a new superactivation-of-advantage phenomenon)? Equivalently, in graph terms: does the support graph obey chi(G^{box/tensor m}) = chi(G)^m and xi(G^{...m}) = xi(G)^m for the relevant graph product?

**Why it matters.** A multiplicativity/non-multiplicativity question of exactly the sort that orbits the big additivity problems but is finite and combinatorial: the relevant graph parameters (chromatic number and orthogonal rank of graph products) are classical objects whose multiplicativity is subtle (cf. Hedetniemi's conjecture and its recent refutation by Shitov, and the known non-multiplicativity of Shannon capacity/Lovasz theta). Settling it either provides a clean 'the advantage is exactly exponential' theorem, or a new superactivation phenomenon. Very well suited to a short paper because the counterexample search space is finite graphs.

**Tractability 7 - Direct reduction to multiplicativity of chi and xi under the graph product induced by channel tensoring. Shitov's refutation of Hedetniemi's conjecture (2019) supplies a ready-made source of non-multiplicativity for chromatic number under the categorical product; the question is whether that product is the one induced here and whether the exponential-vs-linear normalisation preserves the counterexample. Orthogonal rank is submultiplicative by tensoring representations, so a gap would come from chi. The main risk is bookkeeping about which graph product arises.**

**Ten-page fit:** 9/10

**Attack ideas:**

- Identify precisely the graph product: for N^{x m} the support graph is the tensor/categorical or strong product of S_N with itself; then chi of the categorical product is exactly the setting of Hedetniemi's conjecture, refuted by Shitov (2019) - port the counterexample.
- Orthogonal rank under products: xi(G x H) <= xi(G) xi(H) via tensoring orthogonal representations; look for strict inequality using Lovasz theta / vector-chromatic lower bounds.
- Fractional relaxations: the fractional chromatic number IS multiplicative under the categorical product, so any non-multiplicativity must come from the integrality gap - quantify it.
- Shannon-capacity analogy: Haemers bound and Alon's non-multiplicativity constructions for Shannon capacity of graph unions are a template for building non-multiplicative examples here.
- Exhaustive/SAT search over small support graphs (|X| <= 8) with an SMT solver to certify chi and xi of products, to decide the answer empirically first.

**Openness-check search terms:** `multiplicativity quantum advantage conclusive identification`; `chromatic number categorical product Hedetniemi orthogonal rank`; `orthogonal rank multiplicative graph product`; `superactivation quantum advantage tensor power channel identification`

---

## shannon-entropy-7 — No critical rate in the error exponent for general quantum channel simulation

**Source:** arXiv:2410.10770, `2410.10770/main.tex`, ~line 1036  
**Asked by:** Aadil Oufkir, Yongsheng Yao, Mario Berta, 'Exponents for classical-quantum channel simulation in purified distance' (2024)

**Verbatim tex quote:**

```tex
In contrast to previous work~\cite{LiYao2021reliable}, our characterization of the error exponents does not  exhibit a critical rate. Hence, we address the gap in the error exponent in the high-rate regime for classical-quantum channel simulation. We conjecture that there is no critical rate in the error exponent for general quantum channel simulation, and we leave this as an open question for future research. Another interesting open question is to determine the exponents of channel simulation under the diamond distance in the quantum setting.
```

**Precise restatement.** For entanglement-assisted / non-signaling-assisted simulation of a fully quantum channel W at classical communication cost rate r, the paper conjectures that the optimal error exponent is given by the single-letter expression sup_{alpha >= 0} (alpha/2)(r - tilde-I_{1+alpha}(W)) with NO critical rate, i.e. the sandwiched Renyi mutual information optimization stays unrestricted over the whole rate range (this is proved for classical-quantum channels in purified distance; Li-Yao's earlier characterization for quantum channels had a critical rate above which the formula changes). Sub-question, also stated open: determine the error and strong converse exponents for quantum channel simulation under the DIAMOND norm rather than purified distance.

**Why it matters.** 'Critical rate or not' is precisely the kind of sharp-vs-loose structural constant the campaign targets: it decides whether a large-deviation exponent is given by one clean single-letter formula on the whole rate range or is piecewise. Channel simulation is the reverse Shannon theorem's quantitative core, and the exponent feeds into quantum rate-distortion, decoupling and soft covering. The c-q case is already done by the same authors using a rounding technique, so the fully quantum gap is well-scoped.

**Tractability 5 - The c-q proof relies on (i) exact exponents for non-signaling strategies via partially smoothed max-information and (ii) the Berta-Fawzi-Oufkir rounding/approximation-algorithm bridge from non-signaling to entanglement-assisted. Both steps have known but dimension-dependent quantum analogues; the obstruction is that the quantum rounding guarantee currently loses a factor that destroys the exponent. A 10-page paper could plausibly settle the non-signaling case fully quantum (removing the critical rate there) and leave the EA case, which would already be a solid result.**

**Ten-page fit:** 6/10

**Attack ideas:**

- Partially smoothed max-information: compute its exact exponent in the quantum case via a minimax/Sion argument plus Holder-type inequalities for sandwiched Renyi divergences (Li-Wilde-Datta).
- Rounding technique of Berta-Fawzi-Oufkir: improve the approximation ratio for fully quantum channels from dimension-dependent to dimension-independent using operator Chernoff / matrix concentration.
- Convex duality: the critical rate in Li-Yao arises from a boundary of the domain where the optimizer hits the constraint alpha >= 1; show the constraint is never active by a strict-monotonicity argument for tilde-I_alpha.
- Diamond-norm variant: use the 'amortized' channel divergence machinery (Berta-Wilde) and the equivalence between diamond-norm simulation and worst-case-input purified distance up to dimension factors.
- Import from classical large deviations: Gallager's shaping/method-of-types argument for the classical reverse Shannon theorem may transfer via pinching (Hayashi) at a polynomial-in-n cost that does not affect the exponent.

**Openness-check search terms:** `critical rate error exponent quantum channel simulation`; `reverse Shannon theorem error exponent sandwiched Renyi no critical rate`; `quantum channel simulation diamond norm exponent`; `partially smoothed max-information exponent`

---

## shannon-entropy-8 — Are the EA, NS and meta-converse *error* exponents equal (below capacity)?

**Source:** arXiv:2410.21124, `2410.21124/main-quantum.tex`, ~line 1057  
**Asked by:** Aadil Oufkir and Mario Berta, 'Quantum channel coding: Approximation algorithms and strong converse exponents' (Conclusion) (2024)

**Verbatim tex quote:**

```tex
We explored entanglement-assisted quantum channel coding from an algorithmic point of view. We developed approximation algorithms for the entanglement-assisted success probability using non-signaling relaxation in the quantum-classical and in the quantum setting. As an application, we provided an alternative proof for the characterization of the entanglement-assisted strong converse exponent. The achievability proof proceeds by connecting the entanglement-assisted (EA), non-signaling (NS), and meta-converse (MC) strong converse exponents. The latter is then deduced from the inherent relation between the meta-converse and composite hypothesis testing. While this technique worked effectively for strong converse exponents, it remains unclear whether the EA, NS, and MC error exponents are equal. Moreover, obtaining tight approximation bounds in the fully quantum setting remains an open problem.
```

**Precise restatement.** For classical communication over a quantum channel below capacity, three success-probability quantities are defined: EA (entanglement-assisted), NS (non-signaling-assisted) and MC (meta-converse / hypothesis-testing relaxation). The paper proves EA, NS and MC have the SAME strong converse exponent (rates above capacity), via a dimension-dependent approximation ratio. Open: are the ERROR exponents (rates below capacity) of EA, NS and MC also equal? Equivalently, does the constant-factor approximation EA >= c * NS with c independent of the blocklength survive in the low-rate regime, or is there a strict exponent separation? Second, closely related open problem: obtain approximation ratios for fully quantum channels that are independent of (or only mildly dependent on) the output dimension.

**Why it matters.** The meta-converse and non-signaling relaxation are the two standard computable proxies for entanglement-assisted capacity; whether they are exponent-tight below capacity determines whether SDP-computable bounds give the true finite-blocklength/error-exponent behaviour. It is the natural companion to the already-settled strong-converse case, and the technique (approximation algorithms / rounding for the success probability) is imported from theoretical computer science, which fits the campaign's 'obscure tool from another field' preference.

**Tractability 6 - A constant-factor approximation between success probabilities automatically preserves exponents; the strong-converse case worked because the ratio was 1/poly. Below capacity the success probability tends to 1 and one instead needs a constant-factor approximation of the ERROR probability, which is a strictly harder rounding guarantee. A 10-page paper could settle the c-q case (where the NS success probability is an LP with known structure) or exhibit an explicit separation for a small channel, both of which are publishable.**

**Ten-page fit:** 7/10

**Attack ideas:**

- Rounding for the failure probability: adapt Barman-Fawzi style approximation algorithms to approximate 1 - p_succ instead of p_succ, using a Chernoff-type derandomization of the NS optimal strategy.
- LP/SDP duality: the NS success probability is exactly an SDP (Polyanskiy-Poor-Verdu meta-converse); compare its dual with the EA dual and bound the duality gap via a matrix Holder inequality.
- Explicit separation: for the classical binary symmetric channel the NS and unassisted error exponents are known to differ below the critical rate (sphere-packing vs random coding); check whether the analogous gap survives entanglement assistance for a qubit dephasing channel.
- Use the known EA error exponent lower bound (Renes / Cheng's integral pretty-good measurement, arXiv:2507.06232) and the NS upper bound and compare them numerically over a family of qubit channels.
- Import approximation-algorithm machinery: the 'oblivious rounding' and 'correlated rounding' techniques from Unique-Games-style algorithms give constant-factor guarantees for bilinear maximizations of exactly this shape.

**Openness-check search terms:** `entanglement-assisted non-signaling meta-converse error exponent equal`; `approximation algorithm entanglement-assisted success probability error exponent`; `non-signaling assisted error exponent quantum channel coding`; `meta-converse error exponent tight quantum`

---

## shannon-entropy-9 — Data-processing inequality for the cumulant-based relative quantumness under commutativity-preserving channels

**Source:** arXiv:2606.31205, `2606.31205/section07.tex`, ~line 298  
**Asked by:** Atirat Meunson and Tanapat Deesuwan (Quantum Computing and Information Research Centre QX, Mahidol University), 'Cumulant-based quantum relative Renyi functional' (2026)

**Verbatim tex quote:**

```tex
\begin{conjecture}[QDPI at $\alpha=0$ for non-commuting inputs under CoP channels]
\label{conj:QDPI-alpha0}
Let $\rho,\sigma)\in \mathcal D(\mathcal H)\times\mathcal D(\mathcal H)$
satisfy $[\rho,\sigma]\neq0,$ where $\rho_\varepsilon,\sigma_\varepsilon$
are the regularized states defined in Eq.\eqref{state_regularized}.
Suppose that $\mathcal N $ is a CoP channel satisfying $\operatorname{supp}\!\bigl(\mathcal N(\rho_\varepsilon)\bigr) \subseteq\operatorname{supp}\!\bigl(\mathcal N(\sigma_\varepsilon)\bigr). $
Then,
\begin{equation}
    Q(\rho_\varepsilon\|\sigma_\varepsilon)
    \geq
    Q\left(
        \mathcal N(\rho_\varepsilon)\|\,
        \mathcal N(\sigma_\varepsilon)
    \right) \geq 0.
\end{equation}
\end{conjecture}
```

**Precise restatement.** Define the cumulant-based quantum relative Renyi functional S_alpha^Q(rho||sigma) from the cumulant generating function of the relative surprisal operator, and set the 'relative quantumness' Q(rho||sigma) := -S_0^Q(rho_eps||sigma_eps) at alpha = 0 (with epsilon-regularized full-rank states). The paper proves Q(rho||sigma) = 0 iff [rho,sigma] = 0, and Q > 0 otherwise. Conjecture: Q is monotone non-increasing under every commutativity-preserving (CoP) channel N satisfying the support condition supp(N(rho_eps)) subset of supp(N(sigma_eps)). Note that CoP channels are completely classified: for qubits they are exactly the unital and the semi-classical channels; for dim >= 3 they are exactly the completely decohering channels and the nontrivial isotropic channels. So the conjecture is a data-processing inequality over an explicitly classified, very small family of channels. (The paper also states that the general-CPTP data-processing inequality for this functional is FALSE / remains open for arbitrary alpha.)

**Why it matters.** A brand-new candidate quantum Renyi divergence whose only missing structural property is data processing on a fully classified channel family. Because the CoP class is completely characterized (Yu et al., Guo et al.), the conjecture is a finite, checkable statement rather than an open-ended DPI question: for dim >= 3 one only has to handle completely decohering channels and isotropic channels; for qubits, unital plus semi-classical. That makes it an unusually well-posed 10-page target, and 5x10^4-sample Monte Carlo evidence already supports it.

**Tractability 8 - The channel class is classified into two/three explicit families and each is highly structured. For completely decohering channels the output states commute so the right-hand side is 0 and the claim is just Q >= 0, already proved. For isotropic channels N(X) = p X + (1-p) tr(X) 1/d (or its transpose variant) the images are affine deformations of the inputs, so Q(N(rho)||N(sigma)) can be computed by explicit spectral perturbation. For qubit unital channels, use the Bloch-ball picture: [rho,sigma] != 0 iff the Bloch vectors are non-parallel, and a unital qubit channel is a contraction of the Bloch ball, so 'degree of non-commutativity' should contract. The main technical work is a closed-form or integral representation of S_0^Q.**

**Ten-page fit:** 9/10

**Attack ideas:**

- Bloch-ball geometry for qubits: express Q(rho||sigma) as a function of |r x s| (cross product of Bloch vectors); unital channels act as contractions A of the ball, and |Ar x As| <= ||A||^2 |r x s| by the compound-matrix / second exterior power inequality - this is exactly a statement about the second compound of a contraction.
- Exterior algebra / compound matrices: non-commutativity measures are naturally functions of Lambda^2 of the operators; monotonicity under channels becomes a statement about the induced map on the second exterior power (Bapat-Sunder type results).
- Isotropic channels: N_p(X) = p X + (1-p) tr(X) 1/d and the transpose variant; compute S_0^Q(N_p(rho)||N_p(sigma)) exactly via a rank-one-perturbation spectral formula and check monotonicity in p by differentiation.
- Integral/Frenkel representation of the relative surprisal cumulant generating function, then term-by-term DPI on each layer.
- Operator convexity: identify the function f such that Q is an f-divergence-like quantity restricted to CoP channels; if f is operator convex, Petz's theorem gives DPI immediately - determining whether such an f exists is itself the paper.
- Random-matrix stress test: extend the Monte Carlo to non-CoP isotropic-like channels to delimit exactly where the inequality fails, which sharpens the statement.

**Openness-check search terms:** `cumulant-based quantum relative Renyi functional data processing`; `commutativity preserving channel data processing inequality relative quantumness`; `relative quantumness monotone CoP channel`; `Meunson Deesuwan cumulant Renyi QDPI`

---

## shannon-entropy-10 — Second-order / small-deviation constant for channel interconversion

**Source:** arXiv:2509.15200, `2509.15200/main.tex`, ~line 995  
**Asked by:** Aadil Oufkir, Yongsheng Yao, Mario Berta, 'Strong converse exponent of channel interconversion' (Conclusion) (2025)

**Verbatim tex quote:**

```tex
Our analysis is starting from the strong converse exponent methods in \cite{Dueck1979Jan, csiszar2011information, MosonyiOgawa2017strong, Li2023Nov, Berta2024Oct}, combined with an improved first-order achievability scheme. However, several open questions remain. In particular, understanding the small deviation regime and the precise characterization of error exponents appear to require new techniques. We leave these as interesting directions for future research.
```

**Precise restatement.** For the channel interconversion problem (simulating m = ceil(kr) uses of a target channel T from n uses of a source channel W, entanglement-assisted, error measured in purified distance), the paper determines the exact strong converse exponent, sup_{1<p<2} ((2-p)/p)(r * tilde-I_{p/2}(T) - tilde-I_{p/(2(p-1))}(W)). Open: (a) the SMALL-DEVIATION (second-order / dispersion) regime, i.e. the O(1/sqrt(n)) correction to the optimal conversion rate r*(n, epsilon) = r* + a(epsilon)/sqrt(n) + o(1/sqrt(n)) and the constant a(epsilon) in terms of channel dispersions; (b) the exact ERROR exponent (below the interconversion capacity), for which the paper only has bounds.

**Why it matters.** Second-order constants are the single most PC-aligned deliverable in this area (Tomamichel, Datta, Fawzi, Berta all work on exactly these). Channel interconversion generalizes channel simulation and channel coding simultaneously, so a second-order expansion here would specialize to several known results and be new in general. The first-order and large-deviation ends are now nailed down by this paper, which is exactly the situation in which the second-order constant is the natural next 10-page theorem.

**Tractability 6 - Second-order expansions for one-shot conversion tasks are usually obtained by combining a one-shot achievability/converse pair with a Berry-Esseen / central-limit argument on the information-spectrum quantity; the ingredients (partially smoothed max-information, meta-converse, the improved first-order achievability of this paper) exist. Difficulty: interconversion has TWO channels and hence a difference of two information-spectrum random variables, so the CLT has to handle a ratio/difference with possibly degenerate variance (linking to problem shannon-entropy-2). A 10-page paper doing the classical case in full plus the c-q case is realistic.**

**Ten-page fit:** 7/10

**Attack ideas:**

- Berry-Esseen on the difference of information-spectrum random variables of source and target channel; the second-order constant should be a combination sqrt(r V(T) + V(W)) Phi^{-1}(epsilon).
- One-shot bounds via partially smoothed max-information plus the Dupuis/Anshu-Jain-Warsi convex-split lemma, then asymptotic expansion.
- Nagaoka-Hayashi / Gaussian approximation for the meta-converse, as in Tomamichel-Tan's second-order channel coding.
- Handle degenerate dispersion via the moderate-deviation regime (Chubb-Tan-Tomamichel), which interpolates and avoids the CLT degeneracy.
- Reverse Shannon theorem specialisation: set T = identity channel to recover known second-order channel simulation results as a consistency check.
- For the error exponent: use the operator layer cake theorem / integral pretty-good measurement of Cheng et al. (arXiv:2507.06232) which recently produced dimension-free constants for packing problems.

**Openness-check search terms:** `second order asymptotics channel interconversion`; `channel simulation second order dispersion quantum`; `small deviation regime channel conversion quantum`; `error exponent channel interconversion`

---

## shannon-entropy-11 — When does almost-i.i.d. behaviour leave the reliability function unchanged?

**Source:** arXiv:2605.18726, `2605.18726/arXiv_v2.tex`, ~line 2139  
**Asked by:** Filippo Girardi, Nilanjana Datta, Giacomo De Palma, Ludovico Lami, 'Quantum Shannon theory made robust: a tale of three protocols for almost i.i.d. sources' (2026)

**Verbatim tex quote:**

```tex
It is not hard to imagine that the reason beyond the counterexample we have provided above is strictly connected to the first point. We leave as an open problem the investigation of the potential settings in which the almost i.i.d.\ behaviour of sequences of channel does not affect the reliability function.
```

**Precise restatement.** Call a sequence of channels (N_n) 'Wasserstein almost i.i.d.' if the quantum Wasserstein-1 distance between N_n and the i.i.d. channel N^{otimes n} is o(n). The paper exhibits a Wasserstein almost i.i.d. sequence whose reliability function (optimal error exponent for classical communication) is 0 while the i.i.d. one is positive - an infinite gap. Their upper bound splits into a term (a) reproducing the i.i.d. exponential decay and a term (b) bounding the probability that more than n*eta symbols are corrupted. Open: characterize the settings (i.e. conditions on the almost-i.i.d. perturbation, e.g. exponential concentration of the number of spoiled symbols) under which the reliability function of the almost-i.i.d. sequence EQUALS that of the i.i.d. channel. Concretely: prove that if the perturbation satisfies a large-deviation bound P(#spoiled > n*eta) <= exp(-n c(eta)) with c(eta) exceeding the target exponent, then E(r, N-tilde) = E(r, N).

**Why it matters.** This is quantum Shannon theory's robustness question: real devices are never exactly i.i.d., and the paper shows that the standard exponents can collapse entirely under arbitrarily small (in Wasserstein sense) perturbations. Pinning down the exact stability condition converts a cautionary counterexample into a usable theorem, and the natural tool - optimal transport / Wasserstein distances on quantum states - is precisely the kind of imported machinery the campaign favours. The companion open problem stated in the same conclusion (a finite-blocklength/one-shot theory of almost-i.i.d. resources) is an equally good target.

**Tractability 7 - The authors have already isolated the mechanism (term (b) must decay exponentially fast at a rate exceeding the target exponent). Turning that into a sharp sufficient-and-necessary condition is a large-deviations exercise on the coupling that realizes the Wasserstein distance. A clean theorem of the form 'exponential-Wasserstein-almost-i.i.d. implies reliability function preserved, and the exponential rate is necessary' is a very plausible 10-page result, with the existing counterexample serving as the sharpness witness.**

**Ten-page fit:** 8/10

**Attack ideas:**

- Define an exponential/Renyi-Wasserstein distance W_{1,exp} (transport cost with exponential moment penalty) and prove that o(n) in this stronger metric preserves the reliability function; show the counterexample fails it.
- Transport-entropy (Talagrand T_1 / T_2) inequalities: a T_1 inequality for the coupling gives sub-Gaussian concentration of the number of spoiled symbols for free.
- Sanov / Cramer large-deviation principle on the number of corrupted positions, combined with the method-of-types random-coding bound.
- Concentration of measure on the symmetric group / permutation-invariant couplings, since the perturbation is naturally exchangeable after symmetrization.
- Sub-additivity / Fekete argument for the almost-i.i.d. reliability function to establish existence of the limit before computing it.
- Compare with the classical arbitrarily-varying-channel and compound-channel literature (Ahlswede's elimination technique), which handles exactly this 'non-i.i.d. but nearly so' regime.

**Openness-check search terms:** `almost i.i.d. channel reliability function Wasserstein quantum`; `robust quantum Shannon theory almost iid error exponent`; `quantum Wasserstein distance channel coding exponent stability`; `Girardi Datta De Palma Lami almost iid`

---

## shannon-entropy-12 — Can a divergence relative expansion coefficient vanish while the Riemannian one stays positive?

**Source:** arXiv:2510.06183, `2510.06183/main.tex`, ~line 2316  
**Asked by:** Shreyas Iyer, Peixue Wu, Paula Belzig, Graeme Smith (Waterloo / IQC), 'Quantum f-divergences and Their Local Behaviour: An Analysis via Relative Expansion Coefficients' (Conclusion and Open Problems) (2025)

**Verbatim tex quote:**

```tex
Thirdly, based on a claim by \cite{Lesniewski_1999}, are there any cases where a divergence relative expansion coefficient is zero, but some Riemannian relative expansion coefficient for the same pair of channels is strictly positive? If the answer to this final question is negative, then the problem of showing that a proportion of information is preserved for a standard $f$-divergence or Riemannian semi-norm will reduce entirely, though we will not be able to deduce exactly the proportion (which Theorem~\ref{thm:RiemInequiv} already tells us is not always possible).
```

**Precise restatement.** For a pair of channels (N, M) define the divergence relative expansion coefficient eta-check_f^std(N,M) = inf over state pairs of D_f(N(rho)||N(sigma)) / D_f(M(rho)||M(sigma)) (a reverse-DPI constant), and the Riemannian relative expansion coefficient eta-check_kappa^Riem(N,M) defined analogously with the monotone Riemannian metric kappa induced by f. Open: does there exist a pair (N,M) and an f such that eta-check_f^std(N,M) = 0 while eta-check_{kappa_f}^Riem(N,M) > 0? A negative answer would show that positivity of the reverse-DPI constant is a metric-independent (purely structural) property of the channel pair, collapsing a whole family of questions to one. Related open items from the same list: can the equality eta-check_g^std = eta-check_{kappa_g}^Riem be extended beyond the known g, and is the Lesniewski-Ruskai conjecture eta_kappa^Riem(N) = eta_2(N) true for unital channels?

**Why it matters.** Contraction (and reverse-contraction) coefficients are THE constants of the entropic-inequality world: they control mixing times, strong data-processing inequalities, recoverability remainder terms and approximate-Markov-chain bounds. Whether the qualitative statement 'some information is preserved' is metric-independent is a genuinely small structural question with an outsized payoff (it would let one work with the analytically convenient Riemannian/chi-squared coefficient throughout). The Riemannian side is a quadratic-form computation, which makes explicit constructions feasible.

**Tractability 6 - The Riemannian coefficient is a generalized-eigenvalue problem for two positive quadratic forms (hence computable), while the divergence coefficient is a global infimum that can degenerate at the boundary of the state space. Positivity of the Riemannian coefficient is a local (tangent-space) condition and positivity of the divergence coefficient is a global one, so a separating example, if it exists, should live at the boundary (rank-deficient states). This gives a concrete search strategy. The paper already proves an inequivalence result (Theorem thm:RiemInequiv) whose construction can likely be pushed.**

**Ten-page fit:** 8/10

**Attack ideas:**

- Boundary/rank-deficiency analysis: divergence coefficients can vanish because of support mismatch at the boundary while Riemannian ones only see the interior tangent space; construct N, M whose images have mismatched supports on a measure-zero set.
- Integral representations: use the Kubo-Ando / operator-monotone integral representation D_f = integral over t of hockey-stick divergences to relate global and local coefficients term by term (cf. Hiai, arXiv:2607.08760).
- Generalized eigenvalue / Kubo-Ando means: the Riemannian coefficient is inf of a Rayleigh quotient of two Kubo-Ando operator means; use matrix-analysis inequalities (Lieb concavity, Ando's convexity) to bound it below.
- Primitive channels and quantum Markov semigroups: use the spectral gap / Poincare inequality machinery (Temme, Gao-Junge, Rouze) which already relates chi-squared and entropic contraction constants.
- Free probability / large-dimension asymptotics: for random channel pairs compute both coefficients in the limit to see whether the zero/positive dichotomy can differ generically.
- Numerical certification: parameterize qubit channel pairs (Pauli, amplitude damping) and compute both coefficients by SDP / eigenvalue problems to locate a candidate separation before proving it.

**Openness-check search terms:** `relative expansion coefficient reverse data processing zero positive Riemannian`; `contraction coefficient chi-squared versus relative entropy equivalence`; `Lesniewski Ruskai conjecture unital channel contraction coefficient`; `reverse data processing inequality expansion coefficient quantum f-divergence`

---

## Papers downloaded (tex source) 

`2309.02074`, `2310.09014`, `2406.03213`, `2407.13728`, `2410.10770`, `2410.21124`, `2502.01611`, `2506.03429`, `2506.06700`, `2506.13397`, `2507.06232`, `2508.09978`, `2509.14852`, `2509.15200`, `2510.06183`, `2602.05521`, `2602.05821`, `2602.05870`, `2603.16722`, `2604.00089`, `2604.01048`, `2604.01217`, `2604.06908`, `2605.18726`, `2605.29787`, `2606.31205`, `2607.08760`, `2607.24687`

Notes: no pdf-only papers were encountered. arXiv API `search_query` endpoint was blocked in this environment (only `id_list` worked, and only one id at a time), so expansion was done via Semantic Scholar + web search + citation trails.

## Read but rejected (with reasons)

- **2506.06700** (Holevo & Zhang-adjacent, "Quantum accessible information and classical entropy inequalities"): proposes tight discrete log-Sobolev-type Shannon-entropy inequalities `(basic)`, `(basic2)`, `(ineqz)` for quantum pyramids. **Closed**: the Postscriptum added 15/07/2026 states that arXiv:2605.05243 (Haonan Zhang) and arXiv:2606.14698 (Alvan Arulandu) proved them, "Thus all our conjectured tight inequalities ... are completely analytically confirmed."
- **2605.29787** (Wooltorton, Brown, Fawzi — chain rules for conditional entropies): excellent Rényi-parameter chain-rule material, but its Question 1 and residual open items are device-independent QKD security questions. Excluded by the campaign's cryptography carve-out.
- **2502.01611** (additivity and chain rules via multi-index Schatten norms): the only "we leave it as an open question" sentence is **commented out** in the tex (line 938, `%`-prefixed), and the surrounding context is entropy accumulation for QKD. Excluded.
- **2602.05870** (seed): connection between two-way key distillation and hypothesis testing; open items are QKD key-rate constants. Excluded by the cryptography carve-out.
- **2507.06232** (Cheng et al., operator layer cake theorem): *resolves* Burnashev–Holevo's conjecture with a dimension-independent prefactor `c < 1.102`. The obvious residual gap (can `c` be pushed to Gallager's `1`?) is **not** stated as open anywhere in the tex, so no verbatim quote exists — flagged here as a latent target only.
- **2607.08760** (Hiai, hockey-stick f-divergences): "It seems unknown whether the above stated (a) holds true or not for general convex functions f" — joint lower semicontinuity of maximal f-divergences in general von Neumann algebras. Genuine, but infinite-dimensional operator-algebra machinery, poor 10-page fit.
- **2508.09978** (permutation-invariant codes): has an `\subsection{Open questions}`, but the items are research programmes (extend to arbitrary permutation-invariant states, wreath-product symmetries), not settleable statements.
- **2602.05521** (seed): "identifying optimal probes for the discrimination of more than two quantum channels ... remains an open problem" — real but broad; the sub-case they flag (qudit depolarizing, general mixed-unitary) is a decent fallback target.
- **2604.01048** (seed): open questions are about probabilistic unitary purification and whether concatenating two optimal 3-slot strategies is 6-slot-optimal. Concrete but higher-order-map/ICO flavoured, further from the entropic core.
- **2602.05821**, **2506.13397**, **2509.14852**, **2310.09014**, **2309.02074**, **2603.16722**, **2604.06908**, **2506.03429**: downloaded, greped and read; no explicitly stated open problem or conjecture worth recording. (2309.02074 *disproves* the Seshadreesan–Berta–Tomamichel–Wilde recoverability conjecture; its implicit question "for which Rényi parameters t besides t=2 does a *uniform* Petz-recoverability bound hold?" is not stated as open in the tex.)
