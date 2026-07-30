export const meta = {
  name: 'qip-phase2-problem-mining',
  description: 'Mine six hot areas for explicitly stated open problems, download tex ground truth, verify still-open, synthesize ranked shortlist',
  phases: [
    { title: 'Mine', detail: 'one opus miner per area; tex sources downloaded to campaign/literature/', model: 'opus' },
    { title: 'Verify', detail: 'still-open checks + quote provenance audit per area', model: 'sonnet' },
    { title: 'Shortlist', detail: 'cross-area ranking against the campaign rubric', model: 'opus' },
  ],
}

const root = args.root

const AREAS = [
  { slug: 'qldpc-ft', name: 'Quantum LDPC codes, decoders, fault tolerance and magic-state cultivation overheads', seeds: ['2604.01059', '2604.01040', '2602.04921', '2602.05343', '2602.05425'], hint: 'distance/rate/locality tradeoffs, decoder guarantees, single-shot soundness parameters, distillation/cultivation overhead constants, transversal-gate and code-switching cost bounds' },
  { slug: 'learning', name: 'Learning theory, shadow tomography, Hamiltonian and Lindbladian learning', seeds: ['2602.04952', '2604.01197', '2602.05058', '2604.00711'], hint: 'sample/copy-complexity constants and gaps between upper and lower bounds, instance-optimality, learning under noise, Heisenberg-limited scaling constants' },
  { slug: 'magic', name: 'Magic, nonstabilizerness, stabilizer rank and extent, Clifford commutant structure', seeds: ['2602.05425', '2604.00766', '2602.05223'], hint: 'stabilizer rank/extent lower bounds, magic monotone inequalities and their constants, tolerant stabilizer testing parameters, coherent/fermionic analogues of stabilizer quantities' },
  { slug: 'shannon-entropy', name: 'Quantum Shannon theory, channel capacity bounds, entropic inequalities and recoverability', seeds: ['2604.01217', '2604.01048', '2602.05521', '2604.00089', '2602.05870', '2602.05821'], hint: 'second-order and moderate-deviation constants, Renyi parameter ranges for chain rules, approximate recoverability remainder terms, capacity bounds for concrete channel families. EXCLUDE the Holevo/capacity additivity questions themselves (famous big problems) - the constants and small structural questions orbiting them are in scope' },
  { slug: 'gibbs-mixing', name: 'Gibbs state preparation, quantum Markov semigroup mixing times, log-Sobolev constants', seeds: ['2604.01192', '2604.01157', '2602.05912', '2602.05828'], hint: 'spectral gap and (modified) log-Sobolev constants for Davies/Metropolis/Glauber-type generators, temperature thresholds, rapid vs slow mixing boundaries, functional-inequality machinery imported from classical probability' },
  { slug: 'lieb-robinson', name: 'Lieb-Robinson bounds, locality and velocity constants, dynamics of open and long-range systems', seeds: ['2604.00711', '2604.00118', '2602.04961', '2602.05343'], hint: 'optimal LR velocity constants for specific model classes, long-range/power-law exponent thresholds, open-system and dissipative LR bounds, applications feeding codes and Gibbs sampling' },
]

const MINE_SCHEMA = {
  type: 'object',
  properties: {
    area: { type: 'string' },
    n_papers_downloaded: { type: 'number' },
    n_candidates: { type: 'number' },
    file: { type: 'string' },
    top: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string' }, statement_short: { type: 'string' }, source_arxiv: { type: 'string' },
    }, required: ['id', 'statement_short', 'source_arxiv'] } },
    notes: { type: 'string' },
  },
  required: ['area', 'n_papers_downloaded', 'n_candidates', 'file', 'top'],
}

const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    area: { type: 'string' },
    n_open: { type: 'number' },
    n_resolved_or_stale: { type: 'number' },
    n_quote_mismatches: { type: 'number' },
    file: { type: 'string' },
    best: { type: 'array', items: { type: 'string' } },
    notes: { type: 'string' },
  },
  required: ['area', 'n_open', 'n_resolved_or_stale', 'n_quote_mismatches', 'file', 'best'],
}

const EXCLUSIONS = 'HARD EXCLUSIONS (the campaign brief forbids these as targets): the quantum PCP conjecture; SIC-POVM existence (Zauner); NPT bound entanglement / distillability; famous "big problems" as a whole (Holevo-capacity additivity, QMA vs QCMA, MIP*-related, quantum Max-Cut Unique-Games-type conjectures as monoliths); and ANYTHING cryptography or security adjacent (no QKD, no unclonable primitives, no commitments, no adversarial security models). Small concrete questions ORBITING big problems are fine. Favor: explicitly stated open problems with improvable constants, sharp-vs-loose bound gaps the authors themselves flag, small structural questions, quantitative conjectures - things settleable or substantially advanced in about 10 pages of mathematics.'

phase('Mine')

const mined = await pipeline(
  AREAS,
  a => agent(
    `You are a literature-mining agent for a campaign preparing a QIP 2027 submission. Your area: ${a.name}. Focus themes: ${a.hint}. Seed papers (recent, high-signal): ${a.seeds.join(', ')}. Optional context: ${root}/analysis/predictions.md explains why this area was chosen.\n\nTASK: find explicitly stated OPEN PROBLEMS and CONJECTURES in the 2023-2026 literature of this area, with tex-source ground truth. Steps:\n(1) EXPAND: from the seeds, use the arXiv API (http://export.arxiv.org/api/query) and Semantic Scholar API (https://api.semanticscholar.org/graph/v1/paper/arXiv:<id>/references and /citations, fields=title,externalIds,year,abstract; free tier, back off on HTTP 429) plus web search to assemble the 12-20 most relevant recent THEORY papers in the area - include the seeds themselves and prioritize papers likely to STATE open problems (survey sections, conclusion/outlook sections, papers titled or abstracted with "open", "conjecture", "towards").\n(2) DOWNLOAD TEX SOURCE ONLY (never PDFs): for each paper, curl -sL https://export.arxiv.org/e-print/<id> -o src.bin with a 3-second sleep between downloads; the payload is a tar.gz, a bare gzipped .tex, or occasionally pdf-only (file(1) tells you which; skip pdf-only papers and note them). Extract into ${root}/literature/${a.slug}/<arxiv_id>/.\n(3) HARVEST: search the extracted .tex files (grep -riE "open (problem|question)|conjectur|remains? open|leave.{0,20}open|do not know|unknown whether|would be interesting" plus your own reading of conclusion sections) and read the surrounding tex to understand each item.\n(4) RECORD: for each genuinely promising open problem (aim for 5-10 across the area), write into ${root}/literature/${a.slug}/open_problems.json an entry: {"id": "${a.slug}-N", "statement_quote": <EXACT verbatim tex quote of the open problem/conjecture statement>, "provenance": {"arxiv_id":..., "file":..., "approx_line":...}, "plain_statement": <your precise mathematical restatement>, "why_it_matters":..., "who_asked":..., "year_asked":..., "tractability_guess": <1-10 with reasoning>, "ten_page_fit": <1-10>, "attack_ideas": [<techniques, especially imports from other fields: functional inequalities, optimal transport, algebraic geometry, combinatorics, random matrix theory, differential topology...>], "search_terms_for_openness_check": [...]}. Also write a human-readable open_problems.md.\n\n${EXCLUSIONS}\n\nANTI-FABRICATION: statement_quote must be copy-pasted from a downloaded tex file you actually extracted - never paraphrased from memory or from abstracts. If an area yields fewer than 5 good problems, honesty beats padding. Return the summary.`,
    { label: `mine:${a.slug}`, phase: 'Mine', model: 'opus', effort: 'high', schema: MINE_SCHEMA }
  ),
  (mineResult, a) => mineResult && mineResult.n_candidates > 0 ? agent(
    `You are a verification agent auditing candidate open problems in the area "${a.name}". Input: ${root}/literature/${a.slug}/open_problems.json (fields documented in the file itself; each entry has statement_quote, provenance, plain_statement, search_terms_for_openness_check).\n\nFor EVERY entry perform two independent checks:\n(A) PROVENANCE AUDIT: open the cited tex file at ${root}/literature/${a.slug}/<arxiv_id>/ and confirm the statement_quote appears verbatim (allow whitespace/linebreak differences only). Flag any mismatch prominently - a mismatch means the miner fabricated or mangled a quote.\n(B) STILL-OPEN CHECK (as of July 2026): search hard for any resolution or major progress: (i) Semantic Scholar citations of the source paper (api.semanticscholar.org/graph/v1/paper/arXiv:<id>/citations?fields=title,abstract,year&limit=100, paginate; back off on 429), scanning titles+abstracts for solutions; (ii) arXiv API keyword searches using search_terms_for_openness_check plus your own; (iii) general web search including the problem's name if it has one. Verdict per entry: OPEN (no trace of resolution, with the searches you ran listed), PARTIAL (progress exists - cite it), RESOLVED (cite the resolving paper), or UNCLEAR. Be adversarial: assume the miner missed a resolution and try to find it.\n\nWrite ${root}/literature/${a.slug}/open_problems_verified.json: the original entries augmented with {"verdict":..., "verdict_evidence": [urls/ids], "quote_verified": true/false, "searches_run": [...]}. Return the summary (best = ids of the 3 strongest OPEN entries).`,
    { label: `verify:${a.slug}`, phase: 'Verify', model: 'sonnet', schema: VERIFY_SCHEMA }
  ) : null
)

const verified = mined.filter(Boolean)
log(`Areas verified: ${verified.length}/6; open problems: ${verified.reduce((s, v) => s + (v.n_open || 0), 0)}; quote mismatches: ${verified.reduce((s, v) => s + (v.n_quote_mismatches || 0), 0)}`)

phase('Shortlist')

const shortlist = await agent(
  `You are the selection judge for a campaign preparing a QIP 2027 submission. Inputs: the six files ${root}/literature/{qldpc-ft,learning,magic,shannon-entropy,gibbs-mixing,lieb-robinson}/open_problems_verified.json (some may be missing if an area failed - work with what exists), plus ${root}/analysis/predictions.md (area hotness scores) and ${root}/analysis/topic_trends.md.\n\nTASK: produce the audition shortlist. Consider ONLY entries with verdict OPEN or PARTIAL and quote_verified=true. Rank on: (1) confidence the problem is genuinely open yet tractable - the sweet spot is "dangling, not deep"; (2) ten-page fit: could a complete rigorous treatment (or a substantial quantitative improvement) fit in ~10 pages; (3) area heat per predictions.md; (4) concreteness: named constants, explicit bounds, decidable small cases beat vague structural questions; (5) surprise potential: does a technique imported from another field (functional inequalities, optimal transport, random matrices, algebraic combinatorics, differential topology, coding theory crossovers...) plausibly bite; (6) appeal to the Hamiltonian-complexity-adjacent QIP crowd. ${EXCLUSIONS}\n\nOutput ${root}/analysis/problem_shortlist.md: the TOP 8 problems, each with: exact statement (quote + source arxiv id), plain-math restatement, why-now (tie to specific Phase 1 evidence), a concrete 3-6 step attack sketch naming the technique to try first, kill criteria for the audition round (what failure would look like after ~2 hours of expert effort), and a predicted headline ("We improve X from a to b"-style). Also rank 3 reserves. Be decisive and specific. Return the structured shortlist.`,
  { label: 'shortlist', phase: 'Shortlist', model: 'opus', effort: 'high', schema: {
      type: 'object',
      properties: {
        shortlist: { type: 'array', items: { type: 'object', properties: {
          id: { type: 'string' }, area: { type: 'string' }, headline: { type: 'string' },
          statement: { type: 'string' }, source_arxiv: { type: 'string' },
          attack: { type: 'string' }, ten_page_fit: { type: 'number' },
        }, required: ['id', 'area', 'headline', 'statement', 'source_arxiv', 'attack'] } },
        reserves: { type: 'array', items: { type: 'string' } },
        file: { type: 'string' },
      },
      required: ['shortlist', 'file'],
    } }
)

return {
  mined_areas: verified.map(v => ({ area: v.area, open: v.n_open, mismatches: v.n_quote_mismatches })),
  shortlist,
  output_tokens_spent: budget.spent(),
}