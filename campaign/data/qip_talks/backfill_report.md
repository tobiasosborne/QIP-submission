# QIP arXiv ID Back-fill Report

Generated: 2026-07-31T01:01:53 (updated 2026-07-31 after a targeted retry of 4 talks that failed only due to transient arXiv API rate-limiting during the main run, not due to lack of a plausible match)

Method: arXiv API `ti:"<title>"` exact-phrase search (TeX/markup stripped), falling back to `all:<distinctive words>` when the phrase search returns no candidates. A match is accepted only if normalized-title similarity >= 0.90 (max of difflib ratio and a token-set-style score) AND the arXiv submission date falls in a plausible window for that QIP edition (Jan 1 two years before the conference through end of February of the conference year). No match was guessed; ambiguous/uncertain cases were left as `null`.

Note on API etiquette: the arXiv endpoint imposed unusually aggressive, bursty rate-limiting during this run (well beyond the standard 1-request/3s courtesy this script honors), likely due to shared egress-IP traffic outside this script's control. The client backed off exponentially (up to 90s, 6 attempts) on every 429 and a circuit breaker would have aborted the run after 4 consecutive full-retry failures; in practice only one such stretch of 4 consecutive failures occurred (all in QIP 2025), and those 4 titles were successfully re-queried and matched once the rate limit cleared, so no data was lost to the outage.

## Counts per year

| Year | Total talks | Already had ID | Checked | Matched | No candidates | Below threshold | Date-rejected |
|---|---|---|---|---|---|---|---|
| 2025 | 164 | 9 | 155 | 121 | 7 | 26 | 1 |
| 2026 | 158 | 0 | 158 | 125 | 11 | 21 | 1 |

(2025 "Matched" includes 4 talks recovered by a targeted retry after the main run; see note above. Rows sum to n_checked. The "Already had ID: 9" for 2025 reflects 9 matches applied by an earlier aborted run of this same script in this session, not pre-existing source data — both source files had 0/N arxiv_id filled before this session, as confirmed by the .bak backups.)

## Score distribution (matched talks only)

| Score range | Count |
|---|---|
| 0.99-1.00 | 237 |
| 0.95-0.99 | 3 |
| 0.90-0.95 | 6 |

n=246, mean=0.9975, min=0.9118, max=1.0000

## Non-matches breakdown

- `no_candidates`: neither the exact-phrase nor distinctive-words query returned any arXiv results.
- `below_threshold`: candidates were returned but none reached the 0.90 title-similarity threshold.
- `date_rejected`: a candidate passed the similarity threshold but its arXiv submission date fell outside the plausible window for that QIP edition (so it was treated as a likely different paper / preprint mismatch, or the match was rejected out of caution).

## Sample matches (for audit)

| Year | QIP title | Matched arXiv title | arXiv ID | Score |
|---|---|---|---|---|
| 2025 | Stabilizer bootstrapping: A recipe for efficient agnostic tomography and magic estimation | Stabilizer bootstrapping: A recipe for efficient agnostic tomography and magic estimation | [2408.06967](https://arxiv.org/abs/2408.06967) | 1.0000 |
| 2026 | Group Order is in QCMA | Group Order is in QCMA | [2504.05547](https://arxiv.org/abs/2504.05547) | 1.0000 |
| 2025 | Learning the closest product state | Learning the closest product state | [2411.04283](https://arxiv.org/abs/2411.04283) | 1.0000 |
| 2026 | Multi-qubit Toffoli with exponentially fewer T gates | Multi-qubit Toffoli with exponentially fewer T gates | [2510.07223](https://arxiv.org/abs/2510.07223) | 1.0000 |
| 2025 | Incompressibility and spectral gaps of random circuits | Incompressibility and spectral gaps of random circuits | [2406.07478](https://arxiv.org/abs/2406.07478) | 1.0000 |
| 2026 | A Constant Rate Quantum Computer on a Line | A Constant Rate Quantum Computer on a Line | [2502.16132](https://arxiv.org/abs/2502.16132) | 1.0000 |
| 2025 | A solution of the generalised quantum Stein’s lemma | A solution of the generalised quantum Stein's lemma | [2408.06410](https://arxiv.org/abs/2408.06410) | 0.9901 |
| 2026 | Constructive counterexamples to the additivity of minimum output Rényi entropy of quantum channels for all p>1 | Constructive counterexamples to the additivity of minimum output Rényi entropy of quantum channels for all $p>1$ | [2510.07547](https://arxiv.org/abs/2510.07547) | 1.0000 |
| 2025 | Asymptotic quantification of entanglement with a single copy | Asymptotic quantification of entanglement with a single copy | [2408.07067](https://arxiv.org/abs/2408.07067) | 1.0000 |
| 2026 | Quantum precomputation: how to parallelize cascade circuits and the Moore–Nilsson conjecture is false | Quantum precomputation: parallelizing cascade circuits and the Moore-Nilsson conjecture is false | [2510.04411](https://arxiv.org/abs/2510.04411) | 0.9381 |

## Talks recovered by targeted retry (after transient rate-limit failures)

These 4 QIP 2025 talks failed all 6 in-run retry attempts during a sustained arXiv API rate-limit stretch (status `query_error`), then were re-queried individually once the API was responsive again and matched with high confidence:

| Year | QIP title | Matched arXiv title | arXiv ID | Score |
|---|---|---|---|---|
| 2025 | Low-density parity-check codes as stable phases of quantum matter | Low-density parity-check codes as stable phases of quantum matter | [2411.01002](https://arxiv.org/abs/2411.01002) | 1.0000 |
| 2025 | Explicit error bounds with commutator scaling for time-dependent product and multi-product formulas | Explicit error bounds with commutator scaling for time-dependent product and multi-product formulas | [2410.14243](https://arxiv.org/abs/2410.14243) | 1.0000 |
| 2025 | A Limit on the Power of Entanglement-Assistance in Quantum Communication | Fundamental Limit on the Power of Entanglement Assistance in Quantum Communication | [2408.17290](https://arxiv.org/abs/2408.17290) | 0.9280 |
| 2025 | Quantum Metropolis Sampling via Weak Measurement | Quantum Metropolis Sampling via Weak Measurement | [2406.16023](https://arxiv.org/abs/2406.16023) | 1.0000 |

## Full non-matched titles (for manual follow-up)

| Year | Status | Title |
|---|---|---|
| 2025 | below_threshold | Logical computation demonstrated with a neutral atom quantum processor |
| 2025 | below_threshold | Reducing the Number of Qubits in Quantum Factoring |
| 2025 | below_threshold | Computable entanglement cost |
| 2025 | below_threshold | Beating Grover search for low-energy estimation and state preparation |
| 2025 | below_threshold | Low-Overhead QLDPC Surgery for Logical Measurements |
| 2025 | below_threshold | Automatic generation of classical invariants of quantum programs |
| 2025 | no_candidates | Resolution of Holevo’s Conjecture on the Reliability Function of Classical-Quantum Channels |
| 2025 | no_candidates | Simulability and exact results in a class of exotic highly entangled ground states |
| 2025 | below_threshold | Quantum Advantage from Gibbs Sampling at Finite Temperatures |
| 2025 | below_threshold | Exponentially Improved Product Formulae using Extrapolation |
| 2025 | date_rejected | Communication Complexity Bounds using Information Causality |
| 2025 | below_threshold | Theory of Symmetric Quantum Circuits |
| 2025 | no_candidates | Icosahedral Quantum Codes from Twisted Unitary $t$-groups |
| 2025 | below_threshold | Anonymous Public-key Quantum Money and Universally Verifiable Quantum Voting |
| 2025 | below_threshold | Analytical lower bound on the number of queries to a black-box unitary operation in deterministic exact transformations of unknown unitary operations |
| 2025 | below_threshold | Spontaneous Symmetry Breaking in Open Quantum Systems |
| 2025 | below_threshold | Localized statistics decoding: A parallel decoding algorithm for quantum low-density parity-check codes |
| 2025 | below_threshold | The Magic in Qudit Shadow Estimation based on the Clifford Group |
| 2025 | no_candidates | Unitary Schur sampling with applications in state tomography |
| 2025 | no_candidates | The benefits and costs of quantum error correction with erasure qubits |
| 2025 | below_threshold | Founding Quantum Cryptography on Quantum Advantage |
| 2025 | no_candidates | Rapid mixing, partition function estimation and universal quantum computation with dissipative quantum Gibbs sampling |
| 2025 | no_candidates | Learning and testing quantum states of fermionic systems |
| 2025 | below_threshold | A polynomial method for (pseudo-)random unitaries |
| 2025 | below_threshold | Generalized quantum asymptotic equipartition theorems |
| 2025 | below_threshold | Channel Simulation: Tight meta converse for error and strong converse exponents |
| 2025 | below_threshold | Quantum Space-Time Trade-Offs for Sponge Inversion |
| 2025 | below_threshold | A Criterion for Quantum Advantage |
| 2025 | below_threshold | Quantum algorithms for linear differential equations and eigenvalue transformations via linear combination of Hamiltonian simulation |
| 2025 | below_threshold | Tomography of bosonic systems and optimal estimates of the trace distance between Gaussian states |
| 2025 | below_threshold | Optimal state learning with any amount of entanglement |
| 2025 | below_threshold | Constrained local Hamiltonians: quantum generalizations of classical problems |
| 2025 | below_threshold | LUCI in the Surface Code with Defects |
| 2025 | below_threshold | Testing tree tensor network states |
| 2026 | no_candidates | Representations of f-Divergences and their role in Quantum Hypothesis Testing |
| 2026 | below_threshold | Quantum channel coding with a few code lengths |
| 2026 | below_threshold | Single-Shot, Universal Protocols via Code Switching |
| 2026 | date_rejected | A Quantum Approach For Reducing Communications in Classical Secure Computations with Long Outputs |
| 2026 | no_candidates | Efficient and simple Gibbs sampling state preparation of the 2D toric code via duality to classical Ising chains |
| 2026 | below_threshold | Tile codes |
| 2026 | below_threshold | Universal quantum computing in two dimensions without getting tied in knots |
| 2026 | no_candidates | Symmetric localizable multiparty quantum measurements |
| 2026 | below_threshold | Sum of Squares Spectral Amplification |
| 2026 | no_candidates | Efficient Learning Implies Quantum Glassiness |
| 2026 | below_threshold | Quantum Circuit Complexity of Matrix-Product Unitaries |
| 2026 | no_candidates | Efficient Learning Algorithms for Structured Bosonic and Fermionic Unitary Operators |
| 2026 | below_threshold | Fast and Error-Correctable Quantum RAM |
| 2026 | no_candidates | Efficient implementation of sequential quantum processes with group symmetry |
| 2026 | below_threshold | A complete theory for the Clifford commutant and its applications |
| 2026 | below_threshold | Evidence that the Quantum Approximate Optimization Algorithm Optimizes the Sherrington-Kirkpatrick Model Efficiently in the Average Case |
| 2026 | no_candidates | Efficiently learning depth-3 circuits via quantum agnostic boosting |
| 2026 | below_threshold | Composable logical gate error in approximate quantum error correction |
| 2026 | below_threshold | Quantum oracles, weak and strong |
| 2026 | below_threshold | Topological Quantum Spin Glass Order in qLDPC codes |
| 2026 | below_threshold | An Area Law for Metastable States |
| 2026 | no_candidates | An Algorithmic Polynomial Freiman-Ruzsa Theorem via Stabilizer Learning |
| 2026 | below_threshold | Quantum Spin Chains Thermalize at All Temperatures |
| 2026 | below_threshold | Better completeness for QMA |
| 2026 | no_candidates | Pauli tomography at your fingertips |
| 2026 | no_candidates | Inverse Nonlinear Fast Fourier Transform: Closing A Chapter in Quantum Signal Processing |
| 2026 | below_threshold | Free mutual information and ergodicity in operator space |
| 2026 | below_threshold | Parallel Spooky Pebble Games and Regev's Factoring Algorithm |
| 2026 | below_threshold | Hamiltonians and random unitaries |
| 2026 | below_threshold | Average-Case Hardness and Reducibility of Decoding Quantum Stabilizer Codes |
| 2026 | below_threshold | On the optimization of quantum divergences |
| 2026 | below_threshold | Gluing Random Unitaries with Inverses |
| 2026 | no_candidates | When Quantum Nonlocality Does Not Play Dice & No Bound Randomness in Quantum Nonlocality |
