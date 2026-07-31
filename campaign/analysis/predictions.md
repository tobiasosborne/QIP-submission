# QIP 2027 topic forecast — ranked candidate targets

Inputs: [`campaign/analysis/topic_trends.md`](../campaign/analysis/topic_trends.md) +
[`topic_trends.json`](../campaign/analysis/topic_trends.json) (765 talks, 2021–2026),
[`analysis/hindcast.md`](hindcast.md), [`data/scirate/top_2025.json`](../data/scirate/top_2025.json),
[`data/scirate/top_2026ytd.json`](../data/scirate/top_2026ytd.json),
[`campaign/data/community/signals.md`](../campaign/data/community/signals.md),
[`data/qip2027.json`](../data/qip2027.json).
SciRate topic assignments produced here by [`classify_scirate.py`](classify_scirate.py) →
[`scirate_topic_assignments.json`](scirate_topic_assignments.json).

**Purpose:** pick the areas where phase 2 should mine for a concrete, ~10-page, settleable open
problem for a QIP 2027 submission (deadline **5 Oct 2026**, Singapore, 22–26 Feb 2027).

---

## 0. Read this first: two of the five signals are much weaker than the brief assumed

> **SUPERSEDED IN PART — see [§6 Validation outcome (v2)](#6-validation-outcome-v2--added-after-the-hindcast-was-actually-run).**
> Claim (i) below is **withdrawn**: the hindcast has since been run on real data and the SciRate
> predictor is *validated* (SciRate top-25 of 2023 → 40% became QIP 2024 talks, 4.0× enrichment,
> p = 7.9×10⁻⁵). Claim (ii) stands unchanged and is now the sole reason the weight stays at 0.10.
> An OpenAlex citation proxy was also tested as a substitute and **refuted** (1.3% at K=100 pooled
> over three years). Net effect on the weights and the ranking below: **none**.

**(i) The SciRate predictor is unvalidated. It is not "hindcast-validated".**
[`hindcast.md`](hindcast.md) is unambiguous: *"the hypothesis could not be tested"* — 0 of 3
requested (SciRate year *N* → QIP *N*+1) pairs had data on both sides. `top_2024.json` and
`top_2025.json` contain **0 papers** (scirate.com robots.txt names and disallows `ClaudeBot`;
`/top` has never been captured by the Wayback Machine; the collectors correctly declined to evade
the block). So there is **no measured enrichment factor** to weight SciRate momentum by. Worse,
the hindcast produced a *noise floor*: the brief's own fuzzy-match rule manufactured 5–8 spurious
"hits" per pair on **impossible lags**, i.e. a fake ~12–20% hit rate and a fake ~1.5× enrichment
out of data where no signal can exist.

**(ii) `top_2026ytd.json` is not a top-scited year-to-date ranking.**
Its two sources are single Wayback snapshots of the *recent* quant-ph listing (2026-02-06 and
2026-04-02). Every one of its 66 papers is from arXiv month 2602 (41) or 2604 (25); scite counts
run 55 down to 1, and 27 papers have ≤2 scites. It is two ~one-week slices of new-paper attention,
not a year's momentum. Its composition is also visibly *not* the QIP submission pool: 8 metrology,
7 foundations, 8 NISQ/hardware, 5 QKD papers — categories that carry 0.3–1.6% of recent QIP
programmes. `top_2025.json` is empty, so a 2025→2026 momentum *delta* cannot be computed at all.

**Consequence for the scoring below:** component (b) is given weight **0.10**, not the ~0.30 the
brief's framing implies, and it is read qualitatively — the top-10 band (ranks 1–10, 266 of the 438
total scites) is the only part of the list dense enough in QIP-type theory to be worth reading.
Components (a), (d), (e) carry the weight. Anywhere the SciRate column disagrees with the talk
trend, **believe the talk trend.**

### Weights

| component | weight | source | reliability |
|---|---:|---|---|
| (a) trend slope / ratio in QIP talk data | 0.25 | `topic_trends.json`, 765 talks | good (binomial noise ≈3pp/yr) |
| (b) SciRate momentum 2025–2026 | 0.10 | `top_2026ytd.json` only | **poor** — see §0, §6 (weight re-confirmed at 0.10 after validation) |
| (c) community / workshop buzz | 0.20 | `signals.md` | medium (leading indicator, small n) |
| (d) PC alignment | 0.20 | `qip2027.json` | medium — only the chair is known |
| (e) submission fit (10-page settleability) | 0.25 | judgement | n/a — this is the campaign constraint |

### PC alignment: what is actually known

QIP 2027 has published **exactly one** PC name: **Omar Fawzi** (ENS Lyon / Inria QInfo), stated
areas *"quantum information theory with emphasis on algorithmic questions — quantum Shannon theory
/ quantum algorithms"*. No PC members, no invited speakers, **no CFP** (all
`call-for-submissions` URLs 404). Column (d) therefore leans on: the chair's own areas; the
Singapore local chair **Marco Tomamichel** (entropies, hypothesis testing); and the Steering
Committee as a weak prior on house taste — Datta and Beigi (entropies/Shannon), Marvian (symmetry
& resource theories), Irani (Hamiltonian complexity), Acín/Ambainis/Chiribella, Pérez-García.
The Steering Committee does **not** select papers; treat (d) as a soft prior, not a rule.
A single-chair PC with a Shannon-theory/algorithms background is the single most actionable PC
fact available, and it is why the entropy/Shannon cluster scores far above its trend line.

### SciRate 2026 composition by topic (all 66 papers, my classification)

| topic | papers | in top-25 | in top-10 | scite-weighted | % of 438 scites |
|---|---:|---:|---:|---:|---:|
| classical simulation | 4 | 2 | 2 | 105 | 24.0% |
| learning / tomography | 5 | 3 | 3 | 85 | 19.4% |
| magic / nonstabilizerness | 3 | 3 | 2 | 70 | 16.0% |
| metrology & sensing | 8 | 2 | 2 | 69 | 15.8% |
| error-correcting codes | 3 | 3 | 1 | 64 | 14.6% |
| continuous-variable / bosonic | 6 | 4 | 2 | 55 | 12.6% |
| open systems & dynamics | 8 | 2 | 2 | 47 | 10.7% |
| Hamiltonian/quantum simulation algs | 5 | 4 | 1 | 39 | 8.9% |
| NISQ / VQA / benchmarking | 8 | 3 | 1 | 37 | 8.4% |
| quantum algorithms & optimisation | 5 | 3 | 1 | 36 | 8.2% |
| entropies / divergences | 5 | 3 | 1 | 32 | 7.3% |
| Gibbs / thermalisation / mixing | 3 | 2 | 1 | 29 | 6.6% |
| fault tolerance | 3 | 3 | 1 | 24 | 5.5% |
| (…22 further topics, ≤19 scites each; **query complexity, complexity classes, crypto primitives, post-quantum crypto and quantum advantage each score exactly 0**) |

Caveat: the 24% for "classical simulation" is two papers — `2604.01059` (Tsim, a QEC simulator,
also tagged qec_codes) and `2602.05425` (matchgate synthesis, also tagged magic). Do **not** read
it as a revival of dequantisation, which is the sharpest decliner in the talk data
(5.8% → 2.5%, ratio 0.48).

---

## 1. Ranked table

Score = 0.25a + 0.10b + 0.20c + 0.20d + 0.25e, all components 0–10.
"recent%" = share of QIP 2025+2026 talks; "ratio" = recent/base with Laplace smoothing.

| # | topic | recent% | ratio | slope | a | b | c | d | e | **score** | eligible |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 1 | **Error-correcting codes (qLDPC, decoders, code parameters)** | 12.1 | 1.76 | +1.20 | 8.5 | 8.0 | 9.0 | 7.5 | 8.5 | **8.35** | yes |
| 2 | **Learning theory, shadow tomography, Hamiltonian/Lindbladian learning** | 12.7 | 1.43 | +1.32 | 8.0 | 9.5 | 7.5 | 6.5 | 8.5 | **7.88** | yes |
| 3 | **Magic / nonstabilizerness & stabilizer formalism** | 5.3 | 2.49 | +0.76 | 8.5 | 8.5 | 6.5 | 6.0 | 9.5 | **7.85** | yes |
| 4 | **Fault tolerance, magic-state distillation, logical architectures** | 9.6 | 3.14 | +1.39 | 9.5 | 6.0 | 9.5 | 6.5 | 6.5 | **7.80** | yes |
| 5 | **Quantum Shannon theory & channel capacities** | 3.4 | 1.49 | +0.52 | 6.5 | 5.0 | 7.5 | 9.5 | 8.5 | **7.65** | yes |
| 6 | **Gibbs states, thermalisation, mixing times & samplers** | 5.6 | 1.37 | +0.54 | 6.5 | 6.5 | 8.0 | 6.5 | 9.0 | **7.43** | yes |
| 7 | **Entropies, divergences, hypothesis testing** | 5.0 | 0.87 | +0.09 | 4.5 | 6.0 | 6.5 | 9.5 | 9.5 | **7.30** | yes |
| 8 | **Open systems, Lieb–Robinson bounds, scrambling** | 4.7 | 1.60 | +0.52 | 6.5 | 7.0 | 6.5 | 5.5 | 9.5 | **7.10** | yes |
| 9 | **Decoding-based quantum algorithms (DQI) & optimisation** | 9.6 | 0.67 | −0.94 | 4.0 | 6.0 | 6.5 | 8.0 | 8.0 | **6.50** | yes |
| 10 | **Pseudorandomness, unitary designs, random circuits** | 6.8 | 1.65 | +0.56 | 6.0 | 2.5 | 6.0 | 6.0 | 9.0 | **6.40** | yes |
| 11 | **Compiled nonlocal games & self-testing** | 5.3 | 1.02 | −0.07 | 5.0 | 2.0 | 6.5 | 6.5 | 8.5 | **6.18** | yes |
| 12 | **Hamiltonian complexity minus qPCP (qMaxCut approximation)** | 4.7 | 0.82 | −0.23 | 4.0 | 3.0 | 6.5 | 6.5 | 9.0 | **6.15** | yes |
| — | *Quantum PCP conjecture* | (4.7 / 6.5)† | 0.82 / 0.67 | −0.23 / −0.36 | 4.5 | 3.0 | 9.5 | 6.5 | 1.0 | *4.88* | **INELIGIBLE** |
| — | *Famous big problems (QMA vs QCMA, MIP\*/Connes, Holevo additivity)* | 6.5 | 0.67 | −0.36 | 4.0 | 0.0 | 9.0 | 7.0 | 0.5 | *4.33* | **INELIGIBLE** |
| — | *NPT bound entanglement* | 6.2‡ | 1.07 | +0.05 | 5.0 | 0.7 | 3.0 | 5.5 | 1.0 | *3.27* | **INELIGIBLE** |
| — | *SIC-POVMs* | ~0 | n/a | n/a | 1.0 | 0.0 | 1.5 | 3.0 | 1.5 | *1.53* | **INELIGIBLE** |


† qPCP straddles `hamiltonian_complexity` (4.66%) and `complexity_classes_proofs` (6.52%).
‡ trend shown is the whole `entanglement_theory` topic (a flat giant); NPT bound entanglement
itself is a sub-thread with no separately measurable share.

Scores for the four excluded rows are the counterfactual scores they *would* have earned, shown so
the ranking stays interpretable — they are **not** targets. Note that qPCP would have placed 13th
even before exclusion: enormous buzz (the Simons "A Quantum Sprint" programme, Mar–Aug 2027, names
"quantum complexity and the quantum PCP conjecture" as an explicit topic) but a fit score of 1
because nothing about it is settleable in 10 pages.

---

## 2. Rationale per topic

### 1. Error-correcting codes (qLDPC, decoders, code parameters) — 8.35, eligible

Second-strongest trend in the talk data: 6.7% → 12.1% of the programme (ratio 1.76, slope
+1.20pp/yr), 39 talks across 2025–26, and unlike fault tolerance it did not spike from nothing —
it grew from an already-substantial 8 talks in 2021. The SciRate slice puts a QEC paper at rank 1
(`2604.01059`, Tsim, 55 scites — the single most-scited paper in the file) plus `2604.01040`
(geometry-induced correlated noise in qLDPC syndrome extraction) and `2602.04921` (scalable
testing of QEC), 64 scites / 14.6% in total. Buzz is the strongest of any topic in `signals.md`:
Simons "A Quantum Sprint" (Mar–Aug 2027) has **Nikolas Breuckmann** as an organizer, QuSoft is
running a whole research semester on "Quantum Algorithms and Quantum Error Correction", and the
quantumcomputing.stackexchange hot-questions feed is a solid cluster of qLDPC-decoding
practitioner questions (parallel Pauli-product measurements on qLDPC codes, hypergraph-addition
decoding, Stim/PyMatching thresholds). PC alignment is real rather than assumed: Fawzi's own
research line includes qLDPC codes and decoding, and QIP 2026 ran a dedicated QEC topic chair
(Delfosse). Fit is high because the area is *made of* improvable constants — distance/rate/locality
tradeoffs, soundness parameters, decoder threshold and overhead constants — though it is also the
most crowded field on this list, so phase 2 must hunt for the small structural question, not the
next code family.

### 2. Learning theory, shadow tomography, Hamiltonian/Lindbladian learning — 7.88, eligible

The **largest topic by volume** in the recent window: 12.7% of 2025–26 talks (41 talks), risen
monotonically from 4.8% in 2021 (slope +1.32pp/yr, the second-steepest). It also dominates the
readable part of the SciRate list: three of the top seven papers — `2602.04952` (instance-optimal
high-precision shadow tomography, 43 scites, rank 3), `2604.01197` (learning and generating mixed
states from shallow channel circuits, 24, rank 4), `2602.05058` (learning fermionic linear optics
with Heisenberg scaling, 16, rank 7) — 85 scites, 19.4% of the file's total. Buzz is broad but
diffuse: IPAM's "Frontiers of Quantum Advantage" long programme carries quantum learning as one of
three named streams (with **Sitan Chen** organizing), Perimeter's Physics of Quantum Information II
listed "physics of machine learning / learning of quantum states", and QIP 2026 gave the area its
own topic chair (Robert Huang). The ratio (1.43) is the honest caveat — this is a growing giant,
not an emergence, so a submission here competes with the largest, best-staffed field at the
conference. Fit is nonetheless excellent: sample- and copy-complexity constants, instance-optimal
vs minimax gaps, and Heisenberg-scaling prefactors are exactly the "improve the constant"
genre the campaign wants.

### 3. Magic / nonstabilizerness & stabilizer formalism — 7.85, eligible

One of only two topics the trend analysis flags as genuinely **emerging**: 1–3 talks a year through
2024, then 8 and 9 (1.8% → 5.3%, ratio 2.49, slope +0.76) — magic-state cultivation, the Clifford
commutant, tolerant stabilizer testing, long-range nonstabilizerness. The SciRate slice is
disproportionately magic-flavoured at the very top: rank 2 is `2602.05425` (matchgate synthesis via
Clifford matchgates and *T* gates, 45 scites) and rank 6 is `2604.00766` (**Lower Bounds on Coherent
State Rank**, 19 scites) — the latter is literally a bosonic transplant of the stabilizer-rank
question, and the hindcast independently flagged it as near-matching QIP 2022's "Lower Bounds on
Stabilizer Rank" (token-set 0.756, jaccard 0.500), i.e. the same question recurring across five
years and two settings. Buzz is decent rather than loud: magic-state distillation shows up in the
stackexchange cluster (15-to-1 protocol specifics), and Marvian on the Steering Committee is the
natural resource-theory prior. Fit is the best on the whole list (9.5): stabilizer rank and extent
bounds, magic-monotone constants, tolerant-testing query counts and Clifford-commutant structure
are all small, self-contained, constant-improving questions with a live audience.

### 4. Fault tolerance, magic-state distillation, logical architectures — 7.80, eligible

**The single clearest signal in the entire talk dataset**: 6/1/2/4 talks in 2021–2024, then 15 and
16 in 2025–2026 — 2.7% → 9.6%, a 3.14× jump far outside binomial noise, and the largest slope
(+1.39pp/yr). Buzz matches: Simons "A Quantum Sprint" lists "fault tolerance and fault-tolerant
architectures" first among its topics and runs a dedicated FT-architectures workshop; the June 2026
Simons "Quantum Architecture and Fault Tolerance" workshop was explicitly about "crystallizing open
challenges"; IPAM's 2028 long programme is built around "bridging quantum error correction and
early fault-tolerant algorithms"; and Aaronson's July 2026 post ("NISQ and quantum supremacy did
not fail") argues the field's target has moved wholesale to fault-tolerant advantage. What holds it
to fourth is (b) and (e), not (a) or (c): only 3 SciRate papers / 24 scites, and much of the
literature is architecture and numerics — threshold simulations, resource-estimate spreadsheets —
which is not 10-page-theorem territory. Mine the distillation/cultivation overhead constants and
transversal-gate/code-switching cost bounds, not the architectures. Note the heavy overlap with #1
(the trend doc says so explicitly); treat #1 and #4 as one mining sweep with two exits.

### 5. Quantum Shannon theory & channel capacities — 7.65, eligible

This is the **PC-alignment play**, and it is the one place where a modest trend is worth
overriding. Fawzi's stated research area is, verbatim, "quantum Shannon theory"; the Singapore
general chair Tomamichel and Steering members Datta and Beigi are all one-shot/asymptotic
information theorists. The trend is genuinely positive though fragile — 0 talks in 2021, then
3/4/2/5/6, ratio 1.49, slope +0.52, and the 2021 zero base makes the ratio unstable. Community
evidence is unusually on-the-nose: BIRS workshop **26w5621, "Additivity Problems in Quantum and
Classical Information Theory", 12–17 July 2026** — a five-day meeting convened specifically to find
new methods for non-additivity phenomena, three months before the QIP deadline. SciRate contributes
`2604.01048` (distilling unitary operations: no-go + minimal realization), `2602.05521` (single-shot
distinguishability of noisy channels), `2604.00089` (conclusive identification over noisy channels:
**superactivation** and quantum advantage) — 17 scites, thin but thematically tight. Fit is high
(one-shot converse constants, second-order rates, superactivation parameter regimes) with one
explicit carve-out: the *additivity of Holevo capacity* itself is a famous big problem and is out;
the improvable constants orbiting it are in.

### 6. Gibbs states, thermalisation, mixing times & samplers — 7.43, eligible

Steady rise: 3.9% → 5.6% (ratio 1.37, slope +0.54), with 11 talks in 2026 — its best year — and
QIP 2026 titles like "Quantum Spin Chains Thermalize at All Temperatures" and "Efficient and simple
Gibbs sampling state preparation" show the subject has moved from existence results to quantitative
ones. SciRate puts `2604.01192` (Quantum Gibbs Sampling in Infinite Dimensions: generation, **mixing
times**, circuit implementation) at rank 5 with 20 scites, plus `2604.01157` and `2602.05912`
(29 scites total). Buzz is solid across three independent venues: Perimeter's Physics of Quantum
Information II named "thermalization and thermal-state preparation" as a topic, IPAM ran "New
Frontiers in Quantum Algorithms for Open Quantum Systems" (Jan 2026) and has quantum simulation as
an IPAM-2028 stream with **Cambyse Rouzé** — a quantum functional-inequalities specialist — among
the organizers. Fit is 9.0: mixing times, spectral/log-Sobolev constants and Davies-generator gap
bounds are the purest "we improve the constant" area in quantum information, and the technique
transfer (functional inequalities, hypercontractivity, optimal transport) is exactly the
obscure-tool-from-another-field flavour the campaign is after.

### 7. Entropies, divergences, hypothesis testing — 7.30, eligible

Flat on trend (5.8% base → 5.0% recent, ratio 0.87, slope +0.09) but it is a **stable giant** that
has appeared 5–11 times every single year for six years, including 11 talks in 2026 — its second-
best year. It ranks 7th here on the strength of the two components that matter most for this
campaign: PC alignment is the highest of any topic (chair Fawzi, general chair Tomamichel,
Steering's Datta and Beigi — four people whose primary output is entropic inequalities), and fit is
tied-best at 9.5, because the entire literature is parameterised by constants that get improved:
second-order and moderate-deviation terms, Rényi parameter ranges over which a chain rule or data-
processing refinement holds, sharp remainder terms in approximate recoverability. SciRate supplies
`2604.01217` (conditional channel entropy sets fundamental limits on thermodynamic QIP),
`2602.05821` (quantum statistical functions) and `2602.05870` (entropy bounds via hypothesis
testing, applied to two-way key distillation) — 32 scites. The risk is the mirror image of #4: this
is a *safe* topic that will not by itself read as "just about to be hot", so a submission here needs
its hotness imported from the application side (couple it to #3, #6 or #1).

### 8. Open systems, Lieb–Robinson bounds, scrambling — 7.10, eligible

Quiet, real rise: 2.7% → 4.7% (ratio 1.60, slope +0.52), 9 talks in 2026 versus 2–4 per year
through 2024. SciRate gives it 8 papers and 47 scites, including `2604.01197` (rank 4) and
`2602.05343` (high-order dynamical decoupling in the weak-coupling regime, rank 9), plus
`2604.00711` and `2604.00118`. Community support is indirect but consistent — IPAM's open-quantum-
systems algorithms workshop, Perimeter's "quantum dynamics and out-of-equilibrium phases" strand.
The reason it is here at all is fit (9.5): **Lieb–Robinson velocity constants are the canonical
improvable constant of quantum information**, the proofs are short, self-contained and technique-
portable (Wick rotation, complex-analytic bounds, cluster expansions), and improvements are
immediately consumed by #1, #6 and #2. Its weakness is (d): no known PC signal points at it, so it
scores well as a *technique reservoir* for another topic's headline more than as a headline itself.

### 9. Decoding-based quantum algorithms (DQI) & optimisation — 6.50, eligible

The most contrarian pick. The parent topic has the **steepest negative slope in the dataset**
(−0.94pp/yr, 14.6% → 9.6%) — yet it bounced to 19 talks in 2026, tying for the largest topic that
year, so the trend measures a shrinking *share* of a growing conference, not decline. Inside it, one
thread is unambiguously ascending: decoded quantum interferometry. `2604.01022` ("A Factorization
Identity for Twisted Multinomial Coefficients with Application to Pilot States in **Hamiltonian
Decoded Quantum Interferometry**") is in the SciRate file, QIP 2026 accepted a talk with almost
that title, and `2602.05956` (QAOA for integer graph problems, **surpassing SDP for Max-k-Cut**,
15 scites, rank 8) is the same "beat the classical approximation constant" competition from the
variational side. PC alignment is strong — Fawzi's stated emphasis is "algorithmic questions", he
works on SDP relaxations, and DQI's engine is *classical decoding*, his other area — and Simons'
Quantum Sprint names "quantum algorithm design" as a topic. Fit is 8.0: DQI results are literally
approximation-ratio constants against a named classical baseline, on specific code/instance
families. The risk is that this is the most competitive, most-watched claim-space in the field.

### 10. Pseudorandomness, unitary designs, random circuits — 6.40, eligible

Ratio 1.65 and slope +0.56 look good, but the trend doc's own warning applies: the rise is driven
almost entirely by 2025's 15 talks, which fell back to 7 in 2026 — this is the weakest "rising"
signal in the table, and I would not bet on it as a *trend*. SciRate confirms the cooling: exactly
1 paper of 66 (`2602.05912`, 2 scites). It stays in the list on fit (9.0) and technique adjacency:
design depth constants (the *k* and *n* dependence of approximate unitary/state designs), and
pseudorandomness constructions feeding both fault tolerance (#4) and magic (#3). Community signal
is a person, not a programme — Jonas Haferkamp, a designs specialist, won the STOC 2026 best paper
— which is weak evidence about *designs* specifically. Treat as a technique source that occasionally
produces its own headline, not a primary bet.

### 11. Compiled nonlocal games & self-testing — 6.18, eligible

The share is flat (5.2% → 5.3%, ratio 1.02) and looks boring until you read the trend doc's note on
internal churn: the topic shifted from MIP\*/Tsirelson in 2021 to **compiled** nonlocal games, which
are 5 of 2026's 12 talks. That is a genuine within-topic emergence that the aggregate share hides,
and it is young enough that soundness bounds are loose — which is exactly the 10-page target the
campaign wants (fit 8.5). Community evidence is one strong item: Quanta's April 2026 feature on
"quantum jamming" — post-quantum correlations that would break **monogamy of entanglement** and with
it all device-independent cryptography (Ramanathan, Horodecki, Colbeck, off a Dec-2025 preprint).
PC prior is favourable (Acín, Ambainis, Chiribella on Steering; Fawzi has nonlocal-game/SDP work).
SciRate is nearly silent (1 paper, `2602.05507`, 6 scites), and the parent topic's own trend is
flat, which caps it here. Note that DI-QKD proper is dead at QIP (`qkd_device_independent`:
3/5/3/3 talks then **0 and 1**, ratio 0.21, the sharpest fall in the dataset) — target the
*compiled/self-testing* side, never the QKD side.

### 12. Hamiltonian complexity minus qPCP (qMaxCut approximation) — 6.15, eligible

Included because the campaign brief explicitly wants "the cool people in Hamiltonian complexity to
lose their shit", and because the qMaxCut approximation-ratio literature is the closest thing in
quantum information to a scoreboard of improvable constants. The honest read of the data is that
the topic is *drifting down*: 5.8% → 4.7% (ratio 0.82, slope −0.23) with only 4 talks in 2026,
its worst year, and just 1 SciRate paper (`2602.05069`, near-frustration-free electronic-structure
Hamiltonians with lower-bound certificates, 9 scites). Buzz is real but mostly attached to the part
that is excluded — the Simons Quantum Sprint's complexity strand names the quantum PCP conjecture
by name. PC prior is mild (Irani on Steering; Fawzi's SDP-hierarchy work is directly relevant to
qMaxCut relaxations). Score 6.15 with fit 9.0: a tight, self-contained improvement to a product-
state or SDP-rounding approximation constant would land, but the audience is smaller in 2027 than
it was in 2023.

---

## 3. Excluded topics (reported, not targeted)

- **Quantum PCP conjecture — INELIGIBLE.** Trend: its two parent topics are both mildly declining
  (`hamiltonian_complexity` ratio 0.82, slope −0.23; `complexity_classes_proofs` ratio 0.67, slope
  −0.36). Buzz is the highest of anything measured — the Simons Institute programme "A Quantum
  Sprint" (Mar 1 – Aug 6 2027, organizers Natarajan, Vazirani, Breuckmann, Ding, Mahadev, Tang,
  Zhou) names "quantum complexity and the quantum PCP conjecture" as an explicit topic. Excluded by
  the brief, and independently by fit: there is no 10-page increment here.
- **Famous big problems (QMA vs QCMA, MIP\*/Connes, Holevo additivity) — INELIGIBLE.** Highly
  visible right now: the STOC 2026 Best Paper "Separating QMA from QCMA with a Classical Oracle"
  (Bostanci, Haferkamp, Nirkhe, Zhandry, arXiv:2511.09551) got Quanta's lead quantum-theory feature
  on 6 July 2026, and Aaronson–Witteveen's "QMA Singularity" post (Sept 2025) bears on QMA = QMA₁.
  Excluded by the brief. Note the meta-lesson for this campaign: that result *just closed*, so the
  derived small questions (perfect completeness, oracle-separation parameters) are now open and
  fashionable — but they belong under topic #12/#7, not as a big-problem attempt.
- **NPT bound entanglement — INELIGIBLE.** Parent topic `entanglement_theory` is a flat giant
  (5.8% → 6.2%, ratio 1.07, slope +0.05) with a notably weak 2026 (6 talks, down from 14). SciRate:
  3 papers, 3 scites total (`2604.00875`, `2602.05914`, `2602.04969`). No workshop signal.
  Would rank last-but-one even if eligible.
- **SIC-POVMs — INELIGIBLE.** Zero visible presence in either dataset: no talk in 765 was tagged
  to it, and none of the 66 SciRate papers touch it. Its natural home, `foundations_causality`, is
  declining (2.7% → 1.6%, ratio 0.64). Reported for completeness only.

---

## 4. Mining dossier for the top 5 eligible topics

For phase 2. Key papers are arXiv ids **from `top_2026ytd.json`** (all are 2602.\* or 2604.\*,
per the sampling artefact in §0 — they are entry points, not a complete recent literature).

### 1. Error-correcting codes (qLDPC, decoders, code parameters)
- **Subcommunity keywords:** `qLDPC / hypergraph-product & lifted-product codes`;
  `single-shot decoding and syndrome-measurement noise`; `distance–rate–locality tradeoffs and code soundness`
- **Key papers:** `2604.01059` (Tsim: fast universal QEC simulator — 55 scites, rank 1);
  `2604.01040` (geometry-induced correlated noise in qLDPC syndrome extraction);
  `2602.04921` (scalable testing of quantum error correction);
  `2602.05343` (high-order dynamical decoupling, weak-coupling regime);
  `2602.05425` (matchgate synthesis via Clifford matchgates and *T* gates — code/gate-cost side)
- **Where open problems lurk:** the gap between what decoders provably achieve and what the
  simulators (Tsim) measure; correlated/circuit-level noise models where existing single-shot
  soundness proofs lose constants; testing/certification query counts for code properties.
  Cross-check the stackexchange cluster (parallel Pauli-product measurement on qLDPC codes,
  hypergraph-addition decoding) for the questions practitioners cannot answer.

### 2. Learning theory, shadow tomography, Hamiltonian/Lindbladian learning
- **Subcommunity keywords:** `classical shadows / shadow tomography`;
  `copy & sample complexity lower bounds, instance-optimality`;
  `Hamiltonian and Lindbladian learning, Heisenberg scaling`
- **Key papers:** `2602.04952` (instance-optimal high-precision shadow tomography with few-copy
  measurements — 43 scites, rank 3); `2604.01197` (learning and generating mixed states prepared by
  shallow channel circuits — 24, rank 4); `2602.05058` (learning fermionic linear optics with
  Heisenberg scaling — 16, rank 7); `2604.00711` (learning hidden structures in open quantum
  dynamics); `2602.04934` (agnostic parameter estimation with large spins)
- **Where open problems lurk:** the constant/log factors between instance-optimal upper bounds and
  minimax lower bounds; which restricted measurement classes (few-copy, physical/Gaussian
  operations) still permit Heisenberg scaling and with what prefactor; learnability boundaries for
  shallow *channel* circuits versus shallow unitary circuits.

### 3. Magic / nonstabilizerness & stabilizer formalism
- **Subcommunity keywords:** `stabilizer rank / stabilizer extent / stabilizer fidelity`;
  `magic monotones and tolerant stabilizer testing`;
  `Clifford commutant, matchgate & fermionic-Gaussian hierarchies`
- **Key papers:** `2602.05425` (matchgate synthesis via Clifford matchgates and *T* gates — 45
  scites, rank 2); `2604.00766` (**Lower Bounds on Coherent State Rank** — 19, rank 6);
  `2602.05223` (robust negativity in the quantum-to-classical transition of Kerr dynamics);
  `2604.01059` (Tsim — the stabilizer-simulation cost side);
  `2602.05058` (learning fermionic linear optics — the free-resource side of the same hierarchy)
- **Where open problems lurk:** best-known lower bounds on stabilizer rank and its CV analogue
  (coherent-state rank) are notoriously loose — `2604.00766` is a 2026 restatement of a question
  QIP 2022 already had a talk on ("Lower Bounds on Stabilizer Rank"), so five years of slack is
  documented in our own hindcast; also, tolerant-testing query constants, and the exact resource
  cost of *T* gates relative to matchgate-Clifford free operations.

### 4. Fault tolerance, magic-state distillation, logical architectures
- **Subcommunity keywords:** `magic-state distillation & cultivation overhead`;
  `transversal gates, code switching, logical-gate cost`;
  `fault-tolerance thresholds under correlated / circuit-level noise`
- **Key papers:** `2604.01040` (geometry-induced correlated noise in qLDPC syndrome extraction);
  `2602.04921` (scalable testing of quantum error correction);
  `2602.05343` (high-order dynamical decoupling in the weak-coupling regime);
  `2602.05425` (matchgate synthesis via Clifford matchgates and *T* gates — *T*-count side);
  `2604.01059` (Tsim — the tool everyone will benchmark against)
- **Where open problems lurk:** distillation/cultivation overhead constants (the stackexchange
  15-to-1 thread is a live symptom); how much the transversal/code-switching cost bounds degrade
  under the correlated noise models of `2604.01040`; the theory gap behind Quantum Frontiers'
  Feb-2026 "fault-tolerant quantum advantage via IQP circuits implementable transversally in FT
  codes" agenda item, which is stated there as *open*.

### 5. Quantum Shannon theory & channel capacities
- **Subcommunity keywords:** `additivity / non-additivity and superactivation of capacities`;
  `one-shot and second-order coding rates`;
  `channel divergences, amortized distinguishability, recoverability`
- **Key papers:** `2604.01217` (conditional channel entropy sets fundamental limits on
  thermodynamic quantum information processing); `2604.01048` (distilling unitary operations: a
  no-go theorem and minimal realization); `2602.05521` (single-shot distinguishability of noisy
  quantum channels); `2604.00089` (conclusive identification via noisy classical channel:
  **superactivation** and quantum advantage); `2602.05870` (entropy bounds via hypothesis testing,
  with application to two-way key distillation)
- **Where open problems lurk:** the BIRS 26w5621 additivity workshop (12–17 July 2026) is
  convened precisely to surface these — its abstract frames non-additivity as an open *methods*
  area. Concretely: parameter regimes where superactivation is known versus provably absent;
  second-order/moderate-deviation constants for channel identification and distinguishability;
  sharpening the remainder terms in recoverability-type inequalities. This is also the topic whose
  PC alignment (Fawzi, Tomamichel, Datta, Beigi) is strongest, so a clean constant here is
  disproportionately likely to be read sympathetically.

---

## 5. Honest limitations of this forecast

- ~~**The predictor at the heart of the brief was never validated.**~~ **UPDATED — see §6.** A
  SciRate→QIP enrichment factor now exists: **4.0× vs the submission pool, 50× vs all quant-ph, at
  K=25**, measured on SciRate 2023 → QIP 2024. What remains true is that component (b) is a
  qualitative read of one biased 66-paper file, and
  the two-snapshot sampling means a topic's absence from it (query complexity, complexity classes,
  crypto primitives, quantum advantage all scored **0**) is not evidence of decline — all four are
  healthy in the talk data.
- **PC alignment rests on one name.** No PC members, no invited speakers and no CFP exist for
  QIP 2027 yet. If the published PC (expected alongside the CFP, after the 28 Sep 2026 registration
  deadline) is topic-chaired like QIP 2026's, column (d) should be recomputed then — it can move
  #5 and #7 by more than a point in either direction.
- **The SciRate classification is mine, single-pass, title-only**, over 66 papers with no second
  reader; ~20 of them are hardware/foundations papers whose topic assignment is a judgement call.
  It is recorded in `scirate_topic_assignments.json` so it can be disputed line by line.
- **Component weights are asserted, not fitted.** With no validated predictor there is nothing to
  fit them against. Changing (b) from 0.10 to 0.30 (the brief's implied weight) would promote
  learning/tomography to #1 and demote Shannon theory to #8; that reordering is a statement about
  how much you trust two Wayback snapshots, not about the field.
- **Topic boundaries leak**, exactly as the trend doc warns: #1/#4 (codes vs fault tolerance),
  #5/#7 (Shannon vs entropies), #2/#8 (learning vs open-system dynamics) and #3/#10 (magic vs
  designs) are four pairs that should be mined jointly. The top-5 dossier deliberately shares key
  papers across topics for this reason.
- **Buzz sampling is thin on the social-media side.** `signals.md` records that no substantive
  X/Mastodon/Bluesky researcher discussion was retrieved at all this session; column (c) is
  workshops, blogs and one stackexchange feed only.

---

## 6. Validation outcome (v2) — added after the hindcast was actually run

`hindcast.md` / `hindcast.json` have been **rewritten**. The v1 verdict quoted in §0 above —
*"the hypothesis could not be tested"* — is **withdrawn**. It was a data-availability artefact:
the QIP talk lists for 2021/2023/2024/2025 were not on disk when v1 ran. All six years now are
(2025 and 2026 with back-filled arXiv ids, 79% coverage each), and an OpenAlex citation proxy
covers 2023–2025. **All four now-testable lag+1 pairs were run.** §0(i) of this document is
therefore obsolete; §0(ii) is not, and that turns out to be the whole story.

### What the hindcast found

| lag+1 pair | K=10 | K=25 | K=50 | K=100 | expected fake hits @25 | enrich @25 vs 10% | vs 0.8% |
|---|---|---|---|---|---|---|---|
| **SciRate 2023 → QIP 2024** | **50.0%** (5/10) | **40.0%** (10/25) | 34.2% (14/41) | 34.2% | 0.16 | **4.0×** | **50×** |
| OpenAlex 2023 → QIP 2024 | 10.0% | 4.0% | 2.0% | 3.0% | 0.16 | 0.40× | 5.0× |
| OpenAlex 2024 → QIP 2025 | 0.0% | 0.0% | 0.0% | 1.0% | 0.16 | 0.00× | 0.0× |
| OpenAlex 2025 → QIP 2026 | 0.0% | 0.0% | 0.0% | 0.0% | 0.16 | 0.00× | 0.0× |

Matching rule is v1's calibrated one (`token_set_ratio ≥ 0.75 AND token-set Jaccard ≥ 0.50`, plus
a new arXiv-id-conflict veto); re-measured residual false-positive rate on the enlarged corpus is
0.64%/paper (the brief's bare 0.75 rule scores 8.3%/paper and remains unusable). Every hit rate
above is printed next to its expected-fake count, and all 14 SciRate matches are verbatim title
matches (10 of 14 at Jaccard 1.000).

**The predictor is real, but it lives in the SciRate instrument, not in "citation momentum."**
Same 114 QIP 2024 talks, same matcher, two different year-2023 rankings: SciRate scores 40% at
K=25, OpenAlex scores 4%. Fisher exact **p = 0.0046**. SciRate also has a clean monotone rank
gradient (50% → 33% → 25%), binomial p = 7.9×10⁻⁵ against the 10% submission-pool base rate, and
survives the conservative sensitivity cut (restricting to the Feb–Sep 2023 submission window
leaves 9/31 = 29.0%, p = 0.0026). OpenAlex has no gradient at any depth and, pooled over all three
years, 4 hits / 300 papers = 1.3% at K=100 against ~1.9 expected fakes (p = 0.22 even against the
0.8% all-quant-ph base rate). Its per-year hit counts run 3 → 1 → 0, i.e. exactly the direction
post-hoc citation accumulation would produce.

The structural reason is population, not method: the OpenAlex top-10s are Qiskit, quantum imaging,
satellite QKD, metrology reviews and "Quantum computing for finance" — the citation elite of all
of quant-ph. SciRate scites are cast by the quant-ph theory community, which is the same
population that submits to QIP.

### Decision on the weights — decisive

**(b) SciRate momentum stays at 0.10. Do not raise it. The ranking in §1 does not change, and no
row moves.**

The 0.10 rested on two arguments. Argument (i) — "the predictor is unvalidated" — is now dead.
Argument (ii) — "`top_2026ytd.json` is not a top-scited year ranking, it is two Wayback snapshots
of the *recent* listing (2026-02-06, 2026-04-02), median ~2 scites, 27 of 66 papers with ≤2
scites" — is untouched, and it is the binding one. The instrument that scored 40%@25 is a
**trailing-365-day scite ranking**; the file feeding component (b) is not that object. This
hindcast is itself the cleanest possible demonstration that a validation does not transfer across
instruments — holding the target list and the matcher fixed and swapping only the ranking moved
the hit rate by a factor of ten. Promoting (b) to 0.30 on the strength of a number measured on a
different file would commit precisely the error this exercise just quantified, and it would
promote learning/tomography to #1 and demote Shannon theory to #8 for no measured reason.

**Do not patch the gap with OpenAlex.** The obvious repair — use `top_cited_2025.json` for the
momentum column, since `top_2025.json` is empty — is now measured and refuted (0/100 against QIP
2026, 1/100 against QIP 2025). Keep the OpenAlex files as a sanity check on what is visible
outside the QIP bubble; keep them out of column (b).

**What would justify raising (b) to 0.25–0.30:** exactly one artefact — a trailing-365-day SciRate
quant-ph top list for 2026, obtained by a route that respects scirate.com's robots.txt (site
owner, API key, or a permitted archive). That single acquisition converts a 0.10 qualitative
column into a 0.30 measured one, and it is now the highest-value unblocked item in the campaign.

### Separate flag: component (a) is weaker than component (b)'s problem, not stronger

A leave-one-year-out validation of the trend model itself (fit the same OLS share-slope used by
`topic_trends.json` on 2021–2025, predict 2026, score against held-out actuals; 30 topics, fully
offline from `talk_topics.json`):

| model | MAE (pp) | RMSE (pp) | Spearman vs actual |
|---|---|---|---|
| trend (OLS slope 2021–2025) | 2.28 | 2.92 | 0.596 |
| persistence (= 2025 share) | 2.29 | 2.82 | **0.677** |
| **mean 2021–2025** | **1.97** | **2.39** | 0.594 |

**Slope extrapolation does not beat doing nothing.** The flat 2021–2025 mean wins on MAE and RMSE;
plain persistence wins on rank correlation; the trend model loses to the mean baseline in all
three rolling held-out years (2024, 2025, 2026); its direction-of-change accuracy is 17/30 = 57%,
a coin flip. Its biggest misses are large: `entanglement_theory` predicted 10.5% vs 3.8% actual,
`nonlocality_selftesting` predicted 1.7% vs 7.6% actual, `quantum_algorithms_optimization`
predicted 7.0% vs 12.0% actual.

Consequence for §1: component (a) should be read as a **level** (recent 2-year share), not as a
slope extrapolation. The rows most exposed are the slope-driven promotions — **#4 fault tolerance**
(slope +1.39pp/yr, a = 9.5) above all — which should not be treated as more secure than the
level-driven #1 (codes, 12.1% recent) and #2 (learning, 12.7% recent). This does not reorder the
table on its own, but it means the top-4 ordering is inside the noise and #4's position is the
softest claim in it.

### Caveats carried forward

- **OpenAlex citation counts are as-of-today (late July 2026)**, not as-of the QIP deadline —
  reverse causality inflates them, and the 2023 list most of all. This makes the OpenAlex null
  *stronger*, not weaker: even with post-hoc inflation it cannot beat chance.
- **SciRate 2023 window skew**: `top_2023.json` is 41 papers from a single 2024-02-29 Wayback
  snapshot on a trailing-365d window, so it really covers ~Mar-2023..Feb-2024, K=25 is the deepest
  honest cut, and the Oct–Dec 2023 tail postdates the QIP 2024 announcement. The 29% in-window
  figure is the number to quote if you want the reverse-causality-safe version.
- **QIP 2024 id coverage is 0/114**, so both `→ QIP 2024` rows are fuzzy-only and get no benefit
  from the id-conflict veto; they carry the full 0.64%/paper residual FP rate.
- **One SciRate year only.** The headline rests on a single pair (n = 41). Highly significant
  within itself; unreplicated.
