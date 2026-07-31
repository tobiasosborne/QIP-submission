export const meta = {
  name: 'qip-phase3-audition',
  description: 'Audition 8 shortlisted open problems: attack each, adversarially refute claimed progress, judge survivors',
  phases: [
    { title: 'Attack', detail: 'one opus attacker per problem; kill-tests first, then the attack sketch', model: 'opus' },
    { title: 'Refute', detail: 'two adversarial reviewers per problem that claims progress', model: 'opus' },
    { title: 'Judge', detail: 'rank auditions, pick survivors for the deep-solve round', model: 'opus' },
  ],
}

const root = args.root

const PROBLEMS = [
  { id: 'gibbs-mixing-3', slug: 'gibbs-mixing', name: 'Sharp constant (conjectured 1/2, proven ~46) in the coherent quantum Metropolis discriminant bound of Gilyen-Chen-Doriguello-Kastoryano arXiv:2405.20322' },
  { id: 'magic-1', slug: 'magic', name: 'Mehraban-Tahmasbi conjecture delta_k >= 2^-k/C for stabilizer fidelity vs stabilizer rank (arXiv:2410.24202; best known 2^-Theta(k log k) via arXiv:2503.04101)' },
  { id: 'learning-10', slug: 'learning', name: 'Pauli sparsity vs Pauli dimensionality: does k = O(sqrt(s) polylog s) hold for unitaries (arXiv:2510.00168)' },
  { id: 'shannon-entropy-1', slug: 'shannon-entropy', name: 'Sharp continuity modulus for quantum mutual information extending the July 2026 sharp conditional-entropy modulus (arXiv:2607.24687)' },
  { id: 'qldpc-ft-2', slug: 'qldpc-ft', name: 'Minimal CCZ count over self-dual bases of F_1024 in constant-overhead distillation, Open Question 3 of Wills-Hsieh-Yamasaki arXiv:2408.07764' },
  { id: 'gibbs-mixing-7', slug: 'gibbs-mixing', name: 'Slow mixing (e^Omega(n)) for Davies/CKG Gibbs samplers of the transverse-field Curie-Weiss model via Schur-Weyl instead of Lieb-Robinson (arXiv:2411.04300 + technique from arXiv:2607.21798)' },
  { id: 'magic-3', slug: 'magic', name: 'Gaussian rank of two copies of the fermionic magic state: chi_G(|M> tensor 2) = 4, Cudby-Strelchuk arXiv:2307.12654' },
  { id: 'lieb-robinson-4', slug: 'lieb-robinson', name: 'Conjecture DC: polynomial (not exponential) prefactors in short-range high-temperature Gibbs clustering, Capel-Moscolari-Teufel-Wessel arXiv:2310.09182' },
]

const ATTACK_SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    verdict: { type: 'string', enum: ['DEAD', 'STUCK', 'PARTIAL', 'STRONG'] },
    headline_progress: { type: 'string' },
    claims: { type: 'array', items: { type: 'object', properties: {
      label: { type: 'string' }, type: { type: 'string', enum: ['THEOREM', 'NUMERICS', 'CONJECTURE', 'COUNTEREXAMPLE'] }, oneline: { type: 'string' },
    }, required: ['label', 'type', 'oneline'] } },
    confidence: { type: 'number' },
    file: { type: 'string' },
  },
  required: ['id', 'verdict', 'headline_progress', 'claims', 'confidence', 'file'],
}

const REFUTE_SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    claim_verdicts: { type: 'array', items: { type: 'object', properties: {
      claim: { type: 'string' }, verdict: { type: 'string', enum: ['CONFIRMED', 'GAP', 'FALSE', 'UNVERIFIABLE'] }, note: { type: 'string' },
    }, required: ['claim', 'verdict'] } },
    overall: { type: 'string' },
    file: { type: 'string' },
  },
  required: ['id', 'claim_verdicts', 'overall', 'file'],
}

phase('Attack')

const audition = await pipeline(
  PROBLEMS,
  p => agent(
    `You are a research mathematician auditioning an open problem for a QIP 2027 submission campaign. Problem: ${p.name}.\n\nYOUR DOSSIER (read all three before any mathematics):\n1. The section for "${p.id}" in ${root}/analysis/problem_shortlist.md - exact statement, attack sketch, KILL CRITERIA.\n2. The entry "${p.id}" in ${root}/literature/${p.slug}/open_problems_verified.json.\n3. The actual tex sources in ${root}/literature/${p.slug}/<arxiv_id>/ - RE-DERIVE the problem statement from the source tex yourself; do not trust the dossier's paraphrase blindly, it may contain subtle errors. If you need a paper not present locally, download its tex source from https://export.arxiv.org/e-print/<id> (3s between requests) into that directory.\n\nPROTOCOL:\n(0) Openness spot-check (15 min): quick web + Semantic Scholar search for a resolution posted since the dossier was written.\n(1) KILL TESTS FIRST: execute the dossier's cheapest decisive tests before any real work. A clean kill is a SUCCESSFUL audition outcome - report DEAD with evidence and stop.\n(2) ATTACK: follow the dossier's sketch but deviate freely when the mathematics tells you to. Python numerics: numpy/scipy/sympy/cvxpy/galois/networkx are installed; save every script you run in ${root}/attempts/${p.id}/ with fixed seeds so results are reproducible; for any number that matters, cross-check with an independent second implementation or an analytic sanity case.\n(3) Push until you either hit a genuine wall or have the main result.\n\nABSOLUTE RIGOR RULES: Label every claim as exactly one of THEOREM (complete proof written out in full - every step, no "it is easy to see"), NUMERICS (script + output + what it does and does not establish), CONJECTURE (motivated guess), or COUNTEREXAMPLE (explicit object + verification). Never present a sketch as a proof. An honest STUCK beats an inflated PARTIAL - later adversarial review will check every line and inflation costs the campaign more than failure.\n\nDELIVERABLE: ${root}/attempts/${p.id}/audition.md with sections: Openness re-check / Kill-test results / Statement (as re-derived from source tex) / Work log (what you tried, in order, including dead ends) / Claims (numbered, labeled, complete proofs inline) / Obstructions (the precise mathematical wall, if stuck) / Verdict / Path to 10 pages (what remains, estimated difficulty). VERDICT MEANING: DEAD = kill criterion hit or problem already resolved; STUCK = alive but no real traction gained; PARTIAL = nontrivial new results proved but headline not reached; STRONG = headline result essentially in hand. Set confidence in [0,1] that your Claims section survives hostile expert review. Return the structured summary.`,
    { label: `attack:${p.id}`, phase: 'Attack', model: 'opus', effort: 'high', schema: ATTACK_SCHEMA }
  ),
  (att, p) => {
    if (!att || (att.verdict !== 'PARTIAL' && att.verdict !== 'STRONG')) return { att, refutations: [] }
    const mk = n => agent(
      `You are a hostile referee. A researcher claims progress on: ${p.name}. Their report: ${root}/attempts/${p.id}/audition.md (scripts in the same directory; problem ground truth in ${root}/literature/${p.slug}/, entry "${p.id}" in open_problems_verified.json there).\n\nYour job is to BREAK it. For every numbered claim: (a) THEOREMs - check the proof line by line; hunt for unjustified steps, wrong constants, quantifier slips, misapplied cited results (open the cited tex source and check the exact statement being invoked); attempt small-case counterexamples with your own independent code. (b) NUMERICS - rerun their scripts; then stress-test with different seeds, sizes, and parameter ranges of YOUR choosing; check for silent numerical issues (conditioning, tolerance, complex phases). (c) COUNTEREXAMPLEs - verify the object does what is claimed. (d) Check the overall logic: do the claims, even if individually true, actually constitute the progress the headline asserts? Is the re-derived problem statement faithful to the source tex?\n\nPer-claim verdicts: CONFIRMED (checked and correct), GAP (correct-looking but a specific step is unjustified - name it), FALSE (wrong - give the counterexample or the error), UNVERIFIABLE (cannot be checked as written). Default skeptical: if a step resists verification after honest effort, that is GAP, not CONFIRMED. But be fair - your goal is truth, not maximal carnage; a correct proof deserves CONFIRMED.\n\nWrite ${root}/reviews/${p.id}_refute_${n}.md with your full analysis. Return the structured verdicts.`,
      { label: `refute${n}:${p.id}`, phase: 'Refute', model: 'opus', effort: 'high', schema: REFUTE_SCHEMA }
    )
    return parallel([() => mk(1), () => mk(2)]).then(refutations => ({ att, refutations: refutations.filter(Boolean) }))
  }
)

const done = audition.filter(Boolean)
log(`Auditions: ${done.map(r => `${r.att ? r.att.id + '=' + r.att.verdict : 'FAILED'}`).join(', ')}`)

phase('Judge')

const verdicts = await agent(
  `You are the audition judge for a QIP 2027 submission campaign. Inputs: for each of the eight problems ${PROBLEMS.map(p => p.id).join(', ')}: the attacker report ${root}/attempts/<id>/audition.md and, where progress was claimed, the two hostile reviews ${root}/reviews/<id>_refute_{1,2}.md. Context: ${root}/analysis/problem_shortlist.md (the original rationale per problem).\n\nTASK: decide which problems advance to the deep-solve round. Rules: (1) A claim counts only to the extent the refutations CONFIRM it; treat GAP as unproven-but-possibly-fixable (judge how deep the gap is from the refuters' specifics), FALSE as toxic (does the attack survive at all without it?). (2) Rank surviving candidates by: verified progress already in hand, remaining distance to a complete ~10-page paper, both-ways-publishable safety, area heat, and the wow factor of the imported technique. (3) Select 1-3 survivors. If fewer than 2 auditions produced viable candidates, name which reserve(s) from problem_shortlist.md should be auditioned next round and why. (4) For each survivor write concrete marching orders for the deep-solve round: which confirmed claims to build on, which gaps to close first, what the target theorem statement is, and what would still count as a submittable result if the full target fails.\n\nWrite ${root}/attempts/audition_verdicts.md with the full reasoning. Return the structured decision.`,
  { label: 'audition-judge', phase: 'Judge', model: 'opus', effort: 'xhigh', schema: {
      type: 'object',
      properties: {
        survivors: { type: 'array', items: { type: 'object', properties: {
          id: { type: 'string' }, verified_progress: { type: 'string' }, marching_orders: { type: 'string' }, target_theorem: { type: 'string' },
        }, required: ['id', 'verified_progress', 'marching_orders', 'target_theorem'] } },
        eliminated: { type: 'array', items: { type: 'object', properties: {
          id: { type: 'string' }, reason: { type: 'string' },
        }, required: ['id', 'reason'] } },
        promote_reserves: { type: 'array', items: { type: 'string' } },
        file: { type: 'string' },
      },
      required: ['survivors', 'eliminated', 'file'],
    } }
)

return {
  auditions: done.map(r => r.att ? { id: r.att.id, verdict: r.att.verdict, confidence: r.att.confidence, n_claims: r.att.claims.length, refuted: r.refutations.length } : null).filter(Boolean),
  verdicts,
  output_tokens_spent: budget.spent(),
}