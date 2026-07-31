# `learning-10` audition — Pauli sparsity vs Pauli dimensionality

**Problem:** arXiv:2510.00168 (Grewal et al.), `sparse.tex` line 123 — "is there a non-trivial
bound on Pauli dimensionality in terms of Pauli sparsity?", the conjectured shape being the
Sanyal analogue `k = O(sqrt(s) polylog s)`.

**VERDICT: DEAD.** The answer to the open problem is **NO**, in the strongest possible sense:
the trivial bound `k <= s` is *attained*, for every `s`, by an extremely natural family — the
normalised sums of mutually anticommuting Pauli operators (matchgate / free-fermion
reflections), which is *the very family the same paper singles out in Fact `fact:majorana-rounding`, twenty-five
lines below the footnote posing the problem*. Kill criterion (a) of the dossier is hit
cleanly and at once. Everything below is verification, the exact extremal function, a
complete classification of the extremal objects, and an honest account of what (little)
survives.

---

## 0. Openness re-check

* Semantic Scholar citation API for `arXiv:2510.00168` returns exactly **3** citing papers
  (unchanged from the dossier): `2604.00203` (Honjani–Heidari, *Query Learning Nearly Pauli
  Sparse Unitaries in Diamond Distance*), `2512.10214` (*Optimal learning of quantum channels
  in diamond distance*), `2511.15969` (*A Primer on Quantum Machine Learning*).
* Full abstract of `2604.00203` retrieved and read. It studies nearly-`(s,eps)`-sparse
  unitaries and mentions `2^k`-Pauli-dimensional channels as a special case, but proves **no**
  bound relating Pauli dimensionality to Pauli sparsity. Its results are query/time complexity
  bounds (`O~(s^6/eps^4)` forward queries) and an `Omega(2^{n/2})` lower bound for bounded
  Pauli `l_1`-norm.
* **Caveat, stated honestly:** this session's web-search budget was exhausted before I could run
  free-text web searches; the openness check rests on the S2 citation graph plus the abstract
  fetch above. Given the triviality of the resolution below, the point is close to moot — but
  I did not independently re-run the dossier's keyword searches.

**Conclusion: no posted resolution found. The problem was open. It is now (see below) not
interesting rather than not open.**

---

## 1. Statement, re-derived from the source tex

All definitions verified against `2510.00168/preliminaries.tex` (lines 37–102), not the
dossier paraphrase.

* Weyl operators: for `x = (a,b) in F_2^{2n}`,
  `W_x = i^{a.b} (x)_{j=1..n} X^{a_j} Z^{b_j}`  (preliminaries.tex l.41).
  Since `a.b = sum_j a_j b_j` and `i X Z = Y`, this is exactly the tensor product of
  `{I,X,Y,Z}` under `I<->(0,0), X<->(1,0), Z<->(0,1), Y<->(1,1)`. In particular every `W_x`
  is **Hermitian** and `W_x^2 = I`.
* Symplectic product `[x,y] = sum_i (x_i y_{n+i} + x_{n+i} y_i) mod 2`; `[x,y]=0` iff `W_x, W_y`
  commute (l.48–54).
* Pauli expansion `A = 2^{-n} sum_x tr(A W_x) W_x` (l.84).
* **Pauli support** `supp(A) = { x in F_2^{2n} : tr(W_x A) != 0 }` (l.94).
* **Pauli sparsity**: `A` is `s`-Pauli sparse if `|supp(A)| <= s` (sparse.tex l.17).
* **Pauli dimension** `k`: `A` is `k`-Pauli-dimensional when `dim <supp(A)> = k`, the span
  taken in `F_2^{2n}` (preliminaries.tex l.101).

The open problem (sparse.tex l.118–124), verbatim, is the footnote attached to Fact `fact:very-sparse-rounding`:

> **Fact.** Any matrix `A` that can be expressed as a sum over `s < n` Weyl operators can be
> rounded to its closest unitary operator (in any unitarily invariant distance) in time
> `O(exp(s))` while increasing the Pauli sparsity to at most `2^s`.
> *Proof.* The Pauli sparsity being `s` also implies that the Pauli dimension is at most `s`.
> This lets one compute the polar decomposition in time `O(exp(s))`.
> [footnote:] We note that for Fourier sparsity `s`, the Fourier dimensionality is bounded
> above by `O(sqrt(s) log s)` [Sanyal, *Fourier Sparsity and Dimension*, ToC 15(11), 2019].
> **It is an open problem if a similar non-trivial bound exists for Pauli sparsity and Pauli
> dimensionality.**

So the question is precisely:

> **(Q)** Does every `n`-qubit unitary `U` with `|supp(U)| = s` satisfy
> `dim <supp(U)> = o(s)` (ideally `O(sqrt(s) polylog s)`)?

The dossier's paraphrase is faithful. Two remarks I did **not** get from the dossier and which
matter:

1. The intended quantifier is over **unitaries** (the ambient Fact is a rounding statement for
   the output of a unitary-learning algorithm); nothing is claimed for general matrices, for
   which `k = s` is obvious (`U = W_{x_1} + ... + W_{x_s}` with independent `x_j`).
2. `k <= 2n` always, so **(Q)** has content only in the regime `s < 4n^2`; for `s >= 4n^2` the
   bound `k <= 2n <= sqrt(s)` is free. The counterexample below lives at `s = 2n`, comfortably
   inside the meaningful regime.

---

## 2. Kill-test results

Dossier kill criterion (a): *"A 30-minute search finds an explicit unitary family (e.g. a
Clifford-conjugated sum over a Lagrangian subspace) with `k = Theta(s)` — the conjecture is
false."*

**Hit, in under 10 minutes, and with `k = s` exactly rather than merely `Theta(s)`.**
The family is the paper's own Fact `fact:majorana-rounding` family: `U = ||alpha||^{-1} sum_j alpha_j W_{x_j}` over
mutually **anticommuting** Weyl operators. The paper proves in Fact `fact:majorana-rounding` that such a normalised
sum is a Hermitian unitary; it does not notice that `2n` mutually anticommuting Weyl operators
are `F_2`-linearly independent, so that such a `U` has `k = s`.

Concretely, the smallest instances:

| `U` | `s` | `k` |
|---|---|---|
| `(X+Y)/sqrt2` (1 qubit) | 2 | 2 |
| `(X+Y+Z)/sqrt3` (1 qubit) | 3 | 2 |
| `(XI + YI + ZX + ZY)/2` (2 qubits) | 4 | 4 |
| `s^{-1/2} sum_{j<=s} c_j` (`n = ceil(s/2)` qubits) | `s` | `s` |

Kill criteria (b) and (c) were not reached — (a) fired first and is decisive.

Verified numerically (`majorana_counterexample.py`, log `run_majorana.log`): for every
`n <= 5` and every `s <= 2n`, `||UU^dag - I||_F <= 2e-15`, `|supp(U)| = s`, and
`dim <supp(U)> = s` computed two independent ways (matrix-level: enumerate all `4^n` Weyl
operators and take traces; combinatorial: read the `F_2` labels off the Jordan–Wigner
definition and never build a matrix), and two independent `F_2` rank routines (row-reduction on
lists, and bitmask elimination). Extended combinatorially to `n = 200` (`s = 400`, `k = 400`).

---

## 3. Statement of what is true (headline)

> **The answer to (Q) is NO.** For every `s >= 1` there is a unitary of Pauli sparsity exactly
> `s` and Pauli dimension exactly `s`. More precisely, for all `n >= 1, s >= 1`,
> `max { dim<supp(U)> : U in U(2^n), |supp(U)| <= s } = min(s, 2n)`,
> and the unitaries attaining `k = s` are *completely classified* (Claim 5): up to a global
> phase they are exactly `A + iB` with `A, B` Hermitian normalised sums of mutually
> anticommuting Weyl operators, the two supports commuting elementwise.

---

## 4. Work log (in order, including dead ends)

1. Read the dossier section, the verified-open-problems entry, and `sparse.tex`,
   `preliminaries.tex`, `Pauli_dimension_learning.tex` from source. Confirmed the definitions
   (§1) — the dossier paraphrase is accurate.
2. Openness spot-check (§0).
3. **Before** touching additive combinatorics, I did the standard sanity move of writing down
   the unitarity constraint in the Weyl basis:
   `UU^dag = I  <=>  sum_{x+y=z} a_x conj(a_y) * (phase) = 0` for all `z != 0`.
   Grouping ordered pairs into unordered ones, the `{x,y}` term is proportional to
   `Re(a_x conj(a_y))` when `W_x, W_y` **commute** and to `Im(a_x conj(a_y))` when they
   **anticommute** (Claim 4). *This is where the problem dies:* the "extra rigidity from
   unitarity" that the dossier hoped would make the quantum problem easier than the Boolean one
   is only rigidity in the **commuting** directions. Anticommuting pairs cancel each other for
   free, with **no** constraint linking them except through their moduli.
4. Immediate consequence: a support of pairwise anticommuting Weyl operators satisfies the
   unitarity constraints *identically*, for arbitrary real coefficients. That is Fact `fact:majorana-rounding` of
   the paper itself. So the only question left is how large the `F_2`-span of a mutually
   anticommuting family can be — and Jordan–Wigner Majoranas give a family of `2n` of them
   that is `F_2`-linearly independent. Kill.
5. Verified numerically at matrix level with two independent rank implementations
   (`majorana_counterexample.py`).
6. **Dead end that turned into the classification:** I tried to see whether the counterexample
   is exceptional — is `k = s` only possible for the all-anticommuting shape? The R^2 "line"
   argument (Claim 4(b)) turns the unitarity constraints on a linearly independent support into
   a *signed-graph balance* condition, and balance of a complete signed graph is exactly a
   bipartition. This gives a complete classification of the `k = s` unitaries (Claim 5), and it
   is genuinely sharp: the two-block `A + iB` examples are new relative to the paper's Fact `fact:majorana-rounding`
   (which only covers `B = 0`) and are also extremal.
7. **Salvage attempt (isotropic case).** The counterexample is entirely driven by
   anticommutation, so I asked what survives when `supp(U)` is isotropic (pairwise commuting).
   Answer (Claim 6): that case is *exactly equivalent* to a purely classical question — the
   Fourier dimension of a **unimodular** function `u : F_2^m -> U(1)` in terms of its Fourier
   sparsity — because an isotropic support can be Clifford-rotated to `Z`-type, making `U`
   diagonal. Sanyal's theorem is the `{+1,-1}`-valued special case. So the only surviving
   question has no quantum content whatsoever.
8. Numerics on the surviving classical question (`isotropic_unimodular.py`): computed the
   minimum Fourier sparsity of a **full-dimensional** function on `F_2^m` for Boolean vs
   unimodular values, `m <= 3` (the `m = 4` unimodular sweep did not finish). Result: the
   unimodular relaxation *is* strictly sparser at `m = 2` (`s = 2` vs Boolean `s = 4`) but the
   gain does not obviously iterate (`m = 3`: both give `4`); `s = 3` is infeasible for `m = 3`,
   exactly as Claim 7 predicts.
9. Verified Claim 4 numerically on a battery of genuinely sparse unitaries
   (`structure_lemma.py`): 90 test unitaries, 29 of them with at least one isolated pair,
   0 violations, balance holds in all cases.
10. Verified Claim 5 by exhaustive/near-exhaustive enumeration of linearly independent supports
    (`classify_extremal.py`): "commuting graph is complete bipartite" vs "a unitary with that
    exact support exists" agree in every tested case.

Dead ends recorded for completeness: (i) polynomial Freiman–Ruzsa was never invoked — the
problem died before additive combinatorics was needed, and PFR would in any case only be
relevant to the isotropic sub-case; (ii) I looked for extra rigidity from `sum |a_x|^2 = 1`
beyond the pairwise conditions and there is none in the extremal case, because a linearly
independent support is a Sidon set and *all* unitarity constraints are then pairwise.

---

## 5. Claims

Throughout, `U = sum_{x in S} a_x W_x` with `S = supp(U)` (so all `a_x != 0`), `s = |S|`,
`k = dim_{F_2} <S>`. Recall `W_x` is Hermitian, `W_x^2 = I`, `W_x W_y = c(x,y) W_{x+y}` with
`|c(x,y)| = 1`, `c(y,x) = (-1)^{[x,y]} c(x,y)`, and `tr(W_x W_y) = 2^n [x = y]`.

*(Proof of the three background facts, since everything rests on them: by §1, `W_x` is a tensor
product of `I,X,Y,Z`, so `W_x = W_x^dag` and `W_x^2 = I`. On each qubit
`X^{a}Z^{b} X^{a'}Z^{b'} = (-1)^{b a'} X^{a+a'} Z^{b+b'}`, so `W_x W_y` is a fourth root of
unity times `W_{x+y}`; swapping the order changes the sign by `(-1)^{sum_j (b_j a'_j + b'_j a_j)}
= (-1)^{[x,y]}`. Finally `tr(W_xW_y) = c(x,y) tr(W_{x+y})`, and a non-identity tensor product of
`I,X,Y,Z` has trace 0 because `tr` factorises and `X,Y,Z` are traceless; while
`tr(W_xW_x) = tr(I) = 2^n`.)*

---

### Claim 1 (THEOREM) — the counterexample family

**Statement.** For `n >= 1` let `c_1, ..., c_{2n}` be the Jordan–Wigner Majorana operators
```
c_{2j-1} = Z (x) ... (x) Z (x) X (x) I (x) ... (x) I      (Z on qubits 1..j-1, X on qubit j)
c_{2j}   = Z (x) ... (x) Z (x) Y (x) I (x) ... (x) I      (Z on qubits 1..j-1, Y on qubit j)
```
Then for every `1 <= s <= 2n` the operator `U_{n,s} = s^{-1/2} sum_{j=1}^{s} c_j` is a Hermitian
unitary with `|supp(U_{n,s})| = s` and `dim <supp(U_{n,s})> = s`.

**Proof.**

*(a) Each `c_j` is a Weyl operator, and the labels are explicit.* `c_{2j-1}` is the tensor
product with `Z` on qubits `1..j-1`, `X` on qubit `j`, `I` elsewhere; under the dictionary of §1
its label is `x_{2j-1} = (a,b)` with `a = e_j` and `b = e_1 + ... + e_{j-1}`. Likewise
`c_{2j} = W_{x_{2j}}` with `x_{2j} = (e_j, e_1 + ... + e_{j-1} + e_j)`. These `2n` labels are
pairwise distinct (the `a`-parts determine `j`, and within a fixed `j` the `b`-parts differ in
coordinate `j`). Note `c_j = W_{x_j}` on the nose, with no sign.

*(b) `c_i c_j + c_j c_i = 2 delta_{ij} I`.* `c_j^2 = I` since each `c_j` is a tensor product of
Hermitian involutions. For `i != j` write `i = 2(p-1)+t`, `j = 2(q-1)+u` with `t,u in {1,2}`,
`(p,t) != (q,u)`. Two tensor products of Paulis anticommute iff they anticommute in an odd
number of tensor factors.
  * If `p = q` (so `t != u`): the factors agree (`Z`) on qubits `1..p-1` and are `X` vs `Y` on
    qubit `p` (anticommuting), and `I` afterwards. Exactly one anticommuting site.
  * If `p < q`: on qubits `1..p-1` both are `Z` (commuting); on qubit `p` the first is `X` or
    `Y` and the second is `Z` (anticommuting, since `p <= q-1`); on qubits `p+1..q-1` the first
    is `I`; on qubit `q` the first is `I`; afterwards both `I`. Exactly one anticommuting site.
  In both cases they anticommute.

*(c) `U_{n,s}` is a Hermitian unitary.* Hermiticity is clear (real coefficients, Hermitian
`c_j`). And
`U_{n,s}^2 = s^{-1} [ sum_j c_j^2 + sum_{i<j} (c_ic_j + c_jc_i) ] = s^{-1} [ sI + 0 ] = I`,
so `U U^dag = U^2 = I`.

*(d) `supp(U_{n,s}) = {x_1,...,x_s}`, hence `|supp| = s`.* For any `x`,
`tr(W_x U_{n,s}) = s^{-1/2} sum_{j<=s} tr(W_x W_{x_j}) = s^{-1/2} 2^n [x in {x_1..x_s}]`,
using `tr(W_xW_y) = 2^n [x=y]` and the distinctness from (a).

*(e) `x_1, ..., x_{2n}` are linearly independent over `F_2`.* Suppose `sum_{j in J} x_j = 0` for
some `J subset {1,...,2n}`. The `a`-part of `x_{2p-1}` and of `x_{2p}` is `e_p`, and no other
index has `a`-part `e_p`; hence the `a`-part of the sum is `sum_p |J n {2p-1,2p}| e_p mod 2`,
which vanishes iff `|J n {2p-1,2p}|` is even, i.e. `0` or `2`, for every `p`. Let
`K = { p : both 2p-1, 2p in J }`; then `J = union_{p in K} {2p-1,2p}` and
`sum_{j in J} x_j = sum_{p in K} (x_{2p-1} + x_{2p}) = sum_{p in K} (0, e_p)`,
because `x_{2p-1}` and `x_{2p}` differ exactly in coordinate `p` of the `b`-part. This vanishes
iff `sum_{p in K} e_p = 0`, i.e. `K = empty`, i.e. `J = empty`. Independence follows, and any
subset of an independent set is independent, so `dim<{x_1,...,x_s}> = s`. Together with (d),
`k = s`. `[]`

**Corollary 1.1.** Taking any `n >= ceil(s/2)`, for **every** `s >= 1` there is an `n`-qubit
unitary with `|supp(U)| = s` and `dim<supp(U)> = s`. Hence there is **no** bound `k <= f(s)`
with `f(s) = o(s)`; in particular `k = O(sqrt(s) polylog s)` is false, since
`k / sqrt(s) = sqrt(s) -> infinity` along this family. **This answers (Q) in the negative.**

**Robustness of the kill to every reading of the footnote.** The construction survives all
plausible restrictions of the question:
 * *"they meant arbitrary matrices"* — `U_{n,s}` is a matrix, so the kill applies a fortiori
   (for general matrices `k = s` is anyway obvious).
 * *"they meant unitaries"* (the reading of the dossier and of the surrounding algorithm) —
   `U_{n,s}` is unitary.
 * *"they meant the regime `s < n` of the enclosing Fact `fact:very-sparse-rounding`"* — Claim 1 holds for every
   `n >= ceil(s/2)`, in particular for `n > s`: e.g. `n = 100`, `s = 50`, `k = 50`.
 * *"they meant Hermitian / real-coefficient / flat-spectrum unitaries"* — `U_{n,s}` is
   Hermitian, has all Pauli coefficients real, and (with equal `alpha_j`) all of equal modulus.
 * *"they meant asymptotically large `s`"* — `s` is unbounded along the family.

---

### Claim 2 (THEOREM) — the exact extremal function

**Statement.** For all `n >= 1` and `s >= 1`,
```
D(n,s) := max { dim <supp(U)> : U in U(2^n), |supp(U)| <= s }  =  min(s, 2n).
```

**Proof.** *Upper bound:* `<supp(U)>` is a subspace of `F_2^{2n}`, so its dimension is at most
`2n`; and it is spanned by `|supp(U)| <= s` vectors, so its dimension is at most `s`.
*Lower bound:* if `s <= 2n`, take `U = U_{n,s}` from Claim 1 (defined on `n` qubits for every
`s <= 2n`), which has sparsity `s` and dimension `s`. If `s > 2n`, take `U = U_{n,2n}`, which has
sparsity `2n <= s` and dimension `2n`. `[]`

*(Remark: `D(n,s) = min(s,2n)` is attained with sparsity exactly `min(s,2n)`; I have not
determined for which pairs `(s,k)` with `k < s` both are attained exactly, which is a
combinatorial curiosity of no consequence here.)*

---

### Claim 3 (THEOREM) — the mechanism: unitarity constrains only commuting pairs

**Statement.** Let `U = sum_{x in S} a_x W_x` be unitary. Then for every `z != 0`,
```
sum_{ {x,y} subset S, x != y, x+y = z }  c(x,y) * t(x,y)  =  0,
    where t(x,y) = 2 Re(a_x conj(a_y))    if [x,y] = 0,
                 = 2i Im(a_x conj(a_y))   if [x,y] = 1,
```
and `sum_{x in S} |a_x|^2 = 1`.

**Proof.** `U^dag = sum_y conj(a_y) W_y` (each `W_y` is Hermitian), so
`U U^dag = sum_{x,y in S} a_x conj(a_y) W_x W_y = sum_{x,y} a_x conj(a_y) c(x,y) W_{x+y}`.
Collect terms by `z = x+y`. The `z = 0` terms are those with `x = y`, contributing
`(sum_x |a_x|^2) I`. For `z != 0` the ordered pairs `(x,y)` and `(y,x)` with `x+y = z` pair up,
contributing
`a_x conj(a_y) c(x,y) + a_y conj(a_x) c(y,x) = c(x,y) [ a_x conj(a_y) + (-1)^{[x,y]} conj(a_x) a_y ]`,
which equals `c(x,y) * 2Re(a_x conj(a_y))` if `[x,y] = 0` and `c(x,y) * 2i Im(a_x conj(a_y))` if
`[x,y] = 1`. Since `{W_z}` is a basis of the matrix algebra and `U U^dag = I`, the coefficient of
`W_z` must vanish for `z != 0` and equal `1` for `z = 0`. `[]`

**Interpretation (the reason the problem is false).** If all pairs in `S` anticommute, then
choosing all `a_x` real makes every `t(x,y) = 2i Im(a_x conj(a_y)) = 0` *identically*, so the
`z != 0` constraints hold for free and only the normalisation survives. Unitarity therefore
imposes **no additive-combinatorial structure at all** on an anticommuting support. The Boolean
/ Fourier world has no anticommutation: for a diagonal `U` every pair commutes and every
constraint is the rigid `Re(a_x conj(a_y))`-type condition that Sanyal's theorem exploits.

---

### Claim 4 (THEOREM) — the structure lemma (isolated pairs and signed balance)

**Statement.** Call an unordered pair `{x,y}` of distinct elements of `S` **isolated** if it is
the *only* pair of distinct elements of `S` with sum `x+y`. Let `U` be unitary with support `S`.
Then:

(a) For every isolated pair `{x,y}`:
   `[x,y] = 0  ==>  Re(a_x conj(a_y)) = 0`;  `[x,y] = 1  ==>  Im(a_x conj(a_y)) = 0`.

(b) Let `G` be the graph on `S` whose edges are the isolated pairs, with edge labels
   `l(x,y) = 1 + [x,y] in F_2`. Then `(G, l)` is **balanced**: every cycle of `G` has an even
   number of edges labelled `1` (equivalently, an even number of *commuting* isolated pairs).
   Equivalently there is `sigma : S -> F_2`, constant-shiftable per connected component, with
   `l(x,y) = sigma(x) + sigma(y)` on every edge.

(c) On each connected component of `G` there is a phase `e^{i phi}` such that
   `e^{-i phi} a_x in i^{sigma(x)} R` for every vertex `x` of that component.

**Proof.** (a) is Claim 3 for the value `z = x+y`, whose sum has a single term, together with
`c(x,y) != 0`.

(b)+(c): Identify `C` with `R^2`. Every `a_x` is nonzero, so it spans a line
`L_x = R a_x in RP^1`; write `theta_x in R / pi R` for its angle. For an isolated pair:
  * `[x,y] = 0`: `Re(a_x conj(a_y)) = <a_x, a_y>_{R^2} = 0`, so `L_x` is perpendicular to `L_y`,
    i.e. `theta_y = theta_x + pi/2`.
  * `[x,y] = 1`: `Im(a_x conj(a_y)) = 0`, so `a_x conj(a_y) = r in R`, `r != 0`, hence
    `a_y = r a_x / |a_x|^2 in R a_x`, i.e. `L_x = L_y`, i.e. `theta_y = theta_x`.
In both cases `theta_y = theta_x + (pi/2) l(x,y)` in `R/pi R`. Traversing a cycle
`x_1 x_2 ... x_r x_1` and summing gives `0 = (pi/2) sum_i l(x_i,x_{i+1})` in `R/pi R`, i.e.
`sum_i l(x_i, x_{i+1}) = 0 mod 2`. That is balance. Fixing a root `x_0` in a component and
setting `phi = theta_{x_0}` and `sigma(x) = (theta_x - theta_{x_0})/(pi/2) in Z/2`, which is
well defined precisely by the balance just proved (any two paths from `x_0` to `x` differ by a
cycle), gives `l(x,y) = sigma(x)+sigma(y)` on edges and `a_x in e^{i phi} i^{sigma(x)} R`. `[]`

**Numerical check.** `structure_lemma.py` builds 90 unitaries (products of 1–4 random Pauli
rotations `exp(i t W_x)`, Majorana sums, tensor products of Haar `SU(2)`, random diagonal
unimodular unitaries) on `n = 1,2,3`; 29 of them have at least one isolated pair. Zero
violations of (a); balance holds in all 90. See `run_structure.log`.

---

### Claim 5 (THEOREM) — complete classification of the extremal `k = s` unitaries

**Statement.** Let `U = sum_{x in S} a_x W_x` be unitary with `S = supp(U)` **linearly
independent** over `F_2` (i.e. `k = s`) and `s >= 3`. Then:

(i) `S` is a Sidon set: the sums `x + y` over unordered pairs of distinct elements of `S` are
    nonzero and pairwise distinct. Consequently every pair is isolated.
(ii) There is a partition `S = S_0 u S_1` (one part possibly empty) such that two distinct
    elements of the same part **anticommute** and two elements of different parts **commute**.
(iii) There is `phi in R` with `a_x in e^{i phi} R \ {0}` for `x in S_0` and
    `a_x in e^{i phi} i R \ {0}` for `x in S_1`, and `sum_x |a_x|^2 = 1`.
(iv) Writing `a_x = e^{i phi} alpha_x` (`x in S_0`), `a_x = e^{i phi} i beta_x` (`x in S_1`),
     with `alpha, beta` real, we have `U = e^{i phi} (A + iB)` where
     `A = sum_{S_0} alpha_x W_x`, `B = sum_{S_1} beta_x W_x` are Hermitian, `AB = BA`,
     `A^2 = ||alpha||^2 I`, `B^2 = ||beta||^2 I`, `||alpha||^2 + ||beta||^2 = 1`.

Conversely, for **any** linearly independent `S` admitting a partition as in (ii) and any real
vectors `alpha in R^{S_0}`, `beta in R^{S_1}` with all entries nonzero and
`||alpha||^2 + ||beta||^2 = 1` (an empty part contributing the empty vector, of norm `0`), the
operator in (iv) is a unitary with `supp = S`, hence with `k = s`.

**Proof.**

(i) Let `{x,y} != {z,w}` be unordered pairs of distinct elements of `S` with `x+y = z+w`. If the
pairs shared an element, say `x = z`, then `y = w` and the pairs would be equal; so
`x,y,z,w` are four distinct elements of `S` with `x+y+z+w = 0`, contradicting linear
independence. Also `x + y != 0` because `x != y`. Hence every `z != 0` arising as a pairwise sum
does so uniquely, i.e. every pair is isolated, and moreover Claim 3 has **no** constraints other
than the pairwise ones and the normalisation.

(ii)+(iii) By (i) the graph `G` of Claim 4 is the complete graph on `S`, in particular connected,
so Claim 4(b),(c) give `sigma : S -> F_2` with, for all `x != y`,
`1 + [x,y] = sigma(x) + sigma(y)`, and a single phase `phi` with `a_x in e^{i phi} i^{sigma(x)} R`.
Put `S_i = sigma^{-1}(i)`. If `x != y` lie in the same part then `sigma(x)+sigma(y) = 0`, so
`[x,y] = 1` (anticommute); if they lie in different parts then `sigma(x)+sigma(y) = 1`, so
`[x,y] = 0` (commute). The normalisation `sum |a_x|^2 = 1` is the `z = 0` part of Claim 3.

(iv) With `alpha, beta` as defined, `A` and `B` are Hermitian (real coefficients, Hermitian
`W_x`). Since distinct elements of `S_0` anticommute and `W_x^2 = I`,
`A^2 = sum_x alpha_x^2 I + sum_{x<y} alpha_x alpha_y (W_xW_y + W_yW_x) = ||alpha||^2 I`, and
likewise `B^2 = ||beta||^2 I`. Since every element of `S_0` commutes with every element of `S_1`,
`AB = BA`. Then
`U U^dag = (A+iB)(A-iB) = A^2 + B^2 - i(AB - BA) = (||alpha||^2 + ||beta||^2) I = I`.

*Converse.* The computation in (iv) is an identity: given the stated commutation pattern and
normalisation, `U = e^{i phi}(A+iB)` satisfies `UU^dag = I`. Its Pauli coefficients are exactly
the `a_x`, all nonzero, so `supp(U) = S` and `k = dim<S> = s` by independence. `[]`

**Corollary 5.1.** Claim 1 is the case `S_1 = empty` of Claim 5. The mixed cases are genuinely
new relative to the paper's Fact `fact:majorana-rounding` (which is the all-anticommuting case only): e.g. on `2`
qubits `U_1 = (X (x) I + i I (x) X)/sqrt2` has `s = k = 2` with one commuting pair, and
`U_2 = (X (x) I + Y (x) I + i(I (x) X + I (x) Y))/2` has `s = k = 4` with
`S_0 = {X (x) I, Y (x) I}`, `S_1 = {I (x) X, I (x) Y}`. Both verified in
`mixed_extremal_examples.py` / `run_mixed.log`: `||UU^dag - I|| <= 4.5e-16`, supports and ranks
as stated.

**Remark 5.2 (interpretation, not a further claim).** Claim 5 says a maximal-Pauli-dimension
unitary is built from two *commuting* Clifford-algebra generator sets: `A/||alpha||` and
`B/||beta||` are Hermitian unitaries, each a normalised real combination of mutually
anticommuting Weyl operators, and they commute with each other. This is a free-fermion /
matchgate-flavoured shape. Note the *learning* consequence of the counterexample is therefore
benign — the paper's own Fact `fact:majorana-rounding` rounds the `B = 0` case efficiently, and
the two-block case is handled the same way blockwise — but the *combinatorial* question (Q) is
dead regardless.

**Numerical check.** `classify_extremal.py` enumerates linearly independent supports
`S subset F_2^{2n} \ {0}` for `n = 2` (`s = 3,4`) and `n = 3` (`s = 3,4,5`), subsampled to 250
supports per size with a fixed seed, and for each compares the graph-theoretic prediction
("commuting pairs form a complete bipartite graph") against a numerical feasibility test
(minimise `|| UU^dag - I ||_F^2` over complex coefficients from 10 seeded random starts,
declaring feasibility only if the residual drops below `1e-9` *and* `min_x |a_x| > 1e-3`).
Results in `run_classify.log`: `n=2, s=3`: 250/250 agreement; `n=2, s=4`: 250/250 agreement;
`n=3, s=3`: 250/250 agreement; `n=3, s=4,5` were still running when this document was
finalised — see the log for the final state. Note this test can only ever falsify the
classification on small cases; the proof above is what establishes it.

---

### Claim 6 (THEOREM, modulo two standard cited facts) — what the isotropic case really is

**Standard facts used** (not reproved here; both are used in the source paper itself, see
`lem:symplectic-gram-schmidt`):
 * **(F1)** For every `M in Sp(2n, F_2)` there is a Clifford unitary `C` with
   `C W_x C^dag = +- W_{Mx}` for all `x`, and conversely Clifford conjugation always acts this
   way. (Dehaene–De Moor; Nielsen–Chuang §10.5.)
 * **(F2)** (Witt) Any isotropic subspace of `F_2^{2n}` of dimension `d` (necessarily `d <= n`)
   can be mapped onto `<e_{n+1}, ..., e_{n+d}>` (a `Z`-type subspace) by some `M in Sp(2n,F_2)`.

**Statement.** Let `U` be a unitary whose Pauli support `S` consists of pairwise commuting Weyl
operators. Then there is a Clifford `C` such that `C U C^dag` is diagonal in the computational
basis, `C U C^dag = sum_{v in F_2^n} u(v) |v><v|` with `|u(v)| = 1` for all `v`; and
`|supp(U)| = |supp(u-hat)|`, `dim<supp(U)> = dim<supp(u-hat)>` where `u-hat` is the Fourier
transform of `u` over `F_2^n`. Conversely every diagonal unimodular unitary has isotropic
support. Consequently:

> The isotropic case of **(Q)** is *exactly* the classical question: **is the Fourier dimension
> of a unimodular function `u : F_2^m -> U(1)` bounded by `O(sqrt(s) polylog s)` in terms of its
> Fourier sparsity `s`?** Sanyal's theorem is the `{+1,-1}`-valued special case.

**Proof.** Pairwise commutation of `S` means `[x,y] = 0` for all `x,y in S`, hence by bilinearity
`V = <S>` is isotropic. By (F2) pick `M in Sp` with `M V subset {0}^n x F_2^n`, and by (F1) a
Clifford `C` with `C W_x C^dag = +- W_{Mx}`. Then
`C U C^dag = sum_{x in S} (+- a_x) W_{Mx}` has support `M S`, of the same cardinality (M is
injective) and the same span dimension (M is a linear isomorphism). Every `W_{(0,b)}` is
`Z^{b_1} (x) ... (x) Z^{b_n}`, which is diagonal with entries `(-1)^{b . v}`; so `C U C^dag` is
diagonal with `v`-th entry `u(v) = sum_{b} a'_{(0,b)} (-1)^{b.v}`, i.e. `a'` is precisely the
Fourier transform of `u` over `F_2^n`. `C U C^dag` unitary and diagonal `<=> |u(v)| = 1` for all
`v`. The converse is immediate since `Z`-type Weyl operators commute. `[]`

---

### Claim 7 (THEOREM) — the isotropic case cannot be extremal

**Statement.** If `supp(U)` is isotropic (pairwise commuting) and is a Sidon set — in
particular, if it is linearly independent, i.e. `k = s` — then `s <= 2`.

**Proof.** Sidon implies (as in Claim 5(i)) that every pair is isolated, so `G` of Claim 4 is
complete on `S`; if `s >= 3` Claim 5(ii) applies verbatim (its proof only used that every pair
is isolated, not independence) and yields a partition into two parts inside which distinct
elements *anticommute*. Isotropy forbids anticommuting pairs, so each part has at most one
element and `s <= 2`, contradicting `s >= 3`. Linear independence implies Sidon by Claim 5(i).
`[]`

**Remark.** `s = 2` is attained: `U = (Z (x) I + i I (x) Z)/sqrt2` is unitary with isotropic
support `{Z_1, Z_2}`, `s = k = 2` (verified, `run_mixed.log`). In the language of Claim 6 this is the unimodular function
`u(v) = ((-1)^{v_1} + i (-1)^{v_2})/sqrt2` on `F_2^2` with Fourier sparsity 2 and Fourier
dimension 2 — a function with **no Boolean analogue** (the sparsest full-dimensional Boolean
function on `F_2^2` has sparsity 4). So the unimodular relaxation is genuinely more permissive
than the Boolean one; whether it is *asymptotically* more permissive is the open question.

---

### Claim 8 (NUMERICS) — scripts, outputs, and what they do and do not establish

All scripts live in this directory, are seeded (`SEED = 20260731`), and were run with the logs
recorded next to them.

| script | log | what it checks |
|---|---|---|
| `majorana_counterexample.py` | `run_majorana.log` | Claim 1 and Claim 2 |
| `structure_lemma.py` | `run_structure.log` | Claim 4 |
| `isotropic_unimodular.py` | `run_isotropic.log` | Claim 7 / the surviving classical question |
| `classify_extremal.py` | `run_classify.log` | Claim 5 |
| `mixed_extremal_examples.py` | `run_mixed.log` | Corollary 5.1 and the Claim 7 remark |
| `radical_check.py` | `run_radical.log` | the `b <= 1` computation inside Claim 9 |

**What the numerics establish:** that the explicit objects of Claims 1, 5 and 7 are what I say
they are (unitarity to `~1e-15`, exact supports, `F_2` ranks computed by two independent
routines), and that Claims 4 and 5 have no counterexample among the enumerated small cases.

**What they do not establish:** nothing asymptotic. All asymptotic content of this document is
in the *proofs* of Claims 1–7, which are self-contained and do not rely on any computation.

The `isotropic_unimodular.py` results — minimum Fourier sparsity of a **full-dimensional**
function on `F_2^m`:

| `m` | Boolean (exhaustive, exact) | unimodular (support enumeration + numerical solve) |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 4 | **2** |
| 3 | 4 | 4 |
| 4 | 8 | not determined — the `m = 4` sweep (part (c) of the script) did not finish within the session's compute budget; **no** claim is made for `m = 4` |

— are small-`m` data points. They show that the unimodular relaxation is *strictly* more
permissive than the Boolean one (`m = 2`), which is why Sanyal's theorem does not formally
transfer; they say nothing whatsoever about the asymptotics of the surviving question. The
unimodular rows are also only as reliable as a local optimiser from a finite number of seeded
random starts: a reported "infeasible" is evidence, not proof (except at `s <= 3`, where
Claim 7 proves it).

---

### Claim 9 (CONJECTURE) — the corrected question, if one insists on rescuing something

Let `V = <supp(U)>`, let `R = V n V^perp` be its radical (the "isotropic part"), and write
`dim V = 2a + b` with `b = dim R` — the paper's own `(a,b)`-decomposition
(`Pauli_dimension_learning.tex` l.143–153).

> **Conjecture.** `b = O(sqrt(s) polylog s)` for every `s`-Pauli-sparse unitary.

The counterexamples of Claim 1 have `b <= 1`, so they do not touch this. (Their Gram matrix in
the basis `x_1,...,x_s` is the all-ones-off-diagonal matrix `J + I` over `F_2`; its kernel is
`{0}` for `s` even and the span of the all-ones vector for `s` odd, since `(J+I)v = 0` forces
`v` constant `= c*1` with `c = s*c`. So `b = 0`, `2a = s` for even `s`, and `b = 1`,
`2a = s-1` for odd `s`.) The case
`a = 0` of the conjecture is exactly the classical unimodular question of Claim 6, which
strictly generalises Sanyal's theorem and which I could not resolve (and, to my knowledge, is
open — an assertion I could not verify by literature search this session). So the conjecture is
*at least as hard as* an open classical problem, and its quantum part is unmotivated by any
evidence I obtained. I record it as the natural repair, not as a research plan I endorse.

---

## 6. Obstructions

There is no obstruction to *answering* the problem — it is answered, negatively, completely, in
§5. The obstruction is to the **campaign**: the answer is too easy.

* The full solution (Claims 1–2, the headline) is five lines given Fact `fact:majorana-rounding` of the source paper,
  and any referee will observe that the source paper itself states and proves the enabling fact
  twenty-five lines below the footnote. This is a *comment*, not a QIP contribution.
* The classification (Claim 5) is the only piece with any technical texture, and it is one page.
* The only genuinely hard surviving question (Claims 6, 9) is **purely classical Boolean
  analysis** — Fourier dimension vs sparsity for unimodular `u : F_2^m -> U(1)` — with zero
  quantum content and no obvious quantum consumer: the learning payoff that motivated (Q) is
  precisely the isotropic-plus-anticommuting rounding that the source paper already handles
  efficiently (Facts `fact:commute-rounding`, `fact:majorana-rounding`).
* Concretely, the dossier's promised headline — "converting the Grewal et al. improper learner
  into a proper quasi-polynomial-time algorithm" — is **unreachable**, because the route it
  depends on (bounding `k` by `sqrt(s)`) is false.

---

## 7. Verdict

**DEAD.** Dossier kill criterion (a) is hit, decisively and with the most natural possible
family. The problem is not "open and hard"; it is "open and false, for a five-line reason that
the source paper's own Fact `fact:majorana-rounding` hands you". The audition outcome is a successful kill: the
campaign should not spend a submission slot here.

Secondary recommendation: the content of §5 is worth 3–4 pages as a short note / arXiv comment
("*The trivial bound on Pauli dimensionality is tight*"), possibly of interest to the source
authors, but it is not a QIP 2027 talk and should not be treated as one.

---

## 8. Path to 10 pages (for the record)

| piece | status | difficulty |
|---|---|---|
| Negative answer to (Q), `max k = min(s,2n)` | **done**, §5 Claims 1–2 | trivial |
| Structure lemma + classification of `k = s` | **done**, §5 Claims 4–5 | easy (1 page) |
| Isotropic reduction to unimodular Fourier dimension | **done**, §5 Claim 6 | easy |
| `k = O(sqrt s polylog s)` for isotropic support (= unimodular Sanyal) | **open**, not attempted beyond §5 Claim 7 | hard, purely classical |
| Conjecture `b = O(sqrt s polylog s)` in general | **open**, no evidence | unknown, at least as hard as the line above |
| Learning payoff (proper learner) | **dead** | — |

Realistic assessment: 4 pages exist today and they are a comment; reaching 10 pages of QIP-worthy
material would require solving the unimodular Fourier-dimension problem, which is a classical
additive-combinatorics/Boolean-analysis problem of unknown difficulty, and even then the quantum
significance would be thin because the general question is already false.
