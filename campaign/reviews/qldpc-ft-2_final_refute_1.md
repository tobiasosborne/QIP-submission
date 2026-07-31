# Hostile referee report (final round) — `qldpc-ft-2`

**Target.** `campaign/attempts/qldpc-ft-2/final.md` — *"How many `|CCZ⟩` magic states does the
constant-overhead distillation protocol really need?"*, attacking Open Question 3 of
Wills–Hsieh–Yamasaki, arXiv:2408.07764 (Nature Physics 2025).

**Ground truth.** `campaign/literature/qldpc-ft/2408.07764/main.tex` (lines 269, 904 ff.,
989–996, 1286–1292, 1392–1396, 1447–1490, 2009–2110, 2156–2179),
`campaign/literature/qldpc-ft/2605.18981/main.tex`, `open_problems_verified.json`,
plus network checks of arXiv:2602.15285 and arXiv:2512.21874.

**Method.** I wrote my own toolkit from scratch (`myf2.py`, `mine.c`/`mine2.c`/`mine3.c`,
`rank.py`, `wgreedy.py`, `iso.c`/`iso2.c`/`iso3.c`, `mod4.c` in my scratchpad,
`/tmp/claude-1000/.../scratchpad/ref/`), sharing **no code** with the attempt directory:
independent GF(2^s) arithmetic and Rabin irreducibility test; `D` evaluated by the
6-permutation trilinear form `Σ_σ tr(σ₁σ₂²σ₃⁴)` rather than the 7-term Möbius formula;
`z_{ab}` obtained by inverting the trace Gram matrix rather than from the dossier's closed
form (Z); a self-dual-basis enumerator with a different candidate mechanism (Gray-code
traversal of the running orthogonal-complement subspace rather than precomputed bitsets);
an independent matroid greedy for `W(s)`; an independent isotropic-subspace DFS; and a
from-scratch certificate checker for all seven `R_3` certificates. I also reran every
relevant script in the attempt directory and re-ran the stochastic searches with fresh seeds.

**Bottom line.** I could not break any theorem. Every one of the five headline results is
mathematically correct and I reproduced every load-bearing number with independent code —
including the two that are new since the audition (the 8-`CCZ` certificate and the `Ω(s²)`
lower bound), and including the certificate whose bit-order caption is *wrong as printed*.
The document is nonetheless **not submission-ready**, for one hard reason and several soft
ones:

* the headline certificate is printed with a **false bit-ordering convention**, so a referee
  who checks it by hand gets a mismatch on 512 of 1024 amplitudes (§D1);
* the "single most quotable sentence" is **literally self-contradictory** (§D7);
* the abstract shape claims to "answer that question exactly" when the question, verbatim,
  asks for something the dossier's own §5 and §13.5 concede is untouched (§D8);
* the title bets on `8`, a heuristic search number the document itself admits a *public*
  tool may beat in minutes, and that tool was not run (§D9);
* several smaller inconsistencies between prose and archived output (§D3–D6, D10, D12).

None of these is a mathematical error. All are exactly what a QIP referee punctures. They are
all fixable in an afternoon.

---

## 1. What I verified independently, and how

### 1.1 Theorem 1 — the objective — **CONFIRMED**

Proof read line by line; every step is justified (linearity of `x↦x²`, `x↦x⁴`; `b_i^{2^r}=b_i`
for `b_i ∈ F_2`; Möbius inversion; the appeal to Houshmand et al. for uniqueness, which is
exactly what main.tex line 1466-ff. cites).

Independent numerical check of all three descriptions of `D` and of formula (Z), for
`s = 3,…,11`, 400 random argument triples each: **0 mismatches** on

* `D(a,b,c) = Σ_{σ∈S₃} tr(σ₁σ₂²σ₃⁴)` vs. the 7-term Möbius form;
* `D = tr(a⁴bc(b+c)+b⁴ca(c+a)+c⁴ab(a+b))`;
* `D = tr(abc·[ab(a+b)²+bc(b+c)²+ca(c+a)²])`;
* `z_{ab} = (ab(a+b))^{1/4} + (a⁴b+ab⁴)^{1/2} + (ab(a+b))²` reproducing `D(a,b,x)=tr(z_{ab}x)`;
* `z_{ab}⁴ = Φ_a(b)`.

**Against the actual tex.** With my own field arithmetic I transcribed
`α_0,…,α_9` from main.tex Eqs. (sdbFirst)–(sdbLast) → bitmasks
`[437, 968, 934, 991, 691, 142, 196, 164, 137, 209]`, confirmed self-duality, and
reproduced the paper's Appendix decomposition. I then regex-extracted the printed
`Z`/`CZ`/`CCZ` index sets from `main.tex` and compared set-for-set:

```
tex CCZ 70  mine 70  equal True
tex CZ  20  mine 20  equal True
tex Z   [1..10]      mine [1..10]
```

So "10 `Z`, 20 `CZ`, 70 `CCZ`, index sets identical" is exact.

### 1.2 Theorem 2 — search space — **CONFIRMED**

Proof correct: `Q(x,x)=tr(x)` linear ⇒ non-alternating with `e = 1`; `tr(α_i)=1`, `Σα_i = 1`;
the recursion `M(m) = (2^{m−1} − [m odd])M(m−1)` with the correct handling of `m=1` and the
correct observation `Q(e_W,e_W) ≡ m (mod 2)`. Hand-evaluating the recursion gives
1, 1, 2, 6, 32, 288, 4608, 130560, **6 684 672**. My own enumerator returns leaf counts
6/32/288/4608/130560 at `s=5..9`, and `step3` returns 6 684 672 leaves at `s=10`.
Arithmetic total `6+32+288+4608+130560+6684672 = 6 820 166` ✓ (the audition's 6 820 156 is
indeed fixed).

### 1.3 Theorem 3 — `min = 34` — **CONFIRMED**

I recompiled and reran `step3_exhaustive.c` for `s = 5,…,10`. `s = 10` output (6 m 47 s wall,
3 m 43 s user on this loaded box):

```
leaves(unordered self-dual bases)=6684672
34:20  38:520  42:7700  46:70590  50:368754  54:1065540  58:1790010
62:1797260  66:1087790  70:397288  74:86770  78:11430  82:940  86:60
min N_CCZ = 34 (#minimisers = 20)   minimiser: 136 220 242 421 655 705 749 903 920 958
max N_CCZ = 86                      minimiser profile: N_Z=6 N_CZ=22 N_CCZ=34
```

byte-identical to the dossier's table, including the printed optimal basis. My own
from-scratch enumerator (different candidate mechanism, different `D` evaluation, different
`z` derivation) reproduces `s = 5,…,9` **exactly** — histogram, min, max, minimiser counts and
the printed minimiser masks. (My `s=10` run is much slower by construction and had not
finished; the `s ≤ 9` agreement plus the completeness argument — the pruning is a *necessary*
condition and the leaf count equals the independently proved `M(10)/10!` — closes the case.)

I re-derived the §5 explicit certificate from the printed bitmasks with my own code: the
`α`-expansions of `β_0,…,β_9` are all correct, the basis is self-dual, and the printed
6 `Z` / 22 `CZ` / 34 `CCZ` index lists match mine **exactly**. `min34_s10.txt` contains 20
self-dual rows, all with `N_CCZ = 34`, profiles `{(6,22,34): 10, (7,21,34): 10}` ✓.

### 1.4 Theorems 4, 5 — **CONFIRMED**

Theorem 4's proof is correct (the `gcd(s₁,s₂)=1` step making `Tr_{L/K₁}(y) = Tr_{K₂/F₂}(y)` for
`y ∈ K₂` is the crux and is right).

Theorem 5: my own scan finds exactly **4** self-dual normal bases of `F_1024` as sets, the
Frobenius orbits of `136, 137, 218, 219`; all four have `N_CCZ = 70`; the paper's own basis is
the orbit of `137` ✓. The divisibility argument (`f∘Frob = f` because `tr(x^14)=tr(x^7)`;
`Z_10` acting freely on itself ⇒ a subgroup stabilising a 3-set has order dividing both 10 and
3) is correct, and `34 ∉ 10Z` finishes it. This is the nicest short argument in the document.

### 1.5 Theorems 6, 7, Cor. 7.1, Conjecture 1 — **CONFIRMED**

Theorem 6's proof I checked step by step and it is right. In particular:

* (a) `Σ_{i,j,l} t_{ijl} = tr((Σα)(Σα)²(Σα)⁴) = tr(1) = s` uses trilinearity of
  `(x,y,z) ↦ tr(xy²z⁴)` correctly;
* (c) each of the three `Σ_{j≠i}` evaluations is correct
  (`tr(u_i)=tr(u_i⁴)=tr(α_i³)`, `tr(u_iα_i)=tr(α_i⁷)`, etc.), and the bookkeeping
  `P = 2Σtr(α_i³) + Σtr(α_i⁵) + 3A ≡ A + R` is right;
* (d) `M_{ij} = tr(α_i⁴α_j)` really is the matrix of `Φ: x ↦ x⁴` in a **self-dual** basis, the
  matrix trace is a similarity invariant, and in a normal basis `Φ` is the shift `r ↦ r+2`
  with `#fix = s·[s|2]`, giving `R ≡ 0` for all `s ≥ 2`.

The three exponent-7 uses and the two self-duality uses are genuine; the claim "this is not a
formal fact" is fair, and O1's counterexample backs it — I reproduced it exactly (`s=4`,
`D` supported on `{1,2,3}`, `v = α₁+α₂+α₃+α₄` of even weight so `T_v ∈ O₄(F₂)`; the transvected
support is `{1,2,4},{1,3,4},{2,3,4}`, `N₃: 1 → 3`).

Theorem 7 and Corollary 7.1 are correct and consistent with the data (`62 ≡ 0 ≡ s`).

Conjecture 1: I **extended** the evidence with a fresh independent sampler. 2 200+ random
self-dual bases, fresh seeds, `s = 11,…,18`:

```
s=11 271 samples  all ≡3 (mod 4)   s=15 285 samples all ≡3
s=12 255 samples  all ≡0           s=16 286 samples all ≡0
s=13 276 samples  all ≡1           s=17 276 samples all ≡1
s=14 273 samples  all ≡2           s=18 290 samples all ≡2
```

zero violations, and the stated failures at `s = 2, 3` and success at `s = 4` all reproduce.
The reduction "Conjecture 1 ⟺ `binom(N_CCZ,2) ≡ binom(s,2) (mod 2)`" is the correct
consequence of Theorem 6 and `n ≡ (n mod 2) + 2binom(n,2) (mod 4)`.

### 1.6 Theorem 8 — **CONFIRMED**, and correctly stated

The proof is right. One point worth stressing because it is the whole game and the dossier
gets it right: `B'` need **not** be self-dual. The source needs self-duality only so that
`θ_P` is a Pauli isomorphism (main.tex, §primePowerQuditsPrelims); Theorem 8 only needs the
*state* identity `|U_s⟩_B = V^†|U_s⟩_{B'}` with `V` a CNOT circuit, which holds for any basis.
That is exactly why `C_min` and `R_3` are legitimate relaxations.

Part (c) is correct, including the requirement that each triple be linearly independent so
that `V_M^†CCZ_{123}V_M` has phase `(−1)^{L₁L₂L₃}`.

### 1.7 Theorem 9 (`R_3(10) ≤ 8`) — **CONFIRMED** … but see §D1

I re-verified the printed certificate from scratch, with my own field arithmetic and my own
ANF machinery: over **all 1024** points `b ∈ F_2^{10}`,

`tr((Σ b_i α_i)^7) = Σ_{t=1}^{8} L_{t1}(b)L_{t2}(b)L_{t3}(b) + Σ_{i∈Z}b_i + Σ_{(i,j)∈CZ}b_ib_j`

exactly, with all 8 triples of rank 3, `|Z| = 7`, `|CZ| = 26` — matching the printed residual
Clifford index-for-index. Since the phase functions agree pointwise, the state vectors agree
exactly, so (V1),(V2),(V3) are all real. I also verified **all seven** certificates in
`chow_certificates.txt`: `r = 2,2,4,5,8,8,12` for `s = 5,…,11`, every one with zero
mismatches over all `2^s` points and all triples independent. `R_3` is `GL_s(F_2)`-invariant,
so computing the `s ≠ 10` ones in the polynomial basis is legitimate.

**However** — see §D1 — I could only make the certificate work after *discarding the stated
bit convention*.

**Fresh-seed stress — `8` is robust.** I recompiled `step18_chow.c` and reran `s = 10` with
five seeds not used in the dossier (`111`, `2718281`, `987654321`, `5551212`, `8675309`).
Every one reached exactly 8, and none ever went below:

```
seed 111        restart 11: chow-cost 8 : 901 977 13 175 534 681 560 139 869 450
seed 2718281    restart 16: chow-cost 8 : 760 772 409 337 632 388 855 510 244 486
seed 987654321  restart  2: chow-cost 8 : 219 623 658 275 490 450 334 596 173 492
seed 5551212    restart  3: chow-cost 8 : 748 760 448 754 631 643 494 798 596 175
seed 8675309    restart 26: chow-cost 8 : 873 699 396 695 522 769 688 712 648 611
```

I then fed two of these *new* bases through `step19_certify_chow.py`: both certify at
`r = 8`, all triples independent, residual degree 2 (`2 Z + 17 CZ`, resp. `3 Z + 16 CZ`),
and **max amplitude error 0** against `|U_10⟩`. So the upper bound `R_3(10) ≤ 8` has five
independent witnesses beyond the two archived, and 8 is a strong attractor of this algorithm
class. (My own attempt at a strictly stronger variant — beam search over free choice of
hyperplane *and* complement vector at every peel level, generalising the fixed flag — was too
slow in Python to complete; inconclusive. The right experiment is `polytof`, see §D9.)

### 1.8 Theorem 10 — **CONFIRMED**, and sharp

The derivation `z_{vc}⁴ = v²c + (v+v⁸)c² + (v²+v¹⁶)c⁸ + v⁸c¹⁶ = Φ_v(c)` is correct (I
re-derived it and checked it numerically); `Φ_v` is `F_2`-linearised of 2-degree `2⁴` with
leading coefficient `v⁸ ≠ 0`, so `dim ker D_v ≤ 4` and `rank D_v ≥ s−4`, improving to `s−3`
for odd `s` by parity of the rank of an alternating form. The internal sanity check
`Φ_v(v)=0` is right.

Independent computation of the **complete** rank spectrum over every nonzero `v`, `s = 3,…,12`
(mine, from the Gram-matrix-derived `z` map):

```
s :  3      4          5          6          7          8           9           10          11            12
   2:7  0:1,2:14  2:15,4:16  2:14,4:49  4:63,6:64  4:21,6:234  6:315,8:196  6:85,8:938  8:1023,10:1024  8:329,10:3766
min  2      0          2          2          4          4           6            6           8              8
```

identical to the dossier's table for `s ≤ 11`, and the bound is attained for every `s ≥ 4`
(including my extra `s = 12` data point). Theorem 10 is sharp.

### 1.9 Theorem 11 and Corollaries 11.1–11.3 — **CONFIRMED**

The proof is correct: `A^{(i)}` is the Gram matrix of `D_{α_i}` in the basis `B` so
`rank A^{(i)} = r(α_i)`; it is the adjacency matrix of the link graph `G_i`;
`rank ≤ #non-isolated vertices ≤ 2m_i`; `Σ_i m_i = 3N`.

My own matroid greedy (weights `r(v)` over all `2^s−1` nonzero elements) gives the **exact**
minimum of `Σ_i r(α_i)` over bases:

```
s        5    6    7    8    9   10   11   12
W(s)    12   12   28   32   54   60   88   96
⌈W/6⌉    2    2    5    6    9   10   15   16
```

identical to the dossier's row, and identical to the closed form `s(s−4)`/`s(s−3)` for
`s ≥ 6`. So `C_min(10) ≥ 10` is doubly established, and I confirm the separation table:

| `s` | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|
| `R_3 ≤` (certificate verified by me) | 4 | 5 | 8 | **8** | 12 |
| `C_min ≥` (Cor. 11.1, verified by me) | 5 | 6 | 9 | **10** | 15 |

I independently verified every `C_min` upper-bound witness quoted anywhere in the document:
`s=5 [1,2,4,16,25] → 2`; `s=6 [3,5,8,17,40,51] → 2`; `s=7 [112,18,4,82,1,81,120] → 5`;
`s=8 → 8`; `s=9 → 12`; `s=10` (all three archived bases) `→ 16`; `s=11 → 26`. Also the
`s = 11` self-dual branch-and-bound incumbent `[3,355,984,1004,1022,1083,1159,1163,1648,1656,1684]`
is self-dual with `N_CCZ = 47` ✓.

Note that **Corollary 11.2 does not need `step15_glexh.c` at all**: `C_min(5)=C_min(6)=2` and
`C_min(7)=5` follow from my independently computed `W(s)` plus the verified witnesses. The
94-million-node `s=7` exhaustive run is a (welcome) redundancy, not load-bearing. Good.

### 1.10 Theorem 12 and `κ(s)` — **CONFIRMED**, modulo one missing sentence (§D2)

The dimension bound `dim W ≤ (s+4)/2` is correct (`b ↦ z_{ab}` maps `W → W^⊥` with kernel
`W ∩ ker D_a` of dimension `≤ 4`).

My independent DFS reproduces `max dim = 4, 4, 4, 5` and hence `κ = 1, 2, 3, 3` for
`s = 5,6,7,8`. For `s = 9` and `s = 10` I did better than re-running their program:

* `s = 9`: the analytic bound already gives `dim ≤ ⌊13/2⌋ = 6`, and I verified a dim-6 witness
  (`⟨12,22,37,70,134,258⟩`, all 41 664 triples of the span vanish), so `κ(9) = 3` **exactly**
  and independently.
* `s = 10`: I have a short independent *proof* that no 7-dimensional totally isotropic
  subspace exists, which the dossier does not give. If `dim W = 7` then `dim W^⊥ = 3`, so for
  every nonzero `a ∈ W`, `dim(W ∩ ker D_a) ≥ 4`; but `dim ker D_a ≤ 4` (Theorem 10), forcing
  `ker D_a ⊆ W` and `rank D_a = 6` for **all 127** nonzero `a ∈ W`. The rank spectrum has only
  **85** elements of rank 6. Contradiction. Combined with the dossier's dim-6 witness
  `⟨1,8,36,66,130,258⟩` — which I verified (span size 64, zero violating triples over all
  262 144 ordered triples) — this gives `κ(10) = 4` and hence `R_3(10) ≥ 4` **exactly**,
  independently of `step16_isotropic.c`.

This is worth putting in the paper: it turns a 6.7-million-node computer search into a
three-line argument.

### 1.11 Citations against the tex — **all CONFIRMED**

| dossier claim | tex | verdict |
|---|---|---|
| OQ3 quoted verbatim (incl. "we may be able to try an exhaustive search of all the self-dual bases") | line 269 | exact |
| Lemma `gatelemma`, `U_1^{(7)}` non-Clifford, third level, `s ≥ 5` | line 993 | exact |
| `|U_s⟩ = θ(U)|+⟩^{⊗s}` | lines 1288, 1394 | exact |
| "CCZ Conversion" §, uniqueness of the `C^kZ` decomposition, `C` copies per `|U_s⟩` | line 1447 ff., 1474 | exact |
| `1 ≤ C ≤ 120`, example `C = 70` | line 1466 + Appendix | exact |
| `ζ = Cn`; per-`|M⟩` error `≤ C p_ph`; `ζ/ξ = Cn/k`; `p_th ≥ liminf 1/(C·2^{(n/(t+1))h(...)})` | §errorAnalysis, line 2009 ff. | exact |
| 2605.18981 defines self-dual bases (l. 825), `U_n^β` (l. 612), never revisits OQ3 | local tex | exact |
| arXiv:2602.15285 = Khoruzhii–Gelß–Pokutta, *Tensor Decomposition for Non-Clifford Gate Minimization*; Basis Change Optimisation / algebraic thickness, symplectic Gaussian elimination, flip-graph search, public C++ `polytof`, AlphaTensor-Quantum as the DRL predecessor | fetched | exact |
| arXiv:2512.21874 = Cervia–Lamm–Liu–Murairi–Zhu, *Magic State Distillation using Asymptotically Good Codes on Qudits*, `q = 64`, constant-depth Clifford reduction circuit | fetched | exact |

I also independently Rabin-tested **every** field polynomial appearing in `gf.py`,
`step3`, `step10`, `step12`, `step15`, `step16`, `step18`: all irreducible. The old
`polys[14] = x^14+x^5+x^3+1` is indeed reducible; the replacement `x^14+x^5+1` is irreducible.
Item 12 of the "what changed" table is delivered.

### 1.12 The downstream / threshold claim (§11) — **CONFIRMED**, and understated

Every one of the four dependences on `C` is verbatim in §errorAnalysis. Moreover the source
states at line 904 ff. (`\label{sec:task}`): *"we assume that stabiliser operations on qubits
have no error, and the error source is the preparation operations to prepare initial noisy
`CCZ` states."* In that model the extra CNOT/CZ layer is **free**, so `C: 70 → 8` goes through
immediately: `ζ = 8n`, union bound `8 p_ph`, `ζ/ξ = 8n/k`, `p_th ≥ 1/(8·2^{…})`. The reverse
conversion `|U_s⟩ → |CCZ⟩` is untouched because `|U_10⟩` and hence its unique `Z/CZ/CCZ`
decomposition is unchanged. The dossier's factor `8.75` on the overhead constant and the
threshold *lower bound* is earned.

---

## 2. Defects

### D1 — **The headline certificate is printed with a false bit-ordering convention.** (must fix)

§8.2 says: *"Each row is a triple of `F_2`-linear forms written as 10-bit masks in the
coordinates of the paper's basis; bit `i` (left-to-right, `i = 0,…,9`) is the coefficient of
qubit `i+1`."*

That is wrong. `step19_certify_chow.py` line 261 prints with Python's `f"{a:010b}"`, which is
**MSB-first**: the leftmost character is the coefficient of qubit **10**, the rightmost of
qubit 1. Reading the certificate as documented, my checker returns

```
mismatches over all 1024 points: 512
residual ANF degree profile: {1: 7, 2: 26, 3: 60}      <-- 60 leftover CCZ terms
```

Reading it MSB-first it returns `0` mismatches and a degree-2 residual matching the printed
`Z`/`CZ` list. To make it worse, the residual `Z` and `CZ` lists *in the same code block* are
printed in the opposite (1-based, low-index-first) convention, so the block is internally
inconsistent, and the trap is invisible: the wrong reading still yields exactly 7 `Z` and
26 `CZ`, so a referee who only counts gates sees nothing wrong and only notices the 60
surviving cubic terms.

The single most important object in the document, the one the title is named after, cannot be
checked as printed. Fix the caption (and, better, print the masks as explicit index sets).
The mathematics is fine; the paper as written is not checkable.

### D2 — Theorem 12's induction has a missing sentence. (minor GAP)

*"Restricting to `W_0` annihilates the first summand, so the cubic part of `f|_{W_0}` is a sum
of `r−1` such products and `R_3(D|_{W_0}) ≤ r−1`."*

`R_3` is defined (Thm 8(c)) only for triples of **linearly independent** forms. A triple can
become dependent on `W_0`, and then it is not one of the admissible summands. The step is
true and one sentence repairs it: over `F_2`, if `L_3|_{W_0} = L_1|_{W_0}` the product drops to
`L_1L_2` (degree 2) and if `L_3|_{W_0} = L_1|_{W_0}+L_2|_{W_0}` it drops to
`L_1L_2(L_1+L_2) = L_1²L_2 + L_1L_2² = 0`; either way the term is absorbed into "modulo degree
≤ 2". As written the induction does not close. Referees do read induction steps.

### D3 — §9.3 contradicts its own archived output. (documentation)

§9.3: *"The `s = 11` search had not terminated at the end of the session, so only the upper
bound `κ(11) ≤ 5` is recorded."* But `kappa_s11.txt` ends with

```
s=11  max isotropic dim = 6  kappa = 5  (analytic bound dim <= 7)
witness: 1 6 202 290 522 1136
nodes: 80171765
```

and `step16_isotropic.c` prints those three lines only *after* the DFS returns (source line
134). The search terminated; `κ(11) = 5` exactly. The dossier under-claims and contradicts
its own artifact. (Under-claiming is the safe direction, but a referee who reads the raw
outputs — which you are inviting them to do — will not know which statement to believe.)

### D4 — Theorem numbers are wrong in the "what changed" table.

§1 row 3: *"Theorem 9 (kernel polynomial) ⇒ Theorem 10 (`C_min(s) ≥ s(s−4)/6`)"*. In the body
Theorem 9 is the 8-`CCZ` upper bound, Theorem 10 is the kernel polynomial, and the
`s(s−4)/6` bound is **Corollary 11.1**. Off by one throughout that row. (§8.3's table header
"`C_min(s)` lower bound (Thm 11)" is likewise really Cor. 11.1.)

### D5 — §10's numerics scope is overstated, and an archived "raw output" is a crash log.

§10 row for Theorem 6 says *"40 random self-dual bases per `s`, `s = 2…12`"*. `step14_out.txt`
shows 40 bases for `s ≤ 10` but **10** for `s = 11` and `s = 12`. Also that file — the archived
output of a *new* script — terminates in an uncaught traceback
(`KeyError: 13` in `gf.py:30`, `DEFAULT_POLY` stops at 14 but the loop runs to 13… and dies).
And §14's reproduction command `python3 step14_kernel_poly.py 11 12` does not regenerate the
archived file. Archive a clean run.

### D6 — "several independent restarts" is two hits.

§8.2: *"the value 8 was reached from several independent restarts of two separate runs."* In
`chow_s10.txt` the value 8 appears once (restart 8); in `chow_s10b.txt` once (restart 7). Two
hits in total. Also §8.2 names three seeds (424242 / 20260801 / 31337) but only two `s = 10`
logs are archived. Say "two independent runs each reached 8 exactly once, from ~10 restarts
apiece"; that is still fine evidence and it is what happened.

### D7 — The "single most quotable sentence" is self-contradictory. (must fix)

§15: *"No change of basis whatsoever can prepare `|U_10⟩` with fewer than 10 `CCZ` gates, and
8 suffice."*

Read literally: `|U_10⟩` needs at least 10 `CCZ` gates, and 8 `CCZ` gates suffice. The
intended reading — the `≥ 10` applies only to decompositions into *monomial* `CCZ`s obtained
by a change of basis, while the 8 are CNOT-conjugated `CCZ`s — is not recoverable from the
sentence, and the sentence is nominated by the document itself as the one to quote. This is
the single easiest thing for a referee to weaponise. Rewrite, e.g.: *"Optimising the qubit
basis — the route Open Question 3 proposes — provably cannot get below 10 `CCZ` gates, yet
8 suffice once one leaves that family."*

### D8 — The abstract over-claims Open Question 3.

§15 describes OQ3 as *"asks (Open Question 3) for the self-dual basis of `F_1024` minimising
`C`"* and then claims *"(i) answer that question exactly"*. The question, verbatim (main.tex
line 269), asks *how to analytically determine* the isomorphism and whether one can
*efficiently identify the optimal solution for general `s`*, and itself nominates the `s = 10`
exhaustive search as the available fallback. §5's framing box and §13.5 concede this squarely;
the abstract does not, and referees read abstracts. Say "settle the `s = 10` instance that the
authors themselves nominate as brute-forceable, and show that the optimisation it poses is
the wrong one".

Likewise §12 item 3 correctly hedges *"as far as we can determine, new"*; §15 flattens it to
*"prove the first lower bounds in this problem"*. Keep the hedge.

### D9 — The title bets on a number a public tool may beat in minutes, and that tool was not run.

The working title is *"Eight CCZ magic states suffice"*. §12 item 2 concedes that
*"a state-of-the-art optimiser (e.g. `polytof`'s flip-graph search) may well beat it"*.
`polytof` is public C++ (arXiv:2602.15285); by its authors' account most benchmarks finish
*"in under a minute on a single CPU"*. The instance here is a **single 10-variable cubic form
over `F_2`** — about the easiest input that pipeline will ever see. And the search actually run
in `step18_chow.c` implements only the BCO+SGE half of that pipeline (annealing over
`GL_10(F_2)` + fixed-flag symplectic peel); there is no flip graph, no plus-transitions.

Running `polytof` on this instance is a few minutes of work and is, in my view, **mandatory**
before submission. Either it confirms 8 — in which case say so, and the claim becomes far
better supported than the present annealing evidence — or it beats 8, in which case the title
and every occurrence of "8.75" change. Publishing a title-bearing number that you have
publicly flagged as beatable by an existing tool you did not run is a self-inflicted wound.

(The `4 ≤ R_3(10) ≤ 8` bracket is honestly stated in §13.1. The problem is the title and
Result 1, not §13.)

### D10 — Misstatement of the source in §11.

*"the number of physical `|CCZ⟩` inputs per output magic state is `ζ = Cn`"*. In the source
`ζ = Cn` is the *total* number of input `|CCZ⟩` states used to make `n` qudit `|M⟩` states;
the per-output figure is `ζ/ξ = Cn/k`, which is the next bullet. As phrased the two bullets
contradict each other.

### D11 — §11's hedging answers a question the source's model does not ask.

The source assumes noiseless stabiliser operations (line 904 ff., quoted in §1.12 above). So
"the induced errors stay in the right unit" and "a full re-derivation of the threshold with
the new circuit's exact error *distribution* is not carried out here" are answering a worry
the paper's own error model excludes. One sentence quoting the noiseless-stabiliser assumption
settles it, and the extra hedging currently makes the section read as if a problem is being
concealed. (Keeping the single-qudit-locality remark as a robustness note *beyond* the
source's model is fine — just label it that way.)

### D12 — The openness re-sweep is claimed but not archived, and its count disagrees with the campaign's own record.

§12: *"the **complete Semantic Scholar citation list** of arXiv:2408.07764 (49 citing records,
2024–2026) was pulled fresh and read title-by-title."* No such list is anywhere in
`campaign/attempts/qldpc-ft-2/`. The only archived openness artifact is
`open_problems_verified.json`, whose evidence field records *"S2 citations of arXiv:2408.07764
(**53 records** …) scanned"*. 49 ≠ 53, and citation counts do not normally shrink.

The **openness verdict itself I independently support**: I re-read the local tex of
Wills' own arXiv:2605.18981 (self-dual bases at line 825, `U_n^β` at line 612, no revisit of
OQ3); I fetched arXiv:2602.15285 and confirmed it is a general circuit-optimisation paper with
no mention of this gate family or of self-dual-basis selection; and I fetched arXiv:2512.21874
and confirmed it is a `q = 64` triorthogonal-code construction whose Clifford reduction circuit
is a different object. Open Question 3 is open. But the *specific sentence* in §12 is
**UNVERIFIABLE** from the artifacts and its number contradicts the campaign's own file. Either
archive the list or delete the number.

### D13 — §10's "independent confirmations of `34`" still conflates two different things.

Change-log item 9 corrected "six" to "three", which was right to do, but the three are not
three confirmations *of 34 as the minimum*:

1. "Formulation check" — reproduces the **paper's own** decomposition for the **paper's own**
   basis. That validates the objective function, not the minimum.
2. `step4_crosscheck.py` — its own docstring says it checks "paper's basis → `N_CCZ = 70`",
   "optimal basis found by exhaustive search → `N_CCZ = 34`", the ANF of that basis, and the
   basis count. It never enumerates, so it confirms that the *reported minimiser* has
   `N_CCZ = 34`; it cannot confirm that nothing is smaller.
3. The two referee re-enumerations — these *are* confirmations of the minimum.

So: **two** independent confirmations that 34 is the minimum (both from the referees), and
several confirmations that the objective and the certificate are right. I add a third partial
confirmation: my own from-scratch enumerator agrees at `s ≤ 9` and `step3` reproduces `s = 10`
on this machine. Relabel the list honestly; the underlying evidence is perfectly adequate.

### D14 — smaller things

* §9.3 asserts `step16_isotropic.c` visits "each subspace exactly once, via its lex-least
  basis". I did not verify that, and correctness of `κ` does not need it (any complete search
  suffices). Don't claim canonicity you haven't tested; claim completeness.
* §8.3's row label "`R_3(s)` lower bound `κ(s)` (Thm 12)" should carry a footnote that
  `κ(11) ≤ 5` is not used (it says so in §9.3, but the table doesn't).
* `chow_certificates.txt` prints "linear forms as bitmasks over the paper's self-dual basis
  `α_0..α_9`" for every `s`, including `s = 5,6,7,8,9,11`, where the basis used is the
  polynomial basis of `F_{2^s}`. Harmless (`R_3` is basis-invariant) but wrong on its face.
* `bnb_s11.txt` is a 0-byte file that is still listed in §14's "raw outputs". Say what it is.
* §10's row "a hard Rabin guard now aborts the C searchers" is looser than change-log item 12,
  which correctly names only `step10_bnb.c` and `step12_gl_anneal.c`. `step3_exhaustive.c` and
  `step18_chow.c` have only a trace-value sanity check; `step15_glexh.c` and
  `step16_isotropic.c` have neither (their tables stop at index 13 so they cannot reach the
  problematic entry). No correctness consequence — I Rabin-tested every polynomial in every
  table myself and all are irreducible — but "the C searchers" should be "two of the C
  searchers".

---

## 3. Is the result worth a QIP submission?

Yes, in substance. Setting aside framing, what is actually here is:

1. an exhaustively certified exact value for a published open instance (`34`, 20 minimisers),
   with a hand-checkable certificate;
2. a correct and genuinely new lower-bound technique — the linearised kernel polynomial `Φ_v`
   of degree `2⁴`, giving `rank D_v ≥ s−4` **sharply**, and through the link-graph counting a
   `Θ(s²)`-type lower bound on the algebraic thickness of an explicit natural family of cubic
   forms over `F_2`. That is a clean result that the CP-rank/Toffoli-count community
   (Khoruzhii et al., AlphaTensor-Quantum) does not have for explicit families, and it is the
   part of the dossier I would most want to see published;
3. a proved separation `R_3(s) < C_min(s)` for `s = 7,…,11`, which is the conceptually right
   observation about the source's question;
4. `N_CCZ ≡ s (mod 2)` for all self-dual bases and all `s` — short, correct, and not formal.

The `8` is the weakest link and it is currently the title. The lower bounds are the strongest
material and they are §9.

### Verdict table

| claim | verdict | note |
|---|---|---|
| Thm 1 — objective is the cubic ANF part of `tr(x^7)`; three forms of `D` | **CONFIRMED** | proof correct; reproduces the paper's Appendix 10/20/70 index-for-index against `main.tex` with my code |
| Thm 2 — `M(m)` recursion, 6 684 672 unordered self-dual bases, `Σα_i = 1` | **CONFIRMED** | every form-theoretic step checked; counts reproduced `s ≤ 9` by my enumerator, `s = 10` by rerun |
| Thm 3 — `min = 34` (20 minimisers), `max = 86`, histogram, explicit certificate | **CONFIRMED** | `step3` rerun byte-identical; my independent enumerator agrees `s ≤ 9`; certificate re-derived from the printed masks |
| Thm 4, Thm 5 — tensor products; self-dual normal bases are not optimal, `10 \| N_CCZ` | **CONFIRMED** | 4 normal self-dual bases (136/137/218/219), all 70, paper's is orbit of 137; `Z_10` argument correct |
| Thm 6 — `N_CCZ ≡ s (mod 2)`, all self-dual `B`, all `s ≥ 2` | **CONFIRMED** | proof correct line by line; `R = Tr(x↦x⁴) ≡ 0` argument is right |
| Thm 7, Cor 7.1 | **CONFIRMED** | correct |
| Conjecture 1 (mod 4) | **CONFIRMED as stated (conjecture)** | I add 2 200+ fresh random self-dual bases at `s = 11…18`, zero violations; false at `s=2,3`, true at `s=4` as stated |
| Thm 8 — basis change is a CNOT circuit; `R_3 ≤ C_min ≤ min_{self-dual}` | **CONFIRMED** | proof correct; correctly does *not* need `B'` self-dual |
| Thm 9 — `R_3(10) ≤ 8`, certified | **CONFIRMED (mathematics) / FALSE as printed (convention)** | identity holds exactly on all 1024 points *only* under MSB-first reading; the stated left-to-right convention fails at 512/1024 points — see D1 |
| all seven `R_3` certificates `2,2,4,5,8,8,12` (`s=5…11`) | **CONFIRMED** | all re-verified from scratch, zero mismatches, all triples independent |
| Thm 10 — kernel polynomial, `rank D_v ≥ s−4` (`s−3` odd) | **CONFIRMED** | proof correct; complete rank spectrum reproduced `s = 3…12`; bound sharp for every `s ≥ 4` |
| Thm 11, Cor 11.1 — `N_CCZ ≥ (1/6)Σ r(α_i)`, `C_min ≥ ⌈s(s−4)/6⌉` | **CONFIRMED** | proof correct; `W(s) = 12,12,28,32,54,60,88,96` reproduced by my own matroid greedy |
| Cor 11.2 — `C_min(5)=C_min(6)=2`, `C_min(7)=5` | **CONFIRMED** | follows from my `W(s)` + independently verified witnesses; the exhaustive `s=7` run is redundancy, not load-bearing |
| Cor 11.3 — `R_3(s) < C_min(s)`, `s = 7…11`; `8 < 10 ≤ C_min(10)` | **CONFIRMED** | both sides independently verified |
| Thm 12 — `R_3(s) ≥ κ(s)`, `dim W ≤ (s+4)/2`, `κ(10) = 4` | **CONFIRMED, one-sentence GAP** | dimension bound correct; the induction step needs the degenerate-restriction remark (D2); I give an independent proof of `κ(10) = 4` |
| §11 downstream: overhead ÷ 8.75, threshold lower bound × 8.75 | **CONFIRMED** | all four `C`-dependences verbatim in §errorAnalysis; source assumes noiseless stabiliser ops, so the substitution is immediate |
| §12 citations (2602.15285, 2512.21874, 2605.18981, source line refs) | **CONFIRMED** | all checked; 2602.15285's BCO/SGE/flip-graph/`polytof` description is accurate |
| §12 "49 citing records pulled fresh, read title-by-title" | **UNVERIFIABLE** | no artifact archived; campaign's own `open_problems_verified.json` says 53. Openness verdict itself independently supported |
| §15 abstract "answer that question exactly"; the quotable sentence; the title | **GAP (framing)** | D7, D8, D9 |

**Recommendation.** Not ready as it stands. Fix D1 and D7 (both are one-line fixes and both
are fatal to a referee's confidence), rewrite the abstract per D8, run `polytof` per D9, and
clean up D3–D6, D10, D12. After that I would be comfortable with my name adjacent to it, with
the title changed to lead on the lower bound rather than on `8`.

---

*Scratch artifacts for this report:*
`/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/ref/`
(`myf2.py`, `rank.py`, `wgreedy.py`, `mine.c`, `mine2.c`, `mine3.c`, `iso.c`, `iso2.c`,
`iso3.c`, `mod4.c`).
