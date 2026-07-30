# Hindcast: are top-scited SciRate year-N quant-ph papers enriched among QIP N+1 talks?

**Bottom line: the hypothesis could not be tested.** Not one of the three requested (SciRate N -> QIP N+1) pairs has data on both sides. What follows documents exactly what is missing, what was computable, and what the off-lag controls show.

## 1. Data inventory

### SciRate top-scited lists

| file | period | papers usable |
|---|---|---|
| `top_2023.json` | 2023-01-01..2023-12-31 | **41** |
| `top_2024.json` | 2024-01-01..2024-12-31 | **0** |
| `top_2025.json` | 2025-01-01..2025-12-31 | **0** |
| `top_2026ytd.json` | 2026-01-01..2026-07-31 | **66** |

`top_2024.json` and `top_2025.json` are *present but empty*: both collection sessions hit scirate.com's Cloudflare managed challenge, found that robots.txt explicitly `Disallow`s `ClaudeBot`, declined to keep evading it, and found that the `/top` endpoint has never been captured by the Wayback Machine. `top_2023.json` (41 papers) comes from a single archived quant-ph page snapshotted 2024-02-29, so its window is really ~Mar-2023..Feb-2024 and Jan/Feb-2023 papers are under-represented. `top_2026ytd.json` (66 papers) is **not a year-to-date ranking at all**: its two sources are single Wayback snapshots of the *recent* quant-ph listing taken 2026-02-06 and 2026-04-02, so it is really two short-window top lists concatenated. Its arXiv months are exclusively 2026-02 and 2026-04 (section 6), which is a fingerprint of the sampling, not of the field.

### QIP accepted-talk lists

| file | talks | with arXiv id | merged-talk entries |
|---|---|---|---|
| `qip_2022.json` | 122 | 24 | 13 |
| `qip_2026.json` | 158 | 0 | 19 |

The brief assumed QIP talk lists for 2021-2026. Only **2022 and 2026** exist on disk. QIP 2026 has **0/158** arXiv ids (the source accepted-papers page is plain text with no links), so every match against it must be fuzzy-title-only.

## 2. Requested pairs: status

| pair | SciRate papers | QIP talks | testable? | why not |
|---|---|---|---|---|
| 2023->2024 | 41 | 0 | NO | no data/qip_talks/qip_2024.json |
| 2024->2025 | 0 | 0 | NO | top_2024.json exists but contains 0 papers (SciRate blocked ClaudeBot / no Wayback capture); no data/qip_talks/qip_2025.json |
| 2025->2026 | 0 | 158 | NO | top_2025.json exists but contains 0 papers (SciRate blocked ClaudeBot / no Wayback capture) |

So: **0 of 3 requested pairs are testable.** The predictor side is empty exactly where the outcome side exists, and vice versa.

## 3. The matcher itself is a problem (calibration)

Before quoting any hit rate, the fuzzy matcher was calibrated against 280 synthetic positives (real QIP titles perturbed the way arXiv titles genuinely differ from program titles: dropped subtitle, dropped article, case change, a dropped word, a truncated tail) and 214 real negatives (SciRate papers matched against QIP lists at impossible lags, where every hit is by construction spurious).

| rule | recall | false-positive rate per paper |
|---|---|---|
| `token_set_ratio >= 0.75` (as specified in the brief) | 100% | **11.7%** |
| `token_set_ratio >= 0.75 AND jaccard >= 0.5` (used here) | 98% | 0.9% |

**The brief's rule as written is unusable.** A 12% false-positive rate is the same order as the ~10% base rate the test is trying to beat, so the naive rule would have manufactured an apparent 'enrichment' out of pure noise. The cause is structural: `token_set_ratio` compares the shared-token string against shared+leftover tokens, so any short title whose words are a subset of a longer one scores ~1.0. Real examples it admitted:

| SciRate paper | 'matched' QIP talk | token-set | jaccard |
|---|---|---|---|
| Computational Entanglement Theory | Entanglement theory with limited computational resources | 1.000 | 0.600 |
| A Factorization Identity for Twisted Multinomial Coefficients with Application to Pilot States… | Hamiltonian Decoded Quantum Interferometry | 1.000 | 0.333 |
| Entropy Bounds via Hypothesis Testing and Its Applications to Two-Way Key Distillation in Quan… | Post-Quantum Cryptography | 0.889 | 0.167 |
| Preparation of matrix product states with log-depth quantum circuits | Testing matrix product states | 0.840 | 0.333 |
| Quantum computational imaging and sensing | Quantum Computational Entropies | 0.808 | 0.400 |
| Generalized Quantum Signal Processing | Inverse Nonlinear Fast Fourier Transform: Closing A Chapter in Quantu… | 0.806 | 0.273 |
| Learning quantum Hamiltonians at any temperature in polynomial time | Quantum Machine Learning | 0.800 | 0.222 |
| A survey on the complexity of learning quantum states | Quantum Machine Learning | 0.800 | 0.333 |
| Learning quantum states and unitaries of bounded gate complexity | Quantum Machine Learning | 0.800 | 0.250 |
| Learning Hidden Structures in Open Quantum Dynamics | Quantum Machine Learning | 0.800 | 0.286 |

(Titles are truncated for the table; the first row's SciRate paper is *A Factorization Identity for Twisted Multinomial Coefficients with Application to Pilot States in Hamiltonian Decoded Quantum Interferometry* -- the QIP talk title is a literal token subset of it, which is exactly how the metric gets fooled.)

Adding a symmetric token-set Jaccard guard (>= 0.50) removes essentially all of these at a cost of ~2% recall. Full threshold grid is in `hindcast.json` under `matcher_calibration.threshold_grid`. All hit rates below use the calibrated rule; the naive count is reported alongside in the JSON so the difference stays visible.

**The guard is not perfect.** 2 spurious match(es) survive it, and they are instructive -- they are near-misses between genuinely adjacent papers rather than random noise:

- `Computational Entanglement Theory` vs QIP talk `Entanglement theory with limited computational resources` (token-set 1.000, jaccard 0.600) -- different papers on a shared topic.
- `Lower Bounds on Coherent State Rank` vs QIP talk `Lower Bounds on Stabilizer Rank` (token-set 0.756, jaccard 0.500) -- different papers on a shared topic.

So even the calibrated rule has a residual ~1%/paper false-positive rate. At K=25 that is ~0.2 expected fake hits; a measured 3-4 hits would still be real signal, but a measured 1 hit would not be distinguishable from noise.

Note: No arXiv id occurs on both a SciRate list and a QIP talk list in this dataset, so recall could only be estimated synthetically. Recall is therefore a synthetic estimate and is probably optimistic -- real arXiv-vs-program title divergence includes retitling between preprint and submission, which no perturbation model captures.

## 4. What was computable: off-lag controls

These are *not* tests of the hypothesis. They are placebo/negative controls that at least validate the matching machinery and bound what a null result looks like.

| pair | lag | SciRate N | QIP talks | matches (calibrated) | matches (naive rule) | top-10 | top-25 | top-50 |
|---|---|---|---|---|---|---|---|---|
| scirate2023_x_qip2022 | -1 | 41 | 122 | 0 | 8 | 0.0% | 0.0% | 0.0% |
| scirate2023_x_qip2026 | +3 | 41 | 158 | 1 | 6 | 0.0% | 4.0% | 2.4% |
| scirate2026_x_qip2022 | -4 | 66 | 122 | 1 | 5 | 10.0% | 4.0% | 2.0% |
| scirate2026_x_qip2026 | +0 | 66 | 158 | 0 | 6 | 0.0% | 0.0% | 0.0% |

All of these lags are impossible, so the true hit rate is 0 in every row. The `matches (naive rule)` column is what the brief's threshold would have reported: a steady trickle of 5-8 spurious 'hits' per pair, i.e. a fake 12-20% hit rate and a fake ~1.5x 'enrichment' over the submission-pool base rate, from data where no signal can exist. This is the single most useful number produced by this exercise: **it sets the noise floor any real result must clear.**

### scirate2023_x_qip2022 (lag -1)

No matches under the calibrated rule (`token_set_ratio >= 0.75 AND jaccard >= 0.5`).


Near-threshold candidates (token-set ratio in [0.6, 0.92]), listed for manual eyeballing -- these are the ones a threshold change would flip. `naive` = admitted by the brief's bare 0.75 rule; `hit` = survives the Jaccard guard:

| SciRate rank | SciRate title | best QIP talk title | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 30 | Preparation of matrix product states with log-depth quantum circuits | Testing matrix product states | 0.840 | 0.333 | Y | - |
| 9 | Learning quantum Hamiltonians at any temperature in polynomial time | Quantum Machine Learning | 0.800 | 0.222 | Y | - |
| 10 | A survey on the complexity of learning quantum states | Quantum Machine Learning | 0.800 | 0.333 | Y | - |
| 18 | Learning quantum states and unitaries of bounded gate complexity | Quantum Machine Learning | 0.800 | 0.250 | Y | - |
| 23 | Fast classical simulation of evidence for the utility of quantum computing befo… | Quantum Computing at Baidu | 0.791 | 0.167 | Y | - |
| 34 | Does provable absence of barren plateaus imply classical simulability? Or, why … | Quantum Computing at Baidu | 0.791 | 0.111 | Y | - |
| 25 | Breaking the cubic barrier in the Solovay-Kitaev algorithm | An inverse-free Solovay-Kitaev algorithm | 0.787 | 0.375 | Y | - |
| 37 | Classical algorithm for simulating experimental Gaussian boson sampling | Efficient approximation of experimental Gaussian boson sampling | 0.750 | 0.444 | Y | - |
| 21 | Computational Entanglement Theory | Irreversibility of entanglement manipulation from first principl… | 0.731 | 0.167 | - | - |
| 5 | High-threshold and low-overhead fault-tolerant quantum memory | Fault tolerant photonic quantum computing | 0.698 | 0.300 | - | - |
| 20 | Constant-Overhead Fault-Tolerant Quantum Computation with Reconfigurable Atom A… | Fault tolerant photonic quantum computing | 0.698 | 0.273 | - | - |
| 6 | Local minima in quantum systems | Optimal scaling quantum linear systems solver via discrete adiab… | 0.698 | 0.182 | - | - |
| 19 | Approximate orthogonality of permutation operators, with application to quantum… | A variational method and its applications in quantum information… | 0.657 | 0.182 | - | - |
| 28 | Tight Bounds for Quantum Phase Estimation and Related Problems | A randomized quantum algorithm for statistical phase estimation | 0.649 | 0.300 | - | - |
| 29 | Quantum and classical query complexities of functions of matrices | On the complexity of quantum partition functions | 0.645 | 0.250 | - | - |
| 38 | On the moments of random quantum circuits and robust quantum complexity | On the complexity of quantum partition functions | 0.643 | 0.250 | - | - |
| 31 | Local Hamiltonian Problem with succinct ground state is MA-Complete | Computational Complexity of the Ground State Energy Density Prob… | 0.639 | 0.250 | - | - |
| 7 | An Efficient Quantum Factoring Algorithm | A randomized quantum algorithm for statistical phase estimation | 0.630 | 0.250 | - | - |
| 14 | Classical simulation of peaked shallow quantum circuits | Quantum simulation of conformal field theory | 0.624 | 0.222 | - | - |
| 41 | Fermionic Hamiltonians without trivial low-energy states | Optimizing Strongly Interacting Fermionic Hamiltonians | 0.618 | 0.200 | - | - |
| 4 | Exponential quantum speedup in simulating coupled classical oscillators | Public-Key Quantum Money with a Classical Bank | 0.607 | 0.182 | - | - |
| 33 | Provably Efficient Learning of Phases of Matter via Dissipative Evolutions | Provably efficient machine learning for quantum many-body proble… | 0.607 | 0.250 | - | - |
| 39 | Unitary Complexity and the Uhlmann Transformation Problem | Computational Complexity of the Ground State Energy Density Prob… | 0.606 | 0.200 | - | - |
| 32 | Hierarchical memories: Simulating quantum LDPC codes with local gates | Balanced Product Quantum Codes | 0.605 | 0.200 | - | - |

### scirate2023_x_qip2026 (lag +3)

Matches under the calibrated rule (`token_set_ratio >= 0.75 AND jaccard >= 0.5`):

| SciRate rank | SciRate title | QIP talk title | method | token-set | jaccard |
|---|---|---|---|---|---|
| 21 | Computational Entanglement Theory | Entanglement theory with limited computational resources | fuzzy_title | 1.000 | 0.600 |

Near-threshold candidates (token-set ratio in [0.6, 0.92]), listed for manual eyeballing -- these are the ones a threshold change would flip. `naive` = admitted by the brief's bare 0.75 rule; `hit` = survives the Jaccard guard:

| SciRate rank | SciRate title | best QIP talk title | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 27 | Generalized Quantum Signal Processing | Inverse Nonlinear Fast Fourier Transform: Closing A Chapter in Q… | 0.806 | 0.273 | Y | - |
| 40 | Quantum Optimization: Potential, Challenges, and the Path Forward | On the optimization of quantum divergences | 0.769 | 0.286 | Y | - |
| 2 | Introduction to Haar Measure Tools in Quantum Information: A Beginner's Tutorial | Umlaut information | 0.759 | 0.100 | Y | - |
| 16 | Semidefinite Programming in Quantum Information Science | Umlaut information | 0.759 | 0.167 | Y | - |
| 19 | Approximate orthogonality of permutation operators, with application to quantum… | Umlaut information | 0.759 | 0.125 | Y | - |
| 10 | A survey on the complexity of learning quantum states | Learning quantum Gibbs states locally and efficiently | 0.719 | 0.375 | - | - |
| 18 | Learning quantum states and unitaries of bounded gate complexity | Quantum Circuit Complexity of Matrix-Product Unitaries | 0.709 | 0.300 | - | - |
| 36 | Grover's Algorithm Offers No Quantum Advantage | Quantum advantage from soft decoders | 0.708 | 0.222 | - | - |
| 30 | Preparation of matrix product states with log-depth quantum circuits | Quantum Circuit Complexity of Matrix-Product Unitaries | 0.703 | 0.273 | - | - |
| 14 | Classical simulation of peaked shallow quantum circuits | Quantum simulation of a noisy classical nonlinear dynamics | 0.700 | 0.333 | - | - |
| 39 | Unitary Complexity and the Uhlmann Transformation Problem | Quantum algorithms for Uhlmann transformation | 0.698 | 0.286 | - | - |
| 6 | Local minima in quantum systems | The Complexity of Thermalization in Finite Quantum Systems | 0.698 | 0.286 | - | - |
| 17 | Circuit-to-Hamiltonian from tensor networks and fault tolerance | Fault Tolerance by Construction | 0.698 | 0.286 | - | - |
| 23 | Fast classical simulation of evidence for the utility of quantum computing befo… | Fault Tolerance by Construction | 0.698 | 0.182 | - | - |
| 24 | Quantum Thermal State Preparation | Efficient and simple Gibbs sampling state preparation of the 2D … | 0.680 | 0.133 | - | - |
| 38 | On the moments of random quantum circuits and robust quantum complexity | Quantum Circuit Complexity of Matrix-Product Unitaries | 0.680 | 0.200 | - | - |
| 7 | An Efficient Quantum Factoring Algorithm | Parallel Spooky Pebble Games and Regev's Factoring Algorithm | 0.679 | 0.200 | - | - |
| 32 | Hierarchical memories: Simulating quantum LDPC codes with local gates | Tile codes | 0.667 | 0.111 | - | - |
| 34 | Does provable absence of barren plateaus imply classical simulability? Or, why … | Quantum Computing Enhanced Sensing | 0.667 | 0.111 | - | - |
| 9 | Learning quantum Hamiltonians at any temperature in polynomial time | Fast quantum computation with all-to-all Hamiltonians | 0.656 | 0.182 | - | - |
| 35 | Certified Randomness from Quantum Supremacy | When Quantum Nonlocality Does Not Play Dice & No Bound Randomnes… | 0.643 | 0.167 | - | - |
| 29 | Quantum and classical query complexities of functions of matrices | On quantum to classical comparison for Davies generators | 0.634 | 0.222 | - | - |
| 20 | Constant-Overhead Fault-Tolerant Quantum Computation with Reconfigurable Atom A… | Fast quantum computation with all-to-all Hamiltonians | 0.633 | 0.167 | - | - |
| 28 | Tight Bounds for Quantum Phase Estimation and Related Problems | Fast-forwardable Lindbladians imply quantum phase estimation | 0.632 | 0.273 | - | - |
| 13 | The 7 faces of quantum NP | Quantum oracles, weak and strong | 0.622 | 0.143 | - | - |

### scirate2026_x_qip2022 (lag -4)

Matches under the calibrated rule (`token_set_ratio >= 0.75 AND jaccard >= 0.5`):

| SciRate rank | SciRate title | QIP talk title | method | token-set | jaccard |
|---|---|---|---|---|---|
| 6 | Lower Bounds on Coherent State Rank | Lower Bounds on Stabilizer Rank | fuzzy_title | 0.756 | 0.500 |

Near-threshold candidates (token-set ratio in [0.6, 0.92]), listed for manual eyeballing -- these are the ones a threshold change would flip. `naive` = admitted by the brief's bare 0.75 rule; `hit` = survives the Jaccard guard:

| SciRate rank | SciRate title | best QIP talk title | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 36 | Entropy Bounds via Hypothesis Testing and Its Applications to Two-Way Key Disti… | Post-Quantum Cryptography | 0.889 | 0.167 | Y | - |
| 62 | Learning Hidden Structures in Open Quantum Dynamics | Quantum Machine Learning | 0.800 | 0.286 | Y | - |
| 22 | Quantum statistical functions | A randomized quantum algorithm for statistical phase estimation | 0.792 | 0.286 | Y | - |
| 60 | Two Problems on Quantum Computing in Finite Abelian Groups | Quantum Computing at Baidu | 0.791 | 0.222 | Y | - |
| 6 | Lower Bounds on Coherent State Rank | Lower Bounds on Stabilizer Rank | 0.756 | 0.500 | Y | Y |
| 54 | Quantum Sequential Circuits | Indistinguishability Obfuscation of Null Quantum Circuits and Ap… | 0.744 | 0.286 | - | - |
| 25 | Scalable testing of quantum error correction | Quantum error correction meets continuous symmetries: fundamenta… | 0.739 | 0.214 | - | - |
| 31 | Quantum computational imaging and sensing | Fermion Sampling: a robust quantum computational advantage schem… | 0.724 | 0.125 | - | - |
| 16 | Conditional channel entropy sets fundamental limits on thermodynamic quantum in… | The platypus of the quantum channel zoo | 0.698 | 0.167 | - | - |
| 44 | Conclusive Identification Via Noisy Classical Channel: Superactivation and Quan… | The platypus of the quantum channel zoo | 0.698 | 0.200 | - | - |
| 39 | Quantum-Inspired Algorithm for Classical Spin Hamiltonians Based on Matrix Prod… | Balanced Product Quantum Codes | 0.667 | 0.167 | - | - |
| 53 | Practical continuous-variable quantum key distribution using dynamic digital si… | Experimental demonstration of universal quantum computation with… | 0.648 | 0.158 | - | - |
| 11 | Reducing the Complexity of Matrix Multiplication to $O(N^2log_2N)$ by an Asympt… | On the complexity of quantum partition functions | 0.643 | 0.200 | - | - |
| 37 | The Quantum Message Complexity of Distributed Wake-Up with Advice | On the complexity of quantum partition functions | 0.643 | 0.222 | - | - |
| 38 | Advanced Quantum Communication and Quantum Networks -- From basic research to f… | A direct product theorem for quantum communication complexity wi… | 0.630 | 0.200 | - | - |
| 30 | Single shot distinguishability of noisy quantum channels | Indistinguishability Obfuscation of Null Quantum Circuits and Ap… | 0.617 | 0.091 | - | - |
| 1 | Tsim: Fast Universal Simulator for Quantum Error Correction | Quantum error correction meets continuous symmetries: fundamenta… | 0.615 | 0.188 | - | - |
| 10 | Simulation of Adjoints and Petz Recovery Maps for Unknown Quantum Channels | Quantum simulation of conformal field theory | 0.610 | 0.182 | - | - |
| 20 | Robust Negativity in the Quantum-to-Classical Transition of Kerr Dynamics | Public-Key Quantum Money with a Classical Bank | 0.607 | 0.182 | - | - |
| 17 | Programmable Signal Design for Quantum Phase Estimation via Quantum Signal Proc… | A randomized quantum algorithm for statistical phase estimation | 0.605 | 0.300 | - | - |
| 21 | Distributed Quantum Error Mitigation: Global and Local ZNE encodings | Distributed quantum inner product estimation | 0.603 | 0.182 | - | - |

### scirate2026_x_qip2026 (lag +0)

No matches under the calibrated rule (`token_set_ratio >= 0.75 AND jaccard >= 0.5`).


Near-threshold candidates (token-set ratio in [0.6, 0.92]), listed for manual eyeballing -- these are the ones a threshold change would flip. `naive` = admitted by the brief's bare 0.75 rule; `hit` = survives the Jaccard guard:

| SciRate rank | SciRate title | best QIP talk title | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 31 | Quantum computational imaging and sensing | Quantum Computational Entropies | 0.808 | 0.400 | Y | - |
| 54 | Quantum Sequential Circuits | Efficient implementation of sequential quantum processes with gr… | 0.800 | 0.250 | Y | - |
| 8 | Quantum Approximate Optimization of Integer Graph Problems and Surpassing Semid… | On the optimization of quantum divergences | 0.769 | 0.154 | Y | - |
| 16 | Conditional channel entropy sets fundamental limits on thermodynamic quantum in… | Umlaut information | 0.759 | 0.091 | Y | - |
| 40 | Quantum Fisher Information Revealing Parameter Sensitivity in Long-Baseline Neu… | Umlaut information | 0.759 | 0.091 | Y | - |
| 25 | Scalable testing of quantum error correction | Fast and Error-Correctable Quantum RAM | 0.747 | 0.250 | - | - |
| 36 | Entropy Bounds via Hypothesis Testing and Its Applications to Two-Way Key Disti… | Non-iid hypothesis testing: from classical to quantum | 0.743 | 0.214 | - | - |
| 22 | Quantum statistical functions | Mechanisms for Quantum Advantage in Global Optimization of Nonco… | 0.739 | 0.250 | - | - |
| 21 | Distributed Quantum Error Mitigation: Global and Local ZNE encodings | Distributed Quantum Advantage for Local Problems | 0.725 | 0.300 | - | - |
| 6 | Lower Bounds on Coherent State Rank | Optimal lower bounds for quantum state tomography | 0.720 | 0.375 | - | - |
| 44 | Conclusive Identification Via Noisy Classical Channel: Superactivation and Quan… | Quantum advantage from soft decoders | 0.708 | 0.200 | - | - |
| 20 | Robust Negativity in the Quantum-to-Classical Transition of Kerr Dynamics | Classical Simulations of Low Magic Quantum Dynamics | 0.703 | 0.300 | - | - |
| 53 | Practical continuous-variable quantum key distribution using dynamic digital si… | Continuous-Variable Quantum MacWilliams Identities | 0.701 | 0.176 | - | - |
| 1 | Tsim: Fast Universal Simulator for Quantum Error Correction | Fast and Error-Correctable Quantum RAM | 0.692 | 0.333 | - | - |
| 60 | Two Problems on Quantum Computing in Finite Abelian Groups | Quantum Computing Enhanced Sensing | 0.667 | 0.222 | - | - |
| 11 | Reducing the Complexity of Matrix Multiplication to $O(N^2log_2N)$ by an Asympt… | Quantum Circuit Complexity of Matrix-Product Unitaries | 0.658 | 0.273 | - | - |
| 39 | Quantum-Inspired Algorithm for Classical Spin Hamiltonians Based on Matrix Prod… | Fast quantum computation with all-to-all Hamiltonians | 0.656 | 0.154 | - | - |
| 63 | Improvement of entanglement generation rate in frequency-multiplexed quantum re… | Quantum Computing Enhanced Sensing | 0.640 | 0.133 | - | - |
| 37 | The Quantum Message Complexity of Distributed Wake-Up with Advice | Average-case quantum complexity from glassiness | 0.632 | 0.200 | - | - |
| 62 | Learning Hidden Structures in Open Quantum Dynamics | Optimal quantum simulation of linear non-unitary dynamics | 0.608 | 0.182 | - | - |
| 50 | Local measurements and the entanglement transition in quantum spin chains | Quantum Spin Chains Thermalize at All Temperatures | 0.607 | 0.273 | - | - |
| 29 | Reducing the Computational Cost Scaling of Tensor Network Algorithms via Field-… | Computational relative entropy | 0.605 | 0.071 | - | - |
| 18 | Thermal Entanglement and Out-of-Equilibrium Thermodynamics in 1D Bose gases | Entanglement sharing schemes | 0.600 | 0.100 | - | - |
| 55 | Taming multiparty entanglement at measurement-induced phase transitions | Entanglement sharing schemes | 0.600 | 0.100 | - | - |
| 61 | Conditions for 3-partite and 4-partite genuine entanglement | Entanglement sharing schemes | 0.600 | 0.125 | - | - |

## 5. Base rates and enrichment (definitions, unused for lack of a test)

- **Submission-pool base rate = 10%.** QIP accepts ~100-160 talks from ~1000+ plausible submissions => ~10% acceptance among papers that actually get submitted. This is the right denominator if you are asking "given a paper that was submitted to QIP, does being top-scited predict acceptance?"
- **All-quant-ph base rate = 0.8%.** arXiv quant-ph posts ~17k-20k papers/yr; QIP accepts ~150 => ~0.8% of all quant-ph papers of a given year become a QIP talk. This is the right denominator if you are asking "given an arbitrary quant-ph paper, does being top-scited predict it shows up at QIP?" -- which is the question the predictor is actually for, and which makes enrichment factors look ~12x larger.

Enrichment = hit_rate / base_rate. Both are reported in `hindcast.json` for every K, so whichever denominator you accept, the numbers are there once real pairs exist.

## 6. Timing check

QIP N+1 submission deadlines fall in late September/October of year N, so the eligible arXiv window is roughly Feb(N)..Sep(N) (papers older than ~Feb(N) are usually stale for QIP; papers after ~Sep(N) miss the deadline). Month histograms of the SciRate lists:

**SciRate 2023**: 31/41 papers (76%) fall in the nominal window 2023-02 .. 2023-09.
  - month histogram: `{'2023-03': 8, '2023-05': 3, '2023-06': 6, '2023-07': 4, '2023-08': 5, '2023-09': 5, '2023-10': 5, '2023-11': 2, '2023-12': 3}`
**SciRate 2026**: 66/66 papers (100%) fall in the nominal window 2026-02 .. 2026-09.  <- artifact: this list is two Wayback snapshots (2026-02, 2026-04), not a ranking over the period, so the 100% is vacuous
  - month histogram: `{'2026-02': 41, '2026-04': 25}`

**Consequence, and it is not a small one:** a calendar-year SciRate list is *not* the same population as the QIP N+1 eligible pool. Papers posted Oct-Dec of year N are top-scited in year N but arrive too late for QIP N+1 and compete for QIP N+2 instead; papers posted Jan-Mar of year N may already have been submitted to QIP N. Any measured hit rate for "top-K SciRate year N -> QIP N+1" is therefore mechanically capped well below 100%, roughly by the in-window fraction above. A sharper version of this predictor would rank on a Feb..Sep window rather than a calendar year.

## 7. Honest limitations

- **No lag+1 pair has data.** Everything above is inventory and controls; no hit rate, enrichment factor, or rank gradient for the actual hypothesis can be quoted.
- **QIP 2026 has zero arXiv ids** (0/158). All matching against it is fuzzy title matching, which is the weaker channel and is what the audit band exists to police.
- **QIP 2022 has 24/122 arXiv ids**, and its own notes say the nulls mean "not verified", not "no preprint exists" -- an arXiv-API rate limit truncated the back-fill.
- **Merged talks**: QIP 2026 lists 158 papers but fewer talk *slots* (19 paper entries sit in shared, merged slots); QIP 2022 likewise (13). A paper inside a merged slot still counts as accepted here, which is the right call for this question, but it means "talks" != "slots", and any denominator built from slot counts would be wrong.
- **`top_2026ytd.json` is two snapshots, not a ranking over the period.** Its 100% "in-window" timing score in section 6 is therefore vacuous -- the window check cannot fail when every paper comes from two months that both happen to sit inside Feb..Sep.
- **SciRate 2023 is a 41-paper partial** from a snapshot two months past year-end, on a trailing-365d window starting ~Mar-2023. K=50 and K=100 are unreachable; K=25 is the deepest honest cut, and even top-41 is a biased sample of the true top-100.
- **Scites are not a fixed quantity in time.** SciRate scite counts keep growing after a paper is posted, and after QIP decisions are made. A snapshot taken in Feb-2024 partly reflects post-hoc popularity, including popularity *caused by* QIP acceptance. A true hindcast needs the ranking as it stood at the QIP submission deadline, which no available source provides.
- **Selection on the outcome side**: the SciRate 'top' list is not the QIP submission pool. Many top-scited quant-ph papers (hardware demos, reviews, tutorials) are not QIP-type theory papers and were likely never submitted; conversely many QIP talks are low-scite technical results. A hit rate below the submission-pool base rate would not necessarily refute the predictor -- it could just mean the two populations barely overlap.
- **Fuzzy matching is asymmetric in error**: token-set ratio over-scores when one title is a subset of the other (e.g. generic titles like "Quantum Optimization"), so false positives concentrate on short titles. Every borderline case is dumped in section 3 for manual review rather than silently accepted.

## 8. What would make this testable

- data/qip_talks/qip_2024.json (would pair with the existing 41-paper SciRate 2023 list -> a real, if small, lag+1 test)
- a non-empty data/scirate/top_2025.json (would pair with the existing 158-talk QIP 2026 list -> the strongest available test)
- arXiv ids back-filled onto QIP 2026 talks (currently 0/158), which would let exact-id matching replace fuzzy title matching
