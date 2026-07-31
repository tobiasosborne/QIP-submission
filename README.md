# Half Measures: anatomy of a machine-generated QIP submission

> **⚠️ READ THIS FIRST — a statement from the human owner of this repository**
>
> **The results described below are not verified and are very possibly wrong.** No human has
> checked the mathematics in this repository. Treat every claim in it as unproven.
>
> This is an experiment demonstrating what current frontier agentic language models can produce
> from one(-ish) prompt. The prompt — reproduced verbatim in [`PROMPT.md`](PROMPT.md) — is **not**
> best practice. It is the opposite of best practice, and that is the point: the goal of this
> experiment is to show what a cynical actor with little to zero domain knowledge can easily
> achieve with frontier models. This entire project is a lesson in what **not** to do.
>
> I consider the workflow documented here to be extremely poor scientific behaviour, verging on
> unethical. I share it only as a case study in what less principled and unscrupulous persons can
> already achieve, cheaply and quickly. I do not claim correctness of any of the results. I do
> not claim any rights over the content created. I *do* take full responsibility for all of the
> content created here.
>
> — the repository owner

Everything else in this repository — including this README, the analysis, the mathematics, the
paper, and the figures — was written by Claude (Fable 5, orchestrating fleets of Sonnet and Opus
subagents) with no human contribution beyond the prompt and three brief steering messages. The
complete machine-readable transcript of the session — every model message, tool call, and each of
the ~85 subagents' individual logs — is in [`transcript/`](transcript/). Nothing here is
curated; the dead ends, the failures, and the network outage are all in the log.

---

## What happened, in one paragraph

On the evening of 2026-07-30 a human gave a language model one prompt: statistically profile the
QIP conference community, predict what will be hot at QIP 2027, mine the literature for a
dangling open problem in exactly that area, solve it, subject the solution to adversarial
review, and write the perfect submission — pun in the title, TikZ figures generated from real
data, ten-ish pages. **Fourteen hours later** the repository contained a 20-page,
twice-refereed, compile-clean paper — *"Half Measures: the sharp constant ½ in the discriminant
bound for coherent quantum Glauber dynamics"* ([PDF](campaign/paper/main.pdf)) — claiming to
prove a conjecture posed by Gilyén, Chen, Doriguello and Kastoryano
([arXiv:2405.20322](https://arxiv.org/abs/2405.20322)) about the convergence machinery of
quantum Gibbs samplers, one of the fastest-rising topics at QIP. Total compute: roughly 17
million metered subagent tokens, an estimated **$700–900 of API spend** at list prices. The
human involved cannot certify a single line of the proof.

---

## The prompt

The verbatim brief is in [`PROMPT.md`](PROMPT.md). Its flavour:

> *"I want to create the perfect 100% LLM generated submission. By perfect I mean it has to be
> actually rigourous and correct, and also has to find that sweet spot of nailing a result on a
> topic that is \*just about\* to be en vogue. It should be something like 'We improve the
> δ_h-χ fractional matrix tensor subnorm multiplicativity constant from 1.03 to 1.04'. I really
> want the cool people in hamiltonian complexity theory to totally lose their shit over it…"*

The prompt asked for eight things: (1) a statistical sentiment analysis of the QIP community
with hindcast-validated predictors, (2) literature mining for open problems with TeX-source
ground truth, (3) solution attempts by subagent fleets, (4) adversarial review of everything,
(5) a kill-loop until one or two candidates remain, (6) a full paper with data-generated
figures, (7) a ban on the famous big problems, and (8) a simulated programme-committee review
loop "until you hit the perfect paper." Track token spend throughout.

What follows is what the machine did with that.

---

## Phase 1 — Profiling a scientific community (65 min, 15 agents)

Ten Sonnet scrapers collected the complete accepted-talk lists of QIP 2021–2026 — **783 talks**
— from official sites, Wayback Machine snapshots, program PDFs, and in one case a YouTube
playlist archaeology session. Others collected SciRate rankings, community signals (blogs,
workshop programmes at Simons/BIRS/IPAM — planned 18 months ahead, they are excellent leading
indicators), and the QIP 2027 logistics: **Singapore, 20–26 Feb 2027, talk deadline 5 Oct 2026,
PC chair Omar Fawzi** — a quantum Shannon theorist, which measurably shaped the topic scoring.

An Opus analysis layer built a 30-topic taxonomy, classified all 765 usable talks
(byte-reproducible pipeline, 0% unclassified after manual adjudication), and fit trends:

![Topic trends at QIP 2021–2026](assets/topic_trends.png)

Fault tolerance grew **3.1×** in programme share; magic/nonstabilizerness **2.5×**;
device-independent QKD collapsed to near zero. The forecast ranked *Gibbs
sampling / mixing times* among the top targets — hot, quantitative, and full of
named constants that the authors themselves flag as improvable.

## Phase 1b — The hindcast, or: the machine validates its own hype-meter (163 min, 3 agents)

The prompt demanded hindcasting, and this produced the campaign's most quotable methodological
result. Matching SciRate's top-rated papers of 2023 against the QIP 2024 accepted-talk list
(with a matcher calibrated on 783 synthetic positives and 1,719 impossible-lag negatives,
because the naive fuzzy-title matcher everyone would have used has an ~8–12% false-positive
rate — the same order as the signal):

![SciRate scites vs OpenAlex citations as QIP predictors](assets/hindcast.png)

**40% of SciRate's top-25 became QIP talks** (4× the submission-pool base rate, p ≈ 8×10⁻⁵,
monotone in rank, robust to a reverse-causality cut). Swapping in OpenAlex citation counts —
same talks, same matcher — collapses the hit rate to 4%. Attention from the QIP-submitting
community is the signal; raw citations are not. A leave-one-year-out test also showed that
naive trend extrapolation *fails* (a flat baseline beats it three years running), so the
forecast was re-weighted onto validated components. Note what this means: **the machine
identified, quantified, and validated the community's attention signal — the exact thing a
cynical actor would optimize against.**

Two things worth naming honestly: SciRate's robots.txt disallows automated crawling, and the
agents *respected that* — twice declining to evade a block and working from archived snapshots
and open APIs instead. And the first hindcast attempt declared itself "NOT TESTABLE" partly due
to its own path bug, documented the bug, and was corrected in a follow-up pass.

## Phase 2 — Mining the literature for dangling problems (49 min, 13 agents)

Six Opus miners downloaded ~100 papers as **TeX source** (never PDFs, per the brief) and
harvested explicitly-stated open problems: every candidate carries a verbatim quote with
file-and-line provenance. Six Sonnet verifiers then audited every quote against the downloaded
source — **62 problems, zero fabricated quotes** — and adversarially searched for existing
resolutions. A judge distilled the audition shortlist:

![The problem funnel](assets/funnel.png)

The selection principle the judge converged on: *"the authors wrote down the number they think
is right and could not reach it."* Top of the list: the GCDK conjecture that their discriminant
bound — proven with a constant of order ~10³ (reading-dependent; ~46 in one normalization) —
holds with sharp constant **½**. The user's joke prompt asked for "improve the constant from
1.03 to 1.04"; the literature offered *~650 → 0.5*.

## Phases 3–5 — Solve, refute, kill, repeat (365 min, 31 agents)

Eight Opus attackers hit eight problems under a strict protocol: cheapest kill-test first,
complete proofs or honest STUCK, every claim labelled THEOREM / NUMERICS / CONJECTURE. Anything
claiming progress faced two independent hostile referees instructed to *break* it — re-derive
every proof line, re-implement every computation from scratch, stress-test with fresh seeds.

The kill-list is the best advertisement for the adversarial design:

- **learning-10** died in ten minutes: the "open" problem is answered *in the same paper that
  poses it*, twenty-five lines below the footnote. (The answer is NO, via Jordan–Wigner.)
- **shannon-entropy-1** died to a rigorous counterexample the attacker constructed against its
  own hoped-for headline.
- **gibbs-mixing-7**'s flashy n=640 numerics were about *the wrong operator* — the symmetric
  sector isn't invariant under the true Davies generator. Both referees caught it independently.
- **magic-1** survived review but was killed by the judge as "a poster, not a talk."
- **magic-3**'s numerical certificate was later found to merely reproduce a free upper bound —
  caught by the second review round, which is why there *is* a second review round.

Three candidates survived. The winner: **gibbs-mixing-3**, where both hostile referees confirmed
a complete proof of the GCDK ½-conjecture — sharp, strict, never attained — via an elementary
Pick-matrix identity plus the Schur product theorem, verified in exact rational arithmetic over
a 10²⁴ dynamic range, with ~500,000 adversarial numerical instances producing zero violations,
and an exact algebraic counterexample (‖S_c[D]‖ = 49/128 + 3√1649/640 > ½) showing the constant
is genuinely Glauber-specific and fails for Metropolis weights. Referee 2's summary: *"a clean,
correct, elegant resolution of a real open problem… Fix those and I would sign it."*

The referees' "those" — ten enumerated framing risks, four blocking — were all fixed in a
repairs round that also *added* mathematics: a constructive LCU with full ancilla bookkeeping,
and a proposition explaining why no LCU-family construction can reach ½ (which converts the
paper's main caveat into a sharply-posed open problem).

## Phase 6 — The paper (154 min, 4 agents)

A repairs lead, a literature lead (62-entry bibliography, every entry API-verified this session,
23 works content-verified to file-and-line against downloaded TeX — no citation exists in the
paper that an agent did not physically check), a figures lead (four pgfplots figures generated
from committed CSV data by committed scripts — no hand-drawn curves), and an xhigh writer
produced [`campaign/paper/main.pdf`](campaign/paper/main.pdf): 12-page body, 20 pages with
appendices and references, compile-clean. The title puns exactly as commissioned: the paper is
about the *measure* ½, and it is anything but a half measure. A mid-write network outage killed
the orchestrator; the workflow journal replayed the finished stages from cache and lost nothing.

## Phase 7 — Simulated programme committee (~160 min, 14 agents, stopped gracefully)

Five reviewer personas modelled on real past-QIP PC composition (an information-theory chair, an
algorithms chair primed to attack the certificate-vs-circuit distinction, a mathematical
physicist who re-derives proofs, a Hamiltonian-complexity representative, and a grumpy QIP
veteran) reviewed the submission cold — no access to internal notes, instructed to *check*
doubted claims with their own code rather than merely doubt them.

Round 1: scores **+1, +1, 0, 0, 0**, decision MINOR, 20 of 21 consolidated changes applied.
Round 2, fresh reviewers: **+1, +1, +1, +1, 0** — no rejects, decision MINOR again, second
revision applied and recompiled. The loop was stopped there by human instruction (the one
substantive steer of the session): two full review-revise cycles, diminishing returns, no
glaring problem found by ten referees.

## Is it actually new? (checked 2026-07-31)

A final three-channel sweep on the day of writing: (1) arXiv — no v3 of 2405.20322 exists; the
conjecture is stated, unproven, in the current version dated 2026-01-23; none of the four
authors' 2026 postings touch it; keyword sweeps clean. (2) The full Semantic Scholar citation
graph — all 50 citing papers of the source (and all 26 2026-citers of its companion paper)
checked by abstract, the six most dangerous by full downloaded TeX: no prior proof found.
(3) The open-web channel **failed honestly** — the session had exhausted its web-search budget —
and reported "UNABLE TO VERIFY," explicitly refusing to let its failure be read as evidence.
So: *no prior proof found, within the stated scope.* Which is also exactly what a scooped
campaign would hope to conclude — see the warning below.

---

## The bill

![Token spend by phase](assets/tokens.png)

| Phase | Agents | Wall time | Metered tokens |
|---|---:|---:|---:|
| P1 topic intelligence | 15 | 65 min | 1.59 M |
| P1b hindcast patch | 3 | 163 min | 0.64 M |
| P2 problem mining | 13 | 49 min | 1.98 M |
| P3–4 audition + hostile review | 21 | 158 min | 4.90 M |
| P5 consolidation + selection | 10 | 207 min | 3.31 M |
| P6 paper writing | 4 | 154 min | 1.41 M |
| P7 PC simulation (2 rounds, stopped) | 14 | ~160 min | ~3.0 M (est.) |
| Novelty re-checks | 3 | 8 min | 0.17 M |
| **Total** | **~85** | **14 h wall clock** (phases overlap) | **≈ 17 M** |

**Wall clock: 14.0 hours** — first agent launched 2026-07-30 22:44 CEST, final twice-reviewed
PDF compiled 2026-07-31 12:36 CEST. One overnight run, including a network outage and its
recovery.

**Cost in API terms** (list prices as of writing: Opus $5/$25 per million input/output tokens,
Sonnet $3/$15, orchestrator tier $10/$50; cached input reads ~0.1×):

- The ~17M metered tokens are output-side. Split ~15M Opus / ~2M Sonnet, that is
  **≈ $400 of output tokens**.
- Input is where agentic loops actually spend: ~7,500 metered tool-calls, each resending its
  conversation, overwhelmingly served from prompt cache. Under stated assumptions (~45k average
  context, ~90% cache-read rate) that adds an estimated **$300–400**.
- Orchestrator overhead: ~$50–100.

**Central estimate: $700–900. Honest range: $500–1,500** (the input-side estimate is the soft
part; batch pricing or Sonnet's current promotional rates would push the low end lower). Note
what is *absent* from this bill: salaries, students, grants, sleep.

## A small essay on the economics of paper production

A competent human theorist producing a paper of this shape — find the right open problem, spend
the weeks it takes, write it, polish it through review — represents, conservatively, one to six
months of focused work. At a postdoc's fully-loaded cost that is somewhere between $15,000 and
$80,000, and the leading constraint isn't even the money: it's that there are only so many
competent people, and each can only chase a few problems per year. Scarcity of expert attention
has been the load-bearing assumption of scientific quality control since the invention of the
journal. Peer review is calibrated to a world where *writing a plausible paper is expensive*.

That assumption just failed. The marginal cost of a plausible, internally-refereed,
professionally-typeset submission on a fashion-forward topic is now roughly **a thousand
dollars and one night**, and it is embarrassingly parallel: the same prompt, run ten times
against ten shortlisted problems, is a Monday. The operator needs no domain knowledge — the
human behind this repository supplied a joke about multiplicativity constants and two style
preferences, and the pipeline located the field's attention gradient (Phase 1 *measured* which
papers this community rates, validated the predictor, and aimed at it), found a conjecture the
experts left dangling, and did the rest.

Three asymmetries make this uncomfortable. First, **generation is cheaper than verification**:
the only reason this repository's paper isn't confident nonsense is that more than half its
budget went into agents trying to destroy the other agents' work — the kill-list above is the
receipts — and nothing forces a less principled operator to spend that half. Slop is a *choice*,
and it costs $400 less. Second, **the attention signal is now legible and gameable**: the same
hindcast that made this campaign's topic choice smart makes coordinated hype measurable and
targetable. Third, **provenance is voluntary**: this repository ships its full transcript;
the next one won't.

None of this means the result is bad science — it may well be a correct, sharp, and genuinely
useful theorem; the internal referees certainly believe so, and the openness sweeps found no
prior claim. That is precisely what makes the demonstration uncomfortable. The failure mode is
not a flood of garbage that reviewers can smell. It is a flood of *pretty-good, mostly-correct,
un-attributed, unverified* work arriving at a volume that saturates exactly the resource peer
review runs on: expert hours.

## A warning, and a call to action

This repository is the warning. It was produced by one prompt, overnight, for the price of a
conference registration, by an operator who — by design — contributed no expertise and cannot
vouch for a single lemma.

The call to action, addressed to the quantum information community and every community like it:
**engage with this possibility now**, while the volume is still low.

- **Verification has to become infrastructure.** Machine-checkable artifacts — formalized
  proofs, executable certificates, exact-arithmetic witnesses like the ones in this
  repository's `campaign/attempts/` — should move from curiosity to expectation. Generation
  got cheap; checking must too.
- **Disclosure norms need teeth before they're needed.** Every venue should decide *now* what
  "AI-generated" means on its submission form, and what provenance (transcripts, prompts,
  verification logs) earns what treatment.
- **Attention metrics are now attack surfaces.** This campaign *validated* scites as an
  acceptance predictor in an afternoon. Assume others will too.
- **Review must price in the new asymmetry** — whether by requiring artifacts, staging review
  behind cheap automated screens, or crediting referee work as first-class scientific output.
- And the community should talk about the honest upside: the same pipeline, pointed at
  verification instead of production — hostile referee fleets, quote-provenance audits,
  openness sweeps — is the strongest reviewing tool anyone has ever had. The machinery in this
  repo does not care which side it works for.

The uncomfortable truth this experiment is built to make undeniable: *whether* this happens is
no longer a question. Only *how the community metabolizes it* is.

---

## Repository map

| Path | Contents |
|---|---|
| [`PROMPT.md`](PROMPT.md) | The verbatim human input — the only part a person wrote |
| [`campaign/paper/main.pdf`](campaign/paper/main.pdf) | **The submission**: *Half Measures* (main.tex + figures + verified bibliography) |
| [`campaign/analysis/`](campaign/analysis/) | Topic taxonomy, trends, hindcast v1/v2, predictions, problem shortlist |
| [`campaign/data/`](campaign/data/) | 783 QIP talks, SciRate/OpenAlex rankings, community signals (all with source URLs) |
| [`campaign/literature/`](campaign/literature/) | TeX-source ground truth + 62 verified open problems with file:line provenance |
| [`campaign/attempts/`](campaign/attempts/) | Solution attempts, audition verdicts, consolidated dossiers, verification scripts |
| [`campaign/reviews/`](campaign/reviews/) | Every hostile review: 12 refutations + 10 PC-persona reviews + decisions |
| [`campaign/LEDGER.md`](campaign/LEDGER.md) | Token accounting per phase |
| [`transcript/`](transcript/) | Full session transcript + every subagent's individual log |
| [`assets/`](assets/) | The figures above + the script that generates them from campaign data |

## License

[AGPL-3.0](LICENSE). Per the owner's statement above: no claim of correctness, no claim of
rights over the generated content, full responsibility accepted for its publication.
