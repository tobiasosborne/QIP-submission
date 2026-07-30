# QIP 2027 Community Intelligence — Signals (collected 2026-07-30/31)

Method: live web search + web fetch during this session only. Nothing below is
reconstructed from model memory; where a claim could not be verified by a direct
fetch it is flagged as "search-snippet only, unverified by direct fetch."
Focus is THEORY topics for the QIP audience, not hardware/engineering news.

---

## 1. Research blogs

### Shtetl-Optimized (Scott Aaronson)
- **"NISQ and quantum supremacy did not fail"**, ~July 18 2026.
  https://scottaaronson.blog/?p=9949
  Argues that (with one clear exception) every NISQ-era "quantum advantage"
  flagship has, within 18 months, been classically reproduced, shown to rest on
  classically-tractable structure, or closed by a simulability theorem. Cites
  six theoretical results 2024–April 2026 explaining the pattern: the regions
  of circuit-space where NISQ hardware has enough fidelity coincide with the
  regions where classical algorithms can compress the computation (low
  effective depth, strong algebraic structure, geometric locality). Frames
  NISQ as a closed loop and argues fault-tolerant quantum advantage is now the
  real target. Directly engages a Oct-2025 classical-simulation paper
  ("Classical simulation of noisy random circuits from exponential decay of
  correlation") and argues it's still exponential in depth, so ~100-qubit deep
  RCS (Google/Quantinuum) remains unsimulated.
- **"Quantum Information Supremacy"**, Sept 12 2025.
  https://scottaaronson.blog/?p=9138
  Announces a paper (Aaronson + UT Austin + Quantinuum) on a new
  "quantum information supremacy" notion: an *unconditional* separation
  between quantum and classical information resources (not resting on
  unproven complexity assumptions) — a task needing 62–382 classical bits
  solved with 12 qubits. Comment thread (incl. Craig Gidney) debates
  classical-control-system loopholes and scaling to n=26+.
- **"The QMA Singularity"**, Sept 27 2025. https://scottaaronson.blog/?p=9183
  Aaronson & Freek Witteveen prove a limit on black-box QMA amplification
  (can't beat doubly-exponentially small completeness error), resolving
  interplay with a companion Jeffery–Witteveen result, and bearing on whether
  QMA = QMA1 (perfect completeness) — flagged as needing "quantumly
  nonrelativizing techniques." Notable meta-story: GPT-5-Thinking suggested
  the key rational-function ansatz (a Stieltjes-transform-like object) after
  iterative correction from Aaronson — framed as the first time an AI
  supplied an essential technical step in a quantum complexity proof; sparked
  discussion of AI's growing role in TCS/quantum theory research.
- Blog's July 2026 front page also shows continued high engagement with
  complexity/quantum items amid non-quantum posts (Trevisan Award speech at
  STOC, response to a White House QC executive order) — confirms the blog is
  active and quantum-complexity-focused through mid-2026.

### Quantum Frontiers (IQIM @ Caltech)
- **"Has quantum advantage been achieved?"**, Dominik Hangleiter, Jan 6 2026.
  https://quantumfrontiers.com/2026/01/06/has-quantum-advantage-been-achieved/
  Perspective drawing on talks at the CIQC annual retreat and a KITP program.
- **"What is next in quantum advantage?"**, Feb 28 2026.
  https://quantumfrontiers.com/2026/02/28/what-is-next-in-quantum-advantage/
  Identifies three directions framed as the field's near-term agenda for a
  "100 logical qubits" era: (1) fault-tolerant quantum advantage via IQP
  circuits implementable transversally in FT codes; (2) verifiable quantum
  advantage using random circuits with built-in symmetries (graph states,
  Bell sampling, stabilizer-based fidelity estimation) to close verification
  loopholes; (3) classically-verifiable quantum advantage via planted secrets
  (e.g., hidden Fourier coefficients) so a classical verifier can certify
  quantum behavior without simulating it — flagged as still open.
- Blog remained active through April/May 2026 (posts by Nicole Yunger
  Halpern, Shayan Majidy also appeared per search index), confirming ongoing
  output, though only the two posts above were read in full this session.

### Quanta Magazine (quantum information theory tag)
https://www.quantamagazine.org/tag/quantum-information-theory/
- **"Researchers Reveal the Power of 'Quantum Proofs'"**, July 6 2026.
  https://www.quantamagazine.org/researchers-reveal-the-power-of-quantum-proofs-20260706/
  Covers the QMA vs QCMA classical-oracle separation (see Prizes/Breakthroughs
  section) — resolves a 20+-year-old open problem in quantum complexity
  theory (first raised by Aharonov–Naveh 2002).
- **"Quantum 'Jamming' Explores the Truly Fundamental Principles of Nature"**,
  Matt von Hippel, April 17 2026.
  https://www.quantamagazine.org/quantum-jamming-explores-the-truly-fundamental-principles-of-nature-20260417/
  Covers "quantum jamming" — hypothetical post-quantum correlations that
  would break the *monogamy of entanglement* underlying all
  device-independent quantum cryptography. Researchers: Ravishankar
  Ramanathan (University of Hong Kong), Paweł Horodecki, and Roger Colbeck
  (King's College London), building on a December 2025 preprint bringing
  these groups into dialogue about which post-quantum causal principles
  would forbid or permit jamming.
- **"New Advances Bring the Era of Quantum Computers Closer Than Ever"**,
  April 3 2026.
  https://www.quantamagazine.org/new-advances-bring-the-era-of-quantum-computers-closer-than-ever-20260403/
  Two groups report large reductions in qubit-count/time needed to break
  RSA/common public-key crypto (cryptanalysis theory, not hardware).
- **"Quantum Cryptography Pioneers Win Turing Award"**, March 18 2026 — see
  Prizes section.

---

## 2. Workshop / program announcements (2026–2027) — leading indicators

### Simons Institute (Berkeley)
- **"A Quantum Sprint"** — Mar 1 – Aug 6, 2027 (break May 3–14).
  https://simons.berkeley.edu/programs/quantum-sprint  [directly fetched, confirmed]
  Organizers: Anand Natarajan (MIT), Umesh Vazirani (Simons/UC Berkeley),
  Nikolas Breuckmann (Bristol), Yongshan Ding (Yale), Urmila Mahadev
  (Caltech), Ewin Tang (U. Washington), Harry Zhou (MIT).
  Explicit topics: fault tolerance and fault-tolerant architectures, quantum
  algorithm design, post-quantum cryptography, **quantum complexity and the
  quantum PCP conjecture**. Structure: boot camp + experimental focus
  fortnight, then workshops on FT architectures / algorithms / complexity.
  This is the single strongest program-level leading indicator found this
  session for QIP 2027 theory topics.
- **Quantum Architecture and Fault Tolerance workshop**, June 16–17, 2026.
  (via search snippet on ciqc.berkeley.edu / simons.berkeley.edu)
  Speakers: Ken Brown (Duke), Harry Levine (UC Berkeley), Nicholas Delfosse
  (IonQ), Qian Xu, Chris Pattison (Simons Institute), Adam Kauffman (Google),
  Robert Huang (Caltech), Yongshan Ding (Yale). Focus: crystallizing open
  challenges at the fault-tolerance/architecture interface.
  Note: same page's coverage of "Quantum Algorithms, Complexity, and Fault
  Tolerance" (the 2024 program, organizers Anurag Anshu, Nikolas Breuckmann,
  Patrick Hayden, Sandy Irani, Urmila Mahadev, Umesh Vazirani) was directly
  fetched and confirms strong continuity of people/topics into the 2027
  Quantum Sprint.
- **Ultra Quantum Matter annual meeting**, Jan 22–23, 2026 (120 in-person) —
  symmetries/anomalies of quantum matter, gapless↔topological connections,
  fracton phases. (search snippet, simonsfoundation.org)

### KITP (UC Santa Barbara)
- KITP "announces research programs for 2026–2027"
  https://www.kitp.ucsb.edu/news/kitp-announces-research-programs-2026-2027
  [fetched — announcement text only, no program list in the excerpt]
- Direct fetch of https://www.kitp.ucsb.edu/programs found only one
  quantum-adjacent 2026 program explicitly: **"Engineering Fractionalization
  in Quantum Many-Body Systems"**, Aug 24 – Oct 22 2026, coordinators
  Immanuel Bloch, Dan Mao, Titus Neupert, Pedram Roushan, Ady Stern — this is
  quantum-matter/condensed-matter theory, adjacent to but not core QIP
  complexity/algorithms territory.
- Hangleiter's Quantum Frontiers Jan 2026 post references "a recent KITP
  programme" on quantum advantage without naming it explicitly (not resolved
  by direct fetch).

### IPAM (UCLA)
- **"New Frontiers in Quantum Algorithms for Open Quantum Systems"**
  workshop, Jan 12–16 2026.
- **"Frontiers of Quantum Advantage"** long program — direct fetch of
  https://www.ipam.ucla.edu/programs/long-programs/frontiers-of-quantum-advantage/
  gives dates **March 6 – June 9, 2028** (i.e., after QIP 2027, but still a
  strong 2-year-out indicator of where the field expects to be).
  Organizers: Ryan Babbush (Google), Sitan Chen (Harvard), Di Fang (Duke),
  Lin Lin (Caltech), John Preskill (Caltech), Cambyse Rouzé (Inria/IP Paris),
  Yu Tong (Duke). Three research streams: quantum simulation; bridging
  quantum error correction and early fault-tolerant algorithms; quantum
  learning. Goal: define the regime where quantum algorithms beat best
  classical methods on practically relevant problems, targeting the
  "early fault-tolerant" era expected ~2028.
  Note: an initial search snippet suggested a Sept 2026 / Mar 2027 date for
  what may be a related or differently-named long program — this was NOT
  corroborated by the direct page fetch, which gave 2028 unambiguously; the
  2026/2027 dates likely belong to the separately-confirmed "Quantum
  Topology, Character Varieties and Low-Dimensional Geometry" long program
  (Fall 2026) — recorded honestly as a discrepancy rather than resolved.
- **Quantum Winter School 2026: Quantum Simulation.**

### Perimeter Institute
- **Physics of Quantum Information II**, May 25–29 2026 — directly fetched,
  https://events.perimeterinstitute.ca/event/1859/
  Organizers: Tim Hsieh, Wenjie Ji, Subhayan Sahu, Beni Yoshida, Yijian Zou
  (all Perimeter). Topics: quantum-simulation hardware progress;
  first-principles classification of topological phases of matter; physics
  of machine learning / learning of quantum states; quantum dynamics and
  out-of-equilibrium phases; thermalization and thermal-state preparation.
  Speakers include Dmitry Abanin, Juan Carrasquilla, Matthew Fisher, Vedika
  Khemani, Michael Levin, Andrew Lucas.
- **"Relativity Reframed: Quantum Reference Frames and Gravity"**,
  Oct 26–30 2026. https://events.perimeterinstitute.ca/event/2058/
  Consolidating quantum reference frames (QRFs) as a framework for
  observers/subsystems/information in a relational, diffeomorphism-invariant
  universe — a foundations/quantum-gravity-adjacent theory cluster.
- (Search-surfaced, not directly fetched) YITP long-term workshop
  **"Quantum Information and Gravitational Holography"**, May 24 – Jun 26
  2027, Kyoto — flagged as search-snippet only.

### QuSoft / CWI (Amsterdam)
- **Research semester on Quantum Algorithms and Quantum Error Correction**
  (summer school + two research workshops) — registration open per
  qusoft.org/2026/06/11 post.
- **QSim2026** international conference on quantum simulation, Aug 10–14
  2026, University of Amsterdam.
- QuSoft 10th-anniversary conference, April 9 2026.

### BIRS / CMO (Banff)
- **26w5621 "Additivity Problems in Quantum and Classical Information
  Theory"**, July 12–17 2026. https://www.birs.ca/events/2026/5-day-workshops/26w5621
  (page itself returned HTTP 403 to direct fetch; description recovered via
  search snippet) — workshop revisits the classic **non-additivity of
  information measures** as a cornerstone open-methods area of quantum
  information theory, gathering experts across the field to find new methods
  for studying non-additivity phenomena.
- **26w5587 "The role of Geometry in Quantum Physics: Foundations and
  emerging Technologies"**, Casa Matemática Oaxaca, May 3–8 2026 — theoretical
  (foundational + applied) quantum theory via shared geometric/mathematical
  methods; includes an associated "Geometry of the Quantum" advanced school.

### Oberwolfach (MFO)
- Workshop **"Noncommutative Harmonic Analysis and Quantum Information"**,
  Jan 25–30 2026 (ID 2605). 2027 workshop list not yet retrievable (Oberwolfach
  Seminar proposal deadline for 2027 is itself 2026-07-31, i.e. today, so the
  2027 schedule was not yet public at fetch time).

### CRM (Montréal) / IPAM stackexchange etc.
- No 2026/2027 quantum-information-specific scientific meeting could be
  pinned down from search results beyond generic CRM research-area listings;
  recorded honestly as a gap rather than filled in.

---

## 3. X/Twitter, Mastodon, quantumcomputing.stackexchange

- Direct/targeted search for quantum-info-researcher discussion on
  X/Mastodon/Bluesky did **not** surface substantive researcher threads this
  session — results were dominated by platform-comparison blog posts. This
  is recorded as a gap, not papered over. The only concrete artifacts found
  were institutional accounts (BIRS_Math, QIPConference) rather than content.
- **quantumcomputing.stackexchange.com** — fetched the newest-questions feed
  (https://quantumcomputing.stackexchange.com/questions?tab=hot, retrieved
  with a browser user-agent; note the page's own `<title>` read "Newest
  Questions" so this may reflect the newest rather than strictly
  vote-weighted "hot" ordering). Recent question topics/themes recovered:
  - Parallel Pauli-product measurements on qLDPC codes; Stim/PyMatching
    decoding of rotated planar codes under Pauli-channel noise; decoding
    "hypergraph additions"; T-state/magic-state-distillation requirements for
    the surface code (15-to-1 protocol specifics) — a cluster of practitioner
    interest squarely on **quantum error correction / decoding theory**,
    consistent with the qLDPC/fault-tolerance signal from the workshop
    circuit above.
  - A question on solving a problem isomorphic to the (non-abelian) hidden
    subgroup problem — continued grassroots interest in algebraic quantum
    algorithms.
  - Randomized-benchmarking SPAM-uncertainty propagation question — ties to
    the "verifiable quantum advantage" / benchmarking theme above.

---

## 4. Prizes / high-profile results, 2025–2026

- **2025 ACM A.M. Turing Award**, announced March 18 2026: **Charles H.
  Bennett** (IBM Fellow) and **Gilles Brassard** (Université de Montréal),
  "for founding the field of quantum information science," citing BB84
  quantum cryptography, quantum teleportation, and entanglement-based
  protocols.
  https://newsroom.ibm.com/2026-03-18-ibm-fellow-and-quantum-pioneer-charles-h-bennett-receives-a-m-turing-award-computings-highest-honor
  Also covered by Quanta Magazine, March 18 2026 ("Quantum Cryptography
  Pioneers Win Turing Award").
- **STOC 2026 Best Paper Award**: "Separating QMA from QCMA with a Classical
  Oracle" — John Bostanci (Columbia/Simons Institute), Jonas Haferkamp (Ruhr
  University Bochum), Chinmay Nirkhe (University of Washington), Mark Zhandry
  (Stanford). arXiv:2511.09551 (posted Nov 13 2025).
  https://informatik.rub.de/en/jonas-haferkamp-wins-best-paper-award-at-stoc-2026/
  Resolves a 20+ year open problem (Aharonov–Naveh 2002; also studied by
  Aaronson & Kuperberg 2007 via a *quantum* oracle) by exhibiting a
  *classical* oracle separating QMA from QCMA, via a "spectral Forrelation"
  problem (a QMA-ified version of the Forrelation problem Raz–Tal used for
  BQP vs PH). A subsequent related result is attributed (via Quanta) to
  Andrew Huang and Vinod Vaikuntanathan (MIT) with Bostanci. Quanta covered
  this as its lead quantum-theory feature of the year so far (July 6 2026).
- **2026 Breakthrough Prize in Fundamental Physics**: Clay Córdova (U.
  Chicago), Thomas Dumitrescu (UCLA/Mani L. Bhaumik Institute), Shu-Heng Shao
  (MIT), Yifan Wang (NYU) — "for generalizing the notion of symmetry ... and
  exploring the consequences of these generalized symmetries in quantum field
  theory, particle physics, condensed matter physics, string theory, **and
  quantum information theory**." https://breakthroughprize.org/News/98
  Signals continued high-prestige interest in the QFT/generalized-symmetries
  ↔ quantum-information-theory boundary (ties to Perimeter/YITP
  holography-and-QI workshop signals above).
- **2026 Gödel Prize**: Diakonikolas, Kamath, Kane, Li, Moitra, Stewart, for
  robust high-dimensional estimation (2019 work) — algorithms/ML theory, not
  quantum-specific; noted for completeness, not counted as a quantum signal.

---

## 5. Cross-cutting meta-observation

Several independent signals this session point to the same emerging
meta-topic: **AI/LLM assistance inside quantum complexity theory proofs and
code discovery** — (a) Aaronson's account of GPT-5-Thinking supplying a key
step in the QMA-amplification proof (Sept 2025 "QMA Singularity" post), and
(b) an arXiv preprint "Large-Language-Model Discovery of Quantum LDPC Codes
through Structured Concept Evolution" (found via search, June 2026,
arXiv:2606.24808 — not independently fetched/read in full this session).
Given Aaronson's direct, first-person framing ("a really huge freaking
deal"), this looks like a plausible panel/invited-talk topic for QIP 2027,
though it is a thinner evidentiary base (2 items) than the complexity-theory
and fault-tolerance signals above.

---

## Honesty / gaps notes
- CRM (Montréal) and Oberwolfach 2027 schedules: no quantum-specific program
  could be confirmed (Oberwolfach's 2027 seminar-proposal deadline was today,
  2026-07-31, so next year's list is not yet public).
- X/Twitter and Mastodon: no substantive researcher-discussion content was
  actually retrieved despite multiple targeted queries; do not infer content
  that wasn't seen.
- IPAM "Frontiers of Quantum Advantage" date conflict (2028 per direct fetch
  vs. an earlier 2026/2027-sounding search snippet) is preserved above rather
  than silently resolved.
- BIRS 26w5621 page itself 403'd to direct WebFetch; its description was
  recovered only via a search-engine snippet (medium-confidence, single
  source).
