export const meta = {
  name: 'qip-phase5-consolidation',
  description: 'Close the gaps on the three audition survivors, adversarially re-review all new material, select the final paper target',
  phases: [
    { title: 'Close', detail: 'openness sweep + marching-order gap closure per survivor', model: 'opus' },
    { title: 'Re-refute', detail: 'two fresh hostile reviewers per survivor on the consolidated dossier', model: 'opus' },
    { title: 'Select', detail: 'final selection: primary paper target + backup', model: 'opus' },
  ],
}

const ROOT = '/home/tobias/Projects/QIP-submission/campaign'

const TRACKS = [
  { id: 'gibbs-mixing-3', slug: 'gibbs-mixing', brief: 'The GCDK sharp-constant theorem (audition verdict STRONG: target proved). Marching orders in the gibbs-mixing-3 section of attempts/audition_verdicts.md: day-1 openness sweep is MANDATORY AND BLOCKING (check for v3 of arXiv:2405.20322, new papers by Gilyen/Chen/Doriguello/Kastoryano since Jan 2026, free-text searches on the discriminant constant; if scooped, record it prominently and stop). Then the six numbered gap items, foremost item (1): the downstream complexity bookkeeping through GCDK sections 5-6 (which statements carry the ~722 constant; the resulting query-cost/block-encoding-subnormalisation improvement for coherent quantum Gibbs sampling) - this is the Fawzi-facing framing and the only substantial remaining work. Then the Metropolis-framing rewrite, out-file re-syncs, the two constant-comparison fixes, the exact-arithmetic replacement of verify_proof.py S3/S3-prime, and the d=3 Metropolis suprema reconciliation with error bars.' },
  { id: 'magic-3', slug: 'magic', brief: 'chi_G(|M> tensor 2) = 4. Marching orders in the magic-3 section of attempts/audition_verdicts.md: (1) day-1 housekeeping - adopt refuter 2 Groebner/ideal-membership proof of Claim 4, fix the (2,2) bidegree sign, DELETE the false strictly-stronger-than-Cudby-Strelchuk claim and restate as incomparable, add the missing chart hypothesis to the section-8 criterion, fix s06_core.py line 102, re-derive Claim 11 table with the scaling symmetry fixed. (2) THE WHOLE GAME: gap (O), the non-vacuum chart, by stratification over (p,q) classes (0,0)/(1,1)/(2,0)/(2,2) - attack (1,1) FIRST, rebuilding the degree bookkeeping in the shifted grading from scratch (do NOT hunt for another chart change; that is proven impossible). Make a serious, sustained attempt. (3) If (1,1) does not yield, ship the designated fallback paper shape (classification-led, dense-open statement) exactly as specified in the verdicts file - it is publishable and honest.' },
  { id: 'qldpc-ft-2', slug: 'qldpc-ft', brief: 'min_B N_CCZ(F_1024) = 34 and C_min(10) <= 16. Marching orders in the qldpc-ft-2 section of attempts/audition_verdicts.md: reframe to lead with C_min(10) <= 16 (basis-free, 4.375x vs published 70) with the threshold consequence earned via refuter 2 single-qudit-error argument. Priority gaps: (1) ANY rigorous lower bound on C_min(10) - try catalecticant/substitution-method rank bounds for symmetric cubic forms over F_2, or the confirmed identity 3*N_CCZ(B) = sum_{i<j} wt_B(z_ij) plus character-sum estimates (the isotropic-subspace route is confirmed dead, the counting bound invalid). (2) Claim 6 N_CCZ = s mod 4 for s >= 5 - must consume f = tr(x^7) specifically; the mod-2 reformulation is a confirmed tautology, only the mod-12 identity has content. (3) The general-s tensor-product construction with explicit O(s^2) upper bound (judged medium difficulty). (4) The half-day housekeeping list (6820156->6820166, s=11 is <= 47 not exact, honest independent-check count of three, fix or delete step11, earned threshold argument, replace reducible polys[14], fresh openness sweep). If (1) and (2) resist, ship the certified fallback as-is.' },
]

const CLOSE_SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    openness: { type: 'string', enum: ['CLEAR', 'SCOOPED', 'CONTESTED'] },
    openness_evidence: { type: 'string' },
    gaps_closed: { type: 'array', items: { type: 'string' } },
    gaps_remaining: { type: 'array', items: { type: 'string' } },
    final_shape: { type: 'string' },
    confidence: { type: 'number' },
    file: { type: 'string' },
  },
  required: ['id', 'openness', 'openness_evidence', 'gaps_closed', 'gaps_remaining', 'final_shape', 'confidence', 'file'],
}

const REFUTE_SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    claim_verdicts: { type: 'array', items: { type: 'object', properties: {
      claim: { type: 'string' }, verdict: { type: 'string', enum: ['CONFIRMED', 'GAP', 'FALSE', 'UNVERIFIABLE'] }, note: { type: 'string' },
    }, required: ['claim', 'verdict'] } },
    overall: { type: 'string' },
    submission_ready: { type: 'boolean' },
    file: { type: 'string' },
  },
  required: ['id', 'claim_verdicts', 'overall', 'submission_ready', 'file'],
}

phase('Close')

const consolidated = await pipeline(
  TRACKS,
  t => agent(
    `You are the deep-solve lead for candidate "${t.id}" in a QIP 2027 submission campaign. ${t.brief}\n\nFULL CONTEXT (read in this order): (1) the "${t.id}" sections of ${ROOT}/attempts/audition_verdicts.md - your complete marching orders, including what is CONFIRMED (build on it, do not re-prove it), what is FALSE (delete/replace), and the fallback shape; (2) the audition report ${ROOT}/attempts/${t.id}/audition.md and its scripts; (3) the hostile reviews ${ROOT}/reviews/${t.id}_refute_1.md and _refute_2.md - every specific defect they name must be addressed; (4) source tex in ${ROOT}/literature/${t.slug}/.\n\nRIGOR RULES (unchanged): THEOREM means complete proof written out; NUMERICS means saved reproducible script + honest error bars; never present a sketch as a proof; an honestly-scoped fallback beats an inflated target. Python numerics: numpy/scipy/sympy/cvxpy/galois/networkx available; save everything in ${ROOT}/attempts/${t.id}/.\n\nDELIVERABLE: ${ROOT}/attempts/${t.id}/final.md - the complete consolidated result dossier from which a paper can be transcribed without consulting anything else: full theorem statements in final form, complete proofs incorporating every fix, numerics tables with error bars and script references, the downstream-consequences section, an honest limitations note, and a short "what changed since the audition" log. Return the structured summary (openness: CLEAR/SCOOPED/CONTESTED with evidence; final_shape: one paragraph describing the paper this dossier now supports).`,
    { label: `close:${t.id}`, phase: 'Close', model: 'opus', effort: 'xhigh', schema: CLOSE_SCHEMA }
  ),
  (closed, t) => {
    if (!closed) return { closed: null, refutations: [] }
    const mk = n => agent(
      `You are a fresh hostile referee (you have NOT seen this material before - form your own view). Candidate "${t.id}" of a QIP 2027 submission campaign has a consolidated result dossier at ${ROOT}/attempts/${t.id}/final.md (scripts alongside; source tex ground truth in ${ROOT}/literature/${t.slug}/; earlier hostile reviews in ${ROOT}/reviews/${t.id}_refute_{1,2}.md - read them LAST so they do not anchor you).\n\nBreak it: (a) every THEOREM proof line by line, with special hostility toward material that changed since the audition (the "what changed" log tells you where to look) - re-derive key computations with your own independent code; (b) rerun and stress-test all NUMERICS (fresh seeds, harder instances, tolerance sensitivity); (c) verify every citation of the source papers against the actual tex (exact statement, exact constant, exact hypotheses); (d) judge the FRAMING: is every sentence of the stated abstract/headline earned by the proofs, with no over-claim a QIP referee could puncture? (e) confirm the openness-sweep evidence is what it claims to be.\n\nVerdicts per claim: CONFIRMED / GAP (name the step) / FALSE (give the error or counterexample) / UNVERIFIABLE. Set submission_ready = true only if you would be comfortable seeing this submitted with your name adjacent to it. Write ${ROOT}/reviews/${t.id}_final_refute_${n}.md. Return structured verdicts.`,
      { label: `rerefute${n}:${t.id}`, phase: 'Re-refute', model: 'opus', effort: 'high', schema: REFUTE_SCHEMA }
    )
    return parallel([() => mk(1), () => mk(2)]).then(refutations => ({ closed, refutations: refutations.filter(Boolean) }))
  }
)

const done = consolidated.filter(Boolean).filter(r => r.closed)
log(`Consolidated: ${done.map(r => `${r.closed.id}(${r.closed.openness}, conf ${r.closed.confidence}, ready ${r.refutations.filter(x => x.submission_ready).length}/${r.refutations.length})`).join('; ')}`)

phase('Select')

const selection = await agent(
  `You are making the final selection for a QIP 2027 submission campaign (talk deadline 5 Oct 2026). Inputs: for each of gibbs-mixing-3, magic-3, qldpc-ft-2: the consolidated dossier ${ROOT}/attempts/<id>/final.md, the two fresh hostile reviews ${ROOT}/reviews/<id>_final_refute_{1,2}.md, and the campaign context ${ROOT}/analysis/predictions.md (area heat, PC alignment) plus ${ROOT}/attempts/audition_verdicts.md.\n\nDecide: (1) PRIMARY paper target - the single candidate the campaign writes up for submission. Criteria in order: correctness confidence after all reviews (a confirmed sharp theorem beats a stronger-sounding but gappier claim); headline quality for the QIP audience ("we improve constant X from a to b" concreteness); area heat and PC fit per predictions.md; 10-page fit; the wow factor of the technique. (2) BACKUP - kept warm in case a fatal flaw or scoop emerges during writing. (3) For the primary: a one-page paper brief for the writing team: proposed abstract (12 lines max), section skeleton with page budget summing to ~10 + references, which figures/visualisations the data supports (there must be TikZ-able quantitative content - name the specific tables/curves in the dossier), 3 candidate titles each containing an OBVIOUS play on words, and the 6-10 core references with arxiv ids. (4) Anything in the dossier a QIP PC would flag that the writing team must pre-empt.\n\nWrite ${ROOT}/attempts/final_selection.md. Return the structured decision.`,
  { label: 'final-selection', phase: 'Select', model: 'opus', effort: 'xhigh', schema: {
      type: 'object',
      properties: {
        primary: { type: 'string' },
        backup: { type: 'string' },
        primary_rationale: { type: 'string' },
        titles: { type: 'array', items: { type: 'string' } },
        pc_risks: { type: 'array', items: { type: 'string' } },
        file: { type: 'string' },
      },
      required: ['primary', 'backup', 'primary_rationale', 'titles', 'file'],
    } }
)

return {
  tracks: done.map(r => ({ id: r.closed.id, openness: r.closed.openness, confidence: r.closed.confidence, ready_votes: r.refutations.filter(x => x.submission_ready).length, final_shape: r.closed.final_shape })),
  selection,
  output_tokens_spent: budget.spent(),
}