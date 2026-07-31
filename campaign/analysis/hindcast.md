# Hindcast v2: are top-ranked year-N quant-ph papers enriched among QIP N+1 talks?

*Generated 2026-07-30T23:29:20.531187Z. **This file supersedes v1.** The v1 verdict (`NOT_TESTABLE`) is withdrawn — it was a data-availability artefact, not a finding. The v1 matcher calibration is kept (§4) because it is still the thing that makes the numbers below readable.*

## 0. Bottom line

Four lag+1 pairs are now testable. Across all four, **18 predictor papers out of 341 matched a QIP N+1 talk.**

| pair | K=10 | K=25 | K=50 | K=100 | hits@25 | expected fakes@25 | enrich@25 vs 10% | enrich@25 vs 0.8% |
|---|---|---|---|---|---|---|---|---|
| `openalex2023_x_qip2024` | 10.0% | 4.0% | 2.0% | 3.0% | 1 | 0.16 | 0.40x | 5.0x |
| `openalex2024_x_qip2025` | 0.0% | 0.0% | 0.0% | 1.0% | 0 | 0.16 | 0.00x | 0.0x |
| `openalex2025_x_qip2026` | 0.0% | 0.0% | 0.0% | 0.0% | 0 | 0.16 | 0.00x | 0.0x |
| `scirate2023_x_qip2024` | 50.0% | 40.0% | 34.2% | 34.2% | 10 | 0.16 | 4.00x | 50.0x |

### Verdict

**The predictor is real — but only when it is instrumented with SciRate scites. The OpenAlex
citation proxy does not reproduce it and must not be substituted for it.**

The cleanest evidence is a head-to-head: two different year-2023 rankings, scored against the
*same* 114 QIP 2024 talks with the *same* matcher.

| year-2023 ranking | top-25 hit rate | hits | expected fakes | enrich vs 10% | enrich vs 0.8% | binomial p vs 10% |
|---|---|---|---|---|---|---|
| **SciRate scites** (`top_2023.json`) | **40.0%** | 10/25 | 0.16 | **4.0x** | **50x** | 7.9e-05 |
| OpenAlex citations (`top_cited_2023.json`) | 4.0% | 1/25 | 0.16 | 0.40x | 5.0x | 1.0 (below base rate) |

Fisher exact between those two columns: **p = 0.0046**. The only thing that changed is which
ranking was used, so the 10x gap is a property of the instrument, not of the matcher, the year,
or the target list.

Three further facts pin it down:

1. **SciRate has a clean monotone rank gradient** — 50.0% (ranks 1–10) → 33.3% (11–25) → 25.0%
   (26–41). Higher on the list really does mean more likely to be a QIP talk. Every one of the 14
   matches is a *verbatim* title match (10 of 14 at token-set 1.000 / Jaccard 1.000), i.e. these
   are the same papers, not near-neighbours. Expected fake hits at K=25 is 0.16 against 10
   measured.
2. **OpenAlex has no gradient and no signal at any depth.** Pooled over 2023→2024, 2024→2025 and
   2025→2026 it is 4 hits / 300 papers = 1.3% at K=100, against ~1.9 expected fakes; p = 0.22 even
   against the *all-quant-ph* 0.8% base rate, and it never clears the 10% submission-pool base
   rate at any K in any year. Its per-year hit counts (3, 1, 0) decline exactly as post-hoc
   citation accumulation would predict, which is the signature of the reverse-causality artefact,
   not of prediction.
3. **The structural reason is population, not method.** The OpenAlex top-10s are Qiskit, quantum
   imaging, satellite QKD, quantum-metrology reviews and "Quantum computing for finance". That is
   the citation elite of *all* of quant-ph; QIP's programme is drawn from a different population.
   SciRate scites are cast by the quant-ph theory community — the same people who submit to and
   referee for QIP — which is why the SciRate list overlaps QIP by 34% and the OpenAlex list by 1%.

**Sensitivity (SciRate pair).** Restricting to the nominal Feb–Sep 2023 submission window leaves
9/31 = 29.0% (p = 0.0026 vs the 10% base rate); the 10 out-of-window Oct–Dec 2023 papers score
5/10 = 50%. The out-of-window papers are the ones most exposed to reverse causality (the QIP 2024
programme was public before the 2024-02-29 snapshot was taken), so 29% is the conservative floor
and 40% the headline. **Both clear the 10% base rate; the conclusion does not depend on which you
take.**

## 1. What changed since v1

v1 hindcast.json / hindcast.md, whose verdict NOT_TESTABLE is now WITHDRAWN: it was caused by missing QIP talk files (2021/2023/2024/2025 absent at the time) plus un-collectable SciRate 2024/2025. QIP 2021-2026 are now on disk with back-filled arXiv ids, and an OpenAlex citation proxy substitutes for SciRate.

| predictor list | file | papers | usable depth |
|---|---|---|---|
| `openalex_2023` | `data/openalex/top_cited_2023.json` | 100 | 100 |
| `openalex_2024` | `data/openalex/top_cited_2024.json` | 100 | 100 |
| `openalex_2025` | `data/openalex/top_cited_2025.json` | 100 | 100 |
| `scirate_2023` | `data/scirate/top_2023.json` | 41 | 25 |
| `scirate_2024` | `data/scirate/top_2024.json` | 0 | n/a |
| `scirate_2025` | `data/scirate/top_2025.json` | 0 | n/a |
| `scirate_2026` | `data/scirate/top_2026ytd.json` | 66 | n/a |

| QIP year | file | talks | with arXiv id | id coverage |
|---|---|---|---|---|
| 2021 | `data/qip_talks/qip_2021.json` | 112 | 3 | 3% |
| 2022 | `data/qip_talks/qip_2022.json` | 122 | 24 | 20% |
| 2023 | `data/qip_talks/qip_2023.json` | 113 | 0 | 0% |
| 2024 | `data/qip_talks/qip_2024.json` | 114 | 0 | 0% |
| 2025 | `data/qip_talks/qip_2025.json` | 164 | 130 | 79% |
| 2026 | `data/qip_talks/qip_2026.json` | 158 | 125 | 79% |

**SciRate 2024/2025 were still not collected** — scirate.com's robots.txt disallows `ClaudeBot` and no attempt was made to evade it. The OpenAlex citation lists are the substitute, and they are a *different* signal (accumulated citations, not same-week community attention). Read §6 before treating them as interchangeable.

## 2. The primary lag+1 results

### `openalex2023_x_qip2024` — 100 papers vs 114 QIP 2024 talks (0% of talks carry an arXiv id)

| K | papers | hits | of which exact-id | of which fuzzy | hit rate | expected fake hits | hits − fakes | enrich vs 10% | enrich vs 0.8% | naive-rule hits |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 10 | **1** | 0 | 1 | **10.0%** | 0.06 | 0.94 | 1.00x | 12.5x | 2 |
| 25 | 25 | **1** | 0 | 1 | **4.0%** | 0.16 | 0.84 | 0.40x | 5.0x | 2 |
| 50 | 50 | **1** | 0 | 1 | **2.0%** | 0.32 | 0.68 | 0.20x | 2.5x | 4 |
| 100 | 100 | **3** | 0 | 3 | **3.0%** | 0.64 | 2.36 | 0.30x | 3.8x | 7 |

Rank gradient (does being *higher* on the list help?):

| rank band | n | hits | hit rate |
|---|---|---|---|
| 1-10 | 10 | 1 | 10.0% |
| 11-25 | 15 | 0 | 0.0% |
| 26-50 | 25 | 0 | 0.0% |
| 51-100 | 50 | 2 | 4.0% |

Matches:

| rank | score | predictor paper | QIP talk | method | token-set | jaccard |
|---|---|---|---|---|---|---|
| 1 | 1045 | Logical quantum processor based on reconfigurable atom arrays | Logical quantum processor based on reconfigurable atom arrays | fuzzy_title | 1.000 | 1.000 |
| 57 | 20 | Quantum Thermal State Preparation | Quantum Thermal State Preparation | fuzzy_title | 1.000 | 1.000 |
| 59 | 20 | A Lie Algebraic Theory of Barren Plateaus for Deep Parameterized Quantum Circ… | A Unified Theory of Barren Plateaus for Deep Parametrized Quantum Cir… | fuzzy_title | 0.832 | 0.545 |

Near-threshold audit band (token-set 0.60–0.92) — the calls a threshold change would flip:

| rank | predictor paper | best QIP talk | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 63 | Sparse Quantum State Preparation for Strongly Correlated Systems | Quantum Thermal State Preparation | 0.862 | 0.375 | Y | - |
| 59 | A Lie Algebraic Theory of Barren Plateaus for Deep Parameterized Quan… | A Unified Theory of Barren Plateaus for Deep Parametrized Q… | 0.832 | 0.545 | Y | Y |
| 3 | Quantum computing for finance | Challenges and Capabilities of Quantum Computing (talk canc… | 0.809 | 0.286 | Y | - |
| 41 | Improving the Performance of Quantum Cryptography by Using the Encryp… | Cryptography from Quantum One-Wayness | 0.769 | 0.182 | Y | - |
| 36 | Quantum Deep Hedging | A Unified Theory of Barren Plateaus for Deep Parametrized Q… | 0.750 | 0.222 | Y | - |
| 35 | Dissipative preparation and stabilization of many-body quantum states… | Quantum Thermal State Preparation | 0.731 | 0.167 | - | - |
| 88 | A Herculean task: Classical simulation of quantum computers | Classical simulation of peaked shallow quantum circuits | 0.705 | 0.333 | - | - |
| 91 | Fast classical simulation of evidence for the utility of quantum comp… | Classical simulation of peaked shallow quantum circuits | 0.700 | 0.231 | - | - |
| 30 | GRAPE optimization for open quantum systems with time-dependent decoh… | Local minima in quantum systems | 0.698 | 0.133 | - | - |
| 45 | A pedagogical introduction to continuously monitored quantum systems … | Local minima in quantum systems | 0.698 | 0.182 | - | - |
| 46 | Systems Architecture for Quantum Random Access Memory | Local minima in quantum systems | 0.698 | 0.250 | - | - |
| 93 | Adiabatic elimination for composite open quantum systems: Reduced-mod… | Local minima in quantum systems | 0.698 | 0.154 | - | - |

### `openalex2024_x_qip2025` — 100 papers vs 164 QIP 2025 talks (79% of talks carry an arXiv id)

| K | papers | hits | of which exact-id | of which fuzzy | hit rate | expected fake hits | hits − fakes | enrich vs 10% | enrich vs 0.8% | naive-rule hits |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 10 | **0** | 0 | 0 | **0.0%** | 0.06 | -0.06 | 0.00x | 0.0x | 0 |
| 25 | 25 | **0** | 0 | 0 | **0.0%** | 0.16 | -0.16 | 0.00x | 0.0x | 0 |
| 50 | 50 | **0** | 0 | 0 | **0.0%** | 0.32 | -0.32 | 0.00x | 0.0x | 1 |
| 100 | 100 | **1** | 1 | 0 | **1.0%** | 0.63 | 0.37 | 0.10x | 1.2x | 4 |

Rank gradient (does being *higher* on the list help?):

| rank band | n | hits | hit rate |
|---|---|---|---|
| 1-10 | 10 | 0 | 0.0% |
| 11-25 | 15 | 0 | 0.0% |
| 26-50 | 25 | 0 | 0.0% |
| 51-100 | 50 | 1 | 2.0% |

Matches:

| rank | score | predictor paper | QIP talk | method | token-set | jaccard |
|---|---|---|---|---|---|---|
| 57 | 17 | Quantum Convolutional Neural Networks are Effectively Classically Simulable | Quantum Convolutional Neural Networks are (Effectively) Classically S… | arxiv_id | 1.000 | 1.000 |

Near-threshold audit band (token-set 0.60–0.92) — the calls a threshold change would flip:

| rank | predictor paper | best QIP talk | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 88 | Efficient Learning of Quantum States Prepared With Few Fermionic Non-… | Learning and testing quantum states of fermionic systems | 0.805 | 0.333 | Y | - |
| 96 | Compact quantum algorithms for time-dependent differential equations | Quantum algorithms for linear differential equations and ei… | 0.781 | 0.308 | Y | - |
| 33 | Reducing the Runtime of Fault-Tolerant Quantum Simulations in Chemist… | Fault-tolerant quantum input/output | 0.772 | 0.214 | Y | - |
| 93 | Experimental Sample-Efficient Quantum State Tomography via Parallel M… | Triply Efficient Shadow Tomography | 0.741 | 0.200 | - | - |
| 27 | High-Speed Quantum Radio-Frequency-Over-Light Communication | Quantum Communication Advantage in TFNP | 0.737 | 0.200 | - | - |
| 52 | Building a Hierarchical Architecture and Communication Model for the … | Quantum Communication Advantage in TFNP | 0.737 | 0.222 | - | - |
| 18 | Quantum error correction below the surface code threshold | The benefits and costs of quantum error correction with era… | 0.710 | 0.273 | - | - |
| 36 | Better than classical? The subtle art of benchmarking quantum machine… | The classical limit of Quantum Max-Cut | 0.708 | 0.154 | - | - |
| 71 | A Quantum-Classical Collaborative Training Architecture Based on Quan… | The classical limit of Quantum Max-Cut | 0.708 | 0.182 | - | - |
| 82 | General quantum-classical dynamics as measurement based feedback | The classical limit of Quantum Max-Cut | 0.708 | 0.182 | - | - |
| 48 | Nonlocal advantages of quantum imaginarity | A Criterion for Quantum Advantage | 0.697 | 0.167 | - | - |
| 61 | Zero-temperature entanglement membranes in quantum circuits | Quantum advantage from measurement-induced entanglement in … | 0.682 | 0.273 | - | - |

### `openalex2025_x_qip2026` — 100 papers vs 158 QIP 2026 talks (79% of talks carry an arXiv id)

| K | papers | hits | of which exact-id | of which fuzzy | hit rate | expected fake hits | hits − fakes | enrich vs 10% | enrich vs 0.8% | naive-rule hits |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 10 | **0** | 0 | 0 | **0.0%** | 0.06 | -0.06 | 0.00x | 0.0x | 0 |
| 25 | 25 | **0** | 0 | 0 | **0.0%** | 0.16 | -0.16 | 0.00x | 0.0x | 2 |
| 50 | 50 | **0** | 0 | 0 | **0.0%** | 0.32 | -0.32 | 0.00x | 0.0x | 4 |
| 100 | 100 | **0** | 0 | 0 | **0.0%** | 0.64 | -0.64 | 0.00x | 0.0x | 9 |

Rank gradient (does being *higher* on the list help?):

| rank band | n | hits | hit rate |
|---|---|---|---|
| 1-10 | 10 | 0 | 0.0% |
| 11-25 | 15 | 0 | 0.0% |
| 26-50 | 25 | 0 | 0.0% |
| 51-100 | 50 | 0 | 0.0% |

*2 guarded-fuzzy match(es) were vetoed because the predictor paper and the matched talk carry different arXiv ids.*

**No matches at all.**

Near-threshold audit band (token-set 0.60–0.92) — the calls a threshold change would flip:

| rank | predictor paper | best QIP talk | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 46 | Long-Range Nonstabilizerness and Phases of Matter | Long-range nonstabilizerness and quantum codes, phases, and… | 0.909 | 0.500 | Y | - |
| 62 | Hierarchical Verification of Non-Gaussian Coherence in Bosonic Quantu… | Is it Gaussian? Testing bosonic quantum states | 0.849 | 0.400 | Y | - |
| 15 | Quantum nonlocal nonstabilizerness | Long-range nonstabilizerness and quantum codes, phases, and… | 0.848 | 0.250 | Y | - |
| 31 | Quantum approximate multi-objective optimization | Evidence that the Quantum Approximate Optimization Algorith… | 0.800 | 0.200 | Y | - |
| 85 | Continuous-variable quantum communication | Continuous-Variable Quantum MacWilliams Identities | 0.794 | 0.500 | Y | - |
| 97 | Pushing the boundary of quantum advantage in hard combinatorial optim… | On the optimization of quantum divergences | 0.769 | 0.200 | Y | - |
| 100 | Quantum Portfolio Optimization with Expert Analysis Evaluation | On the optimization of quantum divergences | 0.769 | 0.286 | Y | - |
| 24 | Krylov Shadow Tomography: Efficient Estimation of Quantum Fisher Info… | Umlaut information | 0.759 | 0.111 | Y | - |
| 76 | Unraveling Superradiance: Entanglement and Mutual Information in Coll… | Umlaut information | 0.759 | 0.125 | Y | - |
| 21 | Dissipative preparation of many-body quantum states: Toward practical… | Quantum advantage from soft decoders | 0.708 | 0.182 | - | - |
| 40 | Efficient quantum circuit compilation for near-term quantum advantage | Quantum advantage from soft decoders | 0.708 | 0.222 | - | - |
| 28 | Coexistence of Continuous-Variable Quantum Key Distribution and Class… | Continuous-Variable Quantum MacWilliams Identities | 0.701 | 0.214 | - | - |

### `scirate2023_x_qip2024` — 41 papers vs 114 QIP 2024 talks (0% of talks carry an arXiv id)

| K | papers | hits | of which exact-id | of which fuzzy | hit rate | expected fake hits | hits − fakes | enrich vs 10% | enrich vs 0.8% | naive-rule hits |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 10 | **5** | 0 | 5 | **50.0%** | 0.06 | 4.94 | 5.00x | 62.5x | 5 |
| 25 | 25 | **10** | 0 | 10 | **40.0%** | 0.16 | 9.84 | 4.00x | 50.0x | 11 |
| 50 (truncated to 41) | 41 | **14** | 0 | 14 | **34.2%** | 0.26 | 13.74 | 3.42x | 42.7x | 16 |
| 100 (truncated to 41) | 41 | **14** | 0 | 14 | **34.2%** | 0.26 | 13.74 | 3.42x | 42.7x | 16 |

Rank gradient (does being *higher* on the list help?):

| rank band | n | hits | hit rate |
|---|---|---|---|
| 1-10 | 10 | 5 | 50.0% |
| 11-25 | 15 | 5 | 33.3% |
| 26-50 | 16 | 4 | 25.0% |
| 51-100 | 0 | — | - |

Matches:

| rank | score | predictor paper | QIP talk | method | token-set | jaccard |
|---|---|---|---|---|---|---|
| 3 | 213 | Logical quantum processor based on reconfigurable atom arrays | Logical quantum processor based on reconfigurable atom arrays | fuzzy_title | 1.000 | 1.000 |
| 4 | 211 | Exponential quantum speedup in simulating coupled classical oscillators | Exponential quantum speedup in simulating coupled classical oscillato… | fuzzy_title | 1.000 | 1.000 |
| 5 | 191 | High-threshold and low-overhead fault-tolerant quantum memory | High-threshold and low-overhead fault-tolerant quantum memory | fuzzy_title | 1.000 | 1.000 |
| 6 | 174 | Local minima in quantum systems | Local minima in quantum systems | fuzzy_title | 1.000 | 1.000 |
| 9 | 162 | Learning quantum Hamiltonians at any temperature in polynomial time | Learning quantum Hamiltonians at any temperature in polynomial time | fuzzy_title | 1.000 | 1.000 |
| 14 | 138 | Classical simulation of peaked shallow quantum circuits | Classical simulation of peaked shallow quantum circuits | fuzzy_title | 1.000 | 1.000 |
| 17 | 127 | Circuit-to-Hamiltonian from tensor networks and fault tolerance | Circuit-to-Hamiltonian from tensor networks and fault tolerance | fuzzy_title | 1.000 | 1.000 |
| 20 | 119 | Constant-Overhead Fault-Tolerant Quantum Computation with Reconfigurable Atom… | Constant-Overhead Fault-Tolerant Quantum Computation with Reconfigura… | fuzzy_title | 1.000 | 1.000 |
| 21 | 115 | Computational Entanglement Theory | Computational Entanglement Theory | fuzzy_title | 1.000 | 1.000 |
| 24 | 108 | Quantum Thermal State Preparation | Quantum Thermal State Preparation | fuzzy_title | 1.000 | 1.000 |
| 29 | 97 | Quantum and classical query complexities of functions of matrices | Quantum query complexity of functions of matrices | fuzzy_title | 0.857 | 0.571 |
| 31 | 93 | Local Hamiltonian Problem with succinct ground state is MA-Complete | Local Hamiltonian Problem with succinct ground state is MA-Complete | fuzzy_title | 1.000 | 1.000 |
| 33 | 91 | Provably Efficient Learning of Phases of Matter via Dissipative Evolutions | Provably Efficient Learning of Phases of Matter | fuzzy_title | 1.000 | 0.714 |
| 39 | 85 | Unitary Complexity and the Uhlmann Transformation Problem | Unitary Complexity and the Uhlmann Transformation Problem | fuzzy_title | 1.000 | 1.000 |

Near-threshold audit band (token-set 0.60–0.92) — the calls a threshold change would flip:

| rank | predictor paper | best QIP talk | token-set | jaccard | naive | hit |
|---|---|---|---|---|---|---|
| 12 | Dissipative ground state preparation and the Dissipative Quantum Eige… | Quantum Thermal State Preparation | 0.862 | 0.429 | Y | - |
| 29 | Quantum and classical query complexities of functions of matrices | Quantum query complexity of functions of matrices | 0.857 | 0.571 | Y | Y |
| 27 | Generalized Quantum Signal Processing | Quantum eigenvalue processing | 0.766 | 0.400 | Y | - |
| 10 | A survey on the complexity of learning quantum states | Quantum query complexity of functions of matrices | 0.738 | 0.250 | - | - |
| 30 | Preparation of matrix product states with log-depth quantum circuits | Quantum Thermal State Preparation | 0.731 | 0.200 | - | - |
| 23 | Fast classical simulation of evidence for the utility of quantum comp… | Classical simulation of peaked shallow quantum circuits | 0.700 | 0.231 | - | - |
| 16 | Semidefinite Programming in Quantum Information Science | Expected Utility Theory and its novel application in Quantu… | 0.683 | 0.300 | - | - |
| 28 | Tight Bounds for Quantum Phase Estimation and Related Problems | Quantum Merlin-Arthur and proofs without relative phase | 0.667 | 0.167 | - | - |
| 36 | Grover's Algorithm Offers No Quantum Advantage | The Power of Adaptivity in Quantum Query Algorithms | 0.667 | 0.091 | - | - |
| 38 | On the moments of random quantum circuits and robust quantum complexi… | Quantum complexity of the Kronecker coefficients | 0.667 | 0.250 | - | - |
| 18 | Learning quantum states and unitaries of bounded gate complexity | Learning shallow quantum circuits | 0.653 | 0.222 | - | - |
| 37 | Classical algorithm for simulating experimental Gaussian boson sampli… | Classical simulation of non-Gaussian fermionic circuits | 0.639 | 0.182 | - | - |

## 3. Off-lag placebo controls

Backward/zero lags only (QIP year ≤ predictor year), where a true match is impossible. These bound what a null looks like.

| pair | lag | predictor n | QIP talks | hits (headline rule) | hits (naive rule) |
|---|---|---|---|---|---|
| `openalex2023_x_qip2021` | -2 | 100 | 112 | 0 | 16 |
| `openalex2023_x_qip2022` | -1 | 100 | 122 | 1 | 11 |
| `openalex2023_x_qip2023` | +0 | 100 | 113 | 1 | 2 |
| `openalex2024_x_qip2021` | -3 | 100 | 112 | 0 | 14 |
| `openalex2024_x_qip2022` | -2 | 100 | 122 | 1 | 10 |
| `openalex2024_x_qip2023` | -1 | 100 | 113 | 0 | 1 |
| `openalex2024_x_qip2024` | +0 | 100 | 114 | 0 | 3 |
| `openalex2025_x_qip2021` | -4 | 100 | 112 | 0 | 8 |
| `openalex2025_x_qip2022` | -3 | 100 | 122 | 1 | 10 |
| `openalex2025_x_qip2023` | -2 | 100 | 113 | 1 | 6 |
| `openalex2025_x_qip2024` | -1 | 100 | 114 | 0 | 2 |
| `openalex2025_x_qip2025` | +0 | 100 | 164 | 0 | 9 |
| `scirate2023_x_qip2021` | -2 | 41 | 112 | 1 | 7 |
| `scirate2023_x_qip2022` | -1 | 41 | 122 | 0 | 8 |
| `scirate2023_x_qip2023` | +0 | 41 | 113 | 3 | 8 |
| `scirate2026_x_qip2021` | -5 | 66 | 112 | 1 | 5 |
| `scirate2026_x_qip2022` | -4 | 66 | 122 | 1 | 5 |
| `scirate2026_x_qip2023` | -3 | 66 | 113 | 0 | 3 |
| `scirate2026_x_qip2024` | -2 | 66 | 114 | 0 | 6 |
| `scirate2026_x_qip2025` | -1 | 66 | 164 | 0 | 3 |
| `scirate2026_x_qip2026` | +0 | 66 | 158 | 0 | 6 |

## 4. Matcher calibration (v1, preserved and re-measured)

v1's calibration is the reason any of the numbers above are readable, so it is kept verbatim:

| rule | recall (synthetic +ves) | FP rate / paper (v1 corpus) | FP rate / paper (v2 corpus) |
|---|---|---|---|
| `token_set_ratio >= 0.75` — the brief's rule | 100% | **11.7%** | **8.3%** |
| `token_set_ratio >= 0.75 AND jaccard >= 0.5` — used here | 98% | 0.9% | 0.6% |

v2 corpus: 783 synthetic positives, 1719 real negatives (predictor lists x QIP talk lists at BACKWARD/zero lags only (QIP year <= predictor year), which cannot contain a true match; all lag+1 pairs excluded by construction). The v1 conclusion is unchanged and if anything reinforced: the bare `token_set_ratio >= 0.75` rule from the brief manufactures hits at ~8%/paper, which is the same order as the 10% base rate the test is trying to beat. The Jaccard guard brings that to 0.6%/paper. Every measured number in §2 is printed next to `fp_rate x (number of papers that went through the fuzzy channel)`.

**New in v2: the id-conflict veto.** Where the QIP side has arXiv ids (2025: 79%, 2026: 79%), a guarded-fuzzy match whose two ids disagree is provably wrong and is rejected. This is why the 2024→2025 and 2025→2026 pairs have a materially lower effective false-positive rate than the 2023→2024 pair, where QIP 2024 has 0% id coverage and every match must be fuzzy.

## 5. Timing

QIP N+1 deadlines fall late Sep/early Oct of year N, so the eligible arXiv window is roughly Feb(N)..Sep(N). A calendar-year top list is not the eligible pool, which mechanically caps the achievable hit rate:

| predictor list | papers with a date | in Feb..Sep of year N | fraction |
|---|---|---|---|
| `openalex_2023` | 100 | 71 | 71% |
| `openalex_2024` | 100 | 79 | 79% |
| `openalex_2025` | 100 | 91 | 91% |
| `scirate_2023` | 41 | 31 | 76% |
| `scirate_2026` | 66 | 66 | 100% |

So a perfect predictor could not score much above the fraction in the right-hand column. Read every hit rate in §2 against that ceiling, not against 100%.

## 6. Trend leave-one-year-out validation (task 2, fully offline)

Leave-one-year-out: fit the SAME model used by topic_trends.json (OLS linear regression of topic share in pp on calendar year) to 2021-2025 only, predict 2026, score against the held-out actual 2026 shares. Baselines: persistence (2025 share) and 2021-2025 mean. 100% offline -- uses only analysis/talk_topics.json.

30 topics, talks/year {'2021': 105, '2022': 112, '2023': 113, '2024': 113, '2025': 164, '2026': 158}.

| model | MAE (pp) | RMSE (pp) | max abs err (pp) | Spearman vs actual | Pearson vs actual |
|---|---|---|---|---|---|
| **trend** (OLS slope on 2021–2025) | 2.280 | 2.917 | 6.67 | 0.596 | 0.643 |
| persistence (= 2025 share) | 2.285 | 2.819 | 5.83 | 0.677 | 0.663 |
| mean 2021–2025 | 1.972 | 2.393 | 5.91 | 0.594 | 0.713 |

Best by MAE: **mean 2021–2025**. Per-topic winner tally: {'trend': 7, 'persistence': 7, 'mean': 16}. Direction-of-change accuracy of the trend model (does it get the sign of the 2025→2026 move right?): 17/30 = 57%.

Rolling one-step-ahead (same exercise at earlier held-out years):

| held-out year | train | trend MAE | persistence MAE | mean MAE | trend ρ | persistence ρ |
|---|---|---|---|---|---|---|
| 2024 | 2021–2023 | 2.880 | 2.153 | 1.675 | 0.470 | 0.582 |
| 2025 | 2021–2024 | 2.534 | 2.386 | 2.293 | 0.459 | 0.551 |
| 2026 | 2021–2025 | 2.280 | 2.285 | 1.972 | 0.596 | 0.677 |

Largest single-topic misses of the trend model:

| topic | 2025 | trend pred 2026 | actual 2026 | trend err (pp) | persistence err (pp) |
|---|---|---|---|---|---|
| `entanglement_theory` | 8.54 | 10.47 | 3.80 | +6.67 | +4.74 |
| `nonlocality_selftesting` | 3.05 | 1.69 | 7.59 | -5.91 | -4.55 |
| `quantum_algorithms_optimization` | 7.32 | 6.97 | 12.03 | -5.06 | -4.71 |
| `hamiltonian_complexity` | 6.71 | 7.44 | 2.53 | +4.91 | +4.17 |
| `nisq_vqa_benchmarking` | 3.05 | 4.48 | 0.00 | +4.48 | +3.05 |
| `pseudorandomness_designs` | 9.15 | 8.51 | 4.43 | +4.08 | +4.72 |
| `query_complexity` | 7.93 | 6.74 | 3.17 | +3.58 | +4.76 |
| `learning_tomography` | 13.41 | 15.46 | 12.03 | +3.43 | +1.39 |

## 7. Caveats that survive v2

- **OpenAlex citation counts are as-of-today (late July 2026), not as-of the QIP submission deadline.** This is a reverse-causality risk in the strict sense: a paper can be highly cited *because* it was a QIP talk. The 2023→2024 pair is the worst affected (2.5 years of post-decision accumulation); 2025→2026 is the least affected but also the least mature ranking. Any hit rate here is an upper bound on what a real-time predictor would have achieved.
- **SciRate 2023 window skew.** `top_2023.json` is 41 papers from a single Wayback snapshot taken 2024-02-29 on a trailing-365d window, so it really covers ~Mar-2023..Feb-2024 and under-represents Jan/Feb 2023. K=25 is the deepest honest cut; K=50/100 do not exist.
- **QIP 2024 id coverage is 0/114.** Every match in the two `->qip2024` pairs is fuzzy, so those two rows carry the full ~1%/paper residual false-positive rate and get no benefit from the id-conflict veto. They are the least trustworthy rows in §2.
- **QIP 2025/2026 id coverage is ~79%.** A predictor paper whose QIP talk is one of the ~21% without an id can only be caught by fuzzy title matching, so the measured hit rates for those pairs are *floors*, not point estimates. Scaling by 1/coverage is the crude correction; it is reported per-pair in `hindcast.json` only implicitly (hits_exact_id vs hits_fuzzy).
- **Merged talks**: talk entries ≠ talk slots. A paper in a merged slot counts as accepted, which is right for this question but means denominators built from slot counts would be wrong.
- **Population mismatch.** Neither SciRate scites nor OpenAlex citations select for the QIP submission pool. Software papers (Qiskit), reviews and hardware demos sit high on the OpenAlex lists and were never QIP submissions; conversely many QIP talks are low-citation technical results. A low hit rate is partly a statement about population overlap, not only about predictive power.
- **Synthetic recall.** No positive control exists that was not constructed by perturbing real titles, so the 98% recall figure is optimistic — real preprint-to-program retitling is not modelled.
- **The lag-0 placebo is not perfectly clean for SciRate 2023.** `scirate2023_x_qip2023` shows 3 headline-rule hits; QIP 2023 ran in Feb 2023 and the SciRate 2023 window starts ~Mar 2023, so some of those are arXiv postings that *followed* a real QIP 2023 talk rather than false positives. The measured 0.6%/paper residual FP rate is therefore an over-estimate, which makes every 'expected fake hits' figure in §2 conservative.
- **Only one SciRate year exists.** The headline result rests on a single pair (2023→2024, n=41). It is highly significant *within* that pair, but it is one year, and SciRate 2024/2025 remain uncollectable, so there is no replication.

## 8. Decision: what this does and does not change

**1. The momentum weight in `predictions.md` stays at 0.10. Do not raise it. The ranking does
not change.**

The stated reason for the 0.10 was two-part: (i) the SciRate predictor was unvalidated, and (ii)
`top_2026ytd.json` is not a top-scited year ranking. Part (i) is now **withdrawn** — the predictor
is validated at 4x enrichment. Part (ii) is **untouched, and it is the binding constraint.** The
instrument that scored 40%@25 is a *trailing-365-day scite ranking* (`top_2023.json`). The file
that actually feeds component (b) is two Wayback snapshots of the *recent* quant-ph listing
(2026-02-06, 2026-04-02), whose median scite count is ~2 and 27 of whose 66 papers have ≤2 scites.
This hindcast supplies the strongest possible argument that you cannot transfer a validation
across instruments: swapping the ranking instrument while holding everything else fixed moved the
hit rate from 40% to 4% (§0, Fisher p = 0.0046). Raising (b) on the strength of a result measured
on a different file would be exactly the error this exercise just quantified.

**2. Do not patch the SciRate gap with OpenAlex.** The obvious repair — "use `top_cited_2025.json`
as the momentum column since SciRate 2025 is empty" — is now measured and refuted: 0/100 hits
against QIP 2026, 1/100 against QIP 2025, pooled 1.3% at K=100 versus a 0.8% null. OpenAlex
citation rank carries no information about QIP acceptance. Keep the OpenAlex files for what they
are good for (a sanity check on which topics are visible outside the QIP bubble) and keep them out
of the momentum column.

**3. What *would* justify raising (b) to 0.25–0.30:** one artefact — a trailing-365-day SciRate
quant-ph top list for 2026, obtained by a route that respects scirate.com's robots.txt (the site
owner, an API key, or a permitted archive). That is a single, well-defined data acquisition, and
it is now the highest-value unblocked item in the campaign: it converts a 0.10 qualitative column
into a 0.30 measured one.

**4. Separate flag, on component (a) rather than (b): the trend model failed its own validation.**
Leave-one-year-out (§6) shows that extrapolating the OLS share-slope is *not* better than doing
nothing: MAE 2.28pp versus 1.97pp for a flat 2021–2025 mean, and rank correlation 0.60 versus 0.68
for plain persistence. It loses to the mean baseline in all three rolling held-out years, and its
direction-of-change accuracy is 17/30 = 57%, i.e. a coin flip. Concretely it predicted
`entanglement_theory` at 10.5% (actual 3.8%) and `nonlocality_selftesting` at 1.7% (actual 7.6%).
Component (a) should therefore be scored on the **level** (recent 2-year share) and not on the
slope. The ranking rows most exposed to this are the slope-driven promotions — #4 fault tolerance
(slope +1.39) above all — which should not be read as more secure than the level-driven #1 and #2.
