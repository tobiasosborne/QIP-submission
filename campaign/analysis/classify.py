#!/usr/bin/env python3
"""
QIP 2021-2026 accepted-talk topic classifier and trend analyser.

Pipeline
--------
1. Load every qip_YYYY.json found under the two data roots
   (campaign/data/qip_talks/ and data/qip_talks/).
2. Drop non-research programme items (industry sessions, tutorials) and the
   handful of non-technical / community talks listed in the manual override
   file under the sentinel topic "__exclude__".
3. Classify each remaining talk into <=2 topics from a 30-topic taxonomy using
   transparent weighted regex rules over the title (authors are never used).
4. Apply manual overrides from manual_topic_assignments.json.  These were
   produced by human-style review of the talks the rules left unclassified or
   ambiguous; keeping them in a file the script reads back in makes the whole
   pipeline reproducible.
5. Emit topic_trends.json (per-topic per-year counts + shares + trend stats).

Run:  python3 campaign/analysis/classify.py            # writes outputs
      python3 campaign/analysis/classify.py --review   # print unclassified
"""

import argparse
import glob
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))          # .../QIP-submission
DATA_ROOTS = [
    os.path.join(REPO, "campaign", "data", "qip_talks"),
    os.path.join(REPO, "data", "qip_talks"),
]
MANUAL_PATH = os.path.join(HERE, "manual_topic_assignments.json")
OUT_JSON = os.path.join(HERE, "topic_trends.json")
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]

# Programme items that are not peer-reviewed research talks.
NON_RESEARCH_TYPE = re.compile(r"industry|tutorial", re.I)

# --------------------------------------------------------------------------
# Taxonomy.  Each topic maps to a list of (weight, regex) rules applied to the
# lower-cased title.  A talk receives the (at most 2) highest-scoring topics
# whose score is >= SCORE_MIN.  Weights: 3 = decisive phrase, 2 = strong,
# 1 = weak/supporting evidence.
# --------------------------------------------------------------------------
SCORE_MIN = 2.0
MAX_TOPICS = 2

TAXONOMY = {
    "qec_codes": [
        (3, r"\b(qldpc|ldpc|low-density parity[- ]check)\w*\b"),
        (3, r"\b(surface code|color code|colour code|toric code|floquet code|layer code|tile code|css code|stabilizer code|subsystem code|homological product code|bivariate bicycle|quantum code|quantum codes|quantum ldpc)\w*\b"),
        (3, r"\bquantum error[- ]correct"),
        (2, r"\b(decoder|decoding)\w*\b.*\bcode|code\b.*\b(decoder|decoding)\w*\b"),
        (2, r"\b(quantum singleton bound|quantum hamming bound|bpt bound|code switching|code embedding|quantum memor(y|ies)|self-correcting)\w*\b"),
        (2, r"\berror[- ]correcting code|error correction\b"),
        (1, r"\b(codes?)\w*\b"),
        (1, r"\b(transversal|logical operators?|logical qubits?|stabilizer codes?)\w*\b"),
    ],
    "fault_tolerance": [
        (3, r"\bfault[- ]toleran|fault tolerance\b"),
        (3, r"\b(magic state (distillation|cultivation|preparation|protocols)|state distillation|magic state)\w*\b"),
        (3, r"\b(single-shot|threshold(s)?\b.*\bcode|code\b.*\bthreshold)"),
        (2, r"\b(transversal (non-)?clifford|transversal gates?|fold-transversal|lattice surgery|surgery\b|code switching|logical computation|logical gate|t[- ]count|t gates?|t-depth)\w*\b"),
        (2, r"\b(overhead)\w*\b.*\b(fault|code|qubit)|constant-overhead\b"),
        (2, r"\b(architecture|modular quantum computer|quantum ram|qram)\w*\b"),
        (1, r"\b(distillation|cultivation|erasure qubits?|biased-noise)\w*\b"),
    ],
    "hamiltonian_complexity": [
        (3, r"\blocal hamiltonian|hamiltonian complexity|qma[- ]hard|qma[_-]?1[- ]?(hard|complete)|nlts\b"),
        (3, r"\b(ground[- ]state energ|ground state energ|ground energy|quantum max-cut|quantum pcp|qpcp)\w*\b"),
        (3, r"\b(quantum unique games|noncommutative csp|non-commutative csp|quantum satisfiab)"),
        (2, r"\b(approximation algorithm|sos\b|sum-of-squares|sum of squares|lasserre|relaxation)s?\b.*\b(hamiltonian|quantum|ground|rotor|max-cut)"),
        (2, r"\b(hamiltonian|ground state|ground space)\w*\b.*\b(hard|complexity|complete|np|qma|ma-complete)"),
        (2, r"\b(optimizing|optimising|lower bounding|hardness of approximation for ground|constrained local hamiltonians|product state problems|consistency of local density matrices|pure-state consistency)\w*\b.*\b(hamiltonian|fermionic|ground)|\boptimizing (sparse fermionic|strongly interacting fermionic) hamiltonians\b"),
        (2, r"\bcircuit[- ]to[- ]hamiltonian|universal hamiltonian|hamiltonian simulators\b"),
        (2, r"\b(gap amplification|glassiness|glassy|planted inference|average-case quantum complexity)\w*\b"),
        (1, r"\b(spectral gap|frustration-free|commuting local hamiltonian|schr(o|ö)dinger operators)\w*\b"),
    ],
    "quantum_simulation_algorithms": [
        (3, r"\bhamiltonian simulation|trotter|product formula|quantum signal processing|qubitization|quantum simulation of\b"),
        (3, r"\b(quantum chemistry|computational catalysis|electronic structure|chemistry through|fermion to qubit mapping|gauge theor(y|ies)|lattice gauge)\w*\b"),
        (2, r"\b(simulat(e|ing|ion)|dynamics)\w*\b.*\b(bosons?|fermions?|oscillators?|lindbladian|non-unitary|classical nonlinear|differential equations)"),
        (2, r"\b(eigenvalue transformation|eigenvalue processing|quantum eigenvalue|phase estimation|matrix arithmetics|linear combination of hamiltonian simulation|hermite transform|quantum fourier transform)\w*\b"),
        (2, r"\banalogue quantum simulator|analog quantum simulat"),
        (1, r"\b(simulation|simulating)\w*\b"),
    ],
    "quantum_algorithms_optimization": [
        (3, r"\bquantum (algorithm|algorithms|speedups?|speed-ups?|advantage)\w*\b.*\b(optimi|regression|gradient|saddle|convex|linear programming|interior point|mean estimation|monte carlo|sampling|partition function|graph|string|walk|lattice|factoring|matrix|eigenvector|topological data)"),
        (3, r"\b(qaoa|quantum approximate optimization|grover|amplitude amplification|hidden subgroup|shortest vector|lattice siev|factoring|quantum walk|quantum walks|decoded quantum interferometry|hhl|linear system(s)? (algorithm|solver)|quantum linear system)\w*\b"),
        (3, r"\b(topological data analysis|clique homology|community detection|k-distinctness|st-connectivity|zero-sum games)\w*\b"),
        (2, r"\b(optimization|optimisation|convex|nonconvex|linear optimization|combinatorial optimization|markov chain|gibbs sampling|log-concave|normalizing constants)\w*\b.*\b(quantum|algorithm|speedup)"),
        (2, r"\bquantum algorithm(s)?\b"),
        (2, r"\b(solovay-kitaev|circuit synthesis|gate approximation|state preparation|state synthesis|quantum precomputation|pebble game|divide and conquer|quantum subroutine|search-to-decision|quantum search)\w*\b"),
        (1, r"\b(speedup|speed-up|speedups|algorithm|algorithms)\w*\b"),
    ],
    "query_complexity": [
        (3, r"\bquery complexity|query lower bound|query algorithm|oracle separation|adversary (method|bound)|polynomial method|forrelation|approximate degree|junta test|property testing\b"),
        (3, r"\b(compressed oracle|permutation oracle|superposition oracle)\w*\b"),
        (2, r"\b(time-space trade|space-bounded|time[- ]space tradeoff|space-time trade)\w*\b"),
        (2, r"\b(quer(y|ies)|oracle|oracles|black-box|black box)\w*\b"),
        (2, r"\b(pauli spectrum|qac0|boolean function|talagrand|kkl|friedgut|sensitivity theorem|block-multilinear)\w*\b"),
        (1, r"\b(lower bound|lower bounds|separation|separations)\w*\b"),
    ],
    "communication_distributed": [
        (3, r"\bcommunication complexity|streaming (problem|complexity|advantage)|distributed quantum|congest|quantum distributed|distributed comput"),
        (3, r"\b(interactive proofs?)\w*\b.*\bcommunication|\bcommunication\b.*\b(complexity|cost|rounds?)"),
        (2, r"\b(distributed|network(s)?)\w*\b.*\b(quantum|proofs|algorithms|detection)"),
        (2, r"\b(entanglement)\w*\b.*\bcommunication\b|\bcommunication\b.*\bentanglement\b"),
        (2, r"\b(secure computation|position verification|position-based verification|non-local computation|local problems|tfnp)\w*\b"),
        (1, r"\bcommunication\b"),
    ],
    "complexity_classes_proofs": [
        (3, r"\b(bqp|qma|qcma|qip\b|pspace|miniqcrypt|ma-complete|qmа|stateqip|statepspace|quantum merlin|merlin-arthur|unentangled (quantum )?proofs|qsz?k|polynomial hierarchy|meta-complexity|re-complete|mip\*|mipco)\w*\b"),
        (3, r"\b(interactive proof|zero-knowledge|zero knowledge|succinct argument|proofs? for qma|proof system|parallel repetition|state synthesis problem|unitary synthesis|unitary complexity|uhlmann transformation)\w*\b"),
        (2, r"\b(complexity class|worst-case to average-case|average-case hardness|reducib|reduction(s)?\b.*\bhardness|dequantiz)"),
        (2, r"\b(complexity of nisq|the acrobatics|quantum advice|kronecker coefficients|chaitin|kolmogorov)\w*\b"),
        (2, r"\b(circuit complexity|circuit lower bound|complexity of|computational complexity)\w*\b"),
        (1, r"\b(hardness|complete|completeness|complexity)\w*\b"),
    ],
    "postquantum_crypto": [
        (3, r"\b(post-quantum|postquantum)\w*\b"),
        (3, r"\b(lattice problem|lattice siev|shortest vector|learning with errors|\blwe\b|dilithium|crystals|even-mansour|sponge|ideal cipher|invertible permutation|symmetric scheme|elliptic-curve|elliptic curve|hash function)\w*\b"),
        (2, r"\blattices?\b.*\b(quantum money|crypt|secur|attack)|\b(attack|cryptanaly|secur)\w*\b.*\blattices?\b"),
        (3, r"\b(rewinding|fiat-shamir|indifferentiable|quantum lifting)\w*\b"),
        (3, r"\b(quantum random[- ]oracle|random oracle model|qrom|reprogramming|online-extractab)\w*\b"),
        (1, r"\b(cryptograph|cryptanalys|encryption|signature)\w*\b"),
    ],
    "quantum_crypto_primitives": [
        (3, r"\b(quantum money|quantum lightning|quantum coins|copy[- ]protection|unclonable|uncloneable|certified deletion|certified deniability|one-time memory|one-shot signature|secure software leasing|obfuscat|quantum fhe|blind (quantum )?(computation|delegation)|delegat)"),
        (3, r"\b(commitment(s)?|one-way function|one-wayness|pseudorandom state|cloning game|copy complexity|quantum public-key|public-key quantum|quantum pke|hidden coset|quantum voting|data hiding|encryption from decoupling)\w*\b"),
        (3, r"\b(proofs? of quantumness|test of quantumness|proof of deletion)\w*\b"),
        (2, r"\b(quantum crypt|cryptographic (characterization|foundations)|minimal quantum cryptography|quantum auxiliary inputs)\w*\b"),
        (2, r"\b(garbled circuits|round complexity of two-party|black-hole radiation decoding)\w*\b"),
        (1, r"\b(crypt|secure|security)\w*\b"),
    ],
    "qkd_device_independent": [
        (3, r"\b(quantum key distribution|\bqkd\b|device[- ]independent|device independent)\w*\b"),
        (3, r"\b(entropy accumulation|privacy amplification|randomness (expansion|generation)|bound randomness)\w*\b"),
        (2, r"\b(finite-size security|security proof|certified by bell)\w*\b"),
        (2, r"\b(position verification|position-based verification|transmission loss)\w*\b"),
    ],
    "nonlocality_selftesting": [
        (3, r"\b(nonlocal game|non-local game|nonlocality|non-locality|bell inequalit|bell game|self[- ]test|selftest|chsh|tsirelson|npa hierarchy|commuting operator|monogamy-of-entanglement game|xor game|ghz game|quantum correlations|contextuality|steering|free games|independent set games)\w*\b"),
        (3, r"\b(mip\*|mipco|compiled (nonlocal|non-local|bell) games?)\w*\b"),
        (2, r"\b(quantum isomorphism|homomorphism counts|entanglement-assisted prepare-and-measure|information causality|simulating qubit correlations)\w*\b"),
        (2, r"\b(rigidity|rigid)\w*\b"),
        (1, r"\b(bell|nonlocal|non-local)\w*\b"),
    ],
    "learning_tomography": [
        (3, r"\b(tomograph|shadow tomography|classical shadow|shadow estimation|state certification|hamiltonian learning|learning (quantum )?(hamiltonians?|states?|circuits?|the structure|unitar|processes|observables|juntas|stabilizer|phases|gate set|graphs|depth-3|k-body|quantum gibbs)|structure learning|agnostic tomography|agnostic boosting)\w*\b"),
        (3, r"\b(estimat(e|ing|ion))\w*\b.*\b(pauli|observable|fidelity|trace distance|entropy|unitary channels|nonlinear propert|state powers|spectral sum)"),
        (3, r"\b(learning theory|pac\b|sample-efficient|sample complexity|information-computation gap|low-degree likelihood|multi-copy quantum learning|with(out)? quantum memory|logarithmic quantum memory|hybrid memory)\w*\b"),
        (2, r"\b(learn|learning|learnab|testing|test(ing)? (quantum|bosonic|matrix product|tree tensor))\w*\b"),
        (2, r"\b(certif(y|ying)|certification)\w*\b.*\b(state|entangled|highly-entangled)"),
        (2, r"\b(machine learning|neural network|predicting ground state|predict arbitrary quantum)\w*\b"),
        (2, r"\b(pauli (channel|noise|tomography|observables))\w*\b"),
        (1, r"\b(measurements?|estimation)\w*\b"),
    ],
    "pseudorandomness_designs": [
        (3, r"\b(unitary (k-)?designs?|t-design|t-designs|k-design|k-designs|state designs?|quantum designs|2-designs|3-design|toric designs|projective toric)\w*\b"),
        (3, r"\b(pseudorandom|pseudo-random|pseudoentangle|pseudo-entangle|random unitar|haar random|haar measure|scrambl)\w*\b"),
        (3, r"\b(random (quantum )?circuits?|random pauli rotations|random local gates|anti-?concentrat)\w*\b"),
        (2, r"\b(unitary t-group|twisted unitary|clifford commutant|epsilon-nets)\w*\b"),
        (2, r"\b(random)\w*\b.*\b(unitaries|circuits|matrices)"),
        (1, r"\b(randomness|random)\w*\b"),
    ],
    "quantum_advantage_sampling": [
        (3, r"\b(quantum supremacy|boson ?sampling|gaussian boson sampling|random circuit sampling|iqp|sampling shallow circuits|quantum computational advantage|verifiable quantum advantage|criterion for quantum advantage|interactive quantum advantage|quantum advantage from)\w*\b"),
        (3, r"\b(shallow (quantum )?circuits?)\w*\b.*\b(advantage|sampling|simulat|classical)|\b(quantum advantage|advantage)\w*\b.*\bshallow\b"),
        (2, r"\b(quantum advantage|advantage of quantum|computational advantage|distributed quantum advantage)\w*\b"),
        (2, r"\b(output probabilit|marginals|peaked shallow)\w*\b"),
        (1, r"\bsampling\b"),
    ],
    "classical_simulation": [
        (3, r"\b(classical(ly)? simulat|classical algorithm|dequantiz|classically simulable|weak to strong simulation|simulation cost)\w*\b"),
        (3, r"\b(stabilizer rank|decision diagram|treewidth|tensor[- ]network contraction|matchgate|free fermion|fermionic linear optics|non-gaussian fermionic circuits|clifford circuits)\w*\b"),
        (2, r"\b(efficient (classical|approximation)|polynomial-time classical|quasi-polynomial time approximation)\w*\b"),
        (2, r"\bsimulat(e|ing|ion|able|ability)\w*\b.*\b(classical|clifford|circuits)"),
    ],
    "tensor_networks_area_laws": [
        (3, r"\b(tensor network|matrix product (state|operator|densit|algebra|unitar)|\bmps\b|\bpeps\b|dmrg|density matrix renormalisation|density matrix renormalization|string-net|area law)\w*\b"),
        (3, r"\b(renormalization group|renormalisation group)\w*\b"),
        (2, r"\b(canonical form|tree tensor network|entanglement entropy|entanglement spread|entropy scaling law|entanglement structure)\w*\b"),
        (2, r"\b(clustering|exponential (decay|clustering))\w*\b.*\b(mutual information|entanglement|correlations)"),
        (1, r"\b(area law|1d|one dimension)\w*\b"),
    ],
    "topological_order_phases": [
        (3, r"\b(topological (order|phase|quantum computation|defect|entanglement entropy|stabilizer models)|anyon|fracton|semion|turaev-viro|fibonacci|string-net|chiral central charge|cellular automat|phases? of matter|symmetry[- ]breaking|landau paradigm|quantum spin glass order|many-body localiz)\w*\b"),
        (3, r"\b(gauging|dualit(y|ies)|morita equivalent|conformal field theor|\bcft\b)\w*\b"),
        (2, r"\b(topological|phase classification|stable phases of quantum matter|recognizing phases)\w*\b"),
        (2, r"\b(dynamical lie algebra|solvable spin model|exotic highly entangled ground states)\w*\b"),
    ],
    "thermal_gibbs_mixing": [
        (3, r"\b(gibbs (state|sampl|preserving)|thermal state|thermalizat|thermalize|eigenstate thermalization|\beth\b|partition function|free energy|davies generator|metropolis|glauber|rapid mixing|rapidly mixing|slow mixing|mixing time|quantum markov chain|markov chains?)\w*\b"),
        (3, r"\b(finite temperature|high[- ]temperature|nonzero temperature|all temperatures|arbitrary temperatures|any temperature|infinite temperature)\w*\b"),
        (2, r"\b(equilibrium states|thermal(ly)?|temperature|qsamples?|quantum monte carlo)\w*\b"),
        (2, r"\b(spectral gap implies rapid mixing|entropic convergence|dobrushin)\w*\b"),
        (1, r"\b(mixing|sampling)\w*\b"),
    ],
    "open_systems_dynamics": [
        (3, r"\b(lindblad|open quantum system|dissipat|decoherence|noise channel|markovian noise|non-markovian|quantum channel(s)? (zoo|estimation)|dynamical semigroup)\w*\b"),
        (3, r"\b(lieb-robinson|light cone|speed limit|quantum speed limits?|scrambling|chaos|ergodicity|operator space)\w*\b"),
        (2, r"\b(dynamics|time evolution|real-time evolution|quantum dynamics|unitary dynamics|floquet)\w*\b"),
        (2, r"\b(relative entropy decay|complete order implies|decay rate|contraction coefficient)\w*\b"),
        (1, r"\b(noise|noisy)\w*\b"),
    ],
    "entanglement_theory": [
        (3, r"\b(entanglement (theory|cost|distillation|dilution|manipulation|measures?|purification|conversion|monogamy|embezzle|sharing|spread|of subspaces)|embezzl|monogamy|\blocc\b|entangleability|epr[- ]pairs?|bound entanglement|ppt|separab)\w*\b"),
        (3, r"\b(entanglement)\w*\b.*\b(irreversib|asymptotic|catalytic|single copy|von neumann algebras|computational)"),
        (2, r"\b(entangl)"),
        (2, r"\b(quantum marginal problem|reduced states|partial trace|schmidt rank)\w*\b"),
        (1, r"\b(multipartite|bipartite)\w*\b"),
        (1, r"\b(purification|distillation)\w*\b"),
    ],
    "magic_nonstabilizerness": [
        (3, r"\b(magic|nonstabilizer|non-stabilizer|wigner negativity|stabilizer rank|t[- ]gates?|contextuality in variational)\w*\b"),
        (3, r"\b(stabilizer (state|formalism|group|learning|bootstrapping)|clifford commutant|magic hierarchy|low magic)\w*\b"),
        (2, r"\b(beyond cliffords|non-clifford|transversal ccz|t-count)\w*\b"),
    ],
    "resource_theories_thermo": [
        (3, r"\b(resource theor|resource purification|resource cost|catalytic|catalyst|quantum coherence|resource theory of (coherence|asymmetry)|asymmetry|second law|wigner-araki-yanase|quantum thermodynamic|work extraction|gibbs paradox|fluctuation theorem)\w*\b"),
        (3, r"\b(quantum resources|reversibility of quantum resources|generalised quantum stein|generalized quantum stein)\w*\b"),
        (2, r"\b(irreversibilit|trade-?off structure|tradeoff relations|majorization|submajorization|dichotomies)\w*\b"),
        (2, r"\b(resource|resources)\w*\b"),
    ],
    "shannon_theory_channels": [
        (3, r"\b(channel capacit|quantum capacit|private capacit|classical communication over quantum|channel coding|coding theorem|superadditiv|additivity|decoupling|channel simulation|resolvability|reliability function|holevo|strong converse|meta converse|network quantum shannon|quantum shannon theor|joint typicality|rate-distance)\w*\b"),
        (3, r"\b(information transmission|communication rates)\w*\b"),
        (1, r"\btransmission\w*\b"),
        (2, r"\b(capacit(y|ies)|channels?)\w*\b.*\b(quantum|bosonic|dephasing|adversarial|classical)"),
        (2, r"\b(one-shot|second-order rate|error exponent|converse exponent|achievability)\w*\b"),
        (1, r"\b(channel|channels)\w*\b"),
    ],
    "entropy_divergences_hypothesis": [
        (3, r"\b(r(e|é)nyi|divergence|entropy inequalit|strong subadditivity|entropic inequalit|hypothesis testing|stein'?s lemma|continuity bound|entropy cone|quantum entrop|von neumann entropy|relative entropy|umlaut information|mutual information|asymptotic equipartition|distinguishability|trace inequalit|wasserstein|optimal transport|central limit theorem)\w*\b"),
        (3, r"\b(pinsker|f-divergence|fidelity estimation|quantum entropies)\w*\b"),
        (2, r"\b(entrop|divergences?)\w*\b"),
        (2, r"\b(uncertainty (relation|principle)|inequalit)"),
        (1, r"\b(bounds?|estimat)"),
    ],
    "foundations_causality": [
        (3, r"\b(indefinite causal order|causal (network|model|decomposition)|quantum foundations|wigner'?s friend|firewall|interference phenomena|essence of quantum theory|complex numbers|jordan structure|self-duality|axiomatic|operational approach|generalized probabilistic|emergent classicality|latent time correlations|preparation games|quantum theory needs)\w*\b"),
        (2, r"\b(causal|causality|foundations)\w*\b"),
        (2, r"\b(interventions|commuting operations factorise|quasi-quantum states)\w*\b"),
    ],
    "holography_black_holes": [
        (3, r"\b(ads/cft|holograph|black hole|bekenstein|firewall|the ghost in the radiation|horizon)\w*\b"),
    ],
    "metrology_sensing": [
        (3, r"\b(metrolog|(?<!compressed )sensing|heisenberg[- ]limited|heisenberg limit|parameter estimation|quantum sensor|clock)\w*\b"),
        (2, r"\b(estimation)\w*\b.*\b(channel|precision|finite-sample)|\buncertainty relation\b.*\bmetrolog"),
    ],
    "continuous_variable_bosonic": [
        (3, r"\b(bosonic|continuous[- ]variable|continuous variables|\bgkp\b|gaussian state|gaussian channel|oscillator|photonic|linear optics|squeez)\w*\b"),
        (2, r"\b(bosons?|gaussian)\w*\b"),
    ],
    "nisq_vqa_benchmarking": [
        (3, r"\b(variational quantum|\bvqe\b|\bvqa\b|\bvqas\b|barren plateau|error mitigation|randomized benchmarking|randomised benchmarking|noisy intermediate|\bnisq\b|parametrized quantum circuit|quantum neural network|quantum convolutional neural)\w*\b"),
        (3, r"\b(benchmark|gate set (tomography|pauli noise)|noise characteriz|calibrat)\w*\b"),
        (2, r"\b(noisy quantum devices|near-term|circuit knitting|invariants of quantum programs)\w*\b"),
        (2, r"\b(experimental demonstration|demonstrated with|logical quantum processor|neutral atom|atom arrays|beyond break-even)\w*\b"),
    ],
}

COMPILED = {
    topic: [(w, re.compile(p, re.I)) for w, p in rules]
    for topic, rules in TAXONOMY.items()
}

TOPIC_LABELS = {
    "qec_codes": "Error-correcting codes (qLDPC, surface/topological codes, decoders)",
    "fault_tolerance": "Fault tolerance, magic-state distillation, logical architectures",
    "hamiltonian_complexity": "Hamiltonian complexity (local Hamiltonian, QMA-hardness, qMaxCut)",
    "quantum_simulation_algorithms": "Hamiltonian simulation & quantum simulation algorithms",
    "quantum_algorithms_optimization": "Quantum algorithms & optimisation",
    "query_complexity": "Query/oracle complexity & property testing",
    "communication_distributed": "Communication complexity & distributed quantum computing",
    "complexity_classes_proofs": "Complexity classes, interactive proofs, state/unitary synthesis",
    "postquantum_crypto": "Post-quantum cryptography & cryptanalysis",
    "quantum_crypto_primitives": "Quantum cryptographic primitives (money, unclonable, commitments)",
    "qkd_device_independent": "QKD, device-independent protocols, randomness",
    "nonlocality_selftesting": "Nonlocality, nonlocal games, self-testing, MIP*",
    "learning_tomography": "Learning theory, tomography, shadows, Hamiltonian learning",
    "pseudorandomness_designs": "Pseudorandomness, unitary designs, random circuits",
    "quantum_advantage_sampling": "Quantum advantage & sampling-based supremacy",
    "classical_simulation": "Classical simulation & dequantisation",
    "tensor_networks_area_laws": "Tensor networks, MPS/MPO, area laws",
    "topological_order_phases": "Topological order & phases of matter",
    "thermal_gibbs_mixing": "Gibbs states, thermalisation, mixing & samplers",
    "open_systems_dynamics": "Open systems, dynamics, Lieb-Robinson, scrambling",
    "entanglement_theory": "Entanglement theory (measures, distillation, monogamy)",
    "magic_nonstabilizerness": "Magic / nonstabilizerness & stabilizer formalism",
    "resource_theories_thermo": "Resource theories, catalysis, thermodynamics",
    "shannon_theory_channels": "Quantum Shannon theory & channel capacities",
    "entropy_divergences_hypothesis": "Entropies, divergences, hypothesis testing",
    "foundations_causality": "Foundations, causality, indefinite causal order",
    "holography_black_holes": "Holography, black holes, quantum gravity",
    "metrology_sensing": "Metrology & sensing",
    "continuous_variable_bosonic": "Continuous-variable & bosonic systems",
    "nisq_vqa_benchmarking": "NISQ, variational algorithms, benchmarking, experiments",
}

assert set(TOPIC_LABELS) == set(TAXONOMY)


# --------------------------------------------------------------------------
def load_talks():
    talks = []
    seen_years = {}
    for root in DATA_ROOTS:
        for path in sorted(glob.glob(os.path.join(root, "qip_*.json"))):
            with open(path) as fh:
                blob = json.load(fh)
            year = int(blob["year"])
            if year in seen_years:
                raise SystemExit(
                    f"duplicate data for {year}: {path} and {seen_years[year]}"
                )
            seen_years[year] = path
            for t in blob["talks"]:
                t = dict(t)
                t["year"] = year
                t["_source"] = os.path.relpath(path, REPO)
                talks.append(t)
    missing = [y for y in YEARS if y not in seen_years]
    return talks, seen_years, missing


def score_title(title):
    """Return {topic: score} for all topics with a non-zero score."""
    scores = {}
    for topic, rules in COMPILED.items():
        s = 0.0
        for w, rx in rules:
            if rx.search(title):
                s += w
        if s:
            scores[topic] = s
    return scores


def rule_classify(title):
    scores = score_title(title)
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    keep = [t for t, s in ranked if s >= SCORE_MIN][:MAX_TOPICS]
    return keep, ranked


def key_of(talk):
    return f"{talk['year']}||{talk['title'].strip()}"


def load_manual():
    if not os.path.exists(MANUAL_PATH):
        return {}
    with open(MANUAL_PATH) as fh:
        blob = json.load(fh)
    return blob.get("assignments", {})


def classify_all():
    talks, sources, missing = load_talks()
    manual = load_manual()

    research, dropped_type = [], 0
    for t in talks:
        if NON_RESEARCH_TYPE.search(t.get("type") or ""):
            dropped_type += 1
            continue
        research.append(t)

    records, excluded, unclassified = [], [], []
    manual_used = set()
    for t in research:
        k = key_of(t)
        auto, ranked = rule_classify(t["title"])
        if k in manual:
            manual_used.add(k)
            topics = list(manual[k])
            src = "manual"
        else:
            topics = auto
            src = "rules"
        if topics == ["__exclude__"]:
            excluded.append(t)
            continue
        topics = [x for x in topics if x != "__exclude__"][:MAX_TOPICS]
        for x in topics:
            if x not in TAXONOMY:
                raise SystemExit(f"unknown topic {x!r} for {k}")
        if not topics:
            unclassified.append((t, ranked))
        records.append(
            {
                "year": t["year"],
                "title": t["title"],
                "type": t.get("type"),
                "topics": topics,
                "assigned_by": src,
                "top_scores": [[a, b] for a, b in ranked[:4]],
            }
        )
    stale = sorted(set(manual) - manual_used)
    return {
        "records": records,
        "excluded": excluded,
        "unclassified": unclassified,
        "sources": sources,
        "missing_years": missing,
        "dropped_non_research": dropped_type,
        "stale_manual_keys": stale,
    }


# --------------------------------------------------------------------------
def linreg_slope(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    if den == 0:
        return 0.0
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den


def build_trends(res):
    recs = res["records"]
    totals = {y: 0 for y in YEARS}
    for r in recs:
        totals[r["year"]] += 1

    counts = {t: {y: 0 for y in YEARS} for t in TAXONOMY}
    for r in recs:
        for t in r["topics"]:
            counts[t][r["year"]] += 1

    BASE = [2021, 2022, 2023]
    RECENT = [2025, 2026]
    out_topics = {}
    for t in TAXONOMY:
        shares = {y: (counts[t][y] / totals[y] if totals[y] else 0.0) for y in YEARS}
        base_n = sum(counts[t][y] for y in BASE)
        base_d = sum(totals[y] for y in BASE)
        rec_n = sum(counts[t][y] for y in RECENT)
        rec_d = sum(totals[y] for y in RECENT)
        base_share = base_n / base_d
        rec_share = rec_n / rec_d
        slope = linreg_slope(YEARS, [shares[y] * 100 for y in YEARS])  # pp / year
        # Laplace-smoothed ratio: avoids div-by-zero and tames tiny denominators.
        ratio = (rec_share + 0.005) / (base_share + 0.005)
        emerging = (
            base_share < 0.03
            and rec_share >= 0.035
            and rec_n >= 8
            and ratio >= 1.8
        )
        declining = (
            base_share >= 0.03
            and ratio <= 0.6
            and base_n >= 8
        )
        mean_share = sum(shares[y] for y in YEARS) / len(YEARS)
        # "Stable giant" = consistently large every year and going nowhere fast.
        stable_giant = (
            mean_share >= 0.05
            and abs(slope) <= 0.5
            and min(counts[t][y] for y in YEARS) >= 3
        )
        out_topics[t] = {
            "label": TOPIC_LABELS[t],
            "counts": {str(y): counts[t][y] for y in YEARS},
            "shares": {str(y): round(shares[y], 5) for y in YEARS},
            "shares_pct": {str(y): round(100 * shares[y], 2) for y in YEARS},
            "total_count": sum(counts[t].values()),
            "mean_share_pct": round(100 * mean_share, 2),
            "base_2021_2023": {
                "count": base_n,
                "denominator": base_d,
                "share_pct": round(100 * base_share, 2),
            },
            "recent_2025_2026": {
                "count": rec_n,
                "denominator": rec_d,
                "share_pct": round(100 * rec_share, 2),
            },
            "ratio_recent_over_base": round(ratio, 3),
            "slope_pp_per_year": round(slope, 3),
            "delta_pp": round(100 * (rec_share - base_share), 2),
            "emerging": bool(emerging),
            "declining": bool(declining),
            "stable_giant": bool(stable_giant),
        }

    n_multi = sum(1 for r in recs if len(r["topics"]) == 2)
    n_zero = sum(1 for r in recs if not r["topics"])
    return {
        "meta": {
            "generated_by": "campaign/analysis/classify.py",
            "years": YEARS,
            "sources": {str(y): os.path.relpath(p, REPO) for y, p in res["sources"].items()},
            "missing_years": res["missing_years"],
            "talks_per_year": {str(y): totals[y] for y in YEARS},
            "n_talks_total": sum(totals.values()),
            "dropped_non_research_programme_items": res["dropped_non_research"],
            "dropped_non_technical_talks": len(res["excluded"]),
            "n_assigned_two_topics": n_multi,
            "n_unclassified": n_zero,
            "pct_unclassified": round(100 * n_zero / max(1, len(recs)), 2),
            "n_manual_assignments_used": sum(
                1 for r in recs if r["assigned_by"] == "manual"
            ),
            "stale_manual_keys": res["stale_manual_keys"],
            "score_min": SCORE_MIN,
            "max_topics_per_talk": MAX_TOPICS,
            "caveat": (
                "~110-165 talks/year; a single talk is 0.6-0.9pp, so year-to-year "
                "share moves under ~3pp are within binomial noise "
                "(sd of a 10% share on n=130 is 2.6pp)."
            ),
        },
        "topics": out_topics,
    }


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--review", action="store_true",
                    help="print unclassified/ambiguous talks and exit")
    args = ap.parse_args()

    res = classify_all()

    if args.review:
        print(f"# unclassified: {len(res['unclassified'])}")
        for t, ranked in res["unclassified"]:
            print(f"{t['year']} | {t['title']}")
            print(f"        scores={ranked[:3]}")
        if res["stale_manual_keys"]:
            print("\n# stale manual keys (no matching talk):")
            for k in res["stale_manual_keys"]:
                print("  ", k)
        return

    trends = build_trends(res)
    with open(OUT_JSON, "w") as fh:
        json.dump(trends, fh, indent=2)

    with open(os.path.join(HERE, "talk_topics.json"), "w") as fh:
        json.dump({"talks": res["records"]}, fh, indent=2)

    m = trends["meta"]
    print(f"talks classified : {sum(m['talks_per_year'].values())}")
    print(f"per year         : {m['talks_per_year']}")
    print(f"unclassified     : {m['n_unclassified']} ({m['pct_unclassified']}%)")
    print(f"two-topic talks  : {m['n_assigned_two_topics']}")
    print(f"manual overrides : {m['n_manual_assignments_used']}")
    if m["stale_manual_keys"]:
        print(f"STALE manual keys: {len(m['stale_manual_keys'])}", file=sys.stderr)
    print(f"wrote {OUT_JSON}")


if __name__ == "__main__":
    main()
