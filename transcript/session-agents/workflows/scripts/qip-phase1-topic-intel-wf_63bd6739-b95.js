export const meta = {
  name: 'qip-phase1-topic-intel',
  description: 'Collect QIP accepted-talk data, SciRate rankings, and community signals; build a hindcast-validated topic-trend predictor for QIP 2027 Singapore',
  phases: [
    { title: 'Collect', detail: 'QIP talk lists 2021-2026, SciRate top papers, community + PC signals', model: 'sonnet' },
    { title: 'Analyze', detail: 'taxonomy, trends, SciRate hindcast, final predictions', model: 'opus' },
  ],
}

const root = args.root
const YEARS = [2021, 2022, 2023, 2024, 2025, 2026]

const TALKS_SCHEMA = {
  type: 'object',
  properties: {
    year: { type: 'number' },
    found: { type: 'boolean' },
    n_talks: { type: 'number' },
    source_urls: { type: 'array', items: { type: 'string' } },
    file: { type: 'string' },
    notes: { type: 'string' },
  },
  required: ['year', 'found', 'n_talks', 'source_urls', 'file'],
}

const SCIRATE_SCHEMA = {
  type: 'object',
  properties: {
    label: { type: 'string' },
    found: { type: 'boolean' },
    n_papers: { type: 'number' },
    file: { type: 'string' },
    notes: { type: 'string' },
  },
  required: ['label', 'found', 'n_papers', 'file'],
}

const ANTIFAB = 'HARD RULES: record ONLY data you actually retrieved in this session from fetched web content. Never reconstruct lists from your training memory. If a page cannot be retrieved, record that honestly in notes instead of filling gaps. Every JSON file you write must include the source_urls you fetched. SciRate and some sites block default curl; use a browser User-Agent (curl -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36") or the WebFetch tool. For dead sites use the Wayback Machine (https://web.archive.org/web/2*/URL).'

phase('Collect')

const talkAgents = YEARS.map(y => () => agent(
  `You are a data-collection agent for a statistical study of the QIP conference (Quantum Information Processing, the main annual quantum information theory conference). Target: the COMPLETE official list of accepted talks for QIP ${y}. Method: (1) web-search for the official QIP ${y} website (queries like "QIP ${y} accepted talks", "QIP ${y} programme quantum information processing"); (2) fetch the accepted-talks and/or schedule pages; (3) if offline, use the Wayback Machine. Extract EVERY accepted talk: title, authors (single string), type if indicated (plenary/invited/contributed/merged/etc), and arXiv id if linked or listed (many QIP talk lists link submissions to arXiv - capture those ids, they matter for later matching). ${ANTIFAB} Write the full list as JSON to ${root}/data/qip_talks/qip_${y}.json with shape {"year": ${y}, "source_urls": [...], "talks": [{"title": ..., "authors": ..., "type": ..., "arxiv_id": ...}]} (arxiv_id null if unknown). Aim for completeness - QIP typically accepts 80-130 talks; if you find far fewer, keep digging (schedule pages, session pages, PDF booklets - you may download and parse a program PDF with Bash). Then return the summary.`,
  { label: `qip-talks-${y}`, phase: 'Collect', model: 'sonnet', schema: TALKS_SCHEMA }
))

const scirateYears = [['2023', '2023-01-01', '2023-12-31'], ['2024', '2024-01-01', '2024-12-31'], ['2025', '2025-01-01', '2025-12-31'], ['2026ytd', '2026-01-01', '2026-07-31']]
const scirateAgents = scirateYears.map(([label, start, end]) => () => agent(
  `You are a data-collection agent. Target: the top ~100 most-scited quant-ph papers on SciRate (https://scirate.com) for the period ${start} to ${end}. SciRate's top page takes URL parameters, e.g. https://scirate.com/top?date=YYYY-MM-DD&range=NN (range in days, date = end of window) and paginates with &page=N; experiment to find the right window covering ${start}..${end} (a 365-day range ending ${end} works for full years). SciRate blocks default curl user agents. ${ANTIFAB} For each paper capture: rank, arXiv id, title, first author + et al, scite count. Write JSON to ${root}/data/scirate/top_${label}.json with shape {"period": "${start}..${end}", "source_urls": [...], "papers": [{"rank":..., "arxiv_id":..., "title":..., "authors":..., "scites":...}]}. Get at least 60 papers (multiple pages); 100 preferred. Return the summary with label "${label}".`,
  { label: `scirate-${label}`, phase: 'Collect', model: 'sonnet', schema: SCIRATE_SCHEMA }
))

const communityAgent = () => agent(
  `You are a research-community intelligence agent studying what topics are heating up in quantum information theory as of mid-2026, to predict hot topics at QIP 2027. Collect signals from: (1) research blogs (Scott Aaronson's Shtetl-Optimized, Quantum Frontiers, Quanta Magazine quantum coverage, any active quantum theory blogs) - what theory topics got excited coverage in late 2025 / 2026; (2) workshop and program announcements for 2026-2027: Simons Institute (Berkeley) programs, IPAM, KITP, Banff/BIRS, Oberwolfach, Centre de recherches mathematiques, QuSoft/CWI, Perimeter Institute - workshops are planned 1-2 years ahead and are excellent leading indicators; (3) discussion on X/Twitter and Mastodon by influential quantum info researchers to the extent web search surfaces it, and quantumcomputing.stackexchange hot questions; (4) recent prize/award announcements and high-profile breakthroughs in quantum theory 2025-2026. ${ANTIFAB} Write findings to ${root}/data/community/signals.md (organized by source, with URLs and dates) and a machine-readable ${root}/data/community/signals.json listing topics with evidence counts: {"topics": [{"topic":..., "evidence": [{"source":..., "url":..., "date":..., "note":...}]}]}. Focus on THEORY topics (the QIP audience), not hardware/engineering news. Return the summary.`,
  { label: 'community-signals', phase: 'Collect', model: 'sonnet', schema: {
      type: 'object',
      properties: { n_topics: { type: 'number' }, top_topics: { type: 'array', items: { type: 'string' } }, file: { type: 'string' }, notes: { type: 'string' } },
      required: ['n_topics', 'top_topics', 'file'],
    } }
)

const qip2027Agent = () => agent(
  `You are a data-collection agent. Target: everything official about the NEXT QIP conference after July 2026 - believed to be QIP 2027 in Singapore (verify this!). Find: exact location/host institution, dates, submission deadline, PC chairs, full programme-committee membership if announced, invited/plenary speakers if announced, and any stated topical emphases in the call for papers. Also record for reference where/when QIP 2026 took place. PC composition matters enormously: for each PC chair (and PC members if listed), note their primary research areas in one line each (you may look these up on their homepages/arXiv). ${ANTIFAB} Write ${root}/data/qip2027.json: {"confirmed_location":..., "dates":..., "submission_deadline":..., "pc_chairs": [{"name":..., "areas":...}], "pc_members": [...], "source_urls": [...], "notes":...}. Return the summary.`,
  { label: 'qip2027-recon', phase: 'Collect', model: 'sonnet', schema: {
      type: 'object',
      properties: { location: { type: 'string' }, deadline: { type: 'string' }, pc_known: { type: 'boolean' }, file: { type: 'string' }, notes: { type: 'string' } },
      required: ['location', 'deadline', 'pc_known', 'file'],
    } }
)

const collected = await parallel([...talkAgents, ...scirateAgents, communityAgent, qip2027Agent])
const talkResults = collected.slice(0, YEARS.length).filter(Boolean)
log(`Collected talk lists for ${talkResults.filter(r => r.found).length}/${YEARS.length} years, total ${talkResults.reduce((s, r) => s + (r.n_talks || 0), 0)} talks; SciRate sets: ${collected.slice(YEARS.length, YEARS.length + 4).filter(r => r && r.found).length}/4`)

phase('Analyze')

const trendsP = agent(
  `You are a quantitative analyst. In ${root}/data/qip_talks/ there are JSON files qip_2021.json .. qip_2026.json, each listing accepted QIP talks (title, authors, type, arxiv_id). Task: (1) Read all files; note any missing/sparse years and weight accordingly. (2) Design a topic taxonomy of 20-30 topics covering quantum information THEORY (e.g. Hamiltonian complexity, error correction/qLDPC, fault tolerance, learning theory/tomography, pseudorandomness/pseudoentanglement, cryptography, algorithms, query/communication complexity, channel capacities/Shannon theory, entanglement theory, magic/resource theories, tensor networks, dynamics/chaos, benchmarking/verification, complexity classes, nonlocality/self-testing, thermodynamics, open systems, metrology, random circuits/supremacy, matrix product states/area laws, etc. - refine from the actual data). (3) Write a Python script ${root}/analysis/classify.py that classifies each talk into topics via transparent keyword/regex rules (a talk may get up to 2 topics); run it; then MANUALLY review the unclassified/ambiguous talks (print them, assign by judgment, record assignments in a supplementary JSON the script reads back in, so the pipeline stays reproducible). Target: less than 10 percent unclassified. (4) Produce ${root}/analysis/topic_trends.json: per topic per year, count and share; plus computed trend statistics: linear slope of share over 2021-2026, share in 2025-2026 vs baseline 2021-2023 (ratio), and a flag for "emerging" (low base, high recent). (5) Write ${root}/analysis/topic_trends.md: readable tables of the top movers, decliners, and stable giants, with the actual numbers. Be honest about small-sample noise (about 100 talks/year means shares have ~2-3pp noise). Return a compact summary.`,
  { label: 'topic-trends', phase: 'Analyze', model: 'opus', effort: 'high', schema: {
      type: 'object',
      properties: {
        n_talks_total: { type: 'number' },
        emerging_topics: { type: 'array', items: { type: 'object', properties: { topic: { type: 'string' }, evidence: { type: 'string' } }, required: ['topic', 'evidence'] } },
        declining_topics: { type: 'array', items: { type: 'string' } },
        stable_giants: { type: 'array', items: { type: 'string' } },
        caveats: { type: 'string' },
      },
      required: ['n_talks_total', 'emerging_topics', 'declining_topics', 'stable_giants'],
    } }
)

const hindcastP = agent(
  `You are a quantitative analyst validating a predictor. Data: ${root}/data/scirate/top_*.json (top-scited quant-ph papers on SciRate for 2023, 2024, 2025, 2026ytd) and ${root}/data/qip_talks/qip_*.json (QIP accepted talks 2021-2026, some with arxiv ids). Hypothesis to test by HINDCASTING: papers that are top-scited in year N are strongly enriched among QIP year N+1 accepted talks. Method: write a Python script ${root}/analysis/hindcast.py that, for each pair (SciRate year N, QIP N+1) with data available (2023->2024, 2024->2025, 2025->2026): match papers to talks by (a) exact arxiv id when both sides have it, (b) fuzzy title match (normalize, token-set ratio via difflib; threshold ~0.75, and eyeball the matches near threshold - list them in the output for audit). Compute: hit rate P(appears as QIP N+1 talk | top-K scirate year N) for K=25,50,100; the base rate (approx: QIP accepts ~100 of ~1000+ plausible submissions; state assumptions); enrichment factor; and how hit rate varies with scite rank (top-10 vs 50-100). Also check timing: QIP submissions are typically papers from roughly Feb(N) - Sep(N), so scirate year N is the right window for QIP N+1 - verify with matched examples' arxiv dates. Output ${root}/analysis/hindcast.json (all numbers + matched pairs for audit) and ${root}/analysis/hindcast.md (readable, honest about limitations: talk lists missing arxiv ids, merged talks, etc). Return a compact summary.`,
  { label: 'hindcast', phase: 'Analyze', model: 'opus', effort: 'high', schema: {
      type: 'object',
      properties: {
        pairs_tested: { type: 'array', items: { type: 'string' } },
        hit_rate_top50: { type: 'number' },
        enrichment_factor: { type: 'number' },
        rank_gradient: { type: 'string' },
        verdict: { type: 'string' },
        caveats: { type: 'string' },
      },
      required: ['pairs_tested', 'hit_rate_top50', 'enrichment_factor', 'verdict'],
    } }
)

const [trends, hindcast] = await parallel([() => trendsP, () => hindcastP])

const predictions = await agent(
  `You are the lead forecaster for a campaign to write a QIP 2027 submission on a topic that will be just-about-to-be-hot. Read ALL of: ${root}/analysis/topic_trends.md and topic_trends.json (talk-count trends 2021-2026), ${root}/analysis/hindcast.md (validation of SciRate top-papers as a QIP predictor), ${root}/data/scirate/top_2025.json and top_2026ytd.json (the current momentum signal - classify the top ~50 papers of each into the same topics as topic_trends uses), ${root}/data/community/signals.md, and ${root}/data/qip2027.json (PC composition, if known). Synthesize a ranked list of 8-12 candidate topics for QIP 2027, each scored on: (a) trend slope from talk data, (b) SciRate momentum 2025-2026 weighted by the hindcast-validated enrichment, (c) community/workshop buzz, (d) PC alignment, (e) SUBMISSION FIT for this campaign: does the area contain concrete, self-contained open problems settleable in ~10 pages (improvable constants, bounds, small structural questions) as opposed to only monolithic big problems. HARD EXCLUSIONS as submission targets (still report their trends, but mark INELIGIBLE): quantum PCP, SIC-POVMs, NPT bound entanglement, and any famous "big problem". Write ${root}/analysis/predictions.md: the ranked table with all component scores and a 3-5 sentence rationale per topic citing specific evidence (specific papers, specific counts). This document drives the next phase (open-problem mining), so for the top 5 eligible topics add: 2-3 subcommunity keywords and 3-5 key recent papers (arxiv ids from the scirate data) where open problems likely lurk. Return the structured ranking.`,
  { label: 'predictions', phase: 'Analyze', model: 'opus', effort: 'high', schema: {
      type: 'object',
      properties: {
        ranking: { type: 'array', items: { type: 'object', properties: {
          topic: { type: 'string' },
          score: { type: 'number' },
          eligible: { type: 'boolean' },
          rationale: { type: 'string' },
          key_papers: { type: 'array', items: { type: 'string' } },
        }, required: ['topic', 'score', 'eligible', 'rationale'] } },
        headline: { type: 'string' },
      },
      required: ['ranking', 'headline'],
    } }
)

return {
  talk_collection: talkResults.map(r => ({ year: r.year, found: r.found, n: r.n_talks })),
  scirate: collected.slice(YEARS.length, YEARS.length + 4).filter(Boolean).map(r => ({ label: r.label, n: r.n_papers })),
  qip2027: collected[YEARS.length + 5],
  trends_summary: trends,
  hindcast_summary: hindcast,
  predictions,
  output_tokens_spent: budget.spent(),
}