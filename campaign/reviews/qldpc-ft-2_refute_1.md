# Hostile referee report — `qldpc-ft-2`

**Target.** `campaign/attempts/qldpc-ft-2/audition.md` — "Minimal CCZ count over self-dual
bases of **F**<sub>1024</sub>", Open Question 3 of Wills–Hsieh–Yamasaki, arXiv:2408.07764.

**Ground truth consulted.** `campaign/literature/qldpc-ft/2408.07764/main.tex` (lines 269,
330–400, 985–1050, 1273–1300, 1447–1490, 2156–2179), `campaign/literature/qldpc-ft/2605.18981/main.tex`,
and the dossier entry `qldpc-ft-2` in `open_problems_verified.json`.

**Method.** I wrote my own implementation from scratch (`ref.py`, `mine.c`, `gl.c` in my
scratchpad) sharing *no code* with the audition: separate GF(2^s) arithmetic (log/antilog
tables built from a primitive element, cross-validated against shift-and-reduce
multiplication), a separate enumerator with a *pseudorandomly permuted* vertex order, and an
objective evaluated by a full 2^s-point Möbius transform rather than the 7-term third
derivative. I also reran every one of the author's scripts, and reran the two stochastic
searches with **different seeds**.

**Bottom line.** I could not break anything material. Every mathematical claim survives
line-by-line checking, and both headline numbers (34 and 16) are reproduced by fully
independent code. What I *can* fault is presentational: two cross-checks are advertised as
independent when they are not, one arithmetic total is wrong, one operational claim
("can only help the threshold") is asserted without argument, and the headline framing
("this is literally the number Open Question 3 asks for") oversells relative to what the
source question actually asks — the source text itself flags the s = 10 exhaustive search as
the *easy* fallback and asks for the analytic/general-`s` half, which is untouched.

---

## 0. Faithfulness of the re-derived problem statement

Verified against `main.tex`:

* Gate: `U = U_1^{(7)} = Σ_γ exp[iπ tr(γ^7)]|γ⟩⟨γ|`, Lemma `gatelemma`, valid for `p = 2`,
  `s ≥ 5` (line 989–996). The audition's "valid for `s ≥ 5`" is exact.
* Self-dual basis definition and the concrete `α_0 … α_9` in `F_2[α]/(α^10+α^3+1)`
  (lines 341–361). Reproduced exactly.
* `|U_s⟩ := ψ(|M⟩) = θ(U)(|+⟩^{⊗s})` — main.tex line 1394 and 1288. This is the exact
  identity Claim 8 leans on; the audition's use of it is faithful.
* "Note that `C` `|CCZ⟩` states are required to make one `|U_s⟩` state" — main.tex line 1474,
  quoted correctly.
* `1 ≤ C ≤ 120`, example with `C = 70` — main.tex line 1466 and Appendix
  `exampleDecomposition`.

**Dossier correction is right, and it matters.** The dossier's `T_{ijk} = tr(b_i b_j b_k)` is
*not* the CCZ tensor. `tr(x^3)` has ANF degree 2 (since `x^3 = x·x^2` with `x ↦ x^2` linear),
so the degree-3 part of the polarisation of `tr(x^3)` vanishes identically, and the paper
itself proves `U_β^{(3)}` is Clifford (main.tex line 1015). The audition's replacement
object — the polarisation of `tr(x^7)` — is the correct one, as certified by reproducing the
paper's printed decomposition (below). *Nitpick:* the audition says the dossier's version of
the problem is "empty"; it is not empty, it is simply a different (and irrelevant) quantity —
`supp tr(α_iα_jα_k)` is generically nonzero. Wrong word, right conclusion.

**Attempted kill on the openness re-check (§0).** Partially unverifiable offline. I confirmed
`2605.18981` (Wills, *A Review of Galois Qudits*) is present locally and that it defines
self-dual bases (line 825) and `U_n^β` (line 612) but nowhere discusses minimising the CCZ
count over bases — the audition's statement is accurate. The claimed "49 citing records" and
the statements about arXiv:2512.21874 cannot be checked: the S2 dump is not in the attempt
directory ("output in the work log" — there is no work log in
`campaign/attempts/qldpc-ft-2/`), and 2512.21874 is not in `literature/`. The audition itself
flags that the web-search budget was exhausted. Not a defect in the mathematics; it is a
reproducibility gap in §0.

---

## 1. Claim-by-claim

### Claim 1 (THEOREM — the objective) — **CONFIRMED**

Proof read line by line; every step is justified.

* `(Σ b_iα_i)^7 = (Σ b_iα_i)(Σ b_iα_i)^2(Σ b_iα_i)^4` and `x ↦ x^2, x ↦ x^4` are
  **F**<sub>2</sub>-linear, so `g_B(b) = Σ_{i,j,k} b_ib_jb_k tr(α_iα_j^2α_k^4)`. Correct;
  `b_i^{2^r} = b_i` is used legitimately since `b_i ∈ F_2`.
* Degree ≤ 3 (hence no `C^kZ`, `k ≥ 3`) follows; the appeal to uniqueness of the
  `C^kZ` decomposition matches what the paper cites (`houshmand2014decomposition`, Lemma 1).
* Möbius inversion `a_S = Σ_{T⊆S} g_B(1_T)` is standard and correctly instantiated at
  `|S| = 3`.
* `D(a,a,c) = 0`: substituting `b = a` in the Möbius form leaves `f(0) = 0`. Correct.
* The regrouping `D = tr(a^4bc(b+c) + b^4ca(c+a) + c^4ab(a+b))` and the factored form
  `D = tr(abc[ab(a+b)^2 + bc(b+c)^2 + ca(c+a)^2])` are both correct (char-2 identity
  `a^3b + ab^3 = ab(a+b)^2`).

**Independent numerical check.** All three descriptions of `D` (Möbius 7-term, `S_3`-sum,
factored form) agree on 3 000 random triples for `s = 5, 6, 10`.

**Independent validation of the whole formulation.** My own code, built from the tex only,
reproduces the paper's Appendix decomposition for the paper's basis *exactly*: `N_Z = 10`,
`N_CZ = 20`, `N_CCZ = 70`, and the CZ index set and all 70 CCZ index triples parsed out of
`main.tex` match set-wise with zero differences, with no degree-≥4 ANF terms.

### Claim 2 (THEOREM — the search space) — **CONFIRMED**

The recursion `M(1) = 1`, `M(m) = (2^{m-1} − [m odd])M(m−1)` and every ingredient checks out:

* `Q(x,y) = tr(xy)` is nondegenerate and non-alternating because `Q(x,x) = tr(x^2) = tr(x)`
  is a *nonzero linear functional*; hence `e = 1` is the distinguished vector. Correct.
* `#{v : Q(v,v) = 1} = 2^{m−1}` — half-space of a nonzero functional. Correct.
* `Q|_{v^⊥}` nondegenerate (as `Q(v,v) = 1`); alternating iff `e_W ∈ (v^⊥)^⊥ = ⟨v⟩` iff
  `v = e_W`. Correct.
* `Q(e_W, e_W) = m mod 2` in an orthonormal basis (`e_W = Σ_i b_i`). Correct.
* The isometry classification of non-alternating nondegenerate symmetric forms over
  **F**<sub>2</sub> is the standard one; invoking it to make `M(m−1)` depend only on the
  dimension is legitimate.
* `tr(α_i) = 1` and `Σ_iα_i = 1` derivations are correct.

**Independent numerics.** My enumerator counts unordered self-dual bases
`1, 1, 2, 6, 32, 288, 4 608, 130 560, 6 684 672` for `s = 2,…,10` — matching the closed form
and the paper's quoted `6 684 672` (Jungnickel–Menezes–Vanstone).

### Claim 3 (THEOREM, computer-assisted — **min = 34**) — **CONFIRMED**

This is the headline and it holds up under a genuinely independent recomputation.

My `mine.c` (different multiplication routine, pseudorandom vertex ordering — hence a
completely different DFS tree traversal — and *every* minimiser re-verified by a full
1024-point Möbius transform) returns for `s = 10`, `poly = 0x409`:

```
leaves = 6 684 672
34:20  38:520  42:7700  46:70590  50:368754  54:1065540  58:1790010
62:1797260  66:1087790  70:397288  74:86770  78:11430  82:940  86:60
min = 34 (20 minimisers)   max = 86
```

— byte-identical to the audition's table, which also sums to exactly 6 684 672. Independently,
`step3_exhaustive.c` rerun here gives the same output (22m55s wall / 3m56s CPU on this heavily
loaded box; the audition's "108 s" is optimistic for this machine but that is not a claim of
substance).

The 20 minimisers: I verified all 20 rows of `min34_s10.txt` are distinct, self-dual, have
`N_CCZ = 34`, split `10 × (6,22,34)` and `10 × (7,21,34)`, and form exactly two Frobenius
orbits of size 10. The audition's explicit basis `136 220 242 421 655 705 749 903 920 958` is
self-dual, has `(N_Z,N_CZ,N_CCZ) = (6,22,34)`, and its **entire printed decomposition** — the
6 `Z`, 22 `CZ`, 34 `CCZ` index sets and the polynomial expansions of `β_0 … β_9` — matches my
recomputation to the last index.

Small `s`: my enumerator independently reproduces `min = 5, 2, 7, 20, 29` and
`max = 5, 18, 23, 40, 57` for `s = 5,…,9`, matching the audition's table.

*Fault found (presentational).* §5 cross-check #5 claims `step10_bnb.c` is a "different search
strategy … which explores a completely different part of the tree". It is not: it is
`step3_exhaustive.c` with an incumbent bound bolted on — same field construction, same trace
table, same `D3` macro, same increasing-tuple order, same candidate bitsets. It shares every
possible common-mode failure with step 3 and is worth ~zero as an independent check.
Similarly, cross-check #3 (alternate irreducible polynomial) is a *guaranteed* pass if the
arithmetic is right, since the field is abstractly the same; it tests the arithmetic, not the
formulation. The genuinely independent checks are #1 (matching the paper's printed
decomposition) and #4 (`galois` + full Möbius), plus my own re-implementation. The conclusion
stands; the advertised "six independent ways" is closer to three.

### Claim 4 (THEOREM, computer-assisted — normal bases not optimal) — **CONFIRMED**

My own enumeration of length-10 Frobenius orbits finds exactly **4** self-dual normal bases
of **F**<sub>1024</sub>, with representatives `136, 137, 218, 219`; all four give
`N_CCZ = 70`; the paper's own basis is the orbit of `137`. None of the 20 minimisers is
normal (they are two Frobenius orbits of size 10), and for all 20 bases and all 1023 scalars
`θ`, `θ·B` is never Frobenius-stable.

The remark's short proof is also correct: `D(a^2,b^2,c^2) = D(a,b,c)` because `tr(x^2)=tr(x)`,
so Frobenius acts on the support; and every `Z_10`-orbit on 3-subsets of `Z_10` has size
exactly 10 (a stabiliser of order `d > 1` would force `d | 3` and `d | 10`). Hence `10 | N_CCZ`
for any self-dual normal basis, excluding 34. Clean and right.

### Claim 5 (THEOREM — tensor-product self-dual bases) — **CONFIRMED**

The proof is correct. The one step worth scrutiny — `Tr_{L/K_1}(y) = Tr_{K_2/F_2}(y) ∈ F_2`
for `y ∈ K_2` — uses `gcd(s_1,s_2) = 1` to say `{s_1 r mod s_2}` exhausts `Z/s_2`, which is
right, and then transitivity of the trace plus `K_1`-linearity gives the product formula.

**Numerics reproduced independently.** For `s = 10 = 2·5`: exactly 1 self-dual basis of
`F_4/F_2` and 6 of `F_32/F_2`; all 6 products are self-dual bases of `F_1024`; five give
`N_CCZ = 62` and the one built on the *normal* self-dual basis of `F_32` gives 70. Exactly as
claimed.

### Claim 6 (CONJECTURE; THEOREM for `5 ≤ s ≤ 10`) — **CONFIRMED as stated**

The theorem half is verified by my own exhaustive histograms: every value in every histogram
for `s = 5,…,10` is `≡ s (mod 4)` (`s=5`: {5}; `s=6`: {2,6,10,14,18}; `s=7`: {7,15,19,23};
`s=8`: {20,…,40}; `s=9`: {29,…,57}; `s=10`: {34,…,86}).

The conjectural half I stress-tested with **my own** random self-dual-basis sampler (different
construction: recursive orthogonalisation rather than randomised backtracking) at
`s = 11, 12` **and 13** (the audition only did 11, 12): 38/42/43 samples give
`N_CCZ ∈ {71,…,95}`, `{84,…,132}`, `{129,…,165}` — all `≡ s (mod 4)`. So the conjecture
survives an extra value of `s` beyond what the audition tested.

The `s ≥ 5` hypothesis is doing real (unexplained) work: `s = 3` gives `N_CCZ = 1 ≢ 3`. The
audition does not remark on this.

**Errors found.**
1. *Arithmetic.* "`6+32+288+4608+130560+6684672 = 6 820 156`" — the correct total is
   **6 820 166**. Off by 10. Cosmetic but it is a printed number in a claim.
2. Obstruction O1's counterexample is correct: I recomputed the transvection action on the
   `s = 4` form supported on `{1,2,3}` with `v = 1111` and got support
   `{124},{134},{234}`, i.e. `N_3: 1 → 3`. The transvection formula
   `D'_{ijk} = D_{ijk} + Σ_{l∈{i,j,k}∩W} E_{{i,j,k}\{l}}` is right (the two-`v` terms die by
   `D(v,v,·) = 0`), and `T_v ∈ O_s(F_2)` for even-weight `v`. The reformulation
   `3·N_CCZ = Σ_{i<j} wt_B(z_{ij})` is right (each triple counted three times, `D(a,b,a)=0`),
   and I re-derived the stated closed form
   `z = (ab(a+b))^{1/4} + (ab(a+b)(a^2+ab+b^2))^{1/2} + (ab(a+b))^2` from
   `D = tr(a^4bc(b+c)+…)` using `tr(x)=tr(x^{1/2})`; it is correct.

### Claim 7 (THEOREM — parity invariant) — **CONFIRMED**

`Σ_{S⊆[s]} a_S ≡ Σ_T g_B(1_T)·2^{s−|T|} ≡ g_B(1,…,1) (mod 2)`, `a_∅ = 0`, degrees ≥ 4 absent
by Claim 1, and `g_B(1,…,1) = f(Σ_iα_i) = f(1) = tr(1) = s mod 2` using Claim 2. Every step
correct; self-duality is genuinely needed (via `Σα_i = 1`) and is present in the hypothesis.
Verified numerically on 30 random self-dual bases each for `s = 6,7,9,10`.

### Claim 8(a),(b) (THEOREM — Clifford reframing) — **CONFIRMED**

* `b = M^T b'` from `α'_i = Σ_j M_{ij}α_j`, so `ψ_{B'}ψ_B^{-1} : |b⟩ ↦ |M^{-T}b⟩`. The
  audition writes `|b⟩ ↦ |M^T b⟩`; this is an inverse-transpose slip that changes nothing
  (only invertibility is used). Not a gap.
* Any **F**<sub>2</sub>-linear permutation of computational basis states is a CNOT circuit —
  standard, correct.
* `θ_{B'}(U) = V θ_B(U) V^†` with `V = ψ_{B'}ψ_B^†`. Correct.
* `V|+⟩^{⊗s} = |+⟩^{⊗s}` because `A^T` permutes `F_2^s`. Correct.
* Hence `|U_s⟩_B = V^†|U_s⟩_{B'}`, and the paper's own `|U_s⟩ = θ(U)|+⟩^{⊗s}` (line 1394)
  makes this exactly the state the protocol needs.

I probed the obvious objection — that self-duality might be load-bearing elsewhere — and it
is not, for this claim: only the *state* is involved. (For the record, the Pauli-group
correspondence also survives a non-self-dual basis, since `Z^γ` still acts diagonally with
phase `Σ_i b_i tr(γα'_i)`, i.e. as a `Z`-type qubit Pauli in dual coordinates; the audition
does not need this and does not claim it.) The degree bound needed for the decomposition to
consist only of `Z/CZ/CCZ` in a non-self-dual basis is supplied by Claim 1, which is stated
for arbitrary bases — my `gl.c` aborts on any degree-≥4 ANF coefficient and never fired,
across every basis visited in my `GL_s(F_2)` searches for `s = 6,…,9` and on all the explicit
`s = 10, 11` certificates.

### Claim 8(c) (NUMERICS — `C_min(10) ≤ 16`) — **CONFIRMED** (as an upper bound)

Certificate verified with my own code: `681, 596, 14, 352, 781, 109, 795, 4, 64, 93` has
rank 10 over **F**<sub>2</sub>, is **not** self-dual, and its ANF has
`(N_Z, N_CZ, N_CCZ) = (4, 21, 16)` with maximum degree 3. So 16 `|CCZ⟩` states do suffice to
prepare `|U_10⟩`, versus the paper's 70 — factor 4.375, correctly computed.

Seed stress-test: I reran `step12_gl_anneal.c` with **different seeds** (987654321 for
`s = 7,8,9`, 555000111 for `s = 10`, instead of 20260731) and it independently returns
`5, 8, 12` and, for `s = 10`, **16 again with a completely different basis**
`560 483 132 199 902 421 264 936 200 29` — which I verified has rank 10, is not self-dual,
has `(N_Z,N_CZ,N_CCZ) = (4,23,16)` and no ANF term of degree > 3. I verified the `s = 7,8,9`
certificates the same way (`(6,10,5)`, `(6,15,8)`, `(3,8,12)`, all rank-full,
none self-dual). So 16 is a reproducible plateau, not a single lucky run. Neither their
annealer under a new seed nor my own search beat 16, though of course no lower bound follows.
The `s = 11` certificate in `gl_s11.txt` gives 26, verified. The `s = 11`
self-dual certificate in `bnb_s11.err` (`3 355 984 … 1684`) is genuinely self-dual with
`N_CCZ = 47`, so the "≤ 47" entry is honest. My own independently written annealer (different
move set, full-Möbius objective, 40 restarts) only reached 6, 10 and 17 at `s = 7, 8, 9`,
i.e. it is weaker than theirs — which is evidence *for* their numbers, not against.

**Faults found.**
1. "*independently reproduced by the Python hill-climber `step11_gl_search.py` with a
   different seed and move set*" — `step11` calls `random.seed(20260731)`, the **same** numeric
   seed as `step12`'s default `rs = 20260731`. Different RNG, yes; "different seed", no.
   Worse, `step11.hill()` returns `cur` (the *current* value at the end of the annealing run),
   not the best value encountered, so it can only over-state the minimum it actually found;
   and no `step11` output is saved in the directory. As written this "independent reproduction" is not evidenced. My
   different-seed rerun of `step12` does supply the missing evidence, so the number survives.
2. "*and lowers the input error rate of the |U_10⟩ states as well … so it can only help the
   threshold*" — asserted with no argument. Fewer noisy `|CCZ⟩` inputs per output does lower
   the raw error rate, but the induced error *distribution* on the qudit is different (the
   `V^†` CNOT circuit relabels the `Z`-error support), and the paper's threshold analysis is
   a function of that distribution, not only of its weight. This is a plausible expectation
   presented as a conclusion. Flagged, not fatal: the mathematical content (16 `|CCZ⟩` suffice)
   is unaffected.
3. Obstruction O3(ii) ("counting … gives `r ≳ 4`") is not an argument about the *specific*
   form `tr(x^7)` — orbit-counting bounds a generic form, not a named one. The audition does
   say it has no rigorous lower bound, so this is internally consistent, but "gives `r ≳ 4`"
   reads as a derivation and is not one. O3(i) *is* rigorous and correct: `tr_{F_1024/F_2}`
   vanishes on `F_32` because `Tr_{F_1024/F_32}(y) = y + y^{32} = 0`, giving a 5-dimensional
   `D`-isotropic subspace and the (useless) bound `r ≥ 2`.

---

## 2. Does the whole thing constitute the asserted progress?

Individually true, collectively less than the headline suggests.

* **What Open Question 3 asks.** Verbatim (main.tex line 269): "*How can we **analytically
  determine** the isomorphism … which leads to the decomposition … containing the smallest
  number of CCZ gates? In the case of `F_q` for `q = 2^s` with fixed `s = 10`, **we may be able
  to try an exhaustive search of all the self-dual bases**, but can we efficiently identify the
  optimal solution for general `s`?*"
  The source text *itself* nominates the `s = 10` exhaustive search as the available fallback.
  The audition executes precisely that fallback. So "min = 34 … this is literally the number
  Open Question 3 asks for" is true only of the number, and the number is the part the authors
  already said was reachable by brute force. Both halves the question actually poses —
  "analytically determine" and "efficiently for general `s`" — are open at the end of the
  audition, and the audition says so in §7 and O2. The headline verdict "PARTIAL–STRONG" is
  therefore generous; on the question as posed this is PARTIAL, with the `s = 10` value plus a
  refuted natural conjecture (Claim 4) as the deliverables.
* **The `16` is the more interesting contribution** and it is correct — but it is a
  reframing, and a fairly immediate one: `|M⟩` is a single qudit state, the qubit picture is a
  relabelling, so of course the labelling is free. Its value is that nobody seems to have said
  it, and it is a real 4.375× constant-factor improvement to the published conversion cost. It
  is also *not* an answer to Open Question 3 — the audition's own §7 concedes this, but the
  abstract's phrase "a strict improvement on the answer to Open Question 3 itself" blurs it.
* **No lower bound anywhere.** Neither `min_B N_CCZ ≥ 34` for general `s` nor any bound on
  `C_min` is proved; the only clean would-be theorem (Claim 6) is a conjecture. A referee for
  a 10-page paper would read Claims 3 and 8(c) as "a computer search plus a nice observation",
  which the audition itself anticipates in §8.
* **Kill test (c) is reported as firing "as a result".** That is fair: Claim 4 does refute the
  dossier's central attack idea. But it also removes the route to the "analytically determine"
  half, which is what the question really wanted — so the honest reading is that the audition
  strengthens the case that OQ3's analytic half is hard, without progress on it.

---

## 2b. Other minor findings (none load-bearing)

* §1, kill test (b): "300 **uniformly-random** self-dual bases". `step2_killtest.py` samples by
  randomised backtracking, which is not the uniform distribution on self-dual bases (early
  choices bias the reachable completions). Harmless — the exhaustive histogram supersedes it —
  but the word "uniformly" is wrong.
* §1, kill test (a): the argument that `N_CCZ` is a function of the *unordered* basis is
  correct (it is a sum over unordered triples), so `M(s)/s!` is the right search-space size.
* Claim 3's proof paragraph rests completeness of the DFS on "leaf count = 6 684 672". That
  inference is sound here (increasing-tuple DFS cannot double-count, and the pruning
  `avail ≥ S−depth−1` is a necessary condition so it can only under-count), but the audition
  does not spell out the "can only under-count" half, which is the half that makes the
  argument work. Worth one sentence in a paper.
* `step11_gl_search.py`'s docstring cites "audition.md, Claim 5" for the CNOT-conjugation
  argument; the relevant claim is Claim 8.
* The "108 s of single-threaded C" figure for the `s = 10` exhaustive search did not
  reproduce here (3 m 56 s CPU / 22 m 55 s wall on a box at load 75). Machine-dependent, not a
  substantive issue.
* The independent `|Aut|` numbers 10, 72, 14, 8 for `s = 5,…,8` reproduce when
  `step8_aut.py` is rerun; I did not manage a from-scratch recomputation within the time
  budget on this loaded machine, so I record these as reproduced-but-not-independently-checked.
  They are not part of any numbered claim.

## 3. Summary table

| Claim | Verdict | Note |
|---|---|---|
| 1 — objective is the cubic ANF part of `tr(x^7)` | CONFIRMED | proof correct; reproduces paper's 70-gate list exactly with my code |
| 2 — `M(s)/s!` = 6 684 672 self-dual bases | CONFIRMED | recursion and all form-theoretic steps correct; counts reproduced `s ≤ 10` |
| 3 — `min = 34`, 20 minimisers, `max = 86` | CONFIRMED | reproduced by fully independent enumerator; explicit certificate verified to the last index. Cross-check #5 is not independent |
| 4 — self-dual normal bases are not optimal | CONFIRMED | 4 normal bases, all 70; `Z_10`-divisibility proof correct |
| 5 — tensor-product self-dual bases | CONFIRMED | proof correct; 5×62 + 1×70 reproduced |
| 6 — `N_CCZ ≡ s (mod 4)` | CONFIRMED as stated (conjecture) | verified `s ≤ 10` exhaustively and `s = 11,12,13` by my own sampler; total "6 820 156" should be 6 820 166; `s ≥ 5` hypothesis unexplained |
| 7 — `N_Z+N_CZ+N_CCZ ≡ s (mod 2)` | CONFIRMED | clean proof |
| 8(a),(b) — CNOT/Clifford reframing | CONFIRMED | correct; `M^T` vs `M^{-T}` slip is harmless |
| 8(c) — `C_min(10) ≤ 16` | CONFIRMED | certificate independently verified; `s=7,8,9` reproduced under a different seed. "different seed" claim for `step11` is false; "can only help the threshold" is unargued |
| Headline framing | GAP | the two halves OQ3 actually asks (analytic; general `s`) are untouched; the source text nominates the `s=10` exhaustive search itself |

**Overall.** Mathematically sound, numerically reproducible, honestly caveated in its own
§6–§7 — but the abstract's rhetoric runs ahead of the content, two advertised independent
cross-checks are not independent, and there is one wrong printed total.
