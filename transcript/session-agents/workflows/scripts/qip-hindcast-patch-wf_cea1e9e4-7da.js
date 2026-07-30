export const meta = {
  name: 'qip-hindcast-patch',
  description: 'Complete the predictor validation: arXiv-id backfill, OpenAlex citation proxy, corrected-path hindcast with leave-one-year-out trend validation',
  phases: [
    { title: 'Enrich', detail: 'arXiv-id backfill on QIP 2025/2026 talk lists; OpenAlex top-cited quant-ph 2023-2025', model: 'sonnet' },
    { title: 'Validate', detail: 'hindcast v2 on corrected paths + trend leave-one-out', model: 'opus' },
  ],
}

const root = args.root

phase('Enrich')

const [backfill, openalex] = await parallel([
  () => agent(
    `You are a bibliographic data agent. Files: ${root}/data/qip_talks/qip_2025.json (164 talks) and ${root}/data/qip_talks/qip_2026.json (158 talks) contain QIP accepted talks with fields title/authors/type/arxiv_id, where arxiv_id is mostly null. Task: back-fill arxiv_id wherever it can be established with HIGH confidence. Method: for each talk lacking an id, query the arXiv API (http://export.arxiv.org/api/query?search_query=ti:%22<url-encoded title>%22&max_results=5 - strip TeX markup and special characters from titles first; if the exact-phrase query returns nothing, retry with all:<the 6-8 most distinctive title words>). Accept a match ONLY if (a) normalized title similarity >= 0.90 (lowercase, strip punctuation, difflib ratio or token-set), AND (b) the paper's arXiv date is plausible for that QIP (between January two years before and February of the conference year). Record matched arxiv_id (versionless), match_score, and matched_title. NEVER guess or accept borderline matches - null is the correct answer when uncertain. Respect arXiv API etiquette: one request per 3 seconds, use a single client session. Write a .bak copy of each file before editing, edit the JSONs in place, and write a match report to ${root}/data/qip_talks/backfill_report.md (counts per year, score distribution, 10 sample matches for audit). Use Python for the whole loop (write it to ${root}/analysis/backfill_ids.py), not manual per-title calls. Return the summary.`,
    { label: 'arxiv-id-backfill', phase: 'Enrich', model: 'sonnet', schema: {
        type: 'object',
        properties: { n2025_matched: { type: 'number' }, n2026_matched: { type: 'number' }, notes: { type: 'string' } },
        required: ['n2025_matched', 'n2026_matched'],
      } }
  ),
  () => agent(
    `You are a data-collection agent. Task: build an open-data proxy for "top quant-ph papers of year N" using the OpenAlex API (https://api.openalex.org, no auth needed; add &mailto=tobias.j.osborne@gmail.com for the polite pool). For each year in {2023, 2024, 2025}: retrieve the ~100 most-cited works that are quantum information/computation THEORY-relevant preprints, e.g. filter on publication_year:N plus an arXiv-hosted location or quantum-related topic/concept filter - experiment with the API (docs at https://docs.openalex.org) and VERIFY your filter works by spot-checking 5 results per year against their arXiv abs pages (confirm primary category quant-ph; note that OpenAlex ids differ from arXiv ids - extract the arXiv id from the work's locations/ids fields). Sort by cited_by_count desc. For each work record: rank, arxiv_id (null if none - but prefer filters that make arXiv ids nearly universal), title, first author + et al, cited_by_count, publication_date. Write ${root}/data/openalex/top_cited_<year>.json with {"year":..., "query_url_template":..., "papers":[...]} and a short methods note ${root}/data/openalex/README.md including the caveat that citation counts are as-of-today (July 2026), not as-of-QIP-deadline. Use Python (save as ${root}/analysis/fetch_openalex.py). Only record data actually returned by the API. Return the summary.`,
    { label: 'openalex-topcited', phase: 'Enrich', model: 'sonnet', schema: {
        type: 'object',
        properties: { years_done: { type: 'array', items: { type: 'number' } }, n_per_year: { type: 'array', items: { type: 'number' } }, arxiv_id_coverage: { type: 'string' }, notes: { type: 'string' } },
        required: ['years_done', 'n_per_year'],
      } }
  ),
])

log(`Backfill: 2025=${backfill ? backfill.n2025_matched : 'FAILED'}, 2026=${backfill ? backfill.n2026_matched : 'FAILED'}; OpenAlex years: ${openalex ? openalex.years_done.join(',') : 'FAILED'}`)

phase('Validate')

const v2 = await agent(
  `You are a quantitative analyst completing a predictor validation that a previous session left unfinished. Context: a hindcast of "top-rated papers in year N predict QIP N+1 accepted talks" was declared NOT TESTABLE because the analyst looked for QIP talk files in the wrong directory and because SciRate 2024/2025 could not be collected (robots policy - do NOT attempt to scrape SciRate). The data now all lives under ${root}: talk lists ${root}/data/qip_talks/qip_2021..2026.json (2025/2026 freshly back-filled with arXiv ids - see backfill_report.md; treat null ids as fuzzy-only), SciRate ${root}/data/scirate/top_2023.json (41 papers, honest depth K=25) , OpenAlex citation proxy ${root}/data/openalex/top_cited_{2023,2024,2025}.json, topic assignments ${root}/analysis/talk_topics.json, and the previous attempt ${root}/analysis/hindcast.{py,md,json} whose noise-floor calibration (guarded matching rule: token_set_ratio >= 0.75 AND token-set Jaccard >= 0.50; naive rule has ~11.7%/paper FP rate) you should REUSE - read hindcast.md first, it is excellent. Tasks: (1) Fix paths; run the real hindcast on every now-testable lag+1 pair: SciRate2023->QIP2024, OpenAlex2023->QIP2024, OpenAlex2024->QIP2025, OpenAlex2025->QIP2026. Use exact arXiv-id matching where both sides have ids, guarded fuzzy otherwise; report hit rates at K=25/50/100 (where depth allows), enrichment vs both base rates (10% submission-pool, 0.8% all-quant-ph), rank gradient, and expected-fake-hits from the calibrated FP rate next to every measured number. (2) Leave-one-year-out TREND validation, independent of any external site: from talk_topics.json compute per-topic shares 2021-2025, fit the same linear-slope model used in topic_trends.json, predict 2026 shares, and report MAE/rank-correlation against (a) persistence (2025 shares) and (b) 2021-2025 mean baselines. (3) Write conclusions over the old files: update ${root}/analysis/hindcast.md and hindcast.json (keep the v1 calibration section, mark superseded verdicts), and append a short "Validation outcome (v2)" section to ${root}/analysis/predictions.md stating whether the momentum weight (currently 0.10) and hence the ranking should change - be decisive. Caveats to carry: OpenAlex citations are as-of-today (reverse-causality risk), SciRate 2023 window skew, QIP 2024 id coverage. Return the verdict.`,
  { label: 'hindcast-v2', phase: 'Validate', model: 'opus', effort: 'high', schema: {
      type: 'object',
      properties: {
        pairs_tested: { type: 'array', items: { type: 'string' } },
        headline_numbers: { type: 'string' },
        trend_loo_result: { type: 'string' },
        momentum_weight_recommendation: { type: 'string' },
        ranking_change: { type: 'string' },
      },
      required: ['pairs_tested', 'headline_numbers', 'trend_loo_result', 'momentum_weight_recommendation', 'ranking_change'],
    } }
)

return { backfill, openalex, hindcast_v2: v2, output_tokens_spent: budget.spent() }