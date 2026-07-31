export const meta = {
  name: 'qip-phase7-pc-review',
  description: 'Simulated QIP PC review: five past-PC personas score the paper, meta-review decides, revision applies; loop to acceptance or 3 rounds',
  phases: [
    { title: 'Review', detail: 'five PC personas, fresh eyes each round', model: 'opus' },
    { title: 'Decide', detail: 'meta-review aggregation', model: 'opus' },
    { title: 'Revise', detail: 'apply required changes, recompile', model: 'opus' },
  ],
}

const ROOT = '/home/tobias/Projects/QIP-submission/campaign'
const PAPER = ROOT + '/paper'

const PERSONAS = [
  { key: 'it-chair', spec: 'Quantum information theory topic chair (in the mould of the QIP 2026 information-theory topic chair and QIP 2027 chair Omar Fawzi: quantum Shannon theory, algorithmic quantum information, SDP methods). You care about: whether the sharp constant is genuinely proved at the stated generality; whether every quantitative claim about prior work (especially the reconstructed ~650-1250 published constant) is scrupulously fair; whether the abstract survives word-by-word scrutiny; whether the open problems are well-posed.' },
  { key: 'alg-chair', spec: 'Quantum algorithms topic chair: block-encodings, QSVT, quantum walks, Gibbs samplers as algorithms. You know the GCDK/CKG/Davies line and the 2025-26 Gibbs-sampling wave intimately. You care about: the certificate-vs-circuit distinction (push HARD on whether the paper is honest about what improves query complexity and what does not); the scoping against Leng-Jiang-Lin-type routes that avoid block-encoding the discriminant; whether Theorem 5 and Propositions N-prime and L are correctly interfaced to the QSVT cost model.' },
  { key: 'math-phys', spec: 'Mathematical physicist on the PC: open quantum systems, quantum Markov semigroups, mixing times, with real operator-theory background (Schur multipliers, complete positivity, Nevanlinna-Pick). You referee the mathematics itself: re-derive the core proof line by line (the Cauchy-kernel positivity, the Pick identity, the Schur product step), check sharpness/non-attainment, check the Metropolis counterexample arithmetic exactly, and verify the second proof in the appendix is genuinely independent.' },
  { key: 'ham-complexity', spec: 'Hamiltonian complexity person (local Hamiltonians, spectral gaps, QMA landscape). You care about: the parent-Hamiltonian gap certificates (is the certified relative gap correctly derived and honestly compared - old vs new, the beta=0 exactness, the instances-tested caveat); whether Theta(n) claims are properly scoped; whether the paper matters to the Hamiltonian-complexity-adjacent QIP audience and says so without overclaiming.' },
  { key: 'veteran', spec: 'A veteran of many QIP PCs, generalist, famously grumpy about overclaiming and about papers that are correct but do not matter. You judge: significance for QIP 2027 specifically (would this make a strong talk? is the topic timing right?); clarity for a broad quantum-information audience (is the 1-page intro actually readable? do the figures earn their space?); whether the title/abstract promise exactly what the paper delivers; formatting, length, and citation practice. You also spot-check 5 random references for existence and accuracy.' },
]

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    persona: { type: 'string' },
    score: { type: 'number', minimum: -3, maximum: 3 },
    confidence: { type: 'number', minimum: 1, maximum: 5 },
    summary: { type: 'string' },
    required_changes: { type: 'array', items: { type: 'string' } },
    suggestions: { type: 'array', items: { type: 'string' } },
    file: { type: 'string' },
  },
  required: ['persona', 'score', 'confidence', 'summary', 'required_changes', 'file'],
}

let round = 1
let accepted = false
let lastMeta = null
const history = []

while (round <= 3 && !accepted) {
  const reviews = await parallel(PERSONAS.map(p => () => agent(
    `You are simulating a QIP 2027 programme-committee reviewer. PERSONA: ${p.spec}\n\nYou are reviewing submission: ${PAPER}/main.tex (compiled PDF at ${PAPER}/main.pdf; figures in ${PAPER}/figures/; bibliography ${PAPER}/references.bib).${round > 1 ? ` This is round ${round}: the authors revised in response to earlier reviews; their response letter is ${PAPER}/response_round${round - 1}.md - judge the CURRENT paper on its merits, using the letter only to check the revisions are real.` : ''}\n\nGROUND RULES: you see ONLY the submission and the public literature - you have NO access to the authors' internal notes (do not read anything under ${ROOT}/attempts/ or ${ROOT}/reviews/). You may download arXiv tex sources (export.arxiv.org/e-print/<id>, 3s spacing) to check claims against cited works, and you may write your own scripts (numpy/scipy/sympy/mpmath available) to re-derive computations - for any mathematical claim you doubt, CHECK it rather than merely doubting it.\n\nWrite a complete QIP-style review: (1) summary of claims in your own words; (2) evaluation of correctness (with what you personally verified and how), significance, novelty, clarity, and fit/timing for QIP 2027; (3) numbered REQUIRED changes (things that must change before you would accept - be specific, quote the offending line); (4) numbered optional suggestions; (5) verdict paragraph: would you fight for this talk? SCORE on the QIP scale: +3 must-accept ... 0 borderline ... -3 strong reject; CONFIDENCE 1-5. A required change must be actionable without new mathematics unless you genuinely believe the mathematics is wrong - in that case say exactly where.\n\nWrite the review to ${ROOT}/reviews/pc_round${round}_${p.key}.md. Return the structured summary with persona="${p.key}".`,
    { label: `r${round}:${p.key}`, phase: 'Review', model: 'opus', effort: 'high', schema: REVIEW_SCHEMA }
  )))

  const valid = reviews.filter(Boolean)
  log(`Round ${round} scores: ${valid.map(r => `${r.persona}:${r.score}`).join(' ')}`)

  lastMeta = await agent(
    `You are the meta-reviewer (area chair) for a simulated QIP 2027 PC evaluation, round ${round}. Read the five reviews ${ROOT}/reviews/pc_round${round}_{${PERSONAS.map(p => p.key).join(',')}}.md and the paper ${PAPER}/main.tex.${round > 1 ? ` Also read ${PAPER}/response_round${round - 1}.md and the previous decision ${ROOT}/reviews/pc_decision_round${round - 1}.md to confirm prior required changes were addressed.` : ''}\n\nDecide: ACCEPT (paper is submission-ready as-is: no reviewer has a remaining required change you consider valid, scores support a QIP talk), MINOR (small required changes, one revision pass suffices), or MAJOR (substantive required changes). Adjudicate conflicts between reviewers explicitly - if a required change is wrong or would make the paper worse, overrule it WITH reasoning. Consolidate the surviving required changes into one deduplicated, numbered, actionable list ordered by importance. Write ${ROOT}/reviews/pc_decision_round${round}.md. Return the structured decision.`,
    { label: `meta:r${round}`, phase: 'Decide', model: 'opus', effort: 'xhigh', schema: {
        type: 'object',
        properties: {
          decision: { type: 'string', enum: ['ACCEPT', 'MINOR', 'MAJOR'] },
          consolidated_changes: { type: 'array', items: { type: 'string' } },
          rationale: { type: 'string' },
          file: { type: 'string' },
        },
        required: ['decision', 'consolidated_changes', 'rationale', 'file'],
      } }
  )

  history.push({ round, scores: valid.map(r => ({ p: r.persona, s: r.score })), decision: lastMeta ? lastMeta.decision : 'META_FAILED' })

  if (!lastMeta || lastMeta.decision === 'ACCEPT') { accepted = true; break }

  await agent(
    `You are the revision lead for the QIP 2027 submission "${PAPER}/main.tex". The round-${round} PC decision is ${ROOT}/reviews/pc_decision_round${round}.md (consolidated required changes) and the five underlying reviews are ${ROOT}/reviews/pc_round${round}_*.md. The mathematical ground truth is ${ROOT}/attempts/gibbs-mixing-3/final_v2.md - you may NOT invent new mathematics; if a required change demands mathematics not in the dossier, either (a) find it already proved in the dossier and surface it, or (b) rescope the text honestly (weaken the claim, add the caveat, or move it to the open-problems section) and record why in the response letter. All other changes: apply them fully.\n\nAfter editing: recompile with latexmk -pdf until zero errors, keep the body within 12 pages before references, keep all figures rendering and all citations resolving. Write ${PAPER}/response_round${round}.md: a point-by-point response letter (change -> what was done -> where in the tex), including honest 'not done because' entries where applicable. Update ${PAPER}/SUBMISSION_NOTES.md if any owner-decision item changed. Return the structured summary.`,
    { label: `revise:r${round}`, phase: 'Revise', model: 'opus', effort: 'xhigh', schema: {
        type: 'object',
        properties: {
          changes_applied: { type: 'number' },
          changes_declined: { type: 'number' },
          compiled_clean: { type: 'boolean' },
          pages_body: { type: 'number' },
          notes: { type: 'string' },
        },
        required: ['changes_applied', 'changes_declined', 'compiled_clean', 'pages_body'],
      } }
  )

  round++
}

return { rounds: history, final_decision: lastMeta ? lastMeta.decision : 'NONE', accepted, output_tokens_spent: budget.spent() }