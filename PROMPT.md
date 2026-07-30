# The Prompt

The following is the verbatim campaign brief given to Claude (Fable 5) in
Claude Code on 2026-07-31. Everything in this repository descends from it.
The full machine-readable transcript of the session — every model message,
tool call, and subagent — lives in [`transcript/`](transcript/).

## Initial campaign brief

> ok bestie I got a good one. So currently the mathematics and theoretical
> physics world is kind of going though a bit of an "oh fuck" moment with the
> collective realisation of the capabilities of frontier LLMs to produce
> decent science. I want to demonstrate this in earnest with the following.
> QIP is the premier conference for quantum information theory and computing.
> I want to create the perfect 100% LLM generated submission. By perfect I
> mean it has to be actually rigourous and correct, and also has to find that
> sweet spot of nailing a result on a topic that is *just about* to be en
> vogue. It should be something like "We improve the \delta_h-\chi fractional
> matrix tensor subnorm multiplicativity constant from 1.03 to 1.04". I
> really want the cool people in hamiltonian complexity theory to totally
> lose their shit over it, so it better address a problem that is deeply
> important to the QIP-related social network.
>
> To this end:
>
> Please orchestrate the following campaign:
> 1. First fan out subagents (sonnet, opus, you decide what the task needs;
>    no fable subagents) to do a full sentiment analysis of the QIP
>    community: I want you to do a complete and comprehensive statistical
>    analysis of what topics feature heavily in previous QIPs and find
>    predictors for what is likely to be a hot topic at the next QIP in
>    singapore. Please do include influential voices on social networks and
>    sources such as scirate (do correlate the top papers in scirate and do
>    hindcasting to validate these correlations).
> 2. Once you have established a viable statistical framework to predict
>    topics likely to be of interest at the next QIP then please fan out
>    subagents to do a deep search through the relevant literature to scour
>    it for open questions that have dangled openly and unaddressed. Please
>    download all ground truth (tex source, no pdf). You have access to the
>    TIB VPN, so do use it.
> 3. Select several possible open questions (do check they are still open!),
>    and launch a round of subagents to try and solve them. Audition this
>    first round for viability. The best kind of outcome would be if the open
>    question could be settled in 10 pages or less using a relatively obscure
>    technique from another field. The question doesn't have to be completely
>    settled, major progress counts. You get bonus marks when the solution
>    uses something a bit surprising like, I don't know, differential
>    topology. You get what I mean.
> 4. Ensure all results are subjected to adversarial review.
> 5. Loop on 3-4 until one or two candidates remain.
> 6. Once a decent result has emerged, spawn several subagents to write a
>    full paper on it. The intro should be about a page. The literature
>    review has to be comprehensive, ground-truth provenanced. I want some
>    awesome diagrams/visualisations. Use tikz, but don't draw them yourself.
>    generate them from actual data. Make sure you choose a nice colour
>    scheme that evokes confidence. The title should use a play on words, but
>    make it obvious so that even I get the joke.
> 7. Quantum PCP, SIC-POVMs, and NPT bound entanglement are disqualified. No
>    big problems. Find conjectures and open problems that lend themselves to
>    about 10 pages.
> 8. After the first draft is written spawn several review subagents whose
>    job is to review the paper from the perspective of people on the PC of
>    previous QIP conferences. Iterate the review/revision loop until you hit
>    the perfect paper.
>
> Install whatever you need to get this done. Don't stop until you have
> created the perfect QIP submission. Please track token usage. I am curious
> how much the API cost would be.

## Follow-up (same session)

> it would be cool to have this transcript in the repo as well. Make the
> readme for the repo (start tracking with git) explicitly refer to the
> prompt and full transcript
