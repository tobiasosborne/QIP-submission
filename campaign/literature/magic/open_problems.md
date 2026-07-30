# Open problems: magic, nonstabilizerness, stabilizer rank/extent, Clifford commutant

Area: **Magic, nonstabilizerness, stabilizer rank and extent, Clifford commutant structure** (QIP 2027 campaign, phase 2 literature mining).

29 papers downloaded by this pass as arXiv **tex source** into `campaign/literature/magic/<arxiv_id>/` (all three seeds included; **0 were PDF-only** — every e-print in the candidate set delivered tar.gz or gzipped tex).
Every `statement_quote` below is copy-pasted verbatim from a `.tex` file in that tree (file + line given) and was verified programmatically to be an exact substring of the extracted source. Machine-readable version: [`open_problems.json`](open_problems.json).

Excluded per campaign brief: quantum PCP; SIC-POVM/Zauner (this ruled out the SIC-set conjecture in arXiv:2512.23050 *Clifford entropy*); NPT bound entanglement; monolithic big problems; anything crypto/security-adjacent (this ruled out the pseudomagic-gap questions in arXiv:2504.18098, which are framed around encryption and commitments).

**One candidate was dropped after an openness check**: Bu–Gu–Jaffe (arXiv:2508.15908, line 1294) ask whether the quantum uniformity measure ‖·‖_{Q^k} satisfies the triangle inequality for k ≥ 4. This was **resolved in June 2026** by arXiv:2606.16862 (*Quantum uniformity norms are pullbacks of matrix-valued uniformity norms*), which transfers the Gowers–Cauchy–Schwarz and triangle inequalities from the Gowers–Hatami matrix-valued theory. Recorded here so nobody re-mines it.

**Ranked shortlist** (tractability × ten-page fit, most promising first): `magic-1` (stabilizer-fidelity constant δ_k), `magic-3` (Gaussian rank of two magic states), `magic-9` (Strange-state rank lower bound), `magic-6` (Clifford-hierarchy generator conjecture), `magic-11` (tolerant testing of rank 2), `magic-8` (commutant monotones), `magic-4` (explicit δ(n) for product states), `magic-5` (rank supermultiplicativity), `magic-10` (Clifford orbit vs Haar), `magic-2` (coherent state rank = 2^n), `magic-7` (1% inverse theorem for P⁴).

---

## magic-1

**Source:** arXiv:2410.24202 — Saeed Mehraban, Mehrdad Tahmasbi (2024) — *Improved bounds for testing low stabilizer complexity states*  
**Provenance:** `2410.24202/main.tex` line ~259  
**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
\noindent We note that our result only proves the existence of $\delta_k$; we leave a more concrete relationship to future work. We conjecture that $\delta_k \geq 2^{- k}/C$ for an absolute constant $C$. The above result holds for approximate rank $\chi_\delta$ for any $0 \leq \delta < \delta_k$.
```

*Supporting quote* (`2410.24202/main.tex` line ~256):

```tex
\label{th:main2}
    For each $k>0$ there exists $\delta_k > 0$ such that the following hold. Let $\ket{\phi}$ be a quantum state with $\chi(\phi) \leq k$. Then, $F(\phi) \geq \delta_k$, where $\delta_k$ is a number that only depends on $k$.
\end{theorem}
```

*Supporting quote* (`2410.24202/main.tex` line ~309):

```tex
One important direction for future research is to refine the constant factors in our results. Currently, many constants are either unspecified or far from optimal. For example, although achieving an exponential-to-polynomial improvement in the relationship between parameters in Theorem~\ref{th:main1} marks significant progress, the constant factor \( C_2 \) (the exponent of \( \gamma \)) in our proof is currently $266$. We believe there is substantial potential for improving these constants. Another instance is $\delta_k$ in Theorem~\ref{th:main2}, which is not explicitly. Our proof technique only shows the existence of $\delta_k$ independent of $n$ but does not prove an explicit relationship. We conjecture that $\delta_k > 2^{-k}/C$ for an absolute constant $C$.
```

**Precise restatement.** Mehraban and Tahmasbi prove (Thm 'Relating stabilizer rank and fidelity') that for every k there is a constant delta_k > 0, INDEPENDENT of the number of qubits n, such that every n-qubit pure state |phi> with exact stabilizer rank chi(|phi>) <= k has stabilizer fidelity F(|phi>) = max_{|s> in Stab_n} |<s|phi>|^2 >= delta_k. Their proof is a compactness argument over Gram matrices of k stabilizer states and yields NO explicit value. CONJECTURE: delta_k >= 2^{-k}/C for an absolute constant C. Equivalently, in the Gram-matrix form used in their proof: the smallest NONZERO eigenvalue of the Gram matrix of any k linearly independent n-qubit stabilizer states is >= 2^{-k}/C', uniformly in n. Best explicit bound currently known: delta_k >= e^{-1}(2k)^{-(2k+1)} = 2^{-Theta(k log k)}, proved by Kalra and Sinha (arXiv:2503.04101, Thms 'Upper bound on stabilizer extent' + 'Lower bound on stabilizer fidelity') via Minkowski's theorem applied to the Barnes-Wall lattice. So the open gap is exactly 2^{-Theta(k log k)} (known) versus 2^{-Theta(k)} (conjectured).

**Why it matters.** This is the quantitative hinge between the two most-used stabilizer complexity measures, and it is a textbook sharp-vs-loose gap that the authors themselves flag. It converts 'low stabilizer rank' into 'detectable by Bell difference sampling', so it sets the parameters of the tolerant stabilizer-testing / pseudorandomness separations (their Corollary: constant-rank states are not pseudorandom). It also feeds back into stabilizer-rank LOWER bounds: any state of exponentially small stabilizer fidelity (e.g. |H>^{otimes n}, F = cos^2(pi/8)^n) inherits chi >= log(1/F)/log(1/delta_k); with the loose k^{-O(k)} bound this gives only Omega(n/log n) (Kalra-Sinha's headline corollary), whereas the conjectured 2^{-k}/C upgrades it to a clean Omega(n) in exactly the exponentially-small-fidelity regime where the Omega(n^2/polylog n) bound of arXiv:2305.10277 says nothing.

**Who asked / when.** Saeed Mehraban and Mehrdad Tahmasbi (Tufts CS / UIUC CS), 'Improved bounds for testing low stabilizer complexity states' (STOC 2025). Best known partial answer: Amolak Ratan Kalra and Pulkit Sinha (IQC Waterloo), 'Stabilizer Ranks, Barnes Wall Lattices and Magic Monotones' (Quantum 2026), who also list 'find more relations between eigenvalues and the extent' as their own open problem. (2024).

**Tractability reasoning.** 7 - Finite-dimensional and completely explicit once reformulated: lower bound the least nonzero eigenvalue of the Gram matrix of k stabilizer states. Overlaps of stabilizer states lie in {0} u {2^{-j/2} * zeta_8^m}, so every such Gram matrix is a k x k Hermitian matrix over Z[zeta_8, 1/sqrt 2] with unit diagonal - an extremely rigid arithmetic object, and (crucially) the n-dependence drops out because only the intersection pattern of the k Lagrangians matters. The Barnes-Wall/Minkowski route already gets 2^{-O(k log k)}, and the k log k loss comes entirely from using only det(G) >= (2k)^{-2k} plus AM-GM, i.e. discarding all but one eigenvalue. Getting 2^{-O(k)} looks like a genuine but bounded improvement (control several small eigenvalues, or replace Minkowski by a Barnes-Wall-specific successive-minima argument). Main risk: the truth may itself be 2^{-Theta(k log k)}, in which case the 10 pages become a matching CONSTRUCTION of k stabilizer states with superexponentially small Gram eigenvalue - equally publishable and arguably easier via explicit Reed-Muller / Barnes-Wall sublattice families.

**Attack ideas.**

- Lattice geometry: the Z[i]-lattice generated by k stabilizer states is a sublattice of the Barnes-Wall lattice BW_n, whose automorphism group is exactly the Clifford group (Kliuchnikov-Schoennenbeck 2024). Replace the single Minkowski determinant bound by Minkowski's SECOND theorem, which controls all 2k successive minima simultaneously (prod lambda_i <= 2^{2k} vol) and hence the whole eigenvalue profile, not just det - this is precisely Kalra-Sinha's own stated open problem.
- Algebraic number theory / separation bounds: clear denominators so that G becomes an integral Hermitian matrix over Z[zeta_8]; then the least nonzero eigenvalue is bounded below by 1/(denominator x |Norm(det)|), a Liouville-type arithmetic separation bound. This is the standard route from superexponential to exponential separation and would give 2^{-O(k)} directly if the denominators can be shown to be 2^{O(k)}.
- Combinatorics of the symplectic building: |<s|s'>|^2 = 2^{-codim(L_s cap L_s')}, so G is determined by a configuration of k Lagrangian subspaces of F_2^{2n} plus phase data. Classify which configurations of Lagrangians can make G nearly singular - a matroid / spherical-building question with a finite answer for each k, independent of n.
- Random matrix theory: prove smallest-singular-value anticoncentration (Rudelson-Vershynin least-singular-value estimates for structured discrete matrices) for the Gram matrix of k random stabilizer states, then reduce the worst case to a small explicit family by a compactness/finiteness argument.
- Clifford commutant moments: stabilizer states form a projective 3-design and the full k-th moment operator is now explicit (arXiv:2504.12263). Use it to compute E[det G] and E[tr G^{-1}] exactly, then union-bound over the 2^{O(n^2)} stabilizer states.
- Lower-bound (counterexample) side: build explicit k-tuples realising 2^{-Omega(k log k)} from nested Reed-Muller codes or a 'cat-state ladder', using the known kissing-number growth of BW_n.

**Openness-check search terms.** `stabilizer fidelity lower bound stabilizer rank delta_k explicit constant`; `smallest eigenvalue Gram matrix of stabilizer states lower bound`; `"stabilizer rank" "stabilizer fidelity" quantitative bound 2^{-k}`; `Barnes-Wall lattice stabilizer states successive minima Minkowski second theorem`; `Mehraban Tahmasbi delta_k conjecture resolved improved`

---

## magic-2

**Source:** arXiv:2604.00766 — Ulysse Chabaud et al. (2026) — *Lower Bounds on Coherent State Rank* — **campaign seed**  
**Provenance:** `2604.00766/main.tex` line ~440  
**Tractability:** 5/10 · **Ten-page fit:** 7/10

**Verbatim quote (tex):**

```tex
In the case of the $n$-mode Fock state $\ket1^{\otimes n}$, we were able to show that $\kappa(\ket1^{\otimes n})=n^{\Omega(\log n)}$ by exploiting a connection to algebraic complexity (see \cref{thm:tensor_fock_lowerbound_csr}), and more precisely to the border complexity of multi-linear formulas for the permanent (see \cref{thm:bordercompperinformal}), generalizing a seminal result of Raz \cite{raz2009multi}. We note that a different generalization was obtained in \cite[Corollary 10]{aaronson2004multilinear}. Since the permanent governs the probabilities of Boson Sampling \cite{aaronson_2010}, \cref{thm:tensor_fock_lowerbound_csr} rules out efficient classical algorithms for simulating Boson Sampling based on coherent state decompositions \cite{Marshall_2023}. For multimode states, only trivial upper bounds on the approximate coherent state rank are known, obtained by taking tensor products of single-mode approximate coherent state decompositions, such as $\kappa(\ket1^{\otimes n})\le2^n$. We conjecture that $\kappa(\ket1^{\otimes n})=2^n$.
```

**Precise restatement.** kappa(psi) is the exact coherent state rank: the least r such that |psi> is a superposition of r multimode coherent states. Trivially kappa(|1>^{otimes n}) <= 2^n (tensoring the rank-2 single-mode decomposition of |1>). This seed paper proves the first nontrivial lower bound kappa(|1>^{otimes n}) = n^{Omega(log n)} by relating coherent-state decompositions to BORDER complexity of multilinear formulas for the permanent (a quantitative approximate strengthening of Raz's theorem). CONJECTURE: the trivial tensor-product upper bound is tight, kappa(|1>^{otimes n}) = 2^n. The concrete open gap is quasipolynomial n^{Omega(log n)} versus exponential 2^n; even kappa(|1>^{otimes n}) = 2^{Omega(n)} would be a major advance, and determining kappa(|1>^{otimes 2}) and kappa(|1>^{otimes 3}) exactly are self-contained sub-problems.

**Why it matters.** This is the continuous-variable transplant of the stabilizer-rank problem and the top-ranked seed of the campaign area (SciRate rank 6; its title-similarity to the QIP 2022 'Lower Bounds on Stabilizer Rank' talk is 0.756). kappa controls the runtime of coherent-state-decomposition simulators for bosonic and linear-optical circuits, so an exponential lower bound unconditionally rules out that whole class of classical simulation algorithms for Boson Sampling. It is also the first place an algebraic-complexity technique has produced a nontrivial rank lower bound in this family, and the authors explicitly ask whether the same route can be ported back to qubit stabilizer rank, where superpolynomial bounds have resisted for a decade.

*Also left open in the same paper.* The paper additionally leaves open: (i) whether the Hankel/Eckart-Young-Mirsky prefactor K(N) can be tightened analytically; (ii) whether the technique extends from coherent-state rank to GAUSSIAN rank (which would prove equivalence of approximate Gaussian rank and approximate stellar rank); (iii) the fermionic/determinant analogue.

**Who asked / when.** Ulysse Chabaud and coauthors (INRIA / DIENS, ENS-PSL), 'Lower Bounds on Coherent State Rank' - campaign seed paper (2026).

**Tractability reasoning.** 5 - The exact value 2^n is likely hard (it would subsume an exponential multilinear-formula lower bound for the permanent). But the paper hands out several 10-page-sized sub-targets and explicitly flags them: (a) exact kappa(|1>^{otimes 2}), kappa(|1>^{otimes 3}) - finite algebraic-geometry problems about secants of the coherent-state variety; (b) tightening K(N) ('It is as well likely that K(N) can be tighten analytically'); (c) a Hankel-specific replacement for Eckart-Young-Mirsky; (d) the multi-signal Prony route directly in the multimode setting, which they identify as the only plausible path to a superpolynomial bound. The score reflects the sub-targets, not the full conjecture.

**Attack ideas.**

- Algebraic geometry: kappa >= r is non-membership in the r-th secant variety of the (Bargmann-Fock) coherent-state variety; apply border-rank lower bounds via catalecticant minors and Koszul flattenings (Landsberg-Ottaviani) adapted to the analytic setting.
- Replace Eckart-Young-Mirsky by AAK theory: Adamyan-Arov-Krein gives the EXACT singular values of a Hankel operator in terms of Blaschke products, which is the sharp form of the low-rank-approximation step the paper uses generically - this alone should improve K(N).
- Multi-signal Prony / ESPRIT / super-resolution: the authors propose applying an approximate Prony method directly to the multimode state; Moitra's condition-number bounds for super-resolution give quantitative separation-dependent lower bounds for exactly this recovery problem.
- Optimal transport: lower bound the trace distance between |1>^{otimes n} and any r-term coherent superposition by a Wasserstein distance between Husimi Q functions; r-term superpositions have Q functions that are r^2-term Gaussian mixtures, and sharp lower bounds for approximation by Gaussian mixtures exist in the density-estimation literature.
- Fermionic transplant: the same border-complexity argument applied to the DETERMINANT (which the authors note is also covered by Raz's theorem) should bound the fermionic Gaussian rank - directly linking magic-2 to magic-3.
- Small cases by computer algebra: decide whether |1,1> is a sum of 3 two-mode coherent states via Groebner bases or numerical irreducible decomposition of the 3-secant.

**Openness-check search terms.** `approximate coherent state rank lower bound exponential Fock state`; `"coherent state rank" 2^n conjecture bosonic simulation`; `border complexity multilinear formula permanent coherent state decomposition`; `Gaussian rank lower bound bosonic states Hankel Prony stellar rank`

---

## magic-3

**Source:** arXiv:2307.12654 — Joshua Cudby, Sergii Strelchuk (2023) — *Gaussian decomposition of magic states for matchgate computations*  
**Provenance:** `2307.12654/revised_manuscript_2.tex` line ~729  
**Tractability:** 8/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
Based on the numerical results discussed in~\autoref{sec:numerical}, we conjecture that the Gaussian rank of 2 copies of $\ket{M}$ is $\chi_2(\ket{M}) = 4$.
```

*Supporting quote* (`2307.12654/revised_manuscript_2.tex` line ~715):

```tex
We conjecture that good decompositions, even approximate ones, do not exist for only a few copies of this state due to the low Gaussian fidelity of $\ket{M}$.
```

*Supporting quote* (`2307.12654/revised_manuscript_2.tex` line ~813):

```tex
With any more copies, the number of terms becomes too unwieldy and it is impractical to unwind all the definitions, even for the reduced case. We therefore expect that further results on lower bounds for the Gaussian rank will require new techniques that we have not considered here.
```

**Precise restatement.** Let |M> = (|0> + |15>)/sqrt(2) be the canonical 4-qubit fermionic magic state (Jordan-Wigner encoded), the standard magic resource for matchgate / fermionic-Gaussian circuits. Its Gaussian rank (least number of fermionic Gaussian states in an exact superposition) is chi_G(|M>) = 2, so chi_G(|M>^{otimes 2}) <= 4. CONJECTURE: chi_G(|M>^{otimes 2}) = 4, i.e. two copies admit NO rank-3 Gaussian decomposition. The authors prove it only under a symmetry restriction (decompositions built from Gaussian states invariant under Z_3 Z_4 on each 4-qubit block) and support the unrestricted case with hundreds of CPU-hours of failed global optimisation. They separately conjecture that no good APPROXIMATE rank-3 decomposition exists either, for 2 or 3 copies.

**Why it matters.** This is the fermionic analogue of the Bravyi-Smith-Smolin question about chi(|T>^{otimes 2}), and it is the base case of the entire Gaussian-rank hierarchy. Any strict submultiplicativity chi_G(|M>^{otimes 2k}) < 4^k at ANY finite k immediately lowers the exponent of matchgate-plus-magic classical simulation, exactly as the 6-copy cat-state trick did for |T> states. Conversely, proving the first level is rigid gives the first unconditional Gaussian-rank lower bound above the trivial one - the fermionic counterpart of a statement still missing for qubits. It is also a clean testbed for importing algebraic geometry: fermionic Gaussian states are precisely the pure spinors, i.e. the points of the spinor variety S_n in its minimal (spinor-embedding) realisation, so the question is literally 'does |M>^{otimes 2} lie on the third secant variety of a spinor variety?'.

**Who asked / when.** Joshua Cudby and Sergii Strelchuk (Cambridge), 'Gaussian decomposition of magic states for matchgate computations' (2023).

**Tractability reasoning.** 8 - Concrete, finite, well-posed: decide whether one explicit 8-qubit (16-Majorana) state lies on sigma_3(S_8). The spinor variety is a homogeneous space with completely understood equations (Cartan's pure-spinor quadrics), its low secants have been studied (Angelini; Landsberg-Weyman classify secants of spinor varieties in small cases), and |M>^{otimes 2} is highly symmetric under an explicit finite subgroup of the Clifford-matchgate group, permitting a representation-theoretic reduction of secant membership. Most direct 10-page route: prove that a minimal Gaussian decomposition can be symmetrised without increasing rank (a Kruskal-type uniqueness/averaging argument), which upgrades the authors' symmetry-restricted theorem to the full conjecture. Failure modes: 8 modes may be just past the classified range for sigma_3(S_n), and certifying non-membership may need an exact Groebner or an explicit separating invariant - both 10-page-scale if the right invariant is found.

**Attack ideas.**

- Algebraic geometry: identify fermionic Gaussian states with pure spinors, so the question is membership of |M>^{otimes 2} in sigma_3(S_8). Use Cartan's quadratic pure-spinor relations plus the known equations/dimensions of secants of spinor varieties (Landsberg-Weyman, Angelini) to exhibit one explicit invariant vanishing on sigma_3 but not on |M>^{otimes 2}.
- Representation theory (MOST DIRECT ROUTE): |M>^{otimes 2} is fixed by an explicit finite group G inside the Clifford-matchgate group. Show any minimal-length Gaussian decomposition can be averaged over G without increasing its length (a Kruskal-type uniqueness of minimal decompositions), which promotes the authors' symmetry-restricted theorem to the full conjecture.
- Kruskal rank: prove that rank-3 decompositions over the spinor variety are unique when they exist (a Kruskal condition on triples of pure spinors), then derive a contradiction with the Z_3 Z_4 symmetry.
- Gaussian extent: compute the fermionic Gaussian extent xi_G(|M>^{otimes 2}) exactly and combine with an extent-vs-rank inequality (Reardon-Smith et al. have the fermionic extent machinery; Dias-Koenig have fermionic simulation bounds).
- Numerical algebraic geometry with certification: homotopy continuation (Bertini) plus alpha-theory to certify exclusion of rank-3, then reverse-engineer a human-readable obstruction.
- Import magic-2: the determinant version of the border-multilinear-formula bound should give asymptotic Gaussian-rank lower bounds for |M>^{otimes m}, complementing the exact small-m statement.

**Openness-check search terms.** `Gaussian rank two copies magic state matchgate lower bound 4`; `"Gaussian rank" fermionic magic state chi_G lower bound proof`; `secant variety spinor variety pure spinors quantum magic state rank`; `Cudby Strelchuk Gaussian decomposition magic states conjecture resolved`

---

## magic-4

**Source:** arXiv:2503.04101 — Amolak Ratan Kalra, Pulkit Sinha (2025) — *Stabilizer Ranks, Barnes Wall Lattices and Magic Monotones*  
**Provenance:** `2503.04101/main.tex` line ~306  
**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim quote (tex):**

```tex
\begin{openproblem}\label{open_prob_prod}
    Find examples of $\delta(n)$ for which $\chi_{\delta(n)}(\ket\psi)=2^{\Omega(n)}$ for some product state $\ket \psi$. 
\end{openproblem}
```

*Supporting quote* (`2503.04101/main.tex` line ~304):

```tex
For the next problem, note that the existence of exact stabilizer rank $2^n$ product states directly implies that there is some function $\delta: \mathbb N \to (0,1)$ such that for each $n$, $\chi_{\delta(n)}(\ket\psi)=2^n$ for some product state $\ket{\psi}$. One can see this by a limiting argument. However, the limiting argument does not tell us what values of $\delta(n)$ work. So, a natural question would be to narrow this down.
```

*Supporting quote* (`2503.04101/main.tex` line ~310):

```tex
Note that if the above holds for any $\delta(n)=2^{-O(n)}$, then $\chi(\ket H^{\otimes n})$ will have to be super polynomial. This is because we can get exponentially small error for product state preparation with only polynomially many $T$ gates.
```

**Precise restatement.** chi_delta(|psi>) denotes delta-approximate stabilizer rank. Lovitz-Steffan (by algebraic geometry) and again Kalra-Sinha (by elementary vector-space/metric arguments) showed that product states of EXACT stabilizer rank 2^n form a dense open subset of the n-qubit product states. A limiting argument then yields, for each n, SOME delta(n) > 0 and some product state with chi_{delta(n)}(|psi>) = 2^n - but with zero control on delta(n). OPEN PROBLEM: exhibit an explicit function delta(n) and an explicit product-state family with chi_{delta(n)}(|psi>) = 2^{Omega(n)}. The payoff threshold is stated by the authors: if this holds for ANY delta(n) = 2^{-O(n)}, then chi(|H>^{otimes n}) is superpolynomial, because any product state can be prepared to error 2^{-O(n)} with only poly(n) T gates.

**Why it matters.** This is the cleanest known reduction of the decade-old 'superpolynomial stabilizer rank of |H>^{otimes n}' problem to a statement that is merely QUANTITATIVE rather than qualitative: everything but the explicit error rate is already proved, and the only task is to make an existing genericity/compactness argument effective down to inverse-exponential error. That is exactly the profile of a 10-page paper that substantially advances a famous problem without being the famous problem. It also connects three different toolkits already present in the same paper (Barnes-Wall lattices, fidelity amplification, algebraic geometry of product states).

**Who asked / when.** Amolak Ratan Kalra and Pulkit Sinha (IQC / Perimeter, Waterloo), 'Stabilizer Ranks, Barnes Wall Lattices and Magic Monotones' (Quantum, 2026); the qualitative statement is due to Benjamin Lovitz and Vincent Steffan (2022) (2025).

**Tractability reasoning.** 6 - The qualitative statement is known and the sole obstruction is effectivity. Two routes: (i) make Lovitz-Steffan quantitative - the set of product states of rank < 2^n is constructible and cut out by explicit determinantal conditions, so effective Lojasiewicz / quantifier-elimination bounds yield an explicit delta(n); the only question is whether it comes out as 2^{-poly(n)} (still interesting, first explicit rate) or 2^{-O(n)} (wins the superpolynomial corollary). Honest risk: effective Lojasiewicz exponents are typically doubly exponential in the ambient dimension, which here is 2^n, so route (i) may be hopelessly lossy. (ii) Build a bespoke product family (tensor powers of a single qubit state with algebraically controlled amplitudes) and bound its distance to the span of any 2^{Omega(n)} stabilizer states directly using the paper's own Barnes-Wall/Gram machinery. Route (ii) is the real target.

**Attack ideas.**

- Diophantine approximation (cleanest 10-page import): pick a product state whose single-qubit amplitudes are algebraic of controlled height. Overlaps with stabilizer states then lie in a fixed cyclotomic field Q(zeta_8), and a Liouville inequality / height bound (or Baker's theorem on linear forms in logarithms for transcendental choices) gives an EXPLICIT delta(n) with no algebraic geometry at all.
- Effective algebraic geometry: quantitative Lojasiewicz inequality and effective Nullstellensatz for the determinantal variety {product states of stabilizer rank <= r}, with Bezout degree bounds on the stabilizer incidence variety.
- Barnes-Wall lattice: the span of r stabilizer states is a sublattice of BW_n; lower bound the distance from a fixed product state to any such rank-r sublattice via covering-radius / successive-minima estimates - reusing exactly the machinery the same paper develops.
- Small-ball probability / tensor-power Littlewood-Offord: overlaps <s|psi> factor as products of one-qubit overlaps, so anticoncentration of the overlap distribution is a multiplicative Littlewood-Offord problem, amenable to Berry-Esseen or Halasz-type inequalities. This handles the epsilon-net obstruction that product states, forming an O(n)-dimensional set, defeat plain net counting.
- Combine with the same paper's Fidelity Amplification theorem (rank k, relative error eps -> rank O(alpha k), relative error eps/alpha) to trade a weak explicit delta(n) for a stronger one.

**Openness-check search terms.** `approximate stabilizer rank product states exponential explicit delta(n)`; `"stabilizer rank" product state 2^n dense open Lovitz Steffan effective bound`; `superpolynomial stabilizer rank magic state H^{otimes n} proof 2026`; `chi_delta product state 2^{Omega(n)} approximate stabilizer rank`

---

## magic-5

**Source:** arXiv:2305.10277 — Saeed Mehraban, Mehrdad Tahmasbi (2023) — *Quadratic Lower Bounds on the Approximate Stabilizer Rank*  
**Provenance:** `2305.10277/main.tex` line ~407  
**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim quote (tex):**

```tex
Another venue for going beyond quadratic lower bounds is by lower bounding the stabilizer rank of $\ket \psi \otimes \ket \phi$ when $\ket \psi$ and $\ket \phi$ are $n/2$ qubit states sampled from the Haar measure. In particular, if we can show that $\chi_\delta (\ket \psi \otimes \ket \phi) > (\chi_\delta (\ket \psi) \chi_\delta(\ket \phi))^{1/2 + c}$ for some constant $c > 0$ and $\delta = 1/2^{\poly(n)}$, 
then we can improve the quadratic lower bound on the stabilizer rank to possibly even exponential. The intuition is that in order to prepare $\ket \psi \otimes \ket \phi$ we quadratically have fewer number of $\ket T$ states than a $n$ qubit state sampled from the Haar measure. We note that we can show $\chi_\delta (\ket \psi \otimes \ket \phi) \approx \chi_\delta (\ket \psi)  \chi_\delta(\ket \phi)$ for $\delta = 1/2^{2^{\Omega(n)}}$ which is not sufficient for our purpose.
```

**Precise restatement.** Let chi_delta be delta-approximate stabilizer rank. QUESTION: is approximate stabilizer rank strictly SUPERmultiplicative across a tensor cut for independent Haar-random halves? Concretely, for |psi>, |phi> independent Haar-random n/2-qubit states and delta = 1/2^{poly(n)}, does chi_delta(|psi> tensor |phi>) > (chi_delta(|psi>) chi_delta(|phi>))^{1/2 + c} hold for some absolute constant c > 0? Mehraban and Tahmasbi show that ANY such c > 0 upgrades their Omega(n^2/polylog n) lower bound on chi_delta(|T>^{otimes n}) to superquadratic and possibly exponential. They can currently prove only chi_delta(psi tensor phi) approx chi_delta(psi) chi_delta(phi) at the doubly exponentially small error delta = 1/2^{2^{Omega(n)}}, which is useless for the application. The entire gap is the error regime: push multiplicativity from delta = 2^{-2^{Omega(n)}} down to delta = 2^{-poly(n)}.

**Why it matters.** Multiplicativity of stabilizer-type rank measures under tensor products is the central structural question of the area - it is why stabilizer EXTENT was introduced, and Heinrich-Gross's disproof of extent multiplicativity was a landmark result. Here it appears as a precise, quantitative, error-regime question with an explicit payoff: the authors identify it as the route past the n^2 barrier for stabilizer-rank lower bounds. Even a partial improvement in the double exponent (e.g. multiplicativity at delta = 2^{-2^{O(sqrt n)}}) is progress and is exactly what an error-amplification lemma delivers.

**Who asked / when.** Saeed Mehraban and Mehrdad Tahmasbi, 'Quadratic Lower Bounds on the Approximate Stabilizer Rank: A Probabilistic Approach' (STOC 2024) (2023).

**Tractability reasoning.** 6 - The reason the current argument needs doubly exponentially small delta is a crude perturbation/union bound when splitting a joint approximate decomposition into local ones. Kalra-Sinha's Fidelity Amplification theorem (arXiv:2503.04101: rank k, relative error eps -> rank O(alpha k), relative error eps/alpha) is precisely an error-versus-rank tradeoff that did not exist in 2023 and looks tailor-made to reduce the required delta; composing the two is a self-contained 10-page project even if strict supermultiplicativity stays out of reach. Risk: strict supermultiplicativity may be FALSE - stabilizer rank is empirically friendly to submultiplicativity (the |T>^{otimes 6} cat-state trick IS a strict submultiplicativity phenomenon) - in which case a counterexample across the tensor cut is the paper.

**Attack ideas.**

- Compose with Kalra-Sinha fidelity amplification to convert doubly-exponential error tolerance into singly-exponential - a direct composition of two existing lemmas and the most likely quick win.
- Tensor-rank analogy: strict supermultiplicativity/additivity of tensor rank is the Strassen additivity problem, resolved negatively by Shitov via substitution arguments. Import Shitov-style substitution and the rank-vs-border-rank gap to the stabilizer dictionary.
- Random matrix theory: the relevant quantity is the least singular value of a random 2^{n/2} x r matrix restricted to the stabilizer dictionary; use restricted-isometry / compressed-sensing bounds for structured (non-random) dictionaries.
- Communication complexity: recast chi_delta as a one-way compression measure and apply a strong direct product theorem, which produces exactly the (product)^{1/2 + c} shape.
- Counterexample hunting: look for pairs of low-magic states whose tensor product has a cheaper joint decomposition (a cat-state trick straddling the tensor cut), which settles the question negatively.

**Openness-check search terms.** `approximate stabilizer rank multiplicativity tensor product supermultiplicative`; `"stabilizer rank" tensor product lower bound Haar random halves`; `stabilizer extent multiplicativity Heinrich Gross counterexample rank`; `superquadratic lower bound approximate stabilizer rank 2025 2026`

---

## magic-6

**Source:** arXiv:2605.26983 — Bao, Bene Watts, Chen, Hinsche et al. (2026) — *On Clifford hierarchy testing and near-extremizers of noncommutative uniformity norms* (restating de Silva 2021)  
**Provenance:** `2605.26983/Clifford-hierarchy-testing-arxiv.tex` line ~931  
**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
\begin{conjecture}[Conjecture 1 of \cite{de2021efficient}, rephrased]
    For any $n$-qudit unitary $V$ and natural number $k$, 
        if $VX_iV^*, VZ_iV^*\in \cC^{(k)}$ for all $i=1,2,\dots,n$,
        then we have $V\in \cC^{(k+1)}$,
    where $X_i = I^{\otimes {i-1}}\otimes X\otimes I^{\otimes n-i}$
        and $Z_i = I^{\otimes {i-1}}\otimes Z\otimes I^{\otimes n-i}$.
\end{conjecture}
```

*Supporting quote* (`2605.26983/Clifford-hierarchy-testing-arxiv.tex` line ~923):

```tex
Therefore, closure under multiplication does not hold for $\cP^{(k-2)}$ for any $k\ge 5$.

What we obtain in the case $k\geq 5$ is that, for any $h\notin A$, $\partial_h U$ is approximated by an element of $\cP^{(k-2),2} := \cP^{(k-2)}\cdot \cP^{(k-2)}$.
There are two obstacles that must be overcome in this case.
First and foremost, after we obtain the final unitary $V$ from the representation-theoretic argument, we only know that $\partial_h V\in \cP^{(k-2)}$ for all $h\in A$, which is not sufficient to imply $V\in \cP^{(k-1)}$.
Following the proof of \Cref{thm:main}, for any $h\in \Fdnn$ there exist $a,b\in A$ such that $a+b=h$, and thus $VW_hV^* = VW_aV^*\cdot VW_bV^*\in \cP^{(k-2),2}$.
Trying to force this unitary to be inside $\cP^{(k-2)}$ leads us to the following conjecture, which was made for an unrelated reason in \cite{de2021efficient}.
```

*Supporting quote* (`2605.26983/Clifford-hierarchy-testing-arxiv.tex` line ~939):

```tex
Note that, although we have a counter-example for the closure of $\cP^{(k-2)}$ under multiplication, in the conjecture above we only consider elements of $\cP^{(k+2)}$ with finite orders and satisfying explicit commutator relations.
The hope is that one might exploit these constraints to derive the desired closure property.
```

**Precise restatement.** Let C^(k) be the k-th level of the Clifford hierarchy on n qudits (C^(1) = Pauli group; V in C^(k) iff V P V^* in C^(k-1) for every Pauli P). CONJECTURE (de Silva 2021, Conjecture 1 of 'Efficient quantum gate teleportation in higher dimensions'; restated as THE barrier by Bao-Bene Watts-Chen-Hinsche et al. 2026): if V X_i V^* and V Z_i V^* lie in C^(k) for every single-qudit generator X_i, Z_i (i = 1..n), then V in C^(k+1). I.e. the hierarchy's defining condition, which quantifies over all d^{2n} Paulis, can be certified on the 2n generators alone. True for k = 1, 2 where C^(k) is a group; genuinely open for k >= 3, where C^(3) is NOT closed under multiplication (HT in C^(3) but (HT)^2 lies in no level of the hierarchy). The conjecture asserts that the extra constraints available here (the images have finite order and satisfy explicit commutation relations) restore enough closure.

**Why it matters.** This one closure statement is the identified barrier to two separate programmes. (i) Extending 99% inverse theorems for the Pauli uniformity norms P^k beyond k = 4, hence efficient property TESTERS for the k-th level of the Clifford hierarchy - the current state of the art (2605.26983) proves k = 4 and shows this conjecture is what blocks k >= 5. (ii) Efficient gate teleportation and semi-Clifford structure theory in the qudit setting, de Silva's original motivation, which controls the ancilla cost of implementing high-level gates. The statement is purely finite-group-theoretic with no analysis in it, is stated cleanly enough that a counterexample is an equally complete answer, and has sat untouched since 2021.

**Who asked / when.** Nadish de Silva (Simon Fraser), Conjecture 1 of 'Efficient quantum gate teleportation in higher dimensions' (Proc. Roy. Soc. A 2021); re-raised as the key barrier by Bao, Bene Watts, Chen, Hinsche et al., 'On Clifford hierarchy testing and near-extremizers of noncommutative uniformity norms' (2026) (2026).

**Tractability reasoning.** 7 - Small, sharply stated, open since 2021 with no recorded serious attack. The k = 3 case alone (generator images in C^(3) implies V in C^(4)) is a complete 10-page paper. The structure theory of C^(3) is well developed for one and two qudits (de Silva-Lautsch 2025 classify the one-qudit hierarchy completely), so induction on n with a two-qudit base case is plausible. Crucially, the known counterexample to multiplicative closure ((HT)^2) does NOT immediately break the conjecture, because the conjecture only involves images that have finite order and satisfy explicit commutator relations - exploiting those constraints is exactly the route 2605.26983 suggests. New leverage available in 2026: arXiv:2606.16862 identifies C^(k) with unitary-valued Leibman polynomial maps of degree <= k, which turns the conjecture into a 'polynomial on generators implies polynomial globally' statement of a familiar type in nilpotent harmonic analysis.

**Attack ideas.**

- Leibman polynomial maps (newest and most promising): via the pullback identification of quantum uniformity norms with Gowers-Hatami matrix-valued uniformity norms (arXiv:2606.16862), C^(k) = unitary-valued Leibman polynomial maps of degree <= k on F_p^{2n}. The conjecture becomes: a map that is polynomial of degree <= k on a generating set is polynomial globally - a statement with known analogues in nilpotent-group / higher-order Fourier theory.
- Weil representation / finite group theory: the Clifford group is the normaliser of the Heisenberg group and is governed by the metaplectic representation of Sp(2n, F_p); analyse a -> V W_a V^* as a cocycle and use cohomological vanishing to force the level.
- Exact-synthesis number theory: entries of C^(k) gates lie in Z[zeta_{2^k}, 1/sqrt d]; Kliuchnikov-Bocharov-Svore-style denominator/level arguments bound the level of V from the levels of V X_i V^*.
- Induction on n with computer-verified base cases: exhaustively verify k = 3 for n = 1, 2 and d = 2, 3 (finite modulo phases up to manageable index), then a commutator/tensor induction.
- Counterexample search using de Silva-Lautsch's complete classification of the one-qudit hierarchy: hunt for V on 2 qudits whose generator images lie in C^(3) but with V outside C^(4).
- Near-extremiser stability: 2605.26983 develops stability of near-extremisers of the P^k norms; a stability statement at exactly value 1 would give the closure property directly.

**Openness-check search terms.** `Clifford hierarchy conjecture generators X_i Z_i implies level k+1 de Silva`; `"Clifford hierarchy" closure under multiplication conjecture open 2026`; `semi-Clifford gates qudit hierarchy structure conjecture proof`; `Leibman polynomial map characterisation Clifford hierarchy Gowers-Hatami`

---

## magic-7

**Source:** arXiv:2605.26983 — Bao, Bene Watts, Chen, Hinsche et al. (2026) — *On Clifford hierarchy testing…*  
**Provenance:** `2605.26983/Clifford-hierarchy-testing-arxiv.tex` line ~288  
**Tractability:** 4/10 · **Ten-page fit:** 5/10

**Verbatim quote (tex):**

```tex
\item \emph{The $1\%$ inverse problem for $P^4$.}
    Is there a $1\%$ inverse theorem for the $P^4$ norm?
    For stabilizer states and Clifford unitaries, polynomial-bound $1\%$ inverse theorems are known, leading to fully tolerant testers with polynomial dependence on the parameters    \cite{arunachalam2024polynomialtimetoleranttestingstabilizer, bao2024toleranttestingstabilizerstates, mehraban2025improved, hinsche2025clifford}.
    In the commutative setting, the best known $1\%$ inverse theorem for the fourth Gowers norm has quasipolynomial bounds \cite{milicevic2024quasipolynomial}.
    Can an analogous result be proved for the fourth Pauli uniformity norm?
```

**Precise restatement.** For a unitary U on n qudits let ||U||_{P^k} be the k-th Pauli uniformity norm (the noncommutative analogue of the Gowers U^k norm) and let F_{C^(k-1)}(U) be the maximal fidelity of U with a unitary in the (k-1)-st level of the Clifford hierarchy. A '1% inverse theorem' asserts: ||U||_{P^k} >= eps implies F_{C^(k-1)}(U) >= delta(eps) with delta POLYNOMIAL in eps and independent of n. This is known for k = 2 and k = 3 (Hinsche et al. 2025, giving fully tolerant polynomial-parameter testers for Pauli and Clifford unitaries). OPEN: prove a 1% inverse theorem for the FOURTH Pauli uniformity norm P^4, i.e. for the third level of the Clifford hierarchy. The commutative benchmark (Milicevic's inverse theorem for the classical U^4 Gowers norm) currently gives only quasipolynomial bounds, so even a quasipolynomial noncommutative version is new; the paper's own k = 4 theorem is a 99% result (eps sufficiently close to 1) only.

**Why it matters.** 'Tolerant stabilizer testing parameters' is a named campaign theme and this is its sharpest open instance: it is precisely the parameter deciding whether one can efficiently and TOLERANTLY test membership in the third level of the Clifford hierarchy - i.e. robustly detect T-like gates - which controls magic-state-verification query counts. The chain 'inverse theorem -> tolerant tester' is mechanical once the inverse theorem exists, so all the mathematical content is isolated in one additive-combinatorics statement. Related improvable constants sit right beside it: the tolerant stabilizer-state literature currently carries exponents gamma^266 (arXiv:2410.24202) and gamma^1089 (Iyer et al. Thm 5.14 as quoted in arXiv:2504.18098 line ~1023, which says 'the power can be significantly improved in future works').

**Who asked / when.** Bao, Bene Watts, Chen, Hinsche et al., 'On Clifford hierarchy testing and near-extremizers of noncommutative uniformity norms' (2026) (2026).

**Tractability reasoning.** 4 - The commutative k = 4 case took Milicevic a long paper for quasipolynomial bounds, and the noncommutative setting adds the non-group structure of C^(3). This is the least 10-page-sized item on the list as stated. Included because a RESTRICTED version is plausibly 10 pages: prove the 1% inverse theorem for P^4 restricted to DIAGONAL unitaries, where the Clifford hierarchy is completely understood (diagonal C^(k) gates are exactly exp(2 pi i f / 2^k) for degree-k polynomials f) and the statement reduces almost exactly to the classical U^4 inverse theorem over F_2, which IS known with quasipolynomial bounds. That restriction is a genuine, quotable, self-contained result. A second bounded target is simply driving the existing exponents (266, 1089) down to single digits.

**Attack ideas.**

- Restrict to diagonal unitaries, where C^(k) = degree-k phase polynomials, and quote Milicevic / Gowers-Milicevic quasipolynomial U^4 inverse theorems essentially verbatim.
- Use the pullback identification of quantum uniformity norms with Gowers-Hatami MATRIX-valued uniformity norms (arXiv:2606.16862) to import matrix-valued inverse theory and Gowers-Hatami stability for approximate representations wholesale.
- Balog-Szemeredi-Gowers plus polynomial Freiman-Ruzsa (Gowers-Green-Manners-Tao) in the noncommutative Heisenberg setting - this is exactly what turned the stabilizer-STATE inverse theorem from exponential to polynomial parameters (arXiv:2408.06289, 2410.24202).
- Constant-chasing as a standalone contribution: bring the gamma^266 exponent of arXiv:2410.24202 and the gamma^1089 exponent quoted in arXiv:2504.18098 down to single digits; the authors of both papers explicitly invite this.
- Quantum-inspired additive combinatorics: settle the doubling conjecture on maximal anticommuting Pauli sets in small-doubling subsets of F_2^{2n} posed in arXiv:2408.06289 (Conjecture 'doubling'), which is the combinatorial bottleneck behind these exponents.

**Openness-check search terms.** `1% inverse theorem fourth Pauli uniformity norm Clifford hierarchy`; `tolerant testing third level Clifford hierarchy polynomial parameters`; `quasipolynomial inverse theorem U^4 Gowers norm unitary noncommutative`; `improve constant exponent tolerant stabilizer testing gamma^266`

---

## magic-8

**Source:** arXiv:2504.12263 — Bittel, Leone, Oliviero, Mele, Eisert et al. (2025) — *A complete theory of the Clifford commutant*  
**Provenance:** `2504.12263/draft_v5.tex` line ~3050  
**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
\begin{open} As noted above, invariance under Clifford operations alone is not sufficient for a quantity to qualify as a monotone. The generalized stabilizer purities defined in \cref{def:generalizedstabilizerpurity} have not yet been proven to be monotones for magic-state resource theory. Specifically, the question of whether $\Omega$-stabilizer purity for $\Omega$ not being a primitive Pauli monomial (hence corresponding to stabilizer entropies) is non-decreasing under stabilizer operations remains an open question. See also Ref.~\cite{Turkeshi_2025}. 
\end{open}
```

*Supporting quote* (`2507.22883/main_quantum.tex` line ~507):

```tex

```

**Precise restatement.** The complete theory of the Clifford commutant shows that the k-th order commutant of the n-qubit Clifford group is spanned by 'Pauli monomials', and that every efficiently MEASURABLE magic measure is the expectation value of an element of that commutant. For each commutant element Omega one defines the generalized stabilizer purity tr(Omega psi^{otimes k}); when Omega is a PRIMITIVE Pauli monomial these reduce to the stabilizer purities P_{2 alpha}, whose monotonicity under stabilizer operations was proved by Leone-Oliviero-Hamma. OPEN: are the other generalized stabilizer purities (Omega not a primitive Pauli monomial) magic MONOTONES, i.e. non-increasing under stabilizer operations (Clifford unitaries, computational-basis measurement with post-selection, partial trace, tensoring with stabilizer ancillas)? They are already known to be Clifford-invariant, additive under tensor products, faithful on stabilizer states, and efficiently measurable; monotonicity is the single missing axiom.

**Why it matters.** This axiom decides whether the Clifford commutant - which the 2025 structure theorem hands over completely explicitly, with a basis indexed by stochastic Lagrangian subspaces - generates a whole FAMILY of bona fide magic monotones, or only the already-known stabilizer entropies. It is the precise interface between the campaign's 'Clifford commutant structure' theme and its 'magic monotone inequalities' theme. Because the commutant basis is combinatorial, monotonicity reduces to a finite combinatorial inequality per basis element, which is 10-page scale; and a negative answer (one explicit Omega plus one explicit stabilizer protocol that increases it) is an equally complete and equally publishable answer. The follow-up arXiv:2507.22883 restates this as one of its central open questions and adds a companion: whether additive measurable monotones must be generalized stabilizer purities when the copy number k is allowed to scale with n.

**Who asked / when.** Lennart Bittel, Lorenzo Leone, Salvatore F. E. Oliviero, Antonio A. Mele, Jens Eisert et al., 'A complete theory of the Clifford commutant' (2025); restated by Leone, Bittel, Eisert et al., 'Operational interpretation of the Stabilizer Entropy' (arXiv:2507.22883) (2025).

**Tractability reasoning.** 7 - Monotonicity under Clifford unitaries and under tensoring is immediate; the entire content is monotonicity under computational-basis measurement with post-selection and under partial trace. For the stabilizer purities this was a direct calculation (Leone-Oliviero-Hamma 2024); generalising requires knowing how a Pauli monomial in the k-th commutant transforms under the projection/partial-trace channel, which the complete-theory paper supplies explicitly in stochastic-Lagrangian combinatorics. So this is a bounded, explicit computation plus a finite combinatorial argument. Main risk: the answer is 'no' for most Omega - but then a single explicit counterexample at n = 1 or 2, k = 4 or 6, where the commutant is small and fully tabulated, settles it.

**Attack ideas.**

- Combinatorics of stochastic Lagrangian subspaces (Gross-Nezami-Walter): write the post-selected-measurement channel's action as an explicit linear map on the commutant index set and reduce monotonicity to positivity/contractivity of that finite matrix.
- Schur-Weyl-type duality for the Clifford group: monotonicity under partial trace is a branching statement for commutant elements from k copies of n qubits to k copies of n-1 qubits.
- Functional inequalities: stabilizer purities are l_{2 alpha} norms of the Pauli spectrum and generalized purities are weighted versions, so monotonicity under measurement is a data-processing / hypercontractivity statement for the Pauli-spectrum distribution - import log-Sobolev and Bonami-Beckner machinery for the Weyl-Heisenberg group.
- Exhaustive small-case search: for n <= 3 and k <= 6 the commutant is fully enumerable; run all single-qubit Z-measurement post-selections over a fine state grid and look for an increase, then convert into either a proof or a counterexample.
- Start from the known partial obstruction: Turkeshi et al. (cited as Turkeshi_2025 in both papers) discuss failures of monotonicity for related quantities - lift their counterexample structure to the general Omega setting.
- Resource-theory route: check whether the generalized purities are additive under the specific 'stabilizer protocols' of arXiv:2504.12263 Sec. on magic-state resource theory, then apply the standard 'additive + faithful + Clifford-invariant => monotone under a restricted operation class' toolbox.

**Openness-check search terms.** `generalized stabilizer purity monotone stabilizer operations Clifford commutant`; `"stabilizer entropy" monotonicity Renyi index magic monotone proof`; `Pauli monomial commutant magic monotone non-increasing stabilizer protocol`; `Bittel Leone complete theory Clifford commutant open question monotone`

---

## magic-9

**Source:** arXiv:2605.28586 — (2026) — *Stabilizer rank bounds for magic-state orbits*  
**Provenance:** `2605.28586/main.tex` line ~987  
**Tractability:** 8/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
An interesting open direction is to establish asymptotic lower bounds
	for $\Strange$, where the subset-sum obstruction technique
	used for the other qutrit orbits does not directly apply.
	Standard stabilizer-nullity or dyadic-monotone techniques
	(e.g., following~\cite{beverland2020lower}) might offer a starting
	point, though their applicability to $\Strange$ remains to be
	fully explored. Similarly, while approximate stabilizer rank lower
	bounds have been studied in the qubit setting (such as the
	probabilistic bounds in~\cite{mehraban2023quadratic}), extending
	these results to the qutrit setting is another potential avenue of
```

**Precise restatement.** For qutrits, the single-qutrit Clifford group has four inequivalent orbits of magic states: the Strange state |S>, the Norrell state |N>, the Hadamard-eigenstate |H_3>, and the qutrit T state. arXiv:2605.28586 proves the first nontrivial asymptotic lower bounds chi(|M>^{otimes m}) = Omega(m / log m) for |H_3> and |N> by adapting the Lovitz-Steffan subset-sum obstruction to qutrits, and gives upper bounds on the per-copy exponents gamma_S <= log_3(2)/2 ~ 0.316 and gamma_{H_3}, gamma_N <= log_3(4)/3 ~ 0.421, all below the previous gamma_{T_3} <= 1/2 baseline. OPEN: prove ANY nontrivial asymptotic lower bound on chi(|S>^{otimes m}) for the Strange state, where the subset-sum obstruction fails (|S> has a vanishing amplitude, violating the geometric-amplitude-ratio hypothesis of that argument). The Strange state currently has the SMALLEST known upper-bound exponent of the four orbits and NO lower bound at all. Secondary open items in the same passage: extend approximate-rank lower bounds from qubits to qutrits, and decide whether a Clifford conversion protocol for |S> exists at any copy number.

**Why it matters.** Orbit dependence of stabilizer rank is a genuinely new structural phenomenon: stabilizer rank is not a function of 'how magic' a state is in any single-parameter sense, since Clifford-inequivalent magic states of the same dimension have provably different small-copy ranks. The Strange state is the extreme case - smallest upper bound, no lower bound, and provably rigid (exhaustive search over 2- and 3-qutrit symplectic groups shows no low-copy Clifford conversion to an injectable phase state exists). Filling in its lower bound is a small, self-contained qutrit computation that also stress-tests whether the standard qubit toolbox (stabilizer nullity, dyadic monotones, subset-sum, higher-order Fourier) is genuinely dimension-independent.

**Who asked / when.** authors of 'Stabilizer rank bounds for magic-state orbits' (arXiv:2605.28586, 2026) (2026).

**Tractability reasoning.** 8 - Very concrete, and three independent standard techniques are candidates, each a 10-page computation: (i) qutrit stabilizer nullity / dyadic monotones (the Beverland-Campbell-Howard-Kliuchnikov toolbox, which the authors themselves suggest); (ii) higher-order Fourier obstructions over F_3 (Labib's method), which is field-agnostic and, crucially, insensitive to vanishing amplitudes - exactly the feature that kills subset-sum for |S>; (iii) the qutrit port of the Mehraban-Tahmasbi probabilistic non-Clifford-complexity argument, which the authors flag as an open avenue. Odd prime dimension is actually the FRIENDLIER setting for Wigner-function methods (discrete Hudson theorem holds, Wigner positivity characterises stabilizer states). Risk is low: some bound will come out; the question is whether it beats Omega(m/log m).

**Attack ideas.**

- Higher-order Fourier analysis over F_3: bound the correlation of |S>^{otimes m} with all quadratic phase functions on F_3^m (Labib's technique), giving a linear lower bound that does not care about zero amplitudes.
- Qutrit stabilizer nullity / dyadic monotones (odd-prime analogue of Beverland-Campbell-Howard-Kliuchnikov), exploiting that for odd d the discrete Wigner function is positive exactly on stabilizer states (discrete Hudson theorem).
- Number theory: qutrit stabilizer amplitudes lie in Z[zeta_9, 1/sqrt 3]; repair the Lovitz-Steffan subset-sum argument by replacing 'geometrically increasing amplitudes' with a 3-adic valuation / Newton-polygon argument tolerant of zero entries.
- Algebraic geometry: |S>^{otimes m} has rank <= r iff it lies on the r-th secant of the qutrit stabilizer variety; use the Weyl-Heisenberg symmetry to compute catalecticant ranks and get a lower bound on r.
- Import magic-1: chi >= log(1/F)/log(1/delta_k) where F is the qutrit stabilizer fidelity of |S>^{otimes m} - a small optimisation over the 12 single-qutrit stabilizer states - combined with a qutrit version of the Gram-matrix eigenvalue bound.
- Wigner negativity / mana: compute the mana of |S>^{otimes m} exactly (it is additive) and combine with mana-vs-rank inequalities for odd-prime qudits.

**Openness-check search terms.** `Strange state qutrit stabilizer rank lower bound asymptotic`; `qutrit magic state orbits stabilizer rank Norrell Hadamard eigenstate`; `stabilizer nullity qutrit lower bound magic state rank`; `"stabilizer rank" qutrit Strange state Omega(m/log m) exponent`

---

## magic-10

**Source:** arXiv:2507.22883 — Leone, Bittel, Eisert et al. (2025) — *Operational interpretation of the Stabilizer Entropy*  
**Provenance:** `2507.22883/main_quantum.tex` line ~510  
**Tractability:** 6/10 · **Ten-page fit:** 8/10

**Verbatim quote (tex):**

```tex
\item While for $k=O(1)$, \cref{th4,corollary2} completely characterize the regime for which the Clifford orbit forms a $\varepsilon$-approximate state $k$-design, i.e. for $M_{2}=\Theta(\log\varepsilon^{-1})$, the careful reader may wonder how tight is the bound provided by \cref{th4} when the number of copies $k$ starts scaling with $n$. Let us consider the state $\ket{\psi} = \ket{T}^{\otimes n}$, consisting of $n$ copies of the $T$-state. It is well known~\cite{leone_stabilizer_2022} that $M(\ket{\psi}) = \Theta(n)$; hence, the Clifford orbit of $\ket{T}^{\otimes n}$ cannot be distinguished with probability greater than $\frac{1}{2} + \operatorname{negl}(n)$ when using at most $k \le o(\sqrt{n})$ copies. On the other hand, $\Omega(n)$ copies of the state suffice to distinguish the Clifford orbit of $\ket{T}^{\otimes n}$ from Haar-random states by examining the Pauli distribution, which can be achieved via shadow tomography on Pauli operators~\cite{Huang_2021,King_2025,aaronson2018shadowtomographyquantumstates}. From this observation, an interesting open question arising from our work is whether the gap between these bounds can be closed. Specifically, can one show that the Clifford orbit of product states is indistinguishable from Haar-random states for any $k = o(n)$, or does there exist an algorithm that uses $O(\sqrt{n})$ samples to distinguish the Clifford orbit of product states from Haar-random states?
```

**Precise restatement.** Let |psi> be an n-qubit product state with stabilizer 2-entropy M_2(|psi>) = Theta(n) (e.g. |T>^{otimes n}) and consider the Clifford orbit ensemble {C|psi> : C uniformly random Clifford}. arXiv:2507.22883 proves the orbit is an eps-approximate state k-design exactly when M_2 = Theta(log 1/eps) for k = O(1), and deduces that no k <= o(sqrt n) copies suffice to distinguish the orbit of |T>^{otimes n} from Haar-random with advantage better than negl(n). On the other side, Omega(n) copies DO suffice (Pauli shadow tomography of the Pauli distribution). OPEN: close the sqrt(n) versus n gap - either prove indistinguishability for every k = o(n), or exhibit an explicit O(sqrt n)-copy distinguisher for Clifford orbits of product states.

**Why it matters.** This is the sharpest quantitative form of 'how much magic buys how much randomness' in the regime where the copy number scales with n - precisely where the Clifford commutant theory stops being usable, because the explicit spanning set of Comm(Cl_n, k) is only linearly independent for k <= n and its behaviour around k ~ sqrt(n) is where the moment analysis degrades. The answer determines the copy complexity of stabilizer-orbit distinguishing, the primitive underlying pseudo-magic gaps and Clifford-orbit design constructions, and it would be a structural theorem about the commutant rather than a soft argument.

**Who asked / when.** Lorenzo Leone, Lennart Bittel, Jens Eisert et al., 'Operational interpretation of the Stabilizer Entropy' (arXiv:2507.22883) (2025).

**Tractability reasoning.** 6 - The lower-bound side needs sharper control of the Clifford commutant for k between sqrt(n) and n, where arXiv:2504.12263 gives an explicit but linearly dependent spanning set; a careful Gram/overlap analysis of stochastic Lagrangian subspaces at k ~ sqrt(n) is a well-defined self-contained calculation with a q-analogue (Gaussian binomial) flavour. The distinguisher side is arguably easier and would settle the question outright: Clifford-orbit states have Pauli spectra supported on coset structure while Haar states have flat spectra, and a collision/birthday statistic on Bell-difference samples naturally produces sqrt-type thresholds. Recommend attempting the distinguisher first.

**Attack ideas.**

- Clifford commutant asymptotics: compute the Gram matrix of the stochastic-Lagrangian spanning set of Comm(Cl_n, k) at k = c sqrt(n) and k = cn, and locate the rank/independence transition - a Gaussian-binomial counting problem amenable to saddle-point analysis.
- Birthday/collision distinguisher: Bell difference sampling on a Clifford orbit yields samples from a Pauli-spectrum distribution with hidden Lagrangian structure; a collision test needs ~sqrt(support) samples - compute whether that lands at sqrt(n) copies.
- Doped-Clifford Weingarten calculus (arXiv:2505.10110) computes frame potentials for k = O(sqrt n); extending those Weingarten asymptotics past sqrt(n) is the technical heart and is itself a contribution.
- Representation theory of Sp(2n, F_2): decompose the orbit's k-th moment operator under the Weil representation and bound design error by asymptotic multiplicity estimates.
- Classical analogue: distinguishing a random coset of a linear code from uniform has a well-understood sqrt-versus-linear threshold governed by Fourier weight concentration - transfer the argument.
- Random matrix theory: model the k-copy overlap matrix of the orbit ensemble and apply free-probability / Marchenko-Pastur asymptotics at k ~ sqrt(n).

**Openness-check search terms.** `Clifford orbit product state indistinguishable Haar random k copies`; `stabilizer entropy approximate state design Clifford orbit copies sqrt(n)`; `distinguish Clifford orbit T state Haar random shadow tomography copies`; `Clifford commutant k scaling with n design lower bound`

---

## magic-11

**Source:** arXiv:2410.24202 — Saeed Mehraban, Mehrdad Tahmasbi (2024) — *Improved bounds for testing low stabilizer complexity states*  
**Provenance:** `2410.24202/main.tex` line ~311  
**Tractability:** 7/10 · **Ten-page fit:** 9/10

**Verbatim quote (tex):**

```tex
Another major open problem is extending the ``tolerant testing'' framework to stabilizer rank. In particular, consider the problem:
\begin{problem*} [Tolerant testing of approximate stabilizer rank]
Let $\ket{\phi} \in (\mathbb{C}^2)^{\otimes n}$, $\delta > 0$ and $k_1 \ll k_2$ such that:
either (i) there exists a quantum state with approximate stabilizer rank $\leq k_1$ that is within Euclidean distance $\delta$ of $\ket \phi$ or (ii) there exists a quantum state with approximate stabilizer rank $\geq k_2$ within $\delta$ distance of this quantum state. How many copies are necessary and sufficient to distinguish between (i) and (ii)?   
\end{problem*}

Currently, the existing tools are only suitable for $k_1 = 1$. For instance, this problem is an instance of \cite{gross2021schur} when $\delta = 0$.  However, the problem already becomes challenging for $k_1 = 2$ and $k_2 = 2^n/n^2$ (even when $\delta = 0$). The main difficulty is that stabilizer states constitute an overcomplete basis, and it is not clear how to decode the information about the minimal number of stabilizer states in any decomposition based on the characteristic function of the quantum states. For instance, for a stabilizer state, we know that the nonzero elements of the corresponding characteristic polynomial correspond to a linear subspace with $2^n$ elements (i.e., Lagrangian). Preserving such structure is crucial in the tools we use in this paper (or those in \cite{arunachalam2024tolerant}). However, if a quantum state is a linear combination of two stabilizer states with nontrivial overlap, then the structure breaks. We emphasize that due to sharp discontinuities in exact rank, tolerant testing would be meaningful only if we consider approximate rank.
```

**Precise restatement.** Tolerant testing is fully developed for stabilizer FIDELITY (rank-1 closeness): given copies of |phi>, distinguish F(|phi>) >= eps_1 from F(|phi>) <= eps_2 using poly(1/eps_1) copies. OPEN: extend the framework to stabilizer RANK. Given copies of an n-qubit |phi>, a tolerance delta > 0 and k_1 << k_2, distinguish (i) some state within Euclidean distance delta of |phi> has approximate stabilizer rank <= k_1, from (ii) every state within distance delta of |phi> has approximate stabilizer rank >= k_2. How many copies are necessary and sufficient? Existing tools handle only k_1 = 1; the problem is already open and hard for k_1 = 2, k_2 = 2^n/n^2, even at delta = 0. The obstruction the authors identify: for a single stabilizer state the Pauli characteristic-function support is a Lagrangian subspace, and that structure - which every current technique needs - is destroyed as soon as one superposes two overlapping stabilizer states.

**Why it matters.** 'Tolerant stabilizer testing parameters' is a named campaign theme, and this is the natural next question after the eps_2 <= eps_1^C results of 2024-2025. It is also the property-testing shadow of the stabilizer-rank problem itself: a copy-efficient rank-2 tester would give a handle on low-rank structure that pure lower-bound techniques have not produced. The k_1 = 2 case is genuinely small - up to Clifford, any rank-2 state is a|s> + b|s'> with <s|s'> = 2^{-j/2}, an explicit three-parameter family - so an exact characterisation of its Bell-difference-sampling distribution is a bounded computation.

**Who asked / when.** Saeed Mehraban and Mehrdad Tahmasbi, 'Improved bounds for testing low stabilizer complexity states' (STOC 2025) (2024).

**Tractability reasoning.** 7 - Restricting to k_1 = 2, delta = 0 makes this a concrete 10-page project. Up to Clifford any rank-2 state is a|s> + b|s'> with overlap 2^{-j/2}, so the Weyl expectation values <phi|W_a|phi> have closed form in (a, b, j) and the Bell-difference-sampling distribution of EVERY rank-2 state is explicit. One then either (a) exhibits a constant-copy statistic separating this family from high-rank states, or (b) proves a lower bound by constructing a high-rank state whose k-copy moments match those of some rank-2 state - the moment operators are now computable via the Clifford commutant. Either direction is a self-contained paper. The general k_1 case is much harder and should be left alone.

**Attack ideas.**

- Explicit rank-2 classification: classify pairs of stabilizer states up to Clifford by the codimension j of their Lagrangian intersection, then compute the exact Pauli spectrum of a|s> + b|s'> as a function of (a, b, j). Testing then becomes hypothesis testing against an explicit three-parameter family.
- Moment matching lower bound: use the complete Clifford commutant (arXiv:2504.12263) to compute k-copy moment operators of the rank-2 family and of a high-rank family; matching moments up to order k implies k copies do not suffice.
- Convex geometry / subspace clustering: the set of states of approximate rank <= k_1 within distance delta is a union of low-dimensional 'stabilizer flats'; testing membership in a union of subspaces from moment data has known sample-complexity theory in compressed sensing.
- Find the right higher-degree statistic: rank-1 testing is governed by the Gowers-3 norm; identify the analogous statistic (a 'second-largest Fourier mass' functional) whose largeness characterises rank <= 2, and prove its inverse theorem.
- Learning-theoretic peeling: stabilizer bootstrapping (Chen et al.) and self-correction (arXiv:2510.05890) already peel off one stabilizer component; analyse when peeling twice is copy-efficient - note 2510.05890 gives a poly(n, kappa^{O(kappa)}) learner for rank-kappa states ASSUMING the algorithmic PFR conjecture, so removing that assumption for kappa = 2 is a concrete sub-target.

**Openness-check search terms.** `tolerant testing stabilizer rank two stabilizer states copies`; `property testing low stabilizer rank sample complexity k copies`; `testing span of two stabilizer states Bell difference sampling`; `tolerant testing approximate stabilizer rank open problem resolved`

---

## Papers downloaded (tex source)

| arXiv | title |
|---|---|
| [2305.10277](https://arxiv.org/abs/2305.10277) | Quadratic Lower Bounds on the Approximate Stabilizer Rank: A Probabilistic Approach |
| [2307.12654](https://arxiv.org/abs/2307.12654) | Gaussian decomposition of magic states for matchgate computations |
| [2311.17384](https://arxiv.org/abs/2311.17384) | Bases for optimising stabiliser decompositions of quantum states |
| [2402.18665](https://arxiv.org/abs/2402.18665) | Efficient Learning of Quantum States Prepared With Few Fermionic Non-Gaussian Gates |
| [2404.07115](https://arxiv.org/abs/2404.07115) | Classical simulation and quantum resource theory of non-Gaussian optics |
| [2408.06289](https://arxiv.org/abs/2408.06289) | Polynomial-Time Tolerant Testing Stabilizer States |
| [2410.07986](https://arxiv.org/abs/2410.07986) | Single-Copy Stabilizer Testing |
| [2410.24202](https://arxiv.org/abs/2410.24202) | Improved bounds for testing low stabilizer complexity states |
| [2503.04101](https://arxiv.org/abs/2503.04101) | Stabilizer Ranks, Barnes Wall Lattices and Magic Monotones |
| [2504.12263](https://arxiv.org/abs/2504.12263) | A complete theory of the Clifford commutant |
| [2504.18098](https://arxiv.org/abs/2504.18098) | Efficient witnessing and testing of magic in mixed quantum states |
| [2505.10110](https://arxiv.org/abs/2505.10110) | Non-Clifford cost of random unitaries |
| [2506.00116](https://arxiv.org/abs/2506.00116) | Fermionic Magic Resources of Quantum Many-Body Systems |
| [2507.22883](https://arxiv.org/abs/2507.22883) | Operational interpretation of the Stabilizer Entropy |
| [2508.15908](https://arxiv.org/abs/2508.15908) | Quantum higher-order Fourier analysis and the Clifford hierarchy |
| [2510.05890](https://arxiv.org/abs/2510.05890) | Learning Stabilizer Structure of Quantum States |
| [2510.07164](https://arxiv.org/abs/2510.07164) | Clifford Testing: Algorithms and Lower Bounds |
| [2512.14811](https://arxiv.org/abs/2512.14811) | Stabilizers may be poor bounds for fidelities |
| [2512.23013](https://arxiv.org/abs/2512.23013) | Stabilizer Entropy of Subspaces |
| [2512.23050](https://arxiv.org/abs/2512.23050) | Clifford entropy |
| [2602.05223](https://arxiv.org/abs/2602.05223) | Robust Negativity in the Quantum-to-Classical Transition of Kerr Dynamics (SEED) |
| [2602.05425](https://arxiv.org/abs/2602.05425) | Matchgate synthesis via Clifford matchgates and T gates (SEED) |
| [2603.12392](https://arxiv.org/abs/2603.12392) | Theory of the Matchgate Commutant |
| [2604.00766](https://arxiv.org/abs/2604.00766) | Lower Bounds on Coherent State Rank (SEED) |
| [2604.05031](https://arxiv.org/abs/2604.05031) | Geometry of Free Fermion Commutants |
| [2605.04758](https://arxiv.org/abs/2605.04758) | Quantum Magic in early FTQC: From Diagonal Clifford Hierarchy No-Go Theorems to Architecture Design Blueprints |
| [2605.26983](https://arxiv.org/abs/2605.26983) | On Clifford hierarchy testing and near-extremizers of noncommutative uniformity norms |
| [2605.28586](https://arxiv.org/abs/2605.28586) | Stabilizer rank bounds for magic-state orbits |
| [2606.16862](https://arxiv.org/abs/2606.16862) | Quantum uniformity norms are pullbacks of matrix-valued uniformity norms |

PDF-only (skipped): none.
