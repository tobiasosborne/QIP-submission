# Hostile referee report — `qldpc-ft-2`

**Target.** `campaign/attempts/qldpc-ft-2/audition.md` — "Minimal CCZ count over self-dual
bases of **F**<sub>1024</sub>", claiming partial progress on Open Question 3 of
Wills–Hsieh–Yamasaki, arXiv:2408.07764.

**Reviewer's summary verdict.** I tried hard to break this and could not break the
mathematics. Every numbered claim survives. I re-derived the objective from the source TeX
independently, wrote my own field arithmetic, my own ANF/Möbius code, my own exhaustive
enumerator in C (different data structures, different pruning, different bookkeeping from
`step3_exhaustive.c`), my own random self-dual-basis sampler and my own GL annealer, and
every headline number reproduces exactly: leaf count 6 684 672, histogram, **min = 34**
attained by exactly 20 bases, max = 86, and the same 20 minimiser sets bit-for-bit. The
`GL` certificate reaching **16** is genuine and I verified the whole
"16 CCZ + Cliffords → the paper's |U₁₀⟩" pipeline end-to-end at the level of the full
1024-dimensional state vector (exact zero error).

What I *can* attack is the **framing**, plus a handful of small blemishes (a typo in a
total, a vacuous "partial result" in Obstruction O1, an invalid counting heuristic in
O3(ii), a misleading table header at `s = 11`, and one latent reducible field polynomial in
a code table). Details below.

---

## 0. What I did (independent reimplementation)

Nothing below reuses the author's code. All my scratch code is in
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/`:
`ind.py` (GF(2^s), Möbius/ANF, self-duality), `exh.c` (exhaustive enumerator),
`rnd.c` (random self-dual sampler for s ≤ 16), `gl2.c` (GL annealer, elementary-op move set
that makes rank checks unnecessary — different from the author's move set).

* Field ×, trace, `x^7`, `f = tr(x^7)` written from scratch.
* Truth table of `g_B` computed by brute force over all 1024 points and reduced by a full
  in-place Möbius transform (no reuse of the seven-term formula), so my ANF is *not*
  derived from Claim 1(2). Claim 1(2) is then a checkable consequence, not an assumption.

---

## 1. Is the problem statement faithful to the source? — **YES**

Read `campaign/literature/qldpc-ft/2408.07764/main.tex` directly.

* Open Question 3 verbatim at line 255–270. Matches `open_problems_verified.json`.
* Gate: line 989, `U_β^{(n)} := Σ_γ exp[iπ tr(βγ^n)]|γ⟩⟨γ|`; the gate of interest is
  `U_1^{(7)}`, Lemma at line 993 asserts non-Clifford / exactly third level for
  `p = 2, s ≥ 5`. The Appendix (line 2156) repeats `U = U_1^{(7)}` for `s = 10`.
  So the phase function really is `f(γ) = tr(γ^7) ∈ F₂` and the gate is `(-1)^{f(γ)}` — the
  audition's `f` is right.
* Self-dual basis definition at line 343, `tr(α_iα_j) = δ_ij`; the count 6 684 672 is
  quoted by the paper itself (Jungnickel–Menezes–Vanstone) at line 348.
* CCZ Conversion §1447 ff.: unique `Z`/`CZ`/`CCZ` decomposition, `1 ≤ C ≤ 120` for `s = 10`,
  example with `C = 70`, and *"Note that C |CCZ⟩ states are required to make one |U_s⟩
  state"*. Confirmed verbatim.
* **Important for the "operational consequence" claims:** the paper's own error analysis
  (§`errorAnalysis`, line 2009 ff.) makes `C` explicit: `ζ = Cn`, the per-`|M⟩` error rate
  is bounded by `C·p_ph` by a union bound, the overhead is `ζ/ξ = Cn/k`, and the threshold
  bound is `p_th ≥ liminf 1/(C·2^{…})`. So a reduction of `C` by a factor `r`
  *literally* divides the overhead constant by `r` and multiplies the paper's threshold
  lower bound by `r`. The audition's "factor 2.06" / "factor 4.375" / "can only help the
  threshold" statements are therefore supported by the source, not hand-waved.
  (Also: errors introduced by the extra CNOT circuit stay inside the `s` qubits of a single
  qudit, hence remain a *single-qudit* error, which is the unit the code corrects. The
  audition does not make this argument explicitly; it should.)

**Correction to the dossier is itself correct.** The dossier's `T_{ijk} = tr(b_ib_jb_k)` is
indeed the polarisation of `tr(x^3)`, and the paper proves `U^{(3)}` is *Clifford*
(line ~1000 ff.). The audition's replacement, the polarisation of `tr(x^7)`, is the right
object. Good catch by the author; I confirm the dossier was wrong.

---

## 2. Claim-by-claim

### Claim 1 (objective) — **CONFIRMED**

Line-by-line audit of the proof:

* (1) `(Σ b_iα_i)^{2^r} = Σ b_iα_i^{2^r}` for `b_i ∈ F₂` — correct (Frobenius is
  `F₂`-linear and `b_i^{2^r} = b_i`). Hence
  `x^7 = x·x^2·x^4 ⇒ g_B(b) = Σ_{ijk} b_ib_jb_k tr(α_iα_j^2α_k^4)`, degree ≤ 3. Correct.
  The step "a diagonal ±1 gate equals `Π_S (C^{|S|-1}Z)_S^{a_S}`" is exactly the
  uniqueness cited by the paper from Houshmand et al.; `a_∅ = g_B(0) = f(0) = 0`, so no
  global-phase term is dropped. Fine.
* (2) Möbius inversion — standard, correct.
* (3) I verified the two alternative forms numerically on 3 000 random triples in
  **F**<sub>1024</sub>: `D(a,b,c) = Σ_{σ∈S₃} tr(σ₁σ₂²σ₃⁴)` ✓ and
  `D = tr(abc[ab(a+b)²+bc(b+c)²+ca(c+a)²])` ✓, and `D(a,a,c) = 0` for all sampled `a,c` ✓.
  The algebra in the proof (grouping by which argument carries the exponent 4, then
  `a³b+ab³ = ab(a+b)²`) is correct as written.
* **Independent end-to-end validation.** My from-scratch Möbius transform of the 1024-point
  truth table for the paper's basis gives `(N_Z, N_CZ, N_CCZ) = (10, 20, 70)`, no degree-≥4
  terms, and the **index sets match the paper's Appendix exactly** (I parsed the TeX with a
  regex and did a set difference: empty in all three degrees). This pins the field
  polynomial, the index order and the trace normalisation, independently of the author.

### Claim 2 (search space) — **CONFIRMED**

The recursion `M(1) = 1`, `M(m) = (2^{m-1} − [m odd])M(m−1)` is proved correctly. I checked
every step:
`Q(x,x) = tr(x²) = tr(x)` is linear ⇒ the "distinguished vector" `e` exists and `e = 1`;
`{v : Q(v,v)=1}` is the affine hyperplane `Q(v,e)=1` of size `2^{m-1}`; `Q(v,v)=1` gives the
orthogonal splitting; `Q|_{v^⊥}` alternating ⟺ `e ∈ (v^⊥)^⊥ = ⟨v⟩` ⟺ `v = e`; the
exclusion is correctly *not* applied at `m = 1` because the "alternating spaces have no
orthonormal basis" step needs `m−1 ≥ 1`. `Q(e,e) = m mod 2` in an orthonormal basis. All
correct. `tr(α_i) = 1` and `Σα_i = 1` are correct and are used later (Claim 7, O1) —
I re-derived both.

Numerically: my own enumerator's leaf counts are 1, 1, 2, 6, 32, 288, 4 608, 130 560,
**6 684 672** for `s = 2…10`, i.e. `M(s)/s!` exactly. The `s = 10` value equals the number
the paper attributes to Jungnickel et al.

### Claim 3 (headline: min = 34) — **CONFIRMED**

My independent `exh.c` (different DFS, different bitset layout, different pruning
predicate, no shared code) on `F₂[α]/(α¹⁰+α³+1)`:

```
s=10 leaves=6684672 min=34 (x20) max=86
34:20  38:520  42:7700  46:70590  50:368754  54:1065540  58:1790010
62:1797260  66:1087790  70:397288  74:86770  78:11430  82:940  86:60
```

Identical to the audition's table in every cell. The 20 minimiser sets I dump are
**set-identical** to `min34_s10.txt`. Smaller `s` also reproduce exactly:

| s | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| # bases (mine) | 6 | 32 | 288 | 4 608 | 130 560 | 6 684 672 |
| min (mine) | 5 | 2 | 7 | 20 | 29 | 34 |
| max (mine) | 5 | 18 | 23 | 40 | 57 | 86 |

Full small-`s` histograms from my run (used again for Claim 6):
`s=6: 2:1 6:6 10:18 14:6 18:1`; `s=7: 7:1 15:112 19:168 23:7`;
`s=8: 20:212 24:1016 28:2136 32:1056 36:180 40:8`;
`s=9: 29:657 33:6789 37:25437 41:44727 45:37117 49:13485 53:2157 57:191`.

The **explicit certificate** printed in the audition (`β = 136, 220, 242, 421, 655, 705,
749, 903, 920, 958`) is self-dual, has `(N_Z,N_CZ,N_CCZ) = (6,22,34)`, the printed
polynomial expansions match the bitmasks, and the printed 6 `Z` + 22 `CZ` + 34 `CCZ` index
list matches my independently computed ANF **exactly** (empty symmetric difference in all
three degrees). A referee can check the upper bound `min ≤ 34` by hand from the paper alone.

Completeness of the enumeration is certified by the leaf count matching the independently
proved (Claim 2) and independently brute-forced count, in two independent programs.

*Caveat on the author's "cross-check 3" (field-representation independence).* Rerunning
with `x¹⁰+x⁴+x³+x+1` **cannot** give a different histogram: any two models of
**F**<sub>1024</sub> are isomorphic by a field isomorphism, which preserves `tr` (hence
self-duality) and `x ↦ x^7`. So that check tests the code, not the mathematics; it should
not be listed as independent confirmation of the *value*. (It is a valid code check.)

### Claim 4 (self-dual normal bases are not optimal) — **CONFIRMED**

My own enumeration of Frobenius orbits of length 10: exactly **4** self-dual normal bases as
sets (generated by 136, 137, 218, 219), all with `N_CCZ = 70`; the paper's basis is the
orbit of 137 (I checked `sorted(paper basis) = [137,142,164,196,209,437,691,934,968,991]`
is one of the four orbits). None of the 20 minimisers is normal; they form exactly two
Frobenius orbits of size 10; and for all 20 minimisers and all 1023 scalars `θ`, `θ·B` is
never Frobenius-stable (I re-ran this from scratch: 20 460 tests, zero hits).

The *Remark*'s short proof is correct and is the nicest piece of mathematics in the
document: `f∘Frob = f` because `tr(x^{14}) = tr((x^7)^2) = tr(x^7)`, so the support of `D` in
a normal basis is `Z₁₀`-invariant; a subgroup of order `d | 10` stabilising a 3-subset
forces `d | 3`, so `d = 1` and every orbit has size exactly 10; hence `10 | N_CCZ` for every
normal self-dual basis of **F**<sub>1024</sub>, and `34` is excluded. I could not fault it.

### Claim 5 (tensor-product self-dual bases) — **CONFIRMED**

Proof is correct. The only step worth scrutiny is `Tr_{L/K₁}(y) = Tr_{K₂/F₂}(y)` for
`y ∈ K₂`, which uses `gcd(s₁,s₂) = 1` to say the exponents `s₁r mod s₂` cover all residues —
correct. The pull-out `Tr_{L/K₁}(xy) = x·Tr_{L/K₁}(y)` for `x ∈ K₁` is `K₁`-linearity of the
relative trace — correct.

Numerics reproduced with my own code (and note the trap: one must use the *subfield's own*
trace, not `tr_{F₁₀₂₄/F₂}` restricted, which vanishes identically on **F**<sub>32</sub>).
1 self-dual basis of **F**<sub>4</sub>, 6 of **F**<sub>32</sub>, giving 6 products, all
self-dual, five with `N_CCZ = 62` and one with 70. Exactly as claimed.

### Claim 6 (`N_CCZ ≡ s mod 4`) — **CONFIRMED as stated** (theorem for `5 ≤ s ≤ 10`, conjecture beyond)

The `5 ≤ s ≤ 10` half follows from my own exhaustive histograms above: every value at
`s = 5,…,10` is `≡ s (mod 4)`. I extended the numerics well past the author:

| s | 11 (poly 0x805) | 11 (poly 0x817) | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|
| samples | 2107 | 2014 | 2035 | 1359 | 558 | 269 | 140 |
| observed `N_CCZ mod 4` | {3} | {3} | {0} | {1} | {2} | {3} | {0} |
| `s mod 4` | 3 | 3 | 0 | 1 | 2 | 3 | 0 |

~8 500 further random self-dual bases, two different field polynomials at `s = 11`, all
consistent. I could not break it and I could not prove it either.

**Two things the author should say and does not:**

1. The congruence is **false for small `s`**: my exhaustive run gives `s = 3 → N_CCZ = 1`
   (vs `s mod 4 = 3`) and `s = 2 → N_CCZ = 0` (vs 2). It holds at `s = 4` (`N_CCZ = 4`).
   So the hypothesis `s ≥ 5` is doing real work, and the audition offers no structural
   reason why (the degeneracy is presumably that `x^7 ≡ 1` on `F_8^*`). Any proof attempt
   must break at `s ≤ 3`; that is a useful constraint and also a warning that the
   congruence is not a soft/formal fact.
2. Obstruction O1's "most promising reformulation" is **vacuous** — see §3 below.

### Claim 7 (parity invariant) — **CONFIRMED**

`Σ_S a_S ≡ Σ_T g(1_T)2^{s-|T|} ≡ g(1,…,1) (mod 2)` is correct; `a_∅ = 0`; degrees ≥ 4 vanish
by Claim 1; `g(1,…,1) = f(Σα_i) = f(1) = tr(1) = s mod 2` uses Claim 2's `Σα_i = 1`. All
correct, and consistent with every data point I generated (all 20 minimisers give
`6+22+34 = 7+21+34 = 62 ≡ 0 ≡ 10`).

### Claim 8(a),(b) (Clifford reframing) — **CONFIRMED**

The proof is correct and I re-derived it: with `α'_i = Σ_j M_{ij}α_j` one has
`g_{B'}(c) = g_B(M^T c)`, so the two identifications differ by the `F₂`-linear permutation
of computational basis states, which is a CNOT circuit `V`, and `V|+⟩^{⊗s} = |+⟩^{⊗s}`
because `A^T` permutes **F**<sub>2</sub><sup>s</sup>. Hence `|U_s⟩_B = V^†|U_s⟩_{B'}`.

I did not stop at the algebra. **End-to-end numerical check** (`numpy`, full 1024-component
state vectors):

* the circuit built literally from the 16-basis ANF (4 `Z`, 21 `CZ`, 16 `CCZ`) applied to
  `|+⟩^{⊗10}` reproduces the phase function `g_{B'}` exactly;
* `g_{B'}(c) = g_{B_paper}(M^T c)` holds at all 1024 points;
* applying the linear permutation `|c⟩ ↦ |(M^T)^{-1}c⟩` to that state gives the paper's
  `|U₁₀⟩` with **max amplitude error 0.0** (exact).

So "16 |CCZ⟩ states + Cliffords ⇒ the exact `|U₁₀⟩` the protocol consumes" is not a
heuristic assertion; it is verified.

### Claim 8(c) (`C_min(10) ≤ 16`) — **CONFIRMED as an upper bound**

* The certificate `681, 596, 14, 352, 781, 109, 795, 4, 64, 93` has rank 10, is *not*
  self-dual (I printed the Gram matrix — it is far from `I`), and gives
  `(N_Z,N_CZ,N_CCZ) = (4,21,16)` by my independent full Möbius transform.
* My **own** annealer (different move set: only `B[i] ^= B[j]`, which generates
  `GL_s(F₂)` and makes rank checks unnecessary; different temperature schedule; seeds
  1234567 / 8675309 / 999331 / 424242) reproduces the author's small-`s` numbers exactly —
  `s = 7 → 5`, `s = 8 → 8`, `s = 9 → 12` — and reaches **16** at `s = 10` on restart 1.
  I did **not** find anything below 16 in ~10⁹ moves. So 16 is robust as an upper bound and
  I have no evidence it is tight.
* The audition is honest that this is an upper bound with no matching lower bound (O3).

**Aside that is asserted without proof.** "Even `C_min` is only an upper bound on the true
CCZ-count of `θ(U)` modulo Clifford, which is `min{r : g_B ≡ Σ L_{t1}L_{t2}L_{t3} mod
(deg ≤ 2)}`." The `≤` direction is clear; that this cubic-form quantity *equals* the
Clifford+CCZ magic-state cost of the state (rather than merely upper-bounding it — adaptive
Clifford circuits with measurement and feed-forward are not obviously captured) is not
argued. It is a remark, not a numbered claim, but if it goes in a paper it needs a proof or
a citation.

---

## 3. Errors I did find (all minor; none touches a numbered claim's truth value)

1. **Arithmetic typo, Claim 6 "Status".** `6+32+288+4608+130560+6684672 = 6 820 166`, not
   `6 820 156`. Off by 10.

2. **Obstruction O1's "most promising reformulation" is a tautology.** The chain is:
   `3·N_CCZ = Σ_{i<j} wt_B(z_{ij})` (correct: `wt_B(z_{ij}) = #{k : D_{ijk}=1}` and each
   triple is counted three times), then `wt_B(x) ≡ tr(x) (mod 2)` (correct, and uses
   `Σα_k = 1`), giving `N_CCZ ≡ Σ_{i<j} D(α_i,α_j,1) (mod 2)`. But `1 = Σ_kα_k`, so
   `Σ_{i<j}D(α_i,α_j,1) = Σ_{i<j}Σ_k D_{ijk} = 3N_CCZ`, and the "conclusion" is
   `N_CCZ ≡ 3N_CCZ (mod 2)` — true for every integer. It carries no information about `f`,
   about self-duality, or about anything else. This is the only concrete step toward Claim 6
   offered anywhere in the document, and it is empty. (The `z_{ij}` closed form itself
   *is* correct — I verified `D(a,b,x) = tr(z_{ab}x)` for 300 random pairs `(a,b)` against
   20 random `x` each.) **The document should not describe this as "the most promising
   reformulation I obtained"; it should say the mod-2 route is provably vacuous and only
   the mod-12 statement `3N_CCZ = Σ wt_B(z_{ij})` has content.**

3. **Obstruction O3(ii)'s counting bound is not valid for this `f`.**
   "`|GL_{10}(F₂)| ≈ 2^{99}` versus `2^{120}` cubic forms gives `r ≳ 4`" is a counting
   argument that most/random cubic forms need `r ≳ 4`; it says nothing about the *specific*
   form `tr(x^7)`, which is highly structured. As written the inference is invalid. (It is
   in a list of routes the author declares "too weak", so nothing downstream depends on it,
   but the reasoning should be deleted or restated as "a generic form needs ≳ 4".)

4. **Table label vs. reality at `s = 11`.** The row header in Claim 8(c) reads "self-dual
   minimum (**exact**)" but the `s = 11` entry is `≤ 47`. `bnb_s11.txt` is a 0-byte file and
   `bnb_s11.err` shows only the incumbent sequence 71 → 67 → … → 47; the branch-and-bound
   never terminated. The `≤` is there, but the column header is misleading. My random
   sampling at `s = 11` (2 000 bases, two field polynomials) never went below 59, so 47 is a
   real search result, just not a proof of minimality.

5. **Latent bug in the shared field-polynomial table (unused, but it would bite).**
   `step10_bnb.c` and `step12_gl_anneal.c` share
   `polys[17] = {…, 0b100000000101001, …}` at index 14, i.e. `x^14+x^5+x^3+1`, which is
   **reducible** (it has `x = 1` as a root, so `x+1` divides it). Every polynomial actually
   used (`s ≤ 13`, and `gf.py`'s table up to `s = 12`) is irreducible — I ran a Rabin
   irreducibility test on all of them — so no reported number is affected. But the guard in
   `step10_bnb.c` (`if(t>1) "poly not irreducible"`) does **not** reliably detect this: with
   a reducible modulus the pseudo-trace can still land in `{0,1}` for every element. If the
   author ever pushes to `s = 14` the program will silently produce nonsense. Replace the
   entry and the guard with a real irreducibility test.

6. **Openness re-check is admittedly partial.** §0 is arXiv/S2-only by the author's own
   admission ("web-search budget was exhausted"). I verified offline what I could: the
   downloaded TeX of arXiv:2605.18981 (Wills, *A Review of Galois Qudits*) does define
   self-dual bases (line 825) and `U_n^β` (line 612) but contains no CCZ-count minimisation
   — its 7 `CCZ` hits are all about the qudit `CCZ^γ` gate, not about the decomposition
   count. I cannot verify the arXiv:2512.21874 claim offline. Openness should be re-checked
   with a real web sweep before submission.

---

## 4. Do the claims constitute the asserted progress? — **partly; the headline over-sells**

This is where I press hardest.

**(a) Open Question 3 explicitly anticipates the exhaustive search.** The question reads:
*"…can we **analytically** determine the isomorphism…? In the case of `F_q` for `q = 2^s`
with fixed `s = 10`, **we may be able to try an exhaustive search of all the self-dual
bases**, but can we **efficiently identify the optimal solution for general `s`**?"* The
audition's Claim 3 is precisely the exhaustive search the authors themselves nominate as
the easy route, executed. It is a real and cleanly certified contribution (the number 34,
20 minimisers, an explicit basis, a factor-2.06 constant), but it answers the half of the
question the authors flagged as *not* the interesting half. The audition's own §7 concedes
this in the last bullet; the **headline "Verdict: PARTIAL–STRONG … this is literally the
number Open Question 3 asks for" does not.** A QIP committee will read `34` as a finite
computation, exactly as the audition's §8 fears.

**(b) The "wrong optimisation" framing is defensible but oversold.** Claim 8 shows the
`|CCZ⟩ → |U_s⟩` direction only needs `min` over *all* bases, not self-dual ones. I checked
the paper: `C` enters only through `ζ = Cn`, `p_ph → Cp_ph`, so the operational quantity
really is "how many `|CCZ⟩` to make one `|U₁₀⟩`", and that is basis-free. So the reframing
is legitimate. But (i) the self-dual basis is still *required* to define `ψ` and `θ_P` and
hence `θ(U)` itself — the audition's phrase "the question itself is shown to be
operationally the wrong optimisation" elides that Claim 8's `C_min` is a *different
quantity* from the one OQ3 defines, not a better answer to OQ3; and (ii) `16` is a heuristic
upper bound on `C_min(10)` with no lower bound at all (O3), so the "factor 4.375" is a
factor relative to a published example, not relative to any proven optimum.

**(c) The "analytic determination" and general-`s` halves are untouched**, as the audition
says. The evidence assembled *against* an analytic characterisation is genuinely good
(minimisers not normal, not scalar × Frobenius-stable, not tensor products, trivial
stabiliser, `|Aut(f,Q)| = 10, 72, 14, 8` for `s = 5..8` — I reproduced all four orders by
rerunning `step8_aut.py`). That is honest negative evidence, but negative evidence.

**(d) Paper viability.** As a 10-page paper: Claims 1, 2, 4(remark), 5, 7, 8(a),(b) are
genuine theorems with correct proofs; Claim 3 is a certified finite computation with a
hand-checkable witness; Claim 8(c) is a certified upper bound. That is a coherent, honest,
verifiable note. It is *not* a resolution of Open Question 3, and the strongest single
theoretical asset — Claim 6 — is unproved. The author's own assessment in §8 ("the
programme committee may read it as 'a computer search with a nice reframing'") is, in this
referee's opinion, the accurate one; the top-of-document "PARTIAL–STRONG" is not.

---

## 5. Reproduction log

| what | my tool | result |
|---|---|---|
| paper's basis → decomposition | `ind.py` (own field + full Möbius) | 10/20/70, index sets identical to Appendix |
| `s = 2..10` self-dual basis counts | `exh.c` | 1,1,2,6,32,288,4608,130560,6684672 |
| `s = 10` full histogram | `exh.c` (142 s CPU; 14 min wall under load — the audition's "108 s single-threaded" for `step3` is entirely plausible) | identical to audition table |
| 20 minimisers | `exh.c` dump | set-identical to `min34_s10.txt` |
| audition's explicit optimal basis + printed gate list | `ind.py` | exact match, `(6,22,34)` |
| self-dual normal bases | own Frobenius-orbit scan | 4 sets, all 70, paper's basis among them |
| tensor products (Claim 5) | own subfield-trace code | 6 bases: 5×62, 1×70 |
| `N_CCZ mod 4`, `s = 11..16` | `rnd.c`, ~8500 samples, 2 polys at `s=11` | always `≡ s (mod 4)` |
| `N_CCZ mod 4`, `s = 2,3,4` | `exh.c` | 0, 1, 4 → **fails at `s = 2,3`** |
| `GL` minima | `gl2.c` (own move set, 4 seeds, ~10⁹ moves) | `s=7:5, s=8:8, s=9:12, s=10:16`; nothing < 16 |
| `s = 11` certificates from `bnb_s11.err` / `gl_s11.txt` | `ind.py` | `3,355,984,…,1684` is self-dual with `N_CCZ = 47` ✓ (and `47 ≡ 3 ≡ 11 mod 4`); `949,374,…,700` has rank 11 and `N_CCZ = 26` ✓ |
| 16-CCZ certificate | `ind.py` | rank 10, not self-dual, `(4,21,16)` |
| 16 CCZ ⇒ paper's `|U₁₀⟩` | numpy, 1024-dim state | exact, max error 0.0 |
| `z_{ij}` closed form (O1) | `ind.py` | correct |
| `|Aut(f,Q)|`, `s = 5..8` | rerun of `step8_aut.py` | 10, 72, 14, 8 |
| author's `step1`, `step2`, `step3`, `step4`, `step8`, `step10` | rerun | reproduce as documented; `./step3 10` gives the same histogram, min 34 ×20, max 86 in 154 s CPU |
| `step10_bnb` at `s = 6,7,8` (uses *different* field polys `0x43/0x83/0x11b` from mine) | rerun | 2, 7, 20 — agrees with my `0x43/0x89/0x11d` runs, a genuine representation-independence check |
| irreducibility of every field polynomial in the code | own Rabin test | all used ones OK; `polys[14]` is reducible (unused) |
| radical of `D` at `s = 10`; `D|_{F_32} ≡ 0` | own scan | radical trivial ✓; `F_32` totally isotropic ✓ (so O3(i)'s `m ≥ 5` is right) |

---

## 6. Verdicts

| claim | verdict | note |
|---|---|---|
| 1 — objective = degree-3 ANF of `tr(x^7)`; three forms of `D` | **CONFIRMED** | proof correct; validated against the paper's printed decomposition index-for-index by independent code |
| 2 — `M(m)` recursion, 6 684 672 unordered bases, `tr(α_i)=1`, `Σα_i=1` | **CONFIRMED** | every step of the bilinear-form argument checked; counts reproduced |
| 3 — `min = 34` (20 minimisers), `max = 86`, full histogram, explicit basis | **CONFIRMED** | reproduced by a fully independent enumerator; certificate checkable by hand |
| 4 — 4 self-dual normal bases, all 70; minimisers not normal | **CONFIRMED** | including the `Z₁₀`-orbit divisibility proof, which is correct |
| 5 — tensor-product self-dual bases | **CONFIRMED** | proof and numerics both check out |
| 6 — `N_CCZ ≡ s (mod 4)` | **CONFIRMED** (as stated) | theorem for `5 ≤ s ≤ 10` verified independently; conjecture for larger `s` supported by my `s = 11..16` sampling. Flag: **false at `s = 2,3`**, so `s ≥ 5` is essential and unexplained; O1's mod-2 "partial result" is a tautology |
| 7 — `N_Z+N_CZ+N_CCZ ≡ s (mod 2)` | **CONFIRMED** | proof correct |
| 8(a),(b) — basis change is a CNOT circuit; `|U_s⟩_B = V^†|U_s⟩_{B'}` | **CONFIRMED** | proof correct and verified end-to-end on the full 1024-dim state vector |
| 8(c) — `C_min(10) ≤ 16`, factor 4.375 | **CONFIRMED** (upper bound) | certificate verified; my own independent annealer also reaches 16 and no lower; no lower bound exists, as the author states |

**Headline assessment.** No mathematical or numerical error found in any numbered claim.
Three cosmetic/logical blemishes outside the numbered claims (§3 items 1–3) and one
misleading table header (§3 item 4). The substantive objection is §4: the s = 10 half of
Open Question 3 is the half its authors explicitly said could be brute-forced, so
"PARTIAL–STRONG" at the top of the document overstates what §7 correctly concedes at the
bottom. Recommended verdict for the campaign: **PARTIAL** — correct, well-certified,
genuinely useful constant-factor work, but not a resolution of Open Question 3, and its most
paper-worthy statement (Claim 6) remains a conjecture.
