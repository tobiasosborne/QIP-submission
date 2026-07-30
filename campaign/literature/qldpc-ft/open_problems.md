# Open problems: qLDPC codes, decoders, fault tolerance, cultivation overheads

Area: **Quantum LDPC codes, decoders, fault tolerance and magic-state cultivation overheads** (QIP 2027 campaign, phase 2 literature mining).

25 papers downloaded (all 5 seeds included) as arXiv **tex source** into `campaign/literature/qldpc-ft/<arxiv_id>/`; 0 were PDF-only.
Every `statement_quote` below is copy-pasted verbatim from a `.tex` file in that tree (file + line given).
Machine-readable version: [`open_problems.json`](open_problems.json).

Excluded per campaign brief: quantum PCP (flagged in 2507.16797), SIC-POVM/Zauner, NPT bound entanglement, monolithic big problems, anything crypto/security.
Self-correcting quantum memory appears only as the *conditional/technical* sub-question in qldpc-ft-8, not as the monolith.

---

## qldpc-ft-1

**Source:** arXiv:2307.03283 — Nouedyn Baspin, Venkatesan Guruswami, Anirudh Krishna, Ray Li (2023)  
**Provenance:** `2307.03283/main.tex` line ~686  
**Tractability:** 6/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
\begin{conjecture}[Graph theory conjecture]
  Let $\beta \ge 1$ and $c\in (0,1)$ be constants. 
  There exists a constant $\alpha=\alpha(\beta,c)$ such that the following holds for all $n\ge d$.
  Let $G$ be a graph with separation profile $s_G(r)\le \beta r^c$ for all $r$.
  Then there exists a partition $A\sqcup B\sqcup C$ of $G$ such that $A$ and $B$ are $d$-correctable with respect to graph $G$ and $|C|\le \alpha n/d^{2(1-c)/c}$.
  \label{conj:graph}
\end{conjecture}
```

*Supporting quote* (`2307.03283/main.tex` line ~669):

```tex
At the same time, we conjecture that this stronger bound $k \le O(n/d^{2(1-c)/c})$ can be proved with additional ideas. See Conjecture~\ref{conj:code} and Conjecture~\ref{conj:graph}.
```

*Supporting quote* (`2307.03283/main.tex` line ~683):

```tex
We conjecture that the Bravyi-Poulin-Terhal bound can be generalized completely from geometrically-local codes to a broader class of codes characterized by non-expanding connectivity graphs.
```

**Precise restatement.** Let beta>=1 and c in (0,1). Conjecture: there is alpha=alpha(beta,c) such that for every graph G on n vertices whose separation profile satisfies s_G(r) <= beta r^c for all r, and every d <= n, there is a vertex partition V(G) = A u B u C with A and B both d-correctable in G and |C| <= alpha n / d^{2(1-c)/c}. The authors prove the weaker bound |C| <= O(n/d^{(1-c)/c}) (one application of their Lemma), and show (their Theorem 'Quantum code bound conjecture') that the conjecture implies k d^{2(1-c)/c} = O(n) for any [[n,k,d]] code whose connectivity graph has separation profile beta r^c -- exactly recovering Bravyi-Poulin-Terhal (k d^2 = O(n) at c=1/2) and extending it from geometrically local codes to all non-expanding connectivity graphs.

**Why it matters.** This is the single cleanest 'sharp-vs-loose gap the authors themselves flag' in the qLDPC locality-tradeoff literature: the current bound is quadratically weaker in the distance exponent than BPT, and the entire gap is isolated into one purely combinatorial statement about separators and correctable sets, with the quantum implication already proved. Resolving it would give one uniform BPT-type theorem covering geometrically local codes, bounded-genus/minor-closed connectivity, and any hardware graph with polynomial separators -- directly bounding what qLDPC codes are achievable on realistic (planar-ish, low-crossing) chip layouts.

**Tractability reasoning.** 6 - The obstruction is precisely identified by the authors (the Expansion Lemma does not compose: sets correctable in the induced subgraph G[V\A] need not be correctable in G), so this is not a fog-of-war problem, it is a single technical blocker. The natural attack is to replace the two-step black-box iteration with a one-shot separator/flow argument, or to strengthen the Expansion Lemma to a version stable under vertex deletion. Risk: the conjecture may be false for adversarial separation profiles, in which case a counterexample graph is itself a 10-page result. Follow-up work by Dai-Li (Locality vs quantum codes, STOC 2025) has already moved the state of the art, so partial credit is contested -- check first.

**Attack ideas.**

- Strengthen the Expansion Lemma to a 'relative' version stable under vertex deletion, so the second application composes: phrase correctability as a submodular/flow condition and use the max-flow min-cut duality on the boundary
- Replace the iterated-separator argument by a single application of a recursive separator decomposition (Lipton-Tarjan style) with a weight function tuned to d, i.e. a padded-decomposition / Assouad-Nagata dimension argument imported from metric geometry (Krauthgamer-Lee, Lang-Schlichenmaier)
- Optimal transport / isoperimetry: view d-correctable sets as sets of small 'boundary measure' and prove a Cheeger-type inequality for the separation profile that gives the squared exponent directly
- Random-graph counterexample search: sample graphs with prescribed polynomial separation profile (e.g. products of expanders with paths, Sierpinski-type fractals) and test whether the conjectured partition exists -- fractal graphs with non-integer separation exponent are the most likely counterexample source
- Combinatorial LP/entropy counting: bound |C| via a fractional relaxation of the correctable-set cover and round using the separator profile

**Openness-check search terms.** `separation profile correctable set quantum code conjecture`; `Bravyi-Poulin-Terhal generalization non-expanding connectivity graph`; `Baspin Guruswami Krishna Li rate-distance restricted connectivity conjecture`; `locality vs quantum codes Dai Li separator`; `k d^{2(1-c)/c} = O(n) separator bound`

---

## qldpc-ft-2

**Source:** arXiv:2408.07764 — Adam Wills, Min-Hsiu Hsieh, Hayata Yamasaki (2024)  
**Provenance:** `2408.07764/main.tex` line ~269  
**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
\noindent\textbf{Open Question 3:} How can we analytically determine the isomorphism between $2^{10}$-dimensional qudits and $10$ qubits (specified by a self-dual basis of $\mathbb{F}_{1024}$ over $\mathbb{F}_2$) which leads to the decomposition of our $10$-qubit non-Clifford gate containing the smallest number of $CCZ$ gates? In the case of $\mathbb{F}_{q}$ for $q=2^{s}$ with fixed $s=10$, we may be able to try an exhaustive search of all the self-dual bases, but can we efficiently identify the optimal solution for general $s$?
```

**Precise restatement.** Fix s and identify a 2^s-dimensional qudit with s qubits via a self-dual basis of F_{2^s} over F_2. The paper's transversal s-qubit diagonal non-Clifford gate (the qudit gate implementing exp(i pi tr(poly(eta)))) then decomposes uniquely into Z, CZ and CCZ gates, but the decomposition -- and in particular the number of CCZ factors N_CCZ(B) -- depends on the chosen self-dual basis B. Problem: determine analytically min_B N_CCZ(B) (concretely for s=10, F_1024), and give an algorithm that finds the minimizing self-dual basis in time polynomial in s rather than by exhaustive search over all self-dual bases.

**Why it matters.** This is the explicit constant-factor bottleneck in the only known constant-overhead magic state distillation protocol (Wills-Hsieh-Yamasaki, Nature Physics 2025). The protocol outputs |U_10> states on a 2^10-dimensional qudit; converting them to the standard |CCZ> currency costs one round of CCZ gates per term in the decomposition, so N_CCZ multiplies the whole protocol's overhead constant. The asymptotic exponent gamma is already 0; every remaining improvement to practicality is exactly of this constant-factor kind, which is what the campaign brief asks for. The problem is self-contained finite-field algebra with a clean optimization objective.

**Tractability reasoning.** 7 - Entirely finite-field algebra: the CCZ count is the number of degree-3 monomials surviving in tr(poly(sum_i x_i b_i)) after expansion in a self-dual basis {b_i}, i.e. the weight of a symmetric 3-tensor built from the trilinear form (x,y,z) -> tr(x y z) in the basis B. Self-dual bases of F_{2^s}/F_2 exist iff s is odd or s = 2 mod 4 (Seroussi-Lempel) and are classified up to the action of the automorphism/orthogonal group, so the search space has a group structure one can quotient by. The exact minimum for s=10 is a finite computation; the general-s algorithmic question is the harder half, plausibly NP-hard, and proving hardness is also a publishable 10-page answer.

**Attack ideas.**

- Reformulate min_B N_CCZ(B) as minimizing the support of the structure tensor T_{ijk} = tr(b_i b_j b_k) of the trilinear trace form over the variety of self-dual bases -- this is a tensor-sparsification problem over F_2
- Algebraic geometry / Galois theory: self-dual normal bases (Lempel-Weinberger, Seroussi-Lempel classification) give a distinguished orbit; compute T for the self-dual normal basis and prove it is extremal via the cyclic symmetry of the Frobenius orbit
- Character-sum / Fourier analysis over F_{2^s}: express N_CCZ(B) as a Walsh-Hadamard coefficient count and lower-bound it by an uncertainty principle, giving an unconditional lower bound to pair with the s=10 exhaustive upper bound
- Coding theory: the map B -> support(T) resembles the trace-dual construction of BCH/Kerdock codes; bounds on the minimum weight of the associated code give bounds on N_CCZ
- Complexity: reduce from a known hard basis-selection or tensor-rank problem over F_2 to show general-s optimality is NP-hard

**Openness-check search terms.** `self-dual basis F_1024 minimal CCZ decomposition`; `constant overhead magic state distillation constant factor improvement`; `trace trilinear form structure tensor self-dual basis sparsity`; `Wills Hsieh Yamasaki open question 3 self-dual basis`

---

## qldpc-ft-3

**Source:** arXiv:2603.05082 — Andrew C. Yuan, Alexander Cowtan, Zhiyang He, Ting-Chun Lin, Dominic J. Williamson (2026)  
**Provenance:** `2603.05082/discussion.tex` line ~13  
**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim quote (tex):**

```tex
However, a number of open questions remain. 
Is it possible to prove that the asymptotic overhead of our quantum code surgery procedure is the lowest achievable for any general purpose quantum code surgery procedure based on an auxiliary graph? 
Is it possible to improve the overhead of quantum code surgery to $O(\Weight)$ by incorporating more of the structure of the underlying code? 
Is it possible to improve the overhead of parallel, or fast (in the sense of single-shot or constant-time), quantum code surgery by applying the quantum weight reduction techniques to many logical operators simultaneously? 
Alternatively, what are the fundamental lower bounds on the spacetime volume required to fault-tolerantly measure a set of commuting logical operators in a qLDPC code? 
These are well-motivated questions which we hope future works could explore.
```

**Precise restatement.** Parsimonious qLDPC code surgery measures an arbitrary weight-W logical Pauli in any qLDPC stabilizer code using an ancilla system of O(W log W) qubits. Two questions: (a) is Theta(W log W) optimal among all 'auxiliary-graph-based' surgery schemes, i.e. is there a matching Omega(W log W) lower bound for that class, or can the log W be removed to O(W) by exploiting code structure? (b) What is the true lower bound on the spacetime volume (qubits x rounds) needed to fault-tolerantly measure a set of commuting logical Paulis in a qLDPC code?

**Why it matters.** Surgery ancilla overhead is now the dominant space cost in every constant-rate qLDPC architecture proposal, and O(W log W) versus O(W) is exactly the kind of sharp-vs-loose gap the authors flag themselves. Part (a) is a concrete combinatorial lower-bound question about coning/weight-reduction of a single logical operator; part (b) is the first-principles spacetime-volume analogue of the BPT bound for logical operations rather than memory, and no such bound exists at all. Either half is a self-contained theorem.

**Tractability reasoning.** 6 - Part (a) reduces to: does parsimonious coning (Berdnikov-Kalachev / Hastings weight reduction) of a single weight-W operator necessarily incur a log W blow-up? The log arises from a recursive halving, so a lower bound should follow from an entropy/counting argument on the auxiliary graph's cycle space, or be defeated by an expander-based one-shot coning. Part (b) is a lower bound and therefore riskier, but a clean special case -- spacetime volume to measure k commuting logicals in a code of distance d -- may follow from a cleaning-lemma/light-cone argument analogous to Bravyi-Terhal. Recommend attacking (a) with a matching construction attempt first, since a positive O(W) result for a structured family (e.g. hypergraph products) is already a paper.

**Attack ideas.**

- Cycle-space / homology counting lower bound: the auxiliary graph must carry enough independent cycles to encode the operator's boundary, giving an Omega(W log W) entropy bound in the spirit of graph-sparsification lower bounds
- Expander coning: replace the recursive halving in parsimonious coning by a single lossless-expander-based cone, using Ta-Shma / Capalbo-Reingold-Vadhan-Wigderson expanders to kill the log
- Cleaning lemma + light cone argument (Bravyi-Terhal style) for the spacetime volume lower bound; combine with the Haah-Preskill / Delfosse-Beaudrap counting of correctable regions in spacetime
- Optimal transport on the Tanner graph: view the ancilla system as a transport plan moving syndrome mass from the logical operator's support to the measurement boundary, and lower-bound its cost by a Wasserstein/Cheeger inequality
- Fine-grained complexity: relate general-purpose surgery cost to graph-thickening lower bounds known in topological graph theory (crossing number, book thickness)

**Openness-check search terms.** `qLDPC surgery ancilla overhead lower bound O(w log w)`; `parsimonious coning weight reduction optimality`; `spacetime volume lower bound logical measurement qLDPC`; `auxiliary graph surgery ancilla qubit lower bound`

---

## qldpc-ft-4

**Source:** arXiv:2410.12963 — Timo Hillmann, Guillaume Dauphinais, Ilan Tzitrin, Michael Vasmer (2024)  
**Provenance:** `2410.12963/main.tex` line ~301  
**Tractability:** 5/10 · **Ten-page fit:** 7/10

**Verbatim quote (tex):**

```tex
We note that there exist single-shot quantum codes with full-rank PCMs~\cite{fawzi_constant_2020,gu_single-shot_2024}, to which our arguments above cannot be applied, and the existence of single-shot lattice surgery protocols for these codes remains an open question.
We conjecture that codes enabling single-shot lattice surgery without performance degradation can be constructed from the balanced product of two good qLDPC codes~\cite{dinur_good_2023, leverrier_quantum_2022, panteleev_asymptotically_2022, breuckmann_balanced_2021, hastings_fiber_2021}.
```

**Precise restatement.** Conjecture: the balanced product Q = C1 (x)_G C2 of two asymptotically good qLDPC codes admits single-shot lattice surgery with no loss of fault distance -- i.e. the fault complex F obtained by merging Q with an ancilla system along a logical operator has primal fault distance d_1(F) = Theta(d(Q)) already at one round of syndrome extraction, rather than requiring Theta(d) rounds. Equivalently: good balanced-product codes have a single-shot-compatible merged complex whose metachecks confine measurement errors, so the time overhead of a logical Pauli measurement drops from Theta(d) to O(1). Also open: whether single-shot lattice surgery exists at all for the known single-shot codes with full-rank parity check matrices (Fawzi-Grospellier-Leverrier, Gu et al.), to which the authors' fault-complex argument does not apply.

**Why it matters.** Time overhead, not space overhead, is now the binding constraint in qLDPC architectures: every logical Pauli measurement currently costs Theta(d) syndrome rounds. This conjecture, if true, removes that factor for the best-known code family, changing the asymptotic spacetime overhead of universal computation. It is stated as a crisp structural claim about balanced products, and the fault-complex formalism to test it is fully developed in the paper, so a proof or counterexample is a self-contained homological-algebra argument.

**Tractability reasoning.** 5 - The statement reduces to computing the primal fault distance of the fault complex of a balanced product, which is a chain-complex tensor/quotient computation; the good qLDPC codes' confinement properties (Leverrier-Zemor, Dinur et al.) are exactly the input needed. The risk is that single-shot-ness for balanced products may require small-set coboundary expansion in a degree the known analyses do not control, which is where progress has stalled elsewhere. A partial result -- proving it for balanced products of a good code with a repetition code, or disproving it by exhibiting a low-weight fault -- is a realistic 10-page target.

**Attack ideas.**

- Compute the fault complex of a balanced product explicitly as a totalization of a double complex and read off the primal fault distance from the Kunneth/Mayer-Vietoris spectral sequence
- Import small-set coboundary expansion machinery for balanced products (Kaufman-Tessler, Dinur-Lin-Vidick) to establish soundness/confinement of the merged complex
- Group-theoretic: balanced products are quotients by a group G acting freely; use representation theory of G to decompose the fault complex into isotypic components and bound distance componentwise
- Counterexample search: small balanced products over cyclic groups (bivariate bicycle codes are balanced products) can be enumerated and their merged fault complexes' distances computed exactly with an ILP/SAT distance solver
- Systolic geometry: interpret primal fault distance as a relative systole of the mapping cone and apply systolic freedom bounds

**Openness-check search terms.** `single-shot lattice surgery balanced product good qLDPC conjecture`; `fault complex primal fault distance balanced product`; `single-shot surgery full-rank parity check matrix code`; `Hillmann Dauphinais Tzitrin Vasmer conjecture single-shot`

---

## qldpc-ft-5

**Source:** arXiv:2604.01874 — Yiming Li, Zimu Li, Zi-Wen Liu (2026)  
**Provenance:** `2604.01874/main.tex` line ~2456  
**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim quote (tex):**

```tex
An immediate next goal is to consider more intricate features of the logical operations, such as addressability and parallelizability, for which we expect that significantly refined analysis and ideas will be needed. Here, we have only rigorously proved the occurrence of nontrivial logical $\mCZ$ action, that is, the subrank $k_{\mCZ}$ of the invariant form, which characterizes the number of parallelizable logical gates, does not vanish. Establishing better lower bounds on $k_{\mCZ}$ remains open. One apparent limitation of our current construction is that one of the code blocks involved is only known to possess a constant number of logical qubits. Progress toward sharper estimates will likely first require a more refined strategy for evaluating the rates of sheaf codes in Ref.~\cite{Dinur2024sheaf} which facilitates a broader choice of local codes in order to overcome the constant-logical-qubit bottleneck.
```

**Precise restatement.** For the almost-good qLDPC/qLTC codes of Li-Li-Liu with parameters [[N, Theta(N), Theta(N/(log N)^{t-1})]] and soundness Theta(1/(log N)^{t-1}), the transversal multi-controlled-Z gate is induced by a cohomological invariant form I_{xi'_t} on the t-fold sheaf-cup-product. The number of simultaneously parallelizable logical C^{t/2-1}Z gates equals the subrank k_{CZ} of this multilinear form. The paper proves only k_{CZ} >= 1 (non-vanishing). Problem: prove a superconstant lower bound on k_{CZ} -- ideally k_{CZ} = N^{Omega(1)} or Theta(N) -- which requires first removing the 'constant-logical-qubit bottleneck', i.e. showing that one can choose the sheaf-code local codes so that all t code blocks in the product have Theta(N) logical qubits.

**Why it matters.** Parallelizability is the whole point of transversal non-Clifford gates: a code that supports one logical CCZ per block gives no overhead advantage over magic-state injection, whereas k_{CZ} = Theta(N) with constant rate would give constant-spacetime-overhead universal computation ('magic state fountain' at scale). The gap between the proved k_{CZ} >= 1 and the hoped-for Theta(N) is a pure quantitative gap in an algebraic quantity (the subrank of an explicit multilinear form over F_q) that the authors isolate exactly. Subrank lower bounds for structured tensors are a mature topic (Strassen, Kopparty-Moshkovitz-Zuiddam, Christandl-Vrana-Zuiddam) whose tools have not been applied here.

**Tractability reasoning.** 6 - The object is explicit: a t/2-linear form on sheaf cochain groups given by iterated cup product paired with a fundamental class. Subrank lower bounds for such 'algebraic' tensors are exactly what the tensor-subrank literature provides (slice rank, the Kopparty-Moshkovitz-Zuiddam barrier results, the Christandl-Vrana-Zuiddam asymptotic spectrum). The hard sub-step is the rate of sheaf codes with low-rate local codes, which the authors flag as needing new ideas; but a lower bound on k_{CZ} conditional on a rate assumption, or an unconditional polynomial bound in a simpler homological-product instance, is a clean 10-page contribution.

**Attack ideas.**

- Tensor subrank machinery: slice rank / partition rank lower bounds (Tao, Naslund-Sawin, Kopparty-Moshkovitz-Zuiddam) applied to the cup-product form; the cyclic symmetry of the cup product makes it a symmetric tensor where subrank = independence number of an associated hypergraph
- Algebraic geometry: for GRS/AG local codes the invariant form is a polynomial multiplication tensor, whose subrank is controlled by Riemann-Roch counts on the underlying curve
- Higher-dimensional expander machinery: relate the subrank to the number of disjoint t-fold intersecting cocycles, i.e. a matching/packing problem on the sheaf complex, then apply hypergraph matching (Keevash / absorption) to get many disjoint gates
- Representation theory of the covering-space deck group used in the paper's covering-space construction, to decompose I_{xi'_t} into blocks and add up subranks
- Combinatorial lower bound via random restriction: show a random coordinate subspace of dimension N^{eps} on which the form restricts to a diagonal (unit) tensor

**Openness-check search terms.** `subrank cohomological invariant form transversal CCZ qLDPC lower bound`; `parallelizable transversal non-Clifford gates number logical qubits sheaf code`; `k_{CZ} subrank cup product quantum code`; `sheaf code rate low-rate local codes Dinur`

---

## qldpc-ft-6

**Source:** arXiv:2508.04769 — Shouzhen Gu, Mehdi Soleimanifar (2025)  
**Provenance:** `2508.04769/paper.tex` line ~609  
**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim quote (tex):**

```tex
Based on our findings, many open directions remain to be explored. Theoretically, one could try to find modifications of the LP decoder that allow for a provable threshold in certain quantum codes. For example, adding redundant parity checks or considering multiple checks simultaneously could tighten the LP relaxation to remove certain fractional solutions~\cite{FeldmanCapacity,BurshteinGoldenberg10improvedLP}, although these methods will lead to increased LP problem sizes.
One could also try to find alternative LP relaxations that are aware of the stabilizer generators in a quantum code to obtain provable guarantees.
```

**Precise restatement.** Classical LP decoding has the ML certificate property and provable thresholds via dual witnesses on the fundamental polytope. Gu-Soleimanifar show the direct quantum analogue fails: they construct explicit constant-weight error patterns (for surface, hypergraph-product and bivariate-bicycle codes) whose LP relaxation has a fractional optimum that rounds to a non-syndrome-satisfying or wrong correction, so LP-with-independent-rounding has NO threshold for these families. Problem: design a modified LP relaxation for CSS qLDPC codes -- e.g. adding redundant parity checks, lifting to multiple checks simultaneously, or a stabilizer-aware (degeneracy-aware) relaxation whose polytope quotients by the stabilizer group -- and PROVE a nonzero threshold, i.e. exhibit a dual witness certifying correct decoding for all errors of weight up to a constant fraction of d under local stochastic noise.

**Why it matters.** Decoder guarantees are the weakest link in qLDPC theory: every deployed decoder (BP+OSD, LSD, BP-guided decimation) is a heuristic with no proved threshold, while the decoders with proofs (small-set-flip, Leverrier-Zemor mismatch decoder) only work for specific expander-based families and perform poorly in practice. A provable-threshold LP relaxation would be the first decoder that is simultaneously general-purpose, efficient, and provably good. Gu-Soleimanifar have already isolated the exact failure mode (fractional vertices that ignore degeneracy), which makes the fix a concrete polyhedral-combinatorics task rather than an open-ended search.

**Tractability reasoning.** 6 - The right formulation is a quotient polytope: the classical fundamental polytope has integral vertices exactly the codewords, whereas the quantum problem needs vertices = cosets modulo stabilizers. Constructing a lift whose integral points are stabilizer cosets, and proving a dual-witness threshold on an expander Tanner graph, is a well-posed convex-geometry problem of the size that fits in 10 pages -- especially if one restricts to a single structured family (hypergraph products of expander codes) where small-set-flip already gives a combinatorial certificate that can be dualized into an LP witness. A negative result (any polynomial-size LP relaxation of the degenerate decoding polytope has an integrality gap) via extended-formulation lower bounds (Rothvoss, Fiorini et al.) is an equally publishable 10-page outcome.

**Attack ideas.**

- Build the dual witness for LP decoding on expander-based hypergraph-product codes by dualizing the small-set-flip / Leverrier-Zemor-Zemor combinatorial decoder's potential function into a feasible dual solution
- Lift-and-project (Sherali-Adams / Lasserre) at constant level on the Tanner polytope, and prove that O(1) rounds suffice on codes with small-set (co)boundary expansion
- Extended-formulation lower bounds (Rothvoss, Fiorini-Massar-Pokutta-Tiwary-de Wolf) to show no polynomial-size LP can capture degenerate quantum decoding -- a clean negative resolution
- Optimal transport / entropy regularization: replace the LP by an entropically regularized transport problem on the Tanner graph (Sinkhorn), where degeneracy is handled by marginalizing over stabilizer cosets, and prove convergence under expansion
- Random matrix theory on the constraint matrix to control the fractional-vertex structure of the polytope for random HGP codes

**Openness-check search terms.** `linear programming decoder quantum LDPC provable threshold`; `stabilizer-aware LP relaxation degenerate decoding polytope`; `dual witness LP decoding quantum code threshold`; `Gu Soleimanifar LP decoder limitations quantum`

---

## qldpc-ft-7

**Source:** arXiv:2510.08552 — Shi Jie Samuel Tan and coauthors (Single-Shot Universality in Quantum LDPC Codes via Code-Switching) (2025)  
**Provenance:** `2510.08552/sections/universal_ftqc.tex` line ~44  
**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim quote (tex):**

```tex
As for higher dimensional HGP codes constructed with a base 2D HGP code built from such Sipser-Spielman codes, it is still very much an open question. Campbell, Quintavalle, and co-authors \cite{quintavalle2021single} showed that higher-dimensional HGP codes from random lossless expanders achieve single-shot correction under the adversarial model in at least one Pauli basis.
```

*Supporting quote* (`2510.08552/sections/introduction.tex` line ~287):

```tex
\begin{problem1}
Can we achieve constant spatial overhead for universal fault-tolerant quantum computation with single-shot universality for HGP codes under the local-stochastic noise model?
\end{problem1}
```

**Precise restatement.** Tan et al. prove that 2D hypergraph-product codes built from random Sipser-Spielman expander codes have linear confinement (small-set coboundary expansion) in BOTH Pauli bases with high probability, which is what makes their single-shot code-switching work. Problem: prove the same for the 3D (and higher-D) hypergraph products built on those base codes, i.e. show that HGP^D of random Sipser-Spielman codes has (t,g)-soundness / linear confinement -- and in how many of the D Pauli sectors. Quintavalle-Webster-Vasmer-Campbell only established single-shot correction in at least one Pauli basis for higher-D HGPs from random lossless expanders under adversarial noise; whether both-basis soundness (which would remove the 'postpone the other basis' workaround, and give a 3D code with transversal CCZ AND dual-basis single-shot) holds is unknown.

**Why it matters.** Single-shot soundness parameters are precisely the campaign's target theme, and this is the specific missing lemma blocking constant-time universal fault tolerance for high-rate qLDPC codes: with dual-basis soundness in 3D one gets single-shot state preparation, single-shot error correction, transversal CCZ, and hence universal computation with O(1) rounds per logical gate, with no code-switching workaround and no 6D rate penalty (the paper's back-of-envelope: rate 1/8 in 3D vs 1/64 in 6D). It is a self-contained probabilistic-combinatorics statement about products of random codes.

**Tractability reasoning.** 6 - The 2D case is proved in the paper by combining product-expansion of random local codes (Dinur-Hsieh-Lin-Vidick) with spectral expansion; the question is whether product expansion is preserved under a further product. There is a known obstruction -- higher tensor powers of codes lose product expansion in general -- but 'robustly testable tensor codes' (Ben-Sasson-Sudan, Dinur-Sudan-Wigderson, Kaufman-Mashiach) give the tools, and a 3-wise product-expansion lemma for random local codes is exactly the kind of statement a careful union bound plus a rank argument can deliver. A negative result (3-wise product expansion fails w.h.p.) would be equally valuable and is testable numerically on small instances first.

**Attack ideas.**

- Prove a 3-wise product-expansion lemma for random local codes generalizing Dinur-Hsieh-Lin-Vidick's 2-wise statement, via a second-moment/union-bound over triples of low-weight patterns
- Robust testability of tensor codes: import Ben-Sasson-Sudan and Dinur-Sudan-Wigderson robustness results and the counterexamples of Valiant / Coppersmith-Rudra to delimit exactly when 3-fold products stay sound
- Random matrix theory: analyze the spectrum of the D-fold product's up-down Laplacians on the Tanner complex to get soundness from spectral gaps (high-dimensional expander local-to-global)
- Numerically compute small-set coboundary expansion for small 3D HGP instances with an ILP to guess the truth before proving
- Interpret confinement as an isoperimetric inequality and use a Bonami-Beckner hypercontractivity argument on the product complex

**Openness-check search terms.** `3D hypergraph product code soundness confinement Sipser-Spielman`; `higher dimensional hypergraph product single-shot both Pauli bases`; `small-set coboundary expansion triple product random codes`; `product expansion three-fold tensor random local codes`

---

## qldpc-ft-8

**Source:** arXiv:2605.31441 — Yimin Lu, Esther Xiaozhen Fu, Zi-Wen Liu (2026)  
**Provenance:** `2605.31441/main-new.tex` line ~1148  
**Tractability:** 5/10 · **Ten-page fit:** 7/10

**Verbatim quote (tex):**

```tex
Whether these desirable properties can be achieved with lower weight or in the single-block case remains as interesting open problems.
   
   For generic qLDPC codes, it remains unknown whether fault-tolerant logical gates can systematically saturate the hierarchy levels corresponding to their Nagata dimensions. Recent studies~\cite{Breuckmann_2026,Li_2025,li2026theorycohomologicalinvariantsquantum} suggest that (co)homological  invariants may offer the algebraic machinery to relate the support of transversal operations to the underlying Nagata division.
```

*Supporting quote* (`2605.31441/main-new.tex` line ~1223):

```tex
\item \textbf{Algorithmic optimization of stabilizer generators.} For a given encoding, an important open question is whether there exists an efficient algorithm for finding a set of stabilizer generators that realizes the minimal intrinsic dimension $\beta_0$. This is a mathematically profound and challenging problem, with some related discussion already included in the main text. This would pave the way for optimal hardware efficiency by systematically minimizing the overhead required for scalable physical implementations.
```

*Supporting quote* (`2605.31441/main-new.tex` line ~1231):

```tex
\item \textbf{Saturating intrinsic code parameter bounds.} Another important question is to identify well-behaved codes and stabilizers that saturate the intrinsic code parameter bounds imposed by Theorem~\ref{Intrinsic BPT bound}. As discussed above, this has been  achieved for integer dimensions, whereas the non-integer dimensional regime remains largely open and constitutes an interesting direction for future work.
```

**Precise restatement.** Lu-Fu-Liu define the intrinsic (Assouad-Nagata) dimension beta of a code family from its interaction graph and prove an intrinsic gate bound: constant-depth fault-tolerant logical gates are confined to level floor(beta) of the Clifford hierarchy, generalizing Bravyi-Konig from geometrically local to arbitrary (possibly fractal, non-integer-dimensional) qLDPC codes. Two concrete gaps they flag: (i) the bound is only known to be TIGHT for integer beta (stacks of D-dimensional toric codes give C^{D-1}Z); for non-integer beta in (D, D+1) it is unknown whether the bound floor(beta) is achievable -- i.e. does there exist a code family of Assouad-Nagata dimension beta = 2 + eps supporting a constant-depth logical CCZ? (ii) The parameter bound (intrinsic BPT bound) k d^{2/(beta-1)} = O(n) is likewise only saturated at integer beta; the non-integer regime is open. (iii) The AG-code constructions that reach arbitrarily high Clifford levels have linear check weight and use multiple blocks -- can arbitrarily high levels be reached with lower weight, or in a single block?

**Why it matters.** This is the sharpest current statement of the distance/rate/locality-versus-logical-gate tradeoff, and the non-integer-dimension regime is exactly where fractal codes (Brell's Sierpinski-carpet homological products, Zhu's fractional 3D toric codes FC(a,b) with beta = log_a(a^3-b^3)) live -- codes that are experimentally attractive because they are almost 2D. Closing the integer/non-integer gap decides whether one can get a transversal CCZ with a 2.x-dimensional layout, which would be an immediately usable architectural result. The tools (Assouad-Nagata dimension, Assouad embedding theorem, padded decompositions) are imported metric geometry, so this is a genuine cross-field 10-page target.

**Tractability reasoning.** 5 - Part (i) is a construction problem: take Brell/Zhu fractal codes with beta slightly above 2 and try to realize a genuinely constant-depth (not lattice-surgery-assisted) logical CCZ; the paper already explains why the known FC(a,b) construction does not count (it uses adaptive lattice merge/split), which pins down what a real answer must avoid. Part (ii), saturating the intrinsic BPT bound at non-integer beta, is a code-construction problem where the Sierpinski-carpet subdivided-manifold machinery (Portnoy, Lin-Hsieh) plausibly transfers. Risk: constructions in fractal geometry are fiddly and the negative direction may need new metric-geometry input. Recommend targeting part (ii) numerically-then-analytically for one explicit fractal family.

**Attack ideas.**

- Metric geometry: Assouad embedding theorem and Lang-Schlichenmaier's Nagata-dimension characterization, plus padded decompositions, to convert a fractal interaction graph into a subdivided manifold a la Portnoy and then read off achievable Clifford level from the manifold dimension
- Explicit fractal constructions: homological products of Sierpinski-carpet / Menger-sponge codes (Brell) with cup-product structure, computing the triple intersection form on the fractal complex
- Differential topology: Freedman-Hastings code-to-manifold mapping applied to fractal-dimension codes, controlling systolic freedom in non-integer dimension
- Combinatorial: compute Assouad-Nagata dimension of explicit qLDPC families (bivariate bicycle, lifted products) to find families with beta in (2,3) and test gate levels by brute-force search for constant-depth logical CCZ circuits
- Ahlfors regularity and self-similar measure theory to produce the tight bi-Lipschitz embeddings the authors conjecture exist

**Openness-check search terms.** `Assouad-Nagata dimension quantum code Clifford hierarchy bound tight`; `non-integer dimension code transversal CCZ fractal`; `intrinsic BPT bound saturation fractional dimension`; `Bravyi-Konig bound fractal codes constant depth logical gate`

---

## qldpc-ft-9

**Source:** arXiv:2502.01864 — Zhiyang He, Vinod Vaikuntanathan, Adam Wills, Rachel Yun Zhang (2025)  
**Provenance:** `2502.01864/arXiv-v3/introduction.tex` line ~136  
**Tractability:** 5/10 · **Ten-page fit:** 7/10

**Verbatim quote (tex):**

```tex
\paragraph{Open Problem 3:} {\em What are the best achievable asymptotic parameters for a quantum code supporting a single-qubit non-Clifford gate, such as the $T$ gate, transversally}? What if we require that the code is LDPC, the gate is addressable, or if we allow Clifford corrections?
```

**Precise restatement.** All known asymptotically-good-parameter transversal non-Clifford constructions (Golowich-Guruswami, Nguyen, He-Vaikuntanathan-Wills-Zhang, Li-Li-Liu) implement DIAGONAL gates with +-1 entries, i.e. C^kZ. For the single-qubit T gate (a diagonal gate with a primitive 8th root of unity), no code with good parameters is known. Problem: determine the best achievable [[n,k,d]] scaling for a qubit code with a strictly transversal logical T gate; and the variants where (a) the code is LDPC, (b) the T gate is addressable, (c) Clifford corrections are allowed (the triorthogonal/addressable-triorthogonal setting). The paper defines addressable triorthogonality in its appendix but has NO instantiation (their Open Problem 4).

**Why it matters.** A transversal T on a good code would replace magic-state distillation entirely for the T-gate currency, which is the single largest overhead term in every resource estimate. The +-1-diagonal barrier is a real structural phenomenon (Bravyi-Haah triorthogonality already forces awkward parameters), and the paper reduces the constructive half to a concrete algebraic condition -- addressable triorthogonality -- for which no example exists. Producing even one nontrivial instantiation, or proving a parameter obstruction for transversal T beyond what is known for C^kZ, is a bounded and checkable 10-page task.

**Tractability reasoning.** 5 - The instantiation half (their Open Problem 4) is the tractable entry point: addressable triorthogonality is an explicit system of polynomial congruences mod 8 over F_2 matrices, and the successful constructions for ordinary triorthogonality (Bravyi-Haah punctured Reed-Muller, Jain et al.'s computer search, Nguyen's AG-code CCZ codes) give templates. Reed-Muller/AG codes with the right weight-divisibility mod 8 are the natural candidates. The obstruction half (upper bounds on d for transversal T) is harder and touches Bravyi-Konig/Pastawski-Yoshida-type no-go territory. Risk: the mod-8 divisibility conditions are genuinely more rigid than mod-4, which is why nobody has an example.

**Attack ideas.**

- Weight-divisibility / algebraic coding: search for triply-even (and addressably triply-even) codes inside families with prescribed divisibility -- Reed-Muller punctures, quadratic-residue codes, AG codes over F_{2^s} with divisible weight enumerators (Ward's divisibility bounds give the tension between divisibility and rate)
- Algebraic geometry: Nguyen's good binary codes with transversal CCZ come from AG codes; upgrade the construction to degree-3 divisibility by using curves with extra automorphisms / higher Riemann-Roch conditions
- Invariant theory of the Clifford hierarchy: Rengaswamy-Calderbank-Pfister-Kadhe optimality results characterize when a diagonal gate at level 3 is transversal; extend from +-1 to 8th roots via the Cui-Gottesman-Krishna classification
- Computer algebra search over small addressable-triorthogonal matrices (SAT/Groebner over Z_8) to find a first instantiation, then generalize the pattern
- No-go direction: adapt Pastawski-Yoshida / Bravyi-Konig cleaning arguments and the Jochym-O'Connor-Kubica-Yoder disjointness bound to upper-bound d for transversal T

**Openness-check search terms.** `transversal T gate asymptotically good quantum code parameters`; `addressable triorthogonality instantiation`; `triply even code divisibility rate distance tradeoff`; `transversal single-qubit non-Clifford gate LDPC best parameters`

---

## qldpc-ft-10

**Source:** arXiv:2408.07764 — Adam Wills, Min-Hsiu Hsieh, Hayata Yamasaki (asked 2024); state of the art advanced by Golowich-Guruswami (2024), Li-Li-Liu (2026) (2024)  
**Provenance:** `2408.07764/main.tex` line ~262  
**Tractability:** 3/10 · **Ten-page fit:** 4/10

**Verbatim quote (tex):**

```tex
\noindent\textbf{Open Question 2:} What are the optimal parameters of a quantum LDPC code supporting a transversally implementable non-Clifford gate? Does an asymptotically good quantum LDPC code supporting a transversally implementable non-Clifford gate exist?
```

**Precise restatement.** Does there exist an asymptotically GOOD quantum LDPC code family (rate Theta(1), distance Theta(N), check weight O(1)) supporting a transversally implementable non-Clifford gate? Current state of the art (Li-Li-Liu 2026, arXiv:2604.01874) achieves [[N, Theta(N), Theta(N/(log N)^{t-1})]] with soundness Theta(1/(log N)^{t-1}) and a transversal C^{t/2-1}Z -- i.e. 'almost good', off by a polylogarithmic factor in the distance. Concrete residual question: can the (log N)^{t-1} distance loss be removed, or is there a barrier forcing distance o(N) for LDPC codes with transversal non-Clifford gates?

**Why it matters.** This is the flagship tradeoff of the area (good parameters vs transversal non-Clifford gates) and it is now a POLYLOG gap rather than a polynomial one -- exactly the 'sharp-vs-loose' situation the campaign wants. Note the constructive half is a big-machinery problem, but the obstruction half is small: proving any distance upper bound of the form d = O(N / polylog N) for LDPC codes with a transversal level-3 gate would be a first barrier result and is a plausible 10-page theorem via cleaning/disjointness arguments. Recorded here mainly because it calibrates the value of qldpc-ft-5 and qldpc-ft-9; as a target on its own the constructive direction is too large.

**Tractability reasoning.** 3 - The constructive direction requires improving sheaf-code rate analysis with low-rate local codes, which the Li-Li-Liu discussion explicitly identifies as needing new ideas (and which the non-LDPC Kopparty-Tamo Tanner-code result only partially addresses). The obstruction direction is more tractable but no existing technique obviously yields a polylog-sharp upper bound. Included for completeness and calibration, not recommended as the primary target.

**Attack ideas.**

- Barrier direction: extend the Bravyi-Konig / Pastawski-Yoshida cleaning argument to LDPC codes on high-dimensional complexes to force a polylog distance loss whenever a transversal level-3 gate exists
- Improve sheaf-code rate bounds for local codes of rate < 1/2 (the low-local-rate regime the authors flag), using the Kopparty-Tamo constant-rate Tanner code idea adapted to bounded degree
- Higher-dimensional expander constructions with better systolic freedom (Freedman-Hastings code-to-manifold, Gromov systolic freedom) to shave the log factors
- Random constructions: show a random balanced product of good codes supports a nontrivial cup product with high probability

**Openness-check search terms.** `asymptotically good qLDPC code transversal non-Clifford gate exists`; `almost-good qLDPC transversal CCZ polylog distance`; `distance barrier transversal non-Clifford LDPC upper bound`; `Golowich Guruswami asymptotically good transversal non-Clifford`

---

## Ranking for campaign use

| rank | id | topic | tract. | 10-pg fit |
|---|---|---|---|---|
| 1 | qldpc-ft-1 | separator/BPT graph conjecture | 6 | 9 |
| 2 | qldpc-ft-2 | self-dual basis minimising CCZ count | 7 | 9 |
| 3 | qldpc-ft-3 | surgery ancilla O(W log W) vs O(W) | 6 | 8 |
| 4 | qldpc-ft-5 | subrank k_CZ of cup-product form | 6 | 8 |
| 5 | qldpc-ft-6 | LP decoder with provable threshold | 6 | 8 |
| 6 | qldpc-ft-7 | 3D HGP dual-basis soundness | 6 | 8 |
| 7 | qldpc-ft-4 | single-shot surgery from balanced products | 5 | 7 |
| 8 | qldpc-ft-8 | Assouad-Nagata gate/parameter bounds, non-integer beta | 5 | 7 |
| 9 | qldpc-ft-9 | transversal T best parameters | 5 | 7 |
| 10 | qldpc-ft-10 | good qLDPC + transversal non-Clifford (calibration only) | 3 | 4 |

**Recommended primary targets:** `qldpc-ft-1` (purely combinatorial, quantum consequence already proved, highest 10-page fit), `qldpc-ft-2` (finite-field algebra, explicit constant in the only constant-overhead MSD protocol), `qldpc-ft-3` (log-factor gap plus a missing lower-bound framework), `qldpc-ft-6` (decoder guarantee; a negative extended-formulation result is equally publishable).

**Caveat on `qldpc-ft-1`:** follow-up work by Dai–Li (*Locality vs quantum codes*, STOC/QIP 2025) and Dai–Li–Tang (*Optimal locality and parameter tradeoffs for subsystem codes*, TQC 2025) advanced this exact line; verify the conjecture's status against those before committing.
