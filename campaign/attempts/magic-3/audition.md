# `magic-3` audition — Gaussian rank of two copies of the fermionic magic state

**Problem.** Cudby–Strelchuk, arXiv:2307.12654: prove `χ_G(|M⟩^{⊗2}) = 4` (unrestricted),
where `|M⟩ = (|0000⟩+|1111⟩)/√2`.

**Date:** 2026-07-31. All scripts in this directory; fixed seeds; every number quoted below
is reproducible by running the named script.

---

## 1. Openness re-check

* **Web search budget for the session was exhausted before I could use it** (200/200 used by
  earlier agents), so the openness check used the arXiv API, Semantic Scholar and alphaXiv
  instead.
* Semantic Scholar `arXiv:2307.12654/citations` → 34 citing papers (list dumped in the work
  log below). Scanned titles + abstracts for "rank", "Gaussian rank", "secant", "spinor",
  "magic state decomposition". **None claims the unrestricted `χ_G(|M⟩^{⊗2})=4` result.** The
  only citing paper whose abstract mentions "rank" at all is arXiv:2409.17953 (trace-distance
  bounds for free-fermionic states), unrelated.
* arXiv full-text API, `abs:"Gaussian rank"` sorted by date: 12 hits, of which only
  2307.12654 itself is in this subject area; the rest are ML/statistics papers.
* alphaXiv topical discovery on {"Gaussian rank", "fermionic magic state", "matchgate",
  "spinor variety", "Cudby", "Strelchuk"} with `prioritize=recency` returned 2307.12654 first
  and nothing resolving it; nearest neighbours are arXiv:2407.20934 (FLO extent multiplicative
  for 4-qubit parity eigenstates) and arXiv:2603.18869 (gate decompositions for near-Gaussian
  fermionic circuits), neither of which touches exact Gaussian rank of `|M⟩^{⊗2}`.

**Verdict: OPEN.** Confidence high, but note the caveat that I could not run a free-form web
search.

---

## 2. Kill-test results

**Dossier kill criterion (a): "`dim σ_3(S_8)` fills the ambient space".** *Not hit, and it
cannot be hit.* The relevant variety is the even spinor variety `S_8 ⊂ P(Δ_+) = P^127`,
`dim S_8 = n(n−1)/2 = 28` for `n = 8` modes. The expected dimension of the third secant is
`3·28 + 2 = 86 < 127`, and secant dimensions never exceed the expected value, so
`dim σ_3(S_8) ≤ 86`, codimension `≥ 41`. So `σ_3(S_8)` is a proper subvariety and a generic
even 8-mode state has Gaussian rank `≥ ⌈128/29⌉ = 5`. (15-minute check, purely analytic.)

**Dossier kill criterion (b): "the averaging/Kruskal route dies".** *Hit — the dossier's
"first tool" is dead.* The proposed route was: average a minimal decomposition over the
symmetry group `G` fixing `|M⟩^{⊗2}` without increasing length. This cannot work as stated:
the group of diagonal Gaussian symmetries `Z^a` fixing `Φ` has order 32 (acting effectively on
the even sector), and averaging a *state* over it produces a sum of 32 Gaussian states, not a
Gaussian state — the projector `P_G` does not map `S_8` to itself. Promoting the
symmetry-restricted theorem to the full one therefore requires *uniqueness* (Kruskal
identifiability) of the minimal decomposition at the specific, highly non-generic point
`|M⟩^{⊗2}`, which is exactly the hard part and is not available. **I abandoned the dossier's
route 1 and built a different attack.**

**Dossier kill criterion (c): "8 modes past the classified range".** Not hit — I never needed
the classification of `σ_3(S_n)`; the attack below reduces everything to `4×4` linear algebra.

**A cheap "the conjecture might be false" test.** Direct nonlinear least squares on
`dist(Φ, span{exp∧(N₁),exp∧(N₂),exp∧(N₃)})²` (script `s04_rank3_search.py`, formulation A)
converges to residual exactly `0.25` from every start — i.e. fidelity `3/4`, which is the
"get 3 of the 4 nonzero amplitudes right" solution the authors also report. No sign of an
exact decomposition.

---

## 3. Statement, re-derived from the source `.tex`

Source: `campaign/literature/magic/2307.12654/revised_manuscript_2.tex`.

* Line 692 (Definition): for an `n`-qubit state `|Ψ⟩`, `χ_G(|Ψ⟩)` is the least `k` with
  `|Ψ⟩ = Σ_{i=1}^k c_i |s_i⟩`, `|s_i⟩` Gaussian, `c_i ∈ C`.
* Line 686: `|M⟩ = (|0⟩+|15⟩)/√2` on 4 qubits; line 699: `χ_G(|M⟩) = 2`, `χ_G(|M⟩^{⊗k}) ≤ 2^k`.
* Line 729 (the conjecture, verbatim): *"Based on the numerical results discussed
  in~\autoref{sec:numerical}, we conjecture that the Gaussian rank of 2 copies of `\ket{M}` is
  `\chi_2(\ket{M}) = 4`."*
* Line 748 (what is proved): `\tilde χ_G(|M⟩|M⟩) = 4` for decompositions into Gaussian states
  invariant under `O_j = Z_{4j−1}Z_{4j}` on each 4-qubit block.

The dossier's paraphrase is **accurate**. Two points the dossier does not spell out, both of
which I verified against the tex and numerically (`s01_verify_setup.py`):

1. "Gaussian state" here means *even* Gaussian (line ~215: `G_n = {U|0⟩^{⊗n} : U ∈ 𝒢_n}`),
   and the paper's Gaussianity criterion is `Λ|ψ⟩|ψ⟩ = Σ_k (c_k⊗c_k)|ψ⟩|ψ⟩ = 0` (eq.
   `gaussian_state_eqn`). Since `Φ` has even parity and odd Gaussian states have zero even
   part, one may assume WLOG all `|s_i⟩` are even.
2. The paper's amplitude convention coincides *exactly* (signs included) with the exterior
   algebra: writing `|x⟩ ↔ e_x = e_{i_1}∧…∧e_{i_k}` (increasing modes), the paper's
   `f(0,15) = a_0a_{15} − a_3a_{12} + a_5a_{10} − a_6a_9` is literally
   `a_∅ a_{1234} − a_{12}a_{34} + a_{13}a_{24} − a_{14}a_{23} = 0`, i.e. `a_{1234} = Pf(N)`.
   (Verified symbolically and numerically in `s01`.)

**Working form of the problem.** Put `A = {1,2,3,4}`, `B = {5,6,7,8}` and

> `Φ := 2·|M⟩⊗|M⟩ = 1 + e_A + e_B + e_{A∪B} = (1+e_A)∧(1+e_B) ∈ Λ^{even}C^8`
> (`s01` verifies `|M⟩|M⟩ = Φ/2` exactly, all four signs `+1`).

Question: is `Φ` a `C`-linear combination of **three** pure even spinors of `Λ^•C^8`?

---

## 4. Work log (in order, including dead ends)

1. Read the tex, rebuilt the Majorana/JW machinery, verified conventions (`s01`).
2. **Dead end #1** — the dossier's Kruskal-averaging route: killed on inspection (§2 above).
3. Reformulated in the exterior algebra: pure even spinors with `a_∅≠0` are exactly
   `exp∧(N)`, `N ∈ Λ²C^8`. This turns "Gaussian" into "sub-Pfaffians of an antisymmetric
   matrix" and makes the grading usable.
4. Discovered the **pencil reduction** (Claim 3 below): a rank-3 decomposition forces the
   three `N_i` into a 2-plane. This is the key structural step and I have not seen it in the
   literature.
5. Derived the necessary condition `Z∧Z' = T := e_A+e_B`, and **hoped it would be
   unsatisfiable**. It is satisfiable — `s03/s06` find solutions to machine precision
   (residual `~10^{-32}`). **Dead end #2** as a stand-alone kill.
6. Pushed to degree 3: derived the "moment cubic" and the identity `m30·m03 − m21·m12 = 1`
   (Claim 4), and separately the two linear conditions any cubic in `ker(Sym³P → Λ^6)` must
   satisfy (Claim 6). Numerically, on every solution of `Z∧Z'=T` the quadratic form
   `m30 m03 − m21 m12` vanishes **identically** on that kernel (`s08`). That is the
   obstruction.
7. Explained *why*: on the solution variety `V = {Z∧Z' = T}` one has, numerically to machine
   precision on 12/12 independently found points,
   `Pf(Z_A)+Pf(Z_B) = 0`, `Pf(Z'_A)+Pf(Z'_B) = 0`, `Pf(Z)·Pf(Z') = 1/16`,
   and in fact **`Z` and `Z'` have zero `A–B` mixed block and `Z' = t(Z_A − Z_B)`**.
8. Found the explicit closed form of `V` (Claim 7), checked `dim V = 11` matches, and then
   **proved the classification completely** (Claim 8): every solution of `Z∧Z' = e_A+e_B` has
   vanishing `A–B` mixed block. The proof needed three ingredients — the eigenvalue structure
   of `R = α̃^{-1}α̃'` (a perfect-square characteristic polynomial), a rank inequality for
   `D(R)∘Λ²M`, and an `SL(A)×SL(B)` normal form for the all-blocks-decomposable stratum.
   This makes Claim 9 unconditional.
9. **Dead end #3** — a naive global search on the "multiplied-through" pencil equation
   (`s04` formulation B) reports residual `10^{-134}`; on inspection these are the *spurious*
   solutions with `1−a−b = 0`. Corrected in `s11` (formulation C).

---

## 5. Claims

Throughout: `V₈ = C^8` with basis `e_1..e_8`; `A = ⟨e_1..e_4⟩`, `B = ⟨e_5..e_8⟩`;
`Λ^•V₈` is the Fock space via Jordan–Wigner (`a_i^† = e_i∧·`, `a_i = ι_{e_i^*}`);
`T = e_A + e_B ∈ Λ^4`, `E = e_{[8]} ∈ Λ^8`; `Φ = 1 + T + E`.
For `N ∈ Λ²V₈` write `exp∧(N) = Σ_{k≥0} N^{∧k}/k!` and `Pf(N) := (N^{∧4}/24)/E`.
For `u,v ∈ Λ²C^4` write `⟨u,v⟩ := (u∧v)/e_{1234}`, so `⟨u,u⟩ = 2Pf(u)`.

---

### Claim 1 (THEOREM). Chart description of even Gaussian states.

*A vector `ψ ∈ Λ^{even}V₈` with `ψ_∅ ≠ 0` is a pure even fermionic Gaussian state if and only
if `ψ = ψ_∅ · exp∧(N)` for a (unique) `N ∈ Λ²V₈`. Equivalently, its amplitudes are
`a_x = ψ_∅ Pf(N[x])`.*

**Proof.** ("if") Let `N ∈ Λ²V₈` and set `ψ = exp∧(N)`. Contraction `ι_i := ι_{e_i^*}` is an
antiderivation, and `N` is even, so `ι_i(N^{∧k}) = k (ι_iN)∧N^{∧(k−1)}`; summing,
`ι_i exp∧(N) = (ι_iN)∧exp∧(N)`. Writing `N = Σ_{p<q} N_{pq} e_p∧e_q` (extended antisymmetrically),
`ι_iN = Σ_j N_{ij}e_j`, hence
`(a_i − Σ_j N_{ij} a_j^†) exp∧(N) = (ι_iN)∧exp∧(N) − (Σ_j N_{ij}e_j)∧exp∧(N) = 0`.
The eight operators `b_i := a_i − Σ_j N_{ij}a_j^†` are linearly independent elements of the
16-dimensional space `W := span{a_i,a_i^†}` (their `a`-parts are independent), and
`{b_i,b_j} = −N_{ji} − N_{ij} = 0`, so `span{b_i}` is a maximal isotropic subspace of `W`
annihilating `ψ`. That is precisely the definition of a pure Gaussian (pure-spinor) state; it
is even because `exp∧(N) ∈ Λ^{even}`.

("only if") Let `ψ` be pure even Gaussian with `ψ_∅ ≠ 0`, and let `W_ψ ⊂ W` be its
(8-dimensional, maximal isotropic) annihilator. If `Σ_i c_i a_i^† ∈ W_ψ` with `c ≠ 0`, then
`e_c ∧ ψ = 0` for `e_c = Σ c_i e_i ≠ 0`; but `ker(e_c∧·) = e_c∧Λ^•V₈`, every element of which
has vanishing `∅`-component, contradicting `ψ_∅ ≠ 0`. Hence `W_ψ ∩ span{a_i^†} = 0`, so `W_ψ`
is the graph of a linear map, `W_ψ = span{a_i − Σ_j N_{ij}a_j^†}` for a unique matrix `N`;
isotropy `{·,·} = 0` forces `N` antisymmetric. Both `ψ` and `exp∧(N)` are annihilated by the
same maximal isotropic subspace, whose joint kernel in the 128-dimensional even sector is
1-dimensional (standard for pure spinors), so `ψ ∝ exp∧(N)`. ∎

*Numerical corroboration* (`s01_verify_setup.py`): for random complex `N` and `n = 4,6,8`,
`‖Λ|ψ⟩|ψ⟩‖ ≤ 7·10^{-16}` where `Λ = Σ_k c_k⊗c_k` is the paper's Gaussianity operator; and
`f(0,15)` vanishes on `exp∧(N)` while `f(0,15)(|M⟩) = 1/2 ≠ 0`.

---

### Claim 2 (THEOREM). Reduction to a graded system.

*Suppose `Φ = Σ_{i=1}^3 λ_i s_i` with `s_i` pure even Gaussian, `λ_i ≠ 0`, and
`(s_i)_∅ ≠ 0` for all `i`. Then there exist `N_1,N_2,N_3 ∈ Λ²V₈` and `ν_1,ν_2,ν_3 ∈ C^×`
with*

| `k` | equation |
|---|---|
| 0 | `Σ_i ν_i = 1` |
| 1 | `Σ_i ν_i N_i = 0` |
| 2 | `Σ_i ν_i N_i^{∧2} = 2T` |
| 3 | `Σ_i ν_i N_i^{∧3} = 0` |
| 4 | `Σ_i ν_i N_i^{∧4} = 24E` |

**Proof.** By Claim 1, `s_i = (s_i)_∅ exp∧(N_i)`; set `ν_i = λ_i (s_i)_∅ ≠ 0`. Then
`Σν_i exp∧(N_i) = Φ`. Compare graded pieces: `Φ_0 = 1`, `Φ_2 = 0`, `Φ_4 = T`, `Φ_6 = 0`,
`Φ_8 = E`, and `(exp∧ N)_{2k} = N^{∧k}/k!`. ∎

---

### Claim 3 (THEOREM). The pencil lemma.

*Under the hypotheses of Claim 2, and assuming additionally that the `s_i` are pairwise
non-proportional, `P := span{N_1,N_2,N_3}` is exactly 2-dimensional, the three points
`p_i := N_i ∈ P` are pairwise non-proportional and nonzero, and there is a basis `(Z,Z')` of
`P` with*

> **`Z ∧ Z' = T = e_A + e_B`.**

**Proof.**

*(a) `dim P ≤ 2`.* Immediate from `Σν_iN_i = 0` with all `ν_i ≠ 0`.

*(b) `dim P ≠ 1`.* Suppose `N_i = t_iX` for a fixed `X ≠ 0` (the case `X = 0` gives
`Σν_iN_i^{∧2} = 0 ≠ 2T`). Then `Σν_it_i = 0` and, from `k = 2` and `k = 4`,
`c·X^{∧2} = 2T` with `c := Σν_it_i²`, and `d·X^{∧4} = 24E` with `d := Σν_it_i^4`.
Since `T ≠ 0`, `c ≠ 0` and `X^{∧2} = (2/c)T`; since `E ≠ 0`, `X^{∧4} ≠ 0`, so `Pf(X) ≠ 0`.
Now introduce the `GL(V₈)`-equivariant invariant: for `Ω ∈ Λ^4V₈` let `B_Ω` be the symmetric
bilinear form on `Λ²V₈ ≅ C^{28}` defined by `B_Ω(u,v)·E = u∧v∧Ω`. If `g ∈ GL(V₈)` then
`B_{gΩ}(gu,gv) = det(g)·B_Ω(u,v)`, so `rank B_Ω` is a `GL(V₈)`-invariant of `Ω`, and it is
scale-invariant in `Ω`.
 * `rank B_T = 12`. Decompose `Λ²V₈ = Λ²A ⊕ (A∧B) ⊕ Λ²B`. For `u ∈ A∧B` and any `v`, the
   bidegree of `u∧v∧e_A` in `A` is `≥ 1+0+4 = 5 > 4`, so it vanishes; likewise with `e_B`.
   Hence `A∧B ⊆ rad B_T`. On `Λ²A ⊕ Λ²B`, `B_T(u_A+u_B, v_A+v_B) = ⟨u_A,v_A⟩_A + ⟨u_B,v_B⟩_B`
   (cross terms have bidegree `(2,2)+(4,0)` or `(2,2)+(0,4)`, both zero), which is a
   nondegenerate form on a 12-dimensional space. So `rank B_T = 12` exactly.
 * `rank B_{X∧X} = 28` when `Pf(X) ≠ 0`. Such an `X` is a symplectic form, so `X = g·ω` for
   `g ∈ GL(V₈)` and `ω` standard (Darboux); `B_{ω∧ω}(u,v)·E = u∧v∧ω∧ω` is the hard-Lefschetz
   pairing `Λ² × Λ² → Λ^8` on an 8-dimensional symplectic space, which is nondegenerate
   because `L²: Λ² → Λ^6` is an isomorphism (hard Lefschetz for `n = 4`, `k = 2`).
   By equivariance `rank B_{X∧X} = rank B_{ω∧ω} = 28`.

`X^{∧2} = (2/c)T` gives `28 = rank B_{X∧X} = rank B_{(2/c)T} = rank B_T = 12`, absurd.
*(Numerically confirmed in `s02_pencil.py`/`s09`: `rank B_T = 12`, `rank B_{ω∧ω} = 28`,
`rank B_{X∧X} = 28` for random `X`.)*

*(c) the `p_i` are pairwise non-proportional.* Suppose `p_1 ∥ p_2` (this includes `p_1 = 0`).
Since `dim P = 2`, `p_3 ∉ ⟨p_1,p_2⟩`; choose a basis `(X,Y)` of `P` with `p_1,p_2 ∈ ⟨X⟩` and
`p_3 = uX + vY`, `v ≠ 0`. The `Y`-component of `Σν_ip_i = 0` reads `ν_3v = 0`, contradicting
`ν_3 ≠ 0`.

*(d) the quadratic form is nondegenerate.* Fix any basis `(X,Y)` of `P`, write
`N_i = ξ_iX + η_iY`, `m_{jk} := Σ_iν_iξ_i^jη_i^k`, and let `S := Σ_i ν_i u_iu_i^{T}` with
`u_i = (ξ_i,η_i)^T`, i.e. `S = [[m_{20},m_{11}],[m_{11},m_{02}]]`. By Cauchy–Binet
`det S = Σ_{i<j} ν_iν_j d_{ij}²` with `d_{ij} := det(u_i,u_j)`. Because the `u_i` are pairwise
independent, the (unique up to scale) relation `Σν_iu_i = 0` forces
`(ν_1,ν_2,ν_3) ∝ (d_{23}, d_{31}, d_{12})`, and `Σν_i = 1` gives
`ν_i = d_{jk}/D`, `D := d_{12}+d_{23}+d_{31} ≠ 0`. Substituting,
`det S = (d_{12}d_{23}d_{31}/D²)·(d_{12}+d_{23}+d_{31}) = d_{12}d_{23}d_{31}/D ≠ 0`.

*(e) factorisation.* The `k=2` equation reads `m_{20}X^{∧2} + 2m_{11}X∧Y + m_{02}Y^{∧2} = 2T`,
i.e. `ev(Q) = 2T` where `Q(x,y) = m_{20}x² + 2m_{11}xy + m_{02}y²` and
`ev : Sym^•(P) → Λ^{even}V₈` is the (well-defined, since 2-forms commute) graded algebra
homomorphism `x ↦ X, y ↦ Y`. By (d) `disc Q ≠ 0`, so `Q = 2ℓ_1ℓ_2` with `ℓ_1,ℓ_2` independent
linear forms. Put `Z := ev(ℓ_1)`, `Z' := ev(ℓ_2)`: these form a basis of `P` and
`2 Z∧Z' = ev(Q) = 2T`. ∎

*Remark.* If the `s_i` are **not** pairwise non-proportional, the decomposition collapses to
rank `≤ 2`; then `dim P ≤ 1` and part (b) already gives a contradiction. So Claim 3 also
proves `χ_G(Φ) ≥ 3` in the chart, which is anyway easy.

**Consequences.** In the basis `(Z,Z')` one has `m_{20} = m_{02} = 0` and `m_{11} = 1`
(because `ev(Q) = 2Z∧Z'` with `Q = 2xy`). Also `Σν_i = 1`, `m_{10} = m_{01} = 0`.

---

### Claim 4 (THEOREM). The moment identity.

*Let `p_i = (ξ_i,η_i) ∈ C²`, `i=1,2,3`, be pairwise non-proportional, `ν_i ∈ C^×`, and
suppose `m_{00}=1`, `m_{10}=m_{01}=0`, `m_{20}=m_{02}=0`, `m_{11}=1` (notation as above).
Then*

> **`m_{30}·m_{03} − m_{21}·m_{12} = 1`.**

**Proof.** Case (i): the `ξ_i` are pairwise distinct. The `3×3` Vandermonde in the `ξ_i` is
invertible, so `m_{00}=1, m_{10}=0, m_{20}=0` determine the `ν_i` uniquely as the Lagrange
weights with `Σν_i f(ξ_i) = f(0)` for all `deg f ≤ 2`. Let `e_1,e_2,e_3` be the elementary
symmetric functions of `ξ_1,ξ_2,ξ_3` and `p_k := Σν_iξ_i^k`; then `p_0=1, p_1=p_2=0` and the
recursion `p_{k+3} = e_1p_{k+2} − e_2p_{k+1} + e_3p_k` gives `p_3 = e_3`, `p_4 = e_1e_3`, ….
Since any function on the three points is a polynomial of degree `≤ 2`, write `η_i = g(ξ_i)`
with `g(t) = g_0+g_1t+g_2t²`. Then `m_{01} = g_0 = 0`;
`m_{11} = Σν_i ξ_i g(ξ_i) = g_1p_2 + g_2p_3 = g_2e_3 = 1`, so `g_2 = 1/e_3 ≠ 0` and `e_3 ≠ 0`;
`m_{02} = Σν_i g(ξ_i)² = g_1²p_2 + 2g_1g_2p_3 + g_2²p_4 = e_3g_2(2g_1 + g_2e_1) = 0`, so
`g_1 = −g_2e_1/2`. Everything is now an explicit rational function of `(ξ_1,ξ_2,ξ_3)`, and
`sympy` simplifies
`m_{30}m_{03} − m_{21}m_{12}` to **`1`** identically (script `s09_verify_claims.py`, part (A);
this is an exact symbolic computation, not floating point). For the record the closed forms are
`m_{30} = e_3`, `m_{21} = e_1/2`, `m_{12} = (e_1²/4 − e_2)/e_3`,
`m_{03} = (e_1³/8 − e_1e_2/2 + e_3)/e_3²`, and one checks by hand
`m_{30}m_{03} = e_1³/8 − e_1e_2/2 + e_3` while `m_{21}m_{12} = e_1³/8 − e_1e_2/2`, difference `1`.

Case (ii): two of the `ξ_i` coincide, say `ξ_1 = ξ_2 = c`, `ξ_3 ≠ c` (all three equal is
impossible: `m_{10} = c = 0` then forces all `ξ_i = 0` and `m_{11} = 0 ≠ 1`). Put
`σ := ν_1+ν_2`. From `m_{10} = σc + ν_3ξ_3 = 0` and `m_{20} = σc² + ν_3ξ_3² = 0` we get
`σc(c−ξ_3) = 0`; `c = 0` would force `ξ_3 = 0` and `m_{11}=0`, so `σ = 0`, hence `ν_3 = 1`
and `ξ_3 = 0`. Set `A := ν_1(η_1−η_2)` (using `ν_2 = −ν_1`). Then
`m_{11} = cA = 1`, `m_{01} = A + η_3 = 0` so `η_3 = −1/c`, and
`m_{02} = A(η_1+η_2) + η_3² = 0` so `η_1+η_2 = −1/c`. Now
`m_{30} = σc³ = 0`, `m_{21} = c²A = c`, `m_{12} = cA(η_1+η_2) = −1/c`, so
`m_{30}m_{03} − m_{21}m_{12} = 0 − c·(−1/c) = 1`. (Case `η_1=η_2` with `ξ_1≠ξ_2` is the same
computation with `ξ ↔ η`; `ξ_1=ξ_2` *and* `η_1=η_2` is excluded by pairwise
non-proportionality.) ∎

---

### Claim 5 (THEOREM). The moment cubic is a nonzero element of `I_3`.

*With `P, Z, Z'` as in Claim 3, let `ev : Sym^•(P) → Λ^{even}V₈` be the algebra map
`x ↦ Z, y ↦ Z'`, and `I_3 := ker(ev|_{Sym³P})`. Let*
`c := m_{30}x³ + 3m_{21}x²y + 3m_{12}xy² + m_{03}y³`.
*Then `c ∈ I_3` and `c ≠ 0`.*

**Proof.** `ev(c) = Σ_{j}\binom{3}{j} m_{3−j,j} Z^{∧(3−j)}∧Z'^{∧j} = Σ_i ν_i N_i^{∧3} = 0`
by Claim 2(`k=3`), so `c ∈ I_3`. It is nonzero because `m_{30}m_{03} − m_{21}m_{12} = 1 ≠ 0`
(Claim 4). *(Alternative argument, independent of Claim 4: the linear functional
`L = Σν_i ev_{p_i}` on `Sym³C²` cannot vanish, since evaluation at three pairwise distinct
points of `P¹` gives linearly independent functionals on binary cubics and `ν_i ≠ 0`.)* ∎

---

### Claim 6 (THEOREM). Every cubic in `I_3` satisfies two linear conditions.

*Let `Z,Z' ∈ Λ²V₈` with `Z∧Z' = T`, and set*
`π := Pf(Z)`, `π' := Pf(Z')`, `σ := Pf(Z_A) + Pf(Z_B)`, `σ' := Pf(Z'_A) + Pf(Z'_B)`,
*where `Z_A ∈ Λ²A`, `Z_B ∈ Λ²B` are the pure blocks of `Z`. Then for every*
`c = a_0x³ + 3a_1x²y + 3a_2xy² + a_3y³ ∈ I_3`:

> `24π a_0 + 6σ a_1 + 6 a_2 + 2σ' a_3 = 0`,  `2σ a_0 + 6 a_1 + 6σ' a_2 + 24π' a_3 = 0`.

*Consequently, if `σ = σ' = 0` then `a_2 = −4π a_0`, `a_1 = −4π' a_3`, and*

> **`a_0a_3 − a_1a_2 = a_0a_3 (1 − 16 ππ')`.**

**Proof.** Set `λ_j := (Z^{∧(4−j)} ∧ Z'^{∧j})/E`. Then
`λ_0 = Z^{∧4}/E = 24π`, `λ_4 = 24π'`,
`λ_2 = (Z∧Z')^{∧2}/E = T∧T/E = 2` (since `T∧T = 2e_A∧e_B = 2E`),
`λ_1 = Z^{∧3}∧Z'/E = Z^{∧2}∧T/E = 2σ`
(the bidegree-`(0,4)` part of `Z^{∧2}` is `Z_B∧Z_B = 2Pf(Z_B)e_B`, and `e_B∧e_A = E`; likewise
with `A,B` swapped), and symmetrically `λ_3 = Z'^{∧2}∧T/E = 2σ'`.
From `ev(c) = 0` in `Λ^6` we get `ev(c)∧Z = 0` and `ev(c)∧Z' = 0` in `Λ^8`; dividing by `E`
these read `a_0λ_0 + 3a_1λ_1 + 3a_2λ_2 + a_3λ_3 = 0` and
`a_0λ_1 + 3a_1λ_2 + 3a_2λ_3 + a_3λ_4 = 0`, which are the two displayed equations. The
consequence is a substitution. ∎

---

### Claim 7 (THEOREM). An explicit 11-dimensional family of solutions of `Z∧Z' = T`.

*Let `t ∈ C^×`, `ζ_A ∈ Λ²A` with `Pf(ζ_A) = 1/(2t)`, `ζ_B ∈ Λ²B` with `Pf(ζ_B) = −1/(2t)`.
Then `Z := ζ_A + ζ_B` and `Z' := t(ζ_A − ζ_B)` satisfy `Z∧Z' = T`, and*

> `σ = σ' = 0` and `π π' = Pf(Z)Pf(Z') = 1/16`.

*This family has dimension `5+5+1 = 11`, which equals `dim_C V` measured numerically at the
solutions found by alternating least squares (rank of the differential `= 45` out of `56`).*

**Proof.** `Z∧Z' = t(ζ_A+ζ_B)∧(ζ_A−ζ_B) = t(ζ_A∧ζ_A − ζ_B∧ζ_B) = t(2Pf(ζ_A)e_A − 2Pf(ζ_B)e_B)
= t(2·(1/(2t))e_A + 2·(1/(2t))e_B) = e_A+e_B = T`
(the cross terms cancel because `ζ_A∧ζ_B = ζ_B∧ζ_A`).
`σ = Pf(ζ_A)+Pf(ζ_B) = 1/(2t) − 1/(2t) = 0`; `Z'_A = tζ_A`, `Z'_B = −tζ_B`, so
`σ' = t²Pf(ζ_A) + t²Pf(ζ_B) = 0`. For block-diagonal forms `Pf` is multiplicative:
`π = Pf(ζ_A)Pf(ζ_B) = −1/(4t²)` and `π' = t^4 Pf(ζ_A)Pf(−ζ_B) = t^4·(1/(2t))(−1/(2t)) = −t²/4`,
hence `ππ' = 1/16`. ∎
*(Verified numerically in `s09_verify_claims.py`, part (B): `‖Z∧Z'−T‖ ≈ 5·10^{-16}`,
`Pf(Z)Pf(Z') = 0.062500000000`.)*

---

### Claim 8 (THEOREM — the classification lemma).

*Let `Z,Z' ∈ Λ²V₈` with `Z∧Z' = T`. Write `Z = α + m + γ` with `α ∈ Λ²A`, `γ ∈ Λ²B`,
`m ∈ A∧B` (matrix `M ∈ C^{4×4}`), and similarly `Z' = α' + m' + γ'`. Then `M = M' = 0`,
`α' = tα`, `γ' = −tγ` for some `t ∈ C^×`, with `Pf(α) = 1/(2t) = −Pf(γ)`. That is, every
solution of `Z∧Z' = e_A + e_B` lies in the family of Claim 7; consequently*

> **`σ = σ' = 0` and `Pf(Z)·Pf(Z') = 1/16` for every `(Z,Z')` with `Z∧Z' = e_A+e_B`.**

**Setup.** Splitting `Z∧Z' = T` by `(A,B)`-bidegree gives, with `ũ` the Pfaffian adjoint on
`Λ²C^4` (`ũ_{12}=u_{34}`, `ũ_{13}=−u_{24}`, `ũ_{14}=u_{23}`, and `ũ_{34}=u_{12}` etc.):

| bidegree | equation |
|---|---|
| (4,0) | `⟨α,α'⟩ = 1` |
| (0,4) | `⟨γ,γ'⟩ = 1` |
| (3,1) | `α̃M' + α̃'M = 0` |
| (1,3) | `Mγ̃' + M'γ̃ = 0` |
| (2,2) | `α⊗γ' + α'⊗γ + Pol(M,M') = 0` in `Λ²A ⊗ Λ²B` |

where `Pol(X,Y)(u∧v) = Xu∧Yv + Yu∧Xv` is the polarised second compound (a `6×6` matrix).
*(All five forms verified numerically in the last block of §"verification" — see the inline
check reported in the work log: imposing `M' = −α̃^{-1}α̃'M` kills the `(3,1)` part to `3·10^{-15}`,
imposing `M' = −Mγ̃'γ̃^{-1}` kills the `(1,3)` part to `10^{-14}`.)*

Also recall the elementary `4×4` identities (verified in `s09`, part (C)):
`ũ u = −Pf(u) I`, `Pf(ũ) = Pf(u)`, `tr(u ṽ) = −2⟨u,v⟩`.

**Two symmetries of the system.** (α) The linear map `e_i ↔ e_{i+4}` lies in `SL(V₈)` (it is a
product of four transpositions) and exchanges `e_A ↔ e_B`, hence fixes `T` and `E`; it
exchanges `α ↔ γ`, `α' ↔ γ'` and `M ↔ −M^{T}`. (β) `Z ↔ Z'` (the wedge of two 2-forms is
symmetric), exchanging unprimed and primed data. So it suffices to treat `Pf(α) ≠ 0`.

**Main Lemma (proved).** *If `Pf(α) ≠ 0` then `M = M' = 0` and `(Z,Z')` is as in Claim 7.*

Assume `Pf(α) ≠ 0`, so `α̃` is invertible; put `R := α̃^{-1}α̃'`, so `(3,1)` gives `M' = −RM`.

*Step 1: `R` has two eigenvalues `κ, κ'`, each of multiplicity 2, with `κ+κ' = ⟨α,α'⟩/Pf(α)`.*
Since `u ↦ ũ` is linear and `Pf(ũ) = Pf(u)`,
`det(xα̃ + yα̃') = Pf((xα+yα')^{~})² = Pf(xα+yα')² = (x²Pf(α) + xy⟨α,α'⟩ + y²Pf(α'))²`.
On the other hand `det(xα̃+yα̃') = det(α̃)·det(xI + yR) = Pf(α)²·det(xI+yR)`. Therefore
`det(xI+yR) = ((x² Pf(α) + xy⟨α,α'⟩ + y²Pf(α'))/Pf(α))²`, a perfect square of a binary
quadratic; its roots give the two eigenvalues, each doubled, with
`κ+κ' = ⟨α,α'⟩/Pf(α) = 1/Pf(α)`.

*Step 2: `rank D(R) ≥ 5`, where `D(R)` is the derivation action of `R` on `Λ²A ≅ C^6`.*
The eigenvalues of `D(R)` are the pairwise sums `r_i + r_j`, `i<j`, of the eigenvalues
`(κ,κ,κ',κ')` of `R`: these are `2κ`, `2κ'`, and `κ+κ'` with multiplicity `4`. By Step 1
`κ+κ' = 1/Pf(α) ≠ 0`, so at least 4 eigenvalues are nonzero, and `κ = κ' = 0` is impossible,
so at least one of `2κ, 2κ'` is nonzero too: at least 5 nonzero eigenvalues, hence
`rank D(R) ≥ 5`.

*Step 3: `rank M ≤ 3`.* From `Λ²((I+tR)M) = Λ²(I+tR)Λ²(M)` and
`Λ²(I+tR) = I + tD(R) + t²Λ²(R)`, comparing the `t`-coefficients gives
`Pol(M,RM) = D(R)Λ²M`. Hence `Pol(M,M') = −D(R)Λ²M`, and `(2,2)` reads
`D(R)Λ²M = α⊗γ' + α'⊗γ`, whose rank is `≤ 2`. Since
`rank(XY) ≥ rank X + rank Y − 6`, we get `2 ≥ rank(D(R)Λ²M) ≥ 5 + rank Λ²M − 6`, so
`rank Λ²M = \binom{rank M}{2} ≤ 3`, i.e. `rank M ≤ 3`.

*Step 4: `rank M ≤ 1` forces `M = M' = 0` and the Claim-7 form.* Then `Λ²M = 0`, so `(2,2)`
becomes `α⊗γ' + α'⊗γ = 0` in `Λ²A⊗Λ²B`. If `α,α'` were independent, comparing `Λ²A`-components
gives `γ = γ' = 0`, contradicting `⟨γ,γ'⟩ = 1`; so `α' = tα` with `t ≠ 0` (note `α' ≠ 0`), and
then `α⊗(tγ+γ') = 0` gives `γ' = −tγ`. Now `1 = ⟨α,α'⟩ = 2tPf(α)` and
`1 = ⟨γ,γ'⟩ = −2tPf(γ)`, so `Pf(α) = 1/(2t) ≠ 0` and `Pf(γ) = −1/(2t) ≠ 0`. `(3,1)` becomes
`α̃(M' + tM) = 0`, so `M' = −tM`; `(1,3)` becomes `−2tMγ̃ = 0`, and `γ̃` is invertible, so
`M = 0` (hence `M' = 0`). This is exactly the family of Claim 7.

*Step 5: `rank M = 2` is impossible.* Then `Λ²M` has rank 1 with image `Λ²(col M) = ⟨α_0⟩`
and co-image `⟨γ_0⟩`, where `α_0, γ_0` are **decomposable** (so `Pf(α_0) = Pf(γ_0) = 0`);
write `Λ²M = c·α_0⊗γ_0`, `c ≠ 0`. By Step 3, `rank(α⊗γ' + α'⊗γ) = rank(D(R)Λ²M) ≤ 1`, so
either `α' ∥ α` or `γ' ∥ γ`.
 * If `α' = tα`: then `α̃' = tα̃`, so `R = tI` and `D(R) = 2tI`; `(2,2)` gives
   `α⊗(γ'+tγ) = −2tc·α_0⊗γ_0`. If `γ'+tγ ≠ 0` this forces `α ∝ α_0`, i.e. `Pf(α) = 0`,
   contradicting `1 = ⟨α,α'⟩ = 2tPf(α)`. If `γ' = −tγ` then `2tc = 0`, i.e. `c = 0`,
   contradicting `rank M = 2`.
 * If `γ' = tγ`: then `1 = ⟨γ,γ'⟩ = 2tPf(γ)`, so `Pf(γ) ≠ 0` and `γ̃` is invertible; `(1,3)`
   gives `M' = −tM`, so `Pol(M,M') = −2tΛ²M`, and `(2,2)` gives
   `(tα+α')⊗γ = 2tc·α_0⊗γ_0`, forcing `γ ∝ γ_0` and `Pf(γ) = 0` (or `c = 0`), a contradiction
   either way.

*Step 6: `rank M = 4` is impossible.* `rank Λ²M = 6 > 3`, contradicting Step 3.

*Step 7: `rank M = 3` is impossible.* Put `V := col M` (`dim V = 3`), so
`im Λ²M = Λ²V` (`dim = 3`). Then
`rank(D(R)Λ²M) = 3 − dim(ker D(R) ∩ Λ²V) ≤ 2`, so `ker D(R) ≠ 0`. By Step 2 the eigenvalues
of `D(R)` are `2κ`, `2κ'` and `κ+κ'` (multiplicity 4) with `κ+κ' ≠ 0`; hence exactly one of
`κ, κ'` vanishes — say `κ' = 0`, `κ = 1/Pf(α) ≠ 0` — and `0` is an eigenvalue of `D(R)` of
**algebraic multiplicity 1**. From Step 1, `κκ' = Pf(α')/Pf(α)`, so `Pf(α') = 0`; and
`α' ≠ 0` because `⟨α,α'⟩ = 1`, so `α' = u∧v` is a nonzero **decomposable** 2-form with support
plane `U := ⟨u,v⟩`. Now `ker R = ker α̃'` (as `α̃` is invertible) and
`⟨α̃'w, x⟩ = (α'∧w∧x)/e_A = (u∧v∧w∧x)/e_A`, which vanishes for all `x` iff `u∧v∧w = 0` iff
`w ∈ U`; so `ker α̃' = U` and `ker R = U`, `dim U = 2`. Hence
`ker D(R) ⊇ Λ²(ker R) = Λ²U = ⟨α'⟩`, and by the multiplicity-1 statement
`ker D(R) = ⟨α'⟩` and `C^6 = ker D(R) ⊕ im D(R)`; in particular **`α' ∉ im D(R)`**.
Now `im(α⊗γ' + α'⊗γ) = im(D(R)Λ²M) ⊆ im D(R)`. If `γ,γ'` are linearly independent this image
is `span{α,α'} ∋ α'` — contradiction. So `γ' = sγ` (or `γ = s'γ'`, same argument), and
`1 = ⟨γ,γ'⟩ = 2sPf(γ)` gives `s ≠ 0`, `Pf(γ) ≠ 0`, `γ̃` invertible; `(1,3)` becomes
`(sM + M')γ̃ = 0`, so `M' = −sM`, and with `M' = −RM` this gives `(R − sI)M = 0`, i.e.
`col M ⊆ ker(R − sI)`. Every eigenspace of `R` has dimension `≤ 2` (its eigenvalues are
`κ,κ,0,0`), while `dim col M = 3` — contradiction. This proves the Main Lemma. ∎

**Deduction of the dichotomy (a)/(b).** By the Main Lemma and symmetry (α), `Pf(γ) ≠ 0`
likewise forces the Claim-7 form, in which `Pf(α) = 1/(2t) ≠ 0`. Hence `Pf(α) = 0 ⇒ Pf(γ) = 0`.
By symmetry (β), `Pf(α') ≠ 0` forces the Claim-7 form with primes swapped, i.e. `α = t'α'`,
so `Pf(α) = t'^2 Pf(α') ≠ 0`. Hence `Pf(α) = 0 ⇒ Pf(α') = 0`, and then `Pf(γ') = 0` as well.
So if any one of the four Pfaffians is nonzero we are in case (a) — the Main Lemma applies and
we are done. It remains to exclude

**case (b): `Pf(α) = Pf(γ) = Pf(α') = Pf(γ') = 0`.**

Then `α,α'` are nonzero decomposable 2-forms on `A` with `α∧α' = ⟨α,α'⟩e_A = e_A`. Writing
`α = u_1∧u_2`, `α' = u_3∧u_4`, the relation `u_1∧u_2∧u_3∧u_4 = e_A` says `(u_1,…,u_4)` is a
basis of `A` of determinant 1, i.e. there is `g ∈ SL(A)` with `g e_i = u_i`. Applying
`g^{-1}` (which preserves `T`, `E` and the whole system) we may assume

> `α = e_1∧e_2`, `α' = e_3∧e_4`, and likewise `γ = e_5∧e_6`, `γ' = e_7∧e_8`.

Then `α̃ = e_3∧e_4` and `α̃' = e_1∧e_2` as `4×4` matrices, i.e. `α̃` has only the entries
`(3,4) = 1`, `(4,3) = −1` and `α̃'` only `(1,2) = 1`, `(2,1) = −1`. Now
`(α̃M')` has nonzero rows only in positions `3,4` (equal to `M'_{4·}` and `−M'_{3·}`), while
`(α̃'M)` has nonzero rows only in positions `1,2` (equal to `M_{2·}` and `−M_{1·}`). Since
these row supports are disjoint, equation `(3,1)` forces **both** terms to vanish:

> rows 1 and 2 of `M` are zero, rows 3 and 4 of `M'` are zero.

Identically, `γ̃ = e_7∧e_8` and `γ̃' = e_5∧e_6` in `B`-coordinates, so in `(1,3)` the term
`Mγ̃'` occupies only columns 1,2 and `M'γ̃` only columns 3,4; hence

> columns 1 and 2 of `M` are zero, columns 3 and 4 of `M'` are zero.

Therefore `im M ⊆ ⟨e_3,e_4⟩` and `im M' ⊆ ⟨e_1,e_2⟩`, so for all `u,v`
`Pol(M,M')(u∧v) = Mu∧M'v + M'u∧Mv ∈ ⟨e_3,e_4⟩ ∧ ⟨e_1,e_2⟩ = span{e_{13},e_{14},e_{23},e_{24}}`,
which meets `span{e_{12}, e_{34}} = span{α, α'}` only in `0`. But equation `(2,2)` requires
`α⊗γ' + α'⊗γ = −Pol(M,M')`, and the left-hand side is a nonzero element of
`span{α,α'} ⊗ Λ²B`. Contradiction. Hence case (b) is empty and the Main Lemma covers
everything. ∎

*Numerical corroboration of case (b)* (`s13_stratum_b.py`, seed 9): in the normal form above,
imposing the forced support of `M,M'`, the coefficients of `e_1∧e_2∧e_7∧e_8` and of
`e_3∧e_4∧e_5∧e_6` in `Z∧Z'` are **exactly 1** in 500/500 random draws (max deviation
`0.00e+00`), whereas `T` has coefficient `0` there; so `‖Z∧Z' − T‖² ≥ 2` on the whole stratum.
Conversely, putting any entry of `M` outside the allowed support (e.g. `M = E_{11}`) makes the
`(3,1)+(1,3)` part nonzero, confirming the forcing.

---

### Claim 9 (THEOREM). Main theorem (vacuum chart).

> **`Φ = 2|M⟩^{⊗2}` is not a linear combination of three pure even fermionic Gaussian states
> all of which have nonzero vacuum amplitude.**

*Equivalently: `χ_G(|M⟩^{⊗2}) = 4` for every decomposition whose three Gaussian states satisfy
`⟨0^{⊗8}|s_i⟩ ≠ 0` — a Zariski-dense open condition on `(S_8)³`.*

**Proof.** Suppose such a decomposition exists. If two of the `s_i` are proportional the rank
is `≤ 2` and Claim 3(b) already gives a contradiction; so assume them pairwise
non-proportional. By Claim 3 we get a pencil `P` with a basis `(Z,Z')` such that `Z∧Z' = T`,
and `m_{20}=m_{02}=0`, `m_{11}=1`, `m_{00}=1`, `m_{10}=m_{01}=0`. By Claims 8 and 7,
`σ = σ' = 0` and `ππ' = 1/16`. Let
`c = (m_{30},m_{21},m_{12},m_{03})` be the moment cubic; by Claim 5 it lies in `I_3`, so by
Claim 6 `m_{30}m_{03} − m_{21}m_{12} = m_{30}m_{03}(1 − 16ππ') = 0`.
But Claim 4 gives `m_{30}m_{03} − m_{21}m_{12} = 1`. Contradiction. ∎

---

### Claim 10 (NUMERICS). The obstruction is exactly what the proof says it is.

Script `s08_decide.py` (seed 20260731). For 8 independently found solutions of `Z∧Z' = T`
(each with `‖Z∧Z'−T‖² ≤ 10^{-31}` after Newton refinement) it computes
`I_3 = ker(Sym³P → Λ^6)` (always 2-dimensional) and the restriction of the quadratic form
`q(c) = m_{30}m_{03} − m_{21}m_{12}` to `I_3`. Output for all 8:

```
conic q(al,be) = O(10^-16) al^2 + O(10^-17) al be + O(10^-18) be^2   (need q = 1)
*** q vanishes identically on I_3 -> NO valid cubic -> NO rank-3 decomposition
```

**What this establishes:** on every numerically found point of `V = {Z∧Z' = T}`, the required
normalisation `q(c) = 1` is unattainable. **What it does not establish:** that these 8 points
(and the 12 more in `s07`/§ below) exhaust the components of `V`.

### Claim 11 (NUMERICS). Structure of `V`, and stress tests of Claim 8.

Script `s07_structure.py` and the inline test reported in the work log (seed 20260731):
for 12 independently found points of `V`,

| quantity | value |
|---|---|
| `‖Z_{AB}‖ + ‖Z'_{AB}‖` (mixed block) | `10^{-23} … 10^{-29}` (relative `≤ 6·10^{-24}`) |
| `Pf(Z)Pf(Z')` | `0.06250000 ± 3·10^{-17}` (`= 1/16`) |
| `Pf(Z_A)+Pf(Z_B)` | `≤ 7·10^{-13}` |
| `Pf(Z'_A)+Pf(Z'_B)` | `≤ 2·10^{-17}` |
| `‖Z' − t(Z_A − Z_B)‖/‖Z'‖` | `≤ 2·10^{-16}` |
| Hilbert function of `ev(Sym^•P)` | `(1,2,3,2,1)` in all 12 cases |
| `dim_C V` (rank of differential) | `56 − 45 = 11` |
| `Pf(xZ+yZ')` | `π x^4 + (1/2)x²y² + π' y^4` (odd coefficients `< 10^{-9}`) |

Every one of these is now a *theorem* (Claims 7–8); the numerics is what found them.
`s13_stratum_b.py` confirms the case-(b) computation exactly (500/500 draws, deviation
`0.00e+00`). `s10_lemma_tests.py` and `s12_degenerate_stratum.py` set up constrained searches
(impose `‖Z_{AB}‖² = 1`; impose all four block Pfaffians `= 0`); **neither finished inside the
wall-clock budget**, and both are now superseded by the proof of Claim 8 — they are kept only
as independent checks a referee may want to run.

### Claim 12 (NUMERICS). No rank-3 decomposition is found by global search.

`s04_rank3_search.py` formulation A (84 complex parameters, unit-normalised states,
coefficients eliminated by exact least squares): best residual `0.25` from all starts —
exactly the "3 of the 4 amplitudes" approximation, i.e. Gaussian fidelity `3/4`.
`s11_final_search.py` runs the *normalised* pencil formulation C,
`‖(exp∧(aX+bY) − a exp∧X − b exp∧Y)/(1−a−b) − Φ‖²` (with `Φ` scaled to `a_∅ = 1`, so
`‖Φ‖² = 4`): residual `1.000001`, again the one-missing-amplitude solution. **Caveat: only one
LM restart of formulation C completed inside the wall-clock budget I gave it** (each restart
with 116 real parameters and a numerical Jacobian is expensive), so treat C/D as weak
evidence; formulation A (`s04`, 13 restarts, all landing on `0.25`) and the *proof* of Claim 9
are the substantive statements. Re-run `python3 s11_final_search.py 600` for more starts.
(Caveat recorded as dead end #3: the un-normalised formulation B has a spurious solution
branch at `a+b = 1`, where the equation degenerates to `0 = 0`; residuals of `10^{-134}` there
are **not** decompositions. I verified `1−a−b = 2·10^{-17}` at the reported minimiser.)

---

## 6. Obstructions — the precise mathematical wall

Exactly **one** gap separates the above from the full conjecture.

**(O) The `⟨0|s_i⟩ = 0` chart.** Claims 2–9 assume all three Gaussian states have nonzero
vacuum amplitude. This is a dense open condition on `(S_8)³`, but the set of *actual* rank-3
representations is only constructible, not closed, so density does not suffice. I checked
whether one can move into the chart using the stabiliser of `Φ`: computing
`Lie Stab_{so(16,C)}([Φ])` by degree gives `sl(A) ⊕ sl(B)` (dim 30) plus a 12-dimensional piece
`{ξ ∈ Λ²A^* ⊕ Λ²B^*}` acting as `N_+ = −(ξ⌟e_A + ξ⌟e_B)`, total **dim 42**. The orbit of the
vacuum under this group spans only `Λ^{ev}A ⊗ Λ^{ev}B` (64 of 128 dimensions) — e.g. the
Gaussian state `e_1∧e_5` is orthogonal to the whole orbit. **So no single chart change can
cover all cases**, and (O) needs a genuine stratification argument (by the "minimal support"
`S` of each `s_i` — up to `Stab(Φ)` the relevant invariant is the pair
`(|S∩A|, |S∩B|)`, giving a bounded number of strata). I estimate 3–5 pages of extra work; the
degree-0/degree-2 bookkeeping of Claim 2 must be redone in each stratum, and the pencil
structure will not survive unchanged.

I can pin the failure down precisely. Exponentiating the 12-dimensional piece of
`Lie Stab([Φ])` shows that the reachable "vacua" are exactly the **product** Gaussian states
`g = g_A ⊗ g_B` with `g_A ∈ S_4(A)`, `g_B ∈ S_4(B)` (`6+6 = 12` dimensions), possibly composed
with the particle–hole involutions on `A` and on `B`. Splitting
`Λ^{even}C^8 = (Λ^{ev}A⊗Λ^{ev}B) ⊕ (Λ^{od}A⊗Λ^{od}B)`, every such `g` lies in the first
summand, so the spinor pairing `⟨g, s⟩` vanishes identically in `g` for any Gaussian `s`
lying in the second summand (e.g. `s = e_1∧e_5`). **So no change of chart inside `Stab(Φ)` can
reach those states**, and (O) is a genuine, irreducible gap rather than a bookkeeping issue.

**A softer caveat (not a gap).** Claim 4's symbolic verification covers the branch "the `ξ_i` in the
`(Z,Z')` basis are pairwise distinct" (plus the hand-done coincident case). I gave both branches (distinct `ξ_i`, and two coincident `ξ_i`), so I believe this is
complete, but a referee will want the statement proved uniformly (the Cauchy–Binet form `det C = Σ_{i<j}ν_iν_j d_{ij}² e_{ij}` with
`e_{ij} = ξ_iη_j + ξ_jη_i` and `Σ_{i<j}ν_iν_jd_{ij}² = det S = −1` looks like the right
uniform route and I did not finish it).

---

## 7. Verdict

**PARTIAL** (a complete theorem strictly stronger than the published one, but not the
headline).

What is proved, unconditionally and in full:

1. **The pencil lemma (Claim 3).** Any rank-3 Gaussian decomposition of `|M⟩^{⊗2}` in the
   vacuum chart forces the three "Thouless" 2-forms into a **2-dimensional pencil**, carrying
   a distinguished basis with `Z∧Z' = e_A + e_B`. This is the structural statement the authors
   said they lacked ("further results on lower bounds for the Gaussian rank will require new
   techniques"); it reduces an 87-parameter problem on a 28-dimensional variety to `4×4`
   linear algebra.
2. **Complete classification of `{ (Z,Z') ∈ (Λ²C^8)² : Z∧Z' = e_A + e_B }`** (Claims 7, 8):
   the solutions are exactly `Z = ζ_A + ζ_B`, `Z' = t(ζ_A − ζ_B)` with
   `Pf(ζ_A) = 1/(2t) = −Pf(ζ_B)`, an irreducible 11-dimensional family. In particular the
   mixed `A–B` block always vanishes — a fact I would not have guessed and which the numerics
   found first.
3. **The obstruction (Claims 4–6, 9): a clash of two scalars.** The *moment* normalisation
   `m_{30}m_{03} − m_{21}m_{12} = 1`, forced by having exactly three atoms, versus the
   *geometric* identity `m_{30}m_{03} − m_{21}m_{12} = m_{30}m_{03}(1 − 16 Pf(Z)Pf(Z')) = 0`,
   forced by `Z∧Z' = T` together with `Pf(Z)Pf(Z') = 1/16`.
4. **Theorem (Claim 9).** `|M⟩^{⊗2}` has no rank-3 Gaussian decomposition in which all three
   Gaussian states have nonzero vacuum amplitude. This is a Zariski-dense open condition, and
   is a strictly stronger and far more natural restriction than Cudby–Strelchuk's
   `Z_3Z_4`-symmetry restriction (which cuts the 28-dimensional spinor variety down to a
   closed subvariety).

What is **not** in hand: the unconditional headline `χ_G(|M⟩^{⊗2}) = 4`, because of (O). I
show in §6 that (O) cannot be removed by any chart change inside `Stab(Φ)`; it needs a
genuine stratification argument.

I also explicitly flag that the dossier's headline attack (Kruskal averaging) is dead, and
that its kill criterion (a) was never a live risk.

---

## 8. Path to 10 pages

| item | content | difficulty | estimate |
|---|---|---|---|
| §1 | Setup: `exp∧(N)` chart, `Φ = (1+e_A)(1+e_B)`, statement | **done** | 1 p |
| §2 | Pencil lemma (Claims 2–3) incl. the `rank B_T = 12` invariant | **done** | 1.5 p |
| §3 | Moment lemma (Claim 4); a uniform proof via Cauchy–Binet would replace the two-branch argument | easy | 1 p |
| §4 | `I_3` conditions (Claim 6) | **done** | 0.5 p |
| §5 | Classification of `{Z∧Z' = e_A+e_B}` (Claims 7–8) | **done** | 2 p |
| §6 | Main theorem in the vacuum chart (Claim 9) | **done** | 0.5 p |
| §7 | **Removing the chart hypothesis (O)** — stratify by the minimal support of each `s_i`, up to `Stab(Φ)` by `(\|S∩A\|,\|S∩B\|)` | **hard, the only remaining risk** | 2.5–3 p |
| §8 | Corollaries: `χ_G(|M⟩^{⊗2}) = 4`; remarks on `k = 3` and the approximate version | easy | 1 p |

So §§1–6 (≈6.5 pages) are written modulo LaTeX. **Everything hinges on §7.**

**Biggest risk:** §7. If the degenerate-support strata cannot be handled, the publishable
statement is *"`χ_G(|M⟩^{⊗2}) = 4` for all decompositions in which the three Gaussian states
have a common nonvanishing amplitude"* — a strict and substantial improvement over
Cudby–Strelchuk (their restriction is a closed, high-codimension condition on each state;
mine is a dense open one), plus a complete classification of `{Z∧Z' = e_A+e_B}` which is of
independent interest. That is a real QIP-length paper but a weaker abstract. My honest
probability that §7 closes with 2–3 further weeks of work: **~45%**.

**Concrete first move for §7.** For a Gaussian `s` with `⟨0|s⟩ = 0`, let `S` be an even subset
with `s_S ≠ 0`. The transformations fixing `Φ` and permuting the coordinate charts are
`SL(A)×SL(B)`, the swap `A↔B`, and the two full-block particle–hole involutions `PH_A`, `PH_B`
(note: particle–hole on a *proper* subset of `A` does **not** fix `Φ`). Hence the invariant of
`S` is the pair `(p,q) = (|S∩A|,|S∩B|)`, `p+q` even, modulo `p ↦ 4−p`, `q ↦ 4−q` and `(p,q) ↦
(q,p)` — leaving exactly four classes: `(0,0)` (= Claim 9, done), `(1,1)`, `(2,0)`, `(2,2)`.
In each class `s = c·PH_S(exp∧(N))` and the degree-0/degree-2 bookkeeping of Claim 2 becomes a
*shifted* grading, so the pencil lemma must be rederived. The `(1,1)` class is the one where
`s ∈ Λ^{od}A ⊗ Λ^{od}B` and is unreachable from the vacuum chart (§6), so it is the case to
attack first.

**Reusable by-products for the campaign:** the `exp∧`/pencil formalism gives, for free, that
`χ_G(ψ) ≥ 4` for *any* even 8-mode `ψ` with `ψ_∅ ≠ 0`, `ψ_2 = 0` and whose degree-4 part `Ψ_4`
satisfies `Ψ_4 ≠ Z∧Z'` for all `Z,Z'` — a checkable criterion. That may be the fastest route
to other exact Gaussian-rank lower bounds.

---

## 9. Files

```
fermi.py                 Majorana/JW machinery, Pfaffians, the Lambda-criterion
fast8.py                 vectorised n=8 exterior algebra (exp_wedge_vec, wedge_ZZ, wedge3, LZ)
s01_verify_setup.py      conventions: exp∧(N) is Gaussian; f(0,15); Phi = |M>|M>*2
s02_pencil.py            rank B_Omega invariant; joint LM for Z^Z'=T (slow, superseded)
s03_pencil_als.py        alternating least squares for Z^Z'=T
s04_rank3_search.py      global search, formulations A and B (B has the spurious branch)
s05_reduction_check.py   (superseded by s06)
s06_core.py              verification of the moment parametrisation; dim V; Hilbert function
s07_structure.py         structure of 10-12 solutions of Z^Z'=T
s08_decide.py            THE DECISIVE SCRIPT: q|_{I_3} == 0 on every point of V
s09_verify_claims.py     sympy proof of Claim 4; Claim 7; the 4x4 Pfaffian identities; eig(R)
s10_lemma_tests.py       constrained infeasibility tests for the classification lemma
s11_final_search.py      normalised global searches (formulations C and D)
s12_degenerate_stratum.py  direct search of the all-blocks-decomposable stratum
s13_stratum_b.py         stratum (b) in SL(A)xSL(B) normal form -- confirms it is empty
```

Reproduce the decisive facts with:
```
python3 s09_verify_claims.py     # sympy proof of the moment lemma; the 4x4 identities
python3 s08_decide.py            # q|_{I_3} == 0 on 8 independent points of V
python3 s13_stratum_b.py         # stratum (b) is empty
python3 s11_final_search.py 60   # global search finds nothing below residual 1
```
