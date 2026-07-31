export const meta = {
  name: 'qip-phase6-paper',
  description: 'Repair the dossier per PC risks, build a provenance-verified bibliography and data-generated TikZ figures, write and compile the full paper',
  phases: [
    { title: 'Prepare', detail: 'dossier repairs, verified lit review, data-generated figures (parallel)', model: 'opus' },
    { title: 'Write', detail: 'assemble, typeset, compile the full paper', model: 'opus' },
  ],
}

const ROOT = '/home/tobias/Projects/QIP-submission/campaign'
const PAPER = ROOT + '/paper'

const PALETTE = 'House palette (confidence-evoking, colorblind-safe, identical across all figures): primary deep petrol blue RGB(31,78,100); secondary slate RGB(96,116,128); accent burnt sienna RGB(193,80,46) used ONLY for the headline object in each figure (the new bound / the constant 1/2); light warm gray RGB(232,230,226) for grids/reference lines; black text. No other colors, no rainbow maps, minimal ink, direct labels over legends where feasible.'

phase('Prepare')

const [repairs, litreview, figures] = await parallel([
  () => agent(
    `You are the repairs lead for the QIP 2027 primary submission (gibbs-mixing-3, the sharp-1/2 GCDK discriminant theorem). Inputs: ${ROOT}/attempts/final_selection.md (read the ENTIRE pc_risks list - it is your work order; 4 items are BLOCKING), ${ROOT}/attempts/gibbs-mixing-3/final.md (the dossier), ${ROOT}/reviews/gibbs-mixing-3_final_refute_1.md and _refute_2.md (the referees' specifics - every named defect must be fixed), source tex in ${ROOT}/literature/gibbs-mixing/2405.20322/ and the Leng-Jiang-Lin paper (download tex of arXiv:2604.22996 into ${ROOT}/literature/gibbs-mixing/ if not present).\n\nExecute EVERY pc_risks item: (1) scope the false universal quantifier (Theorem 7(3) restricted to routes consuming the given block-encoding; delete the O~(n log n)->Theta(n) abstract claim; fix the openness row about 2604.22996). (2) Constant bracketing: verify referee 2's fifth reading (prop:TruncatedIntegral, main.tex ~l.1971 used at l.1407, C_pub ~ 648) against the tex yourself; restate everywhere as "our reconstruction, ~650-1250, of order 10^3, reading-dependent". (3) Certificate-vs-circuit: ATTEMPT the half-page LCU giving a block-encoding of D at subnormalisation matching Theorem 5 (this is the single highest-value remaining item - a real try, with ancilla and error bookkeeping); if it genuinely does not close, demote the downstream claims to certificate-vs-certificate in the same paragraph, exactly as the risk list prescribes. (4) The beta=0 fix: D = (1/4)T - (3n/4)I with min spec T = -n gives ||D|| = n exactly, hence Omega(n) by continuity; and say alpha/Delta is what is Theta(n), not total cost, and surface the eta^{-1} dependence. (5) Metropolis: delete the "normalisation effect" sentence (the literal reading has H=0 value exactly 1/2 so the ~24% excess is genuine), lead with Theorem 8. (6-10) All remaining accuracy/attribution/over-precision/provenance items: three-digit numerics with error bars, GCDK attributions said out loud (D<=0, D|sqrt rho>=0, spec identity at main.tex ~l.1369; the (1/4)||T|| term at l.2180-2182), "on the instances tested", fix sec 6.1(c) and the sec 4.2 bullet list, dump every openness probe to ${ROOT}/attempts/gibbs-mixing-3/openness_probes/ as saved artifacts, re-sync every script-vs-prose mismatch the referees enumerated, extend core.py's cross-check past spread 60 or state its range honestly.\n\nDELIVERABLE: ${ROOT}/attempts/gibbs-mixing-3/final_v2.md - the corrected complete dossier (full statements + proofs + downstream section in final publishable form), plus a repairs_log.md mapping each pc_risk item to its fix. Rigor rules unchanged: complete proofs, exact arithmetic where feasible, honest scoping. Return the summary.`,
    { label: 'repairs', phase: 'Prepare', model: 'opus', effort: 'xhigh', schema: {
        type: 'object',
        properties: {
          blocking_fixed: { type: 'number' },
          lcu_outcome: { type: 'string', enum: ['CONSTRUCTED', 'DEMOTED'] },
          lcu_note: { type: 'string' },
          remaining_concerns: { type: 'array', items: { type: 'string' } },
          file: { type: 'string' },
        },
        required: ['blocking_fixed', 'lcu_outcome', 'remaining_concerns', 'file'],
      } }
  ),
  () => agent(
    `You are the literature lead for the QIP 2027 primary submission: the sharp constant 1/2 in the discriminant bound for coherent quantum Gibbs samplers (proving the conjecture in Gilyen-Chen-Doriguello-Kastoryano arXiv:2405.20322), with a Metropolis counterexample and Pick-matrix/Cauchy-kernel methods. Context: ${ROOT}/attempts/gibbs-mixing-3/final.md (results + which prior works are actually used), ${ROOT}/attempts/final_selection.md (paper brief), local tex corpus in ${ROOT}/literature/gibbs-mixing/.\n\nBuild the COMPLETE, PROVENANCE-VERIFIED bibliography and related-work draft. Coverage required: (a) the quantum Gibbs sampling line (Davies generators; quantum Metropolis; Szegedy-style walks; the modern exact-detailed-balance samplers: Chen-Kastoryano-Brandao-Gilyen and successors; GCDK itself; Leng-Jiang-Lin 2604.22996; the 2025-26 wave from our Phase 1 data - check ${ROOT}/data/scirate/top_2026ytd.json and ${ROOT}/literature/gibbs-mixing/open_problems_verified.json for the current papers); (b) the imported-tool lineage: Schur multipliers and triangular truncation (Kwapien-Pelczynski; Bhatia; Bhatia-Choi-Davis), Cauchy/Pick matrices and Nevanlinna-Pick theory, Schur product theorem; (c) mixing-time/functional-inequality context for why the constant matters; (d) QSVT/block-encoding query-cost framework. Aim: every claim the paper will make about a prior work is supported by that work's actual text.\n\nVERIFICATION PROTOCOL (non-negotiable): every bibliography entry must be verified against the arXiv API or the publisher record fetched THIS session (title, author list, year, id); for the ~10 works whose CONTENT the paper characterises (not just cites), download tex source (export.arxiv.org/e-print, 3s spacing) into ${ROOT}/literature/gibbs-mixing/ and record file+line evidence for the characterisation in a provenance table. Books/pre-arXiv classics: verify against publisher/zbMATH records via web search and mark verification source. NO entry enters the .bib without a verification row.\n\nDELIVERABLES: ${PAPER}/references.bib (clean BibTeX, arxiv eprint fields, DOIs where known); ${PAPER}/related_work.md (1.5-2 pages of draft prose for the paper's related-work + context paragraphs, every sentence keyed to bib entries); ${PAPER}/provenance_table.md (entry -> verification source -> content-evidence file:line). Return the summary.`,
    { label: 'litreview', phase: 'Prepare', model: 'opus', effort: 'high', schema: {
        type: 'object',
        properties: {
          n_entries: { type: 'number' },
          n_content_verified: { type: 'number' },
          gaps: { type: 'array', items: { type: 'string' } },
          files: { type: 'array', items: { type: 'string' } },
        },
        required: ['n_entries', 'n_content_verified', 'files'],
      } }
  ),
  () => agent(
    `You are the figures lead for the QIP 2027 primary submission (sharp constant 1/2 for the coherent Gibbs-sampler discriminant; Metropolis counterexample; Pick-matrix method). Inputs: ${ROOT}/attempts/gibbs-mixing-3/final.md + the scripts and .out files in ${ROOT}/attempts/gibbs-mixing-3/ (the quantitative record), ${ROOT}/attempts/final_selection.md (which figures the selection judge suggested).\n\nProduce 3-4 publication-grade figures, ALL GENERATED FROM ACTUAL COMPUTED DATA - never draw a curve freehand. Pipeline per figure: (1) a Python script in ${PAPER}/figures/src/ that RUNS the relevant computation (reusing/extending the dossier scripts, fixed seeds) and writes a CSV to ${PAPER}/figures/data/; (2) a standalone TikZ/pgfplots .tex in ${PAPER}/figures/ that reads the CSV via \\addplot table and compiles standalone (verify with pdflatex); (3) a caption draft stating exactly what was computed, with script name. Candidate figures (pick the strongest, you may substitute better ones the data supports): (A) the filter functions f_G vs Metropolis weight on the Bohr axis with the 1/2 vs >1/2 outcome annotated - the paper's conceptual picture; (B) kappa(lambda) with sup = 1/2 not attained and kappa(1) = 1/8 marked, from exact/high-precision evaluation; (C) the certified-relative-gap comparison old-vs-new across n (log scale, the ~10^3 factor visible) on GCDK's Pauli-lattice model, honestly labeled as reconstruction-dependent (~650-1250 band, show the band); (D) extremal-search evidence: max ratio vs d with error bars showing flatness within convergence spread (three digits only, per the referee). ${PALETTE} Typography: pgfplots axis fonts \\small, consistent sizing for a 10-page article (figures ~0.75\\textwidth), no titles inside plots (captions carry meaning).\n\nDELIVERABLES: the figure .tex files + data CSVs + src scripts + ${PAPER}/figures/README.md (regeneration instructions). Every figure must compile standalone with zero errors. Return the summary.`,
    { label: 'figures', phase: 'Prepare', model: 'opus', effort: 'high', schema: {
        type: 'object',
        properties: {
          figures: { type: 'array', items: { type: 'object', properties: {
            name: { type: 'string' }, shows: { type: 'string' }, data_script: { type: 'string' },
          }, required: ['name', 'shows', 'data_script'] } },
          all_compile: { type: 'boolean' },
          notes: { type: 'string' },
        },
        required: ['figures', 'all_compile'],
      } }
  ),
])

log(`Repairs: ${repairs ? repairs.blocking_fixed + ' blocking fixed, LCU ' + repairs.lcu_outcome : 'FAILED'}; Bib: ${litreview ? litreview.n_entries + ' entries, ' + litreview.n_content_verified + ' content-verified' : 'FAILED'}; Figures: ${figures ? figures.figures.length + (figures.all_compile ? ' (all compile)' : ' (COMPILE FAILURES)') : 'FAILED'}`)

phase('Write')

const draft = await agent(
  `You are the writer of the QIP 2027 primary submission. Inputs (all mandatory reading): ${ROOT}/attempts/gibbs-mixing-3/final_v2.md (the corrected dossier - THE single source of mathematical truth; where final_v2.md and anything else disagree, final_v2.md wins), ${ROOT}/attempts/gibbs-mixing-3/repairs_log.md, ${ROOT}/attempts/final_selection.md (paper brief: abstract sketch, section skeleton, page budget, title candidates), ${PAPER}/references.bib + related_work.md + provenance_table.md, ${PAPER}/figures/ (compiled TikZ figures + captions).\n\nWRITE THE FULL PAPER at ${PAPER}/main.tex. Specs:\n- Class: article, 11pt, a4paper; amsmath/amsthm/amssymb, microtype, hyperref (links in the house petrol blue RGB 31,78,100), cleveref, natbib with plainnat, pgfplots for the figures (\\input the figure files).\n- TITLE: choose from the three candidates in final_selection.md (default to the "Half Measures" one unless you have a clearly better variant of the same joke). Author block: a single line "\\author{[anonymized for review]}" - authorship is deliberately left for the campaign owner to decide.\n- Abstract <= 12 lines, containing: the proved sharp 1/2 (optimal, not attained), the honest headline ("the first bound on the discriminant that is simultaneously beta*||H||-independent and quantitatively useful; the published constant, our reconstruction ~650-1250, never beats the elementary log bound below beta||H|| ~ e^6032"), the certified-gap improvement with its scoping, and the Glauber-vs-Metropolis dichotomy with the exact witness.\n- INTRO: ONE PAGE. Opening paragraph a QIP audience wants to read (Gibbs samplers as the current workhorse; the discriminant as the object; the dangling conjecture). State main theorems informally. One paragraph of technique (Cauchy kernel positivity + Pick identity + Schur product theorem - stress the import). One paragraph roadmap.\n- Body per the selection skeleton (~10 pages before references): preliminaries kept minimal; the one-page elementary proof as the centerpiece with the second (L^2 contraction) proof in an appendix; sharpness/non-attainment; the downstream section EXACTLY as scoped by final_v2.md (no resurrected over-claims - every deleted quantifier stays deleted); the Metropolis section leading with the provable Pick-criterion failure; open problems (sharp Metropolis constant; Nevanlinna-Pick characterisation). Figures placed where they carry argument weight.\n- Every attribution final_v2.md marks as GCDK's stays attributed; "our reconstruction" language wherever mandated; three-digit numerics with stated error bars.\n- COMPILE: latexmk -pdf until zero errors; fix all overfull boxes > 10pt; confirm page count (10 +- 1 before references) with pdfinfo or page counting; all figures render; all \\cref resolve; zero undefined citations.\n\nAlso write ${PAPER}/SUBMISSION_NOTES.md: title rationale (spell out the pun), page count, checklist of referee-risk items and where each is addressed in the text, and anything the campaign owner must decide before submission (author list, arXiv category quant-ph, the weekly scoop-watch). Return the summary.`,
  { label: 'writer', phase: 'Write', model: 'opus', effort: 'xhigh', schema: {
      type: 'object',
      properties: {
        title: { type: 'string' },
        pages_before_refs: { type: 'number' },
        compiled_clean: { type: 'boolean' },
        n_figures: { type: 'number' },
        n_refs: { type: 'number' },
        open_items: { type: 'array', items: { type: 'string' } },
        pdf: { type: 'string' },
      },
      required: ['title', 'pages_before_refs', 'compiled_clean', 'n_figures', 'n_refs', 'pdf'],
    } }
)

return {
  repairs, litreview_summary: litreview, figures_summary: figures, draft,
  output_tokens_spent: budget.spent(),
}