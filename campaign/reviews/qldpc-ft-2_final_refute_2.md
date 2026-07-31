# Hostile referee report (final round, referee 2 of the final pass) — `qldpc-ft-2`

**Target.** `campaign/attempts/qldpc-ft-2/final.md` — *"Eight CCZ magic states suffice"*,
against Open Question 3 of Wills–Hsieh–Yamasaki, arXiv:2408.07764.

**Ground truth.** `campaign/literature/qldpc-ft/2408.07764/main.tex` (read directly, lines
256–278, 340–420, 985–996, 1440–1500, 2013–2087, 2155–2179),
`campaign/literature/qldpc-ft/2605.18981/main.tex`, plus the full text of arXiv:2602.15285
and the arXiv record of arXiv:2512.21874, both fetched live.

**Method.** I wrote everything from scratch in a clean directory
(`…/scratchpad/f2/`), sharing no code, no field tables and no file with the attempt
directory:

* `ref.py` — my own GF(2^s) arithmetic, trace, `f = tr(x^7)`, `D`, Möbius/ANF transform,
  self-duality test, F_2 rank.
* `enum.c` — my own exhaustive self-dual-basis enumerator, using a **pseudorandomly permuted
  total order on field elements**, so the DFS tree bears no resemblance to a lexicographic
  search.
* `chow.c` / `chowM.c` — my own simulated annealers over `GL_s(F_2)` for the peel/symplectic
  (Chow) cost and for the monomial count.
* `mycert.py` — my own peel + symplectic-Gaussian-elimination decomposer and my own
  1024-dimensional state-vector certifier.
* `iso.c` / `isorand.py` — my own exhaustive and randomised maximum-totally-isotropic
  searches, plus an independent *rank-census* proof of the matching upper bounds.
* `irred.py` — my own Rabin irreducibility test.

I also re-ran the attempt's own scripts and its stochastic searches under **fresh seeds**
(12 new seeds for the Chow search, 6 for the `C_min` search). I read the two earlier hostile
reviews only after all of the above was finished.

**Bottom line.** I could not break any theorem and I could not break any number. Every proof
survives line-by-line reading; every headline figure is reproduced by code I wrote myself;
the 8-`CCZ` certificate verifies at the state-vector level with exactly zero error, and I
produced an *independent* 8-`CCZ` certificate of my own from a different basis found by my
own annealer. The lower bounds (Theorems 10–12, Corollaries 11.1–11.3) are correct and, on
the evidence I could gather, new.

What I *can* fault is four things a QIP referee will hit in the first ten minutes: the
printed certificate's **bit-order legend is inverted** (read as documented, half the
amplitudes are wrong); the **"single most quotable sentence" is self-contradictory as
written**; Theorem 12's induction is **missing one line**; and six of the seven `R_3`
certificates are **mislabelled** as living in "the paper's self-dual basis" when they live in
the power basis. All four are fixable in under an hour. Until they are, I would not put my
name next to it.

---

## 0. Source citations, checked against the tex

| dossier statement | tex | verdict |
|---|---|---|
| `U = U_1^{(7)} = Σ_γ exp[iπ tr(γ^7)]|γ⟩⟨γ|`, "Lemma at line 993, valid for `s ≥ 5`" | `\begin{lemma}\label{gatelemma}` is **exactly** line 993; line 987 states "`p=2` and `s ≥ 5`"; line 994 states the lemma | **exact** |
| self-dual basis `tr(α_iα_j)=δ_{ij}` | line 343 | exact |
| "6 684 672 distinct self-dual bases (Jungnickel–Menezes–Vanstone)" | line 348 quotes 6684672 and cites `jungnickel1990number` Theorem 3 | exact |
| paper's `α_0…α_9`, `α^10 = 1+α^3` | lines 350–366 | I re-transcribed all ten from the tex myself; bitmasks 437, 968, 934, 991, 691, 142, 196, 164, 137, 209; verified self-dual |
| "`1 ≤ C ≤ 120`", "`C = 70` example" | line ~1464 and 1466 | exact |
| decomposition into `C^kZ` is unique (Houshmand et al. Lemma 1) | line 1460 | exact |
| "`C` `|CCZ⟩` states per `|U_s⟩`" | line ~1474 | exact |
| `|U_s⟩ = θ(U)|+⟩^{⊗s}` (lines 1288, 1394) | line 1274 defines `|M⟩`/`|U_s⟩`; line 1390 the `ψ`/`θ` correspondence | exact |
| `ζ = Cn` | lines 2013, 2021, 2051 | exact |
| per-`|M⟩` error rate `≤ C·p_ph` by union bound | line 2052 | **verbatim** |
| `ζ/ξ = Cn/k` | line 2078 | exact |
| `p_th ≥ liminf_n 1/(C·2^{(n/(t+1))h((t+1)/n)})` | line 2067 | exact |
| Open Question 3 text quoted in §5 | line 269 | **verbatim, including the "we may be able to try an exhaustive search" clause** |

Nothing is misquoted. The §5 framing box quotes the question in full including the clause
that is most damaging to the dossier's own novelty story; that is the right thing to do.

**Paper's Appendix reproduced.** I parsed the 100 gate indices out of `main.tex`
(`exampleDecomposition`, lines 2179 ff.) with a regex and compared them against the ANF of
`tr((Σb_iα_i)^7)` computed by my own code from my own transcription of `α_0…α_9`:

```
paper appendix: |Z| 10  |CZ| 20  |CCZ| 70
mine:           |Z| 10  |CZ| 20  |CCZ| 70
Z match: True   CZ match: True   CCZ match: True   (symmetric differences empty)
```

So Theorem 1's identification of the objective is not merely plausible — it reproduces the
source's own printed 100-gate list index for index.

---

## 1. Theorems, line by line

### Theorem 1 (the objective) — **CONFIRMED**

`(Σ b_iα_i)^7 = (Σb_iα_i)(Σb_iα_i)^2(Σb_iα_i)^4` uses `b_i^{2^r} = b_i` for `b_i ∈ F_2` and
F_2-linearity of `x↦x^2, x↦x^4`; reduction mod `b_i^2 = b_i` cannot raise degree; uniqueness
of the `C^kZ` decomposition is the source's own citation. Möbius inversion at `|S| = 3` is
standard. `D(a,a,c) = 0` follows by substitution. The regrouping
`D = tr(a^4bc(b+c)+b^4ca(c+a)+c^4ab(a+b))` and the factored
`tr(abc·[ab(a+b)^2+bc(b+c)^2+ca(c+a)^2])` use `a^3b+ab^3 = ab(a+b)^2` correctly.

*My check.* All four descriptions (7-term Möbius, `Σ_{σ∈S_3} tr(σ_1σ_2^2σ_3^4)`, and both
closed forms) agreed on 400 random triples for **every** `s = 3,…,11`: **0 mismatches**.
The closed form (Z) for `z_{ab}` verified against `D(a,b,x) = tr(z_{ab}x)` on 200 random
pairs × 20 random `x` per `s = 3,…,11`: **0 failures**.

### Theorem 2 (search space) — **CONFIRMED**

Every step of the bilinear-form argument is right: `Q(x,x) = tr(x) = Q(x,1)` gives `e = 1 ≠ 0`
(non-alternating); `#{v : Q(v,v)=1} = 2^{m−1}`; `Q|_{v^⊥}` is alternating iff `e ∈ ⟨v⟩` iff
`v = e`; `Q(e,e) = m mod 2` in an orthonormal basis; the exclusion is correctly **not** applied
at `m = 1` (the "alternating spaces have no orthonormal basis" step needs `m−1 ≥ 1`). Passing
to unordered bases via `/s!` is justified because `N_CCZ` is a sum over unordered triples.

*My check.* `M(s)/s!` from the recursion: 1, 1, 2, 6, 32, 288, 4608, 130560, **6684672** for
`s = 2..10`. My own enumerator's leaf counts: 6, 32, 288, 4608, 130560, **6684672** for
`s = 5..10`. Agrees with the source's own quoted number.

### Theorem 3 (min = 34, exhaustive) — **CONFIRMED, byte for byte**

My `enum.c` (permuted element order, seed 20260731, so an entirely different DFS tree) on
`F_2[α]/(α^{10}+α^3+1)`:

```
s=10 leaves=6684672 nodes=171400946 min=34 count_at_min=20
34:20  38:520  42:7700  46:70590  50:368754  54:1065540  58:1790010
62:1797260  66:1087790  70:397288  74:86770  78:11430  82:940  86:60   total=6684672
```

Identical to the dossier's table in every cell; `max = 86`; 20 minimisers, split
**10 × (6,22,34) + 10 × (7,21,34)** exactly as claimed. Smaller `s`: my run gives min
5, 2, 7, 20, 29 and the `s = 9` histogram
`29:657 33:6789 37:25437 41:44727 45:37117 49:13485 53:2157 57:191` — identical to both
earlier referees' independent runs.

The **printed explicit basis** `136 220 242 421 655 705 749 903 920 958` is in my minimiser
list, is self-dual, has `(N_Z,N_CZ,N_CCZ) = (6,22,34)`, and its printed
`Z_2Z_3Z_4Z_7Z_9Z_{10}` + 22 `CZ` + 34 `CCZ` index sets match my recomputation **to the last
index**. This is now confirmed by three mutually independent implementations (both earlier
referees and me).

Completeness argument (leaf count = `M(10)/10!`, pruning is a necessary condition so the
search can only under-count) is spelled out correctly, including the "can only under-count"
half that the audition omitted.

### Theorem 4 (tensor products) — **CONFIRMED**

`Tr_{L/K_1}(y) = Tr_{K_2/F_2}(y) ∈ F_2` for `y ∈ K_2` uses `gcd(s_1,s_2)=1` correctly; then
transitivity + `K_1`-linearity gives `tr(xy) = Tr_{K_1}(x)Tr_{K_2}(y)`. Reran `step9`:
6 product bases, five with `N_CCZ = 62`, one (built on the normal self-dual basis of `F_32`)
with 70. As claimed.

### Theorem 5 (self-dual normal bases are not optimal) — **CONFIRMED**

My own scan of all 1023 nonzero elements: exactly 4 self-dual normal bases as sets, the
Frobenius orbits of **136, 137, 218, 219**; `N_CCZ = 70` for all four; and the paper's basis
is set-equal to the orbit of 137 (verified). The divisibility argument is right:
`tr(x^{14}) = tr(x^7)` ⇒ `D(a^2,b^2,c^2) = D(a,b,c)` ⇒ the support is `Z_10`-invariant; a
subgroup of order `d` of a regular `Z_10`-action stabilising a 3-set has all orbits of size
`d`, so `d | 3` and `d | 10`, so `d = 1` and every orbit has size 10.

### Theorem 6 (`N_CCZ ≡ s (mod 2)`, all self-dual bases, all `s ≥ 2`) — **CONFIRMED**

I re-derived (a)–(d) independently:

* (a) `tr(xy^2z^4)` is F_2-trilinear, so `Σ_{i,j,l} t_{ijl} = tr(1·1·1) = s mod 2` using
  `Σα_i = 1`. ✓
* (c) `Σ_{j≠i} t_{iij} = tr(u_i(1+α_i)) = tr(u_i^4) + tr((u_iα_i)^4) = tr(α_i^3)+tr(α_i^7)`;
  `Σ_{j≠i} t_{iji} = tr(α_i^5)+tr(α_i^7)`; `Σ_{j≠i} t_{jii} = tr(α_i^6)+tr(α_i^7) =
  tr(α_i^3)+tr(α_i^7)`. Summing, `P = 2Σtr(α_i^3) + Σtr(α_i^5) + 3A ≡ R + A`. ✓
* (d) `R = Σ_i tr(α_i^4α_i) = Σ_i M_{ii}` where `M_{ij} = tr(α_i^4α_j)` is the matrix of
  `Φ: x↦x^4` **because self-duality gives `x = Σ_j tr(xα_j)α_j`**; matrix trace is
  basis-independent; in a normal basis `Φ` is the permutation `r ↦ r+2 mod s`, whose trace is
  `s` if `s|2` and `0` otherwise — `≡ 0 (mod 2)` for all `s ≥ 2`. ✓

*My check.* 25 fresh random self-dual bases at each of `s = 11, 12, 13` (my own sampler,
seed 987654321): **0 violations**. And the essential control: **101 of 200** random *general*
(non-self-dual) full-rank bases at `s = 10` violate `N_CCZ ≡ s (mod 2)`. So self-duality is
genuinely load-bearing and the theorem is not a formal fact, exactly as the dossier says.

### Theorem 7 and Corollary 7.1 — **CONFIRMED**

`Σ_S a_S ≡ Σ_T g(1_T)2^{s−|T|} ≡ g(1,…,1) = f(1) = tr(1) = s (mod 2)`; `a_∅ = 0`; no degree
`≥ 4` terms by Theorem 1. Correct. Corollary 7.1 is Theorem 7 minus Theorem 6.

### Conjecture 1 (mod 4), status "theorem for `5 ≤ s ≤ 10`" — **CONFIRMED as stated**

My exhaustive histograms for `s = 5..10` have every value `≡ s (mod 4)`. The claimed
equivalence is right: `n ≡ (n mod 2) + 2binom(n,2) (mod 4)` (I checked `n = 0..7`), so given
Theorem 6, `N ≡ s (mod 4) ⟺ binom(N,2) ≡ binom(s,2) (mod 2)`. The arithmetic
`6+32+288+4608+130560+6684672 = 6 820 166` is now correct. Fresh samples at `s = 11,12,13`:
0 violations. The "false at `s = 2,3`, true at `s = 4`" caveat is correct
(`N = 0, 1, 4`).

### Theorem 8 (Clifford reframing) — **CONFIRMED**

`α'_i = Σ_j M_{ij}α_j` ⇒ `b = M^Tb'` ⇒ `ψ_{B'}ψ_B^{-1}: |b⟩ ↦ |M^{-T}b⟩` (the audition's
`M^T` slip is fixed); linear permutations of computational basis states are CNOT circuits;
`V|+⟩^{⊗s} = |+⟩^{⊗s}`; hence `|U_s⟩_B = V^†|U_s⟩_{B'}`. Part (c): with `L_1,L_2,L_3`
independent, `V_M^†CCZ_{123}V_M` is diagonal with phase `(−1)^{L_1L_2L_3}`; the residual is
`Z`/`CZ` only; each `CCZ` costs one `|CCZ⟩` by the source's own teleportation gadget. And a
monomial is a product of three independent forms, so `R_3 ≤ C_min`. All correct.

The scope note ("`R_3` is the count in the `CNOT+CZ+Z+CCZ` model, not the magic-state cost
under arbitrary adaptive Clifford circuits") is exactly the right disclaimer and is stated
once, prominently.

### Theorem 9 (`R_3(10) ≤ 8`, certified) — **CONFIRMED** (with a documentation defect, §2 D1)

Three ways:

1. Re-ran `step19_certify_chow.py 10 254 215 634 900 642 384 943 688 878 14`: `r = 8`,
   V1 residual degree 2 (7 `Z`, 26 `CZ`), V2 all triples independent, V3 **max amplitude
   error 0**. The dossier's printed residual `CZ` list is exactly the script's 0-based list
   shifted to 1-based; I checked all 26 pairs.
2. I re-verified the **printed** certificate from `final.md` with my own code, from the
   printed strings, against `g(b) = tr((Σb_iα_i)^7)` in my own transcription of the paper's
   basis: **0 / 1024 mismatching amplitudes** — *under the MSB reading*. Under the reading the
   dossier's own legend prescribes, **512 / 1024** amplitudes are wrong (see D1).
3. **A wholly independent 8-`CCZ` certificate of my own.** My annealer `chow.c` (my move set,
   my seeds) found the basis `822 507 184 224 275 560 678 715 450 869`; my own
   peel + symplectic decomposer `mycert.py` produced 8 triples, all independent, residual ANF
   degree 2, and **0 / 1024 state-vector mismatches** against the paper's `|U_10⟩`.

**Seed stress test.** My annealer reached 8 at `s = 10` from **6 of 6** fresh seeds
(104729·{11..16}) and from 12 further deep runs (1.5 M iterations × 30 restarts each); it
never went below 8. It reproduces 2, 2, 4, 5, 8 at `s = 5,6,7,8,9`, matching the dossier's
row exactly. So `R_3(10) ≤ 8` is robust, and "8" is a stable plateau of this algorithm family
— not a lucky run.

### Theorem 10 (kernel polynomial) — **CONFIRMED**

The derivation of `z_{ab}` by grouping the six `S_3` terms by the slot of `x` and pulling
`x^4, x^2` back through `tr` is correct; the fourth power
`z_{ab}^4 = (a^2b+ab^2) + (a^8b^2+a^2b^8) + (a^{16}b^8+a^8b^{16})` is correct; collecting
powers of `c` gives `Φ_v(c) = v^2c + (v+v^8)c^2 + (v^2+v^{16})c^8 + v^8c^{16}`, F_2-linearised
of 2-degree `2^4` with leading coefficient `v^8 ≠ 0`. `c ∈ ker D_v ⟺ z_{vc} = 0 ⟺ z_{vc}^4 = 0`
(4th power is a bijection). Hence `dim ker ≤ 4`, `rank D_v ≥ s−4`, and `≥ s−3` for odd `s` by
evenness of the rank of an alternating form.

*My check.* `z_{ab}^4 = Φ_a(b)` on 200 random pairs for each `s = 3,…,11`: 0 failures.
Full rank spectrum over **all** `2^s−1` nonzero `v`, computed by my own code:

| `s` | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| spectrum | 2:7 | 0:1,2:14 | 2:15,4:16 | 2:14,4:49 | 4:63,6:64 | 4:21,6:234 | 6:315,8:196 | **6:85,8:938** | 8:1023,10:1024 |

**Identical to the dossier's table in every entry**, and the bound is attained for every
`s ≥ 4`, so Theorem 10 is sharp.

### Theorem 11 and Corollary 11.1 (`C_min(s) ≥ ⌈s(s−4)/6⌉`) — **CONFIRMED**

The proof is short and right: `A^{(i)}_{jk} = D(α_i,α_j,α_k)` is the Gram matrix of `D_{α_i}`
in the basis `B`, so `rank A^{(i)} = r(α_i)`; its diagonal and `i`-th row vanish, so it is the
adjacency matrix of the link graph `G_i`; `rank ≤ #non-isolated vertices ≤ 2m_i`; and
`Σ_i m_i = 3N`. Hence `3N ≥ ½Σ_i r(α_i)`.

*My check.* Independent matroid-greedy computation of `W(s) = min_B Σ_i r(α_i)` (greedy is
provably optimal for minimum-weight matroid bases):

| `s` | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|
| my `W(s)` | 12 | 12 | 28 | 32 | 54 | **60** | 88 |
| `⌈W/6⌉` | 2 | 2 | 5 | 6 | 9 | **10** | 15 |

Identical to the dossier. `C_min(10) ≥ 10` therefore holds two ways. Sanity check on 300
random bases per `s = 7..10`: the inequality `N_CCZ ≥ (1/6)Σr(α_i)` never came within 5 of
being tight, as expected.

### Corollary 11.2 (`C_min(5)=C_min(6)=2`, `C_min(7)=5`) — **CONFIRMED**

I confirm this **without** relying on their 94-million-node branch-and-bound: the lower bounds
2, 2, 5 come from my own `W(s)`, and I verified the witnesses `[1,2,4,16,25]`,
`[3,5,8,17,40,51]`, `[112,18,4,82,1,81,120]` have full rank and `N_CCZ = 2, 2, 5`. The
matching is exact.

### Theorem 12 (`R_3 ≥ κ`) and the `κ(s)` table — **CONFIRMED, with one missing line (D2)**

The dimension bound is right: `b ↦ z_{ab}` is F_2-linear, maps `W` into `W^⊥`, has kernel
`W ∩ ker D_a` of dimension `≤ 4`, so `dim W − 4 ≤ s − dim W`. The substitution induction is
right in substance (see D2 for the missing line).

*My check on `κ(s)` — this is the number I attacked hardest, since `R_3(10) ≥ 4` rests on it.*

* **Exhaustive, my own C search** over all totally-`D`-isotropic subspaces:
  `s = 4,5,6,7` give max dim `3, 4, 4, 4`, i.e. `κ = 1, 1, 2, 3`. Matches the dossier
  (`κ(5)=1, κ(6)=2, κ(7)=3`).
* **An independent proof of the matching upper bounds** that needs no search at all. If
  `dim W = d` and `W` is totally isotropic, then for every nonzero `a ∈ W` the map
  `b ↦ z_{ab}` gives `dim(W ∩ ker D_a) ≥ 2d − s`, hence `rank D_a ≤ 2s − 2d`; so *all*
  `2^d − 1` nonzero elements of `W` must lie in the set of elements of rank `≤ 2s−2d`. Feeding
  in my rank census: at `s = 10`, `d = 7` would need 127 elements of rank `≤ 6`, but there are
  only **85**. Hence **max dim ≤ 6** at `s = 10`, and similarly `≤ 4, 4, 5, 6` at
  `s = 6, 7, 8, 9`.
* **Every claimed witness verified.** `⟨1,8,36,66,130,258⟩` at `s = 10` has dimension 6 and
  **zero** violating triples among all `binom(64,3)` triples of its span; likewise the `s = 8`
  (dim 5), `s = 9` (dim 6) and `s = 11` (dim 6) witnesses.

So `κ(8) = 3`, `κ(9) = 3`, **`κ(10) = 4`** are each established two independent ways, and
`R_3(10) ≥ 4` stands. `R_3(6) = 2` exactly (κ = 2 meets the certified upper bound) also stands.

### Corollary 11.3 (separation `R_3 < C_min`, `s = 7..11`) — **CONFIRMED**

Immediate from the verified upper bounds (`R_3 ≤ 4,5,8,8,12`) and the verified lower bounds
(`C_min ≥ 5,6,9,10,15`). Note for the write-up: arXiv:2602.15285 already exhibits a *generic*
5-variable example where algebraic thickness (5) exceeds CP rank (3), so the *phenomenon* is
known; what is new here is a **proved** separation for a named infinite family, which is a
different and stronger thing. Say so.

### §11 downstream consequences — **CONFIRMED, and slightly under-claimed**

All four dependences are verbatim in the tex (table in §0). Substituting `C = 8` into the
source's own Theorem is legitimate: `C` is a free parameter of their protocol statement (line
2021), and the union bound at line 2052 is over `C` distinct `|CCZ⟩` preparation locations.
Note that in the source's error model the Cliffords are **noiseless** (the local stochastic
model is defined only on "the `ζ` locations of the `CCZ`-state preparation operations", line
917), so the extra CNOT layer costs nothing *within the model*; §11's item-2 single-qudit
argument is a bonus for the noisy-Clifford case and is correct as far as it goes. The dossier
is more cautious here than it needs to be, which is the right direction to err.

---

## 2. Defects

### D1 — **the printed 8-`CCZ` certificate's bit-order legend is inverted** (must fix)

§8.2 says: *"bit `i` (left-to-right, `i = 0,…,9`) is the coefficient of qubit `i+1`."*
The strings are produced by Python's `f"{a1:0{s}b}"`, whose **leftmost** character is bit
`s−1`, i.e. qubit 10. I checked both readings against `g(b)` on all 1024 points:

```
mode=msb (leftmost char = qubit 10):  mismatching amplitudes = 0    / 1024
mode=lsb (leftmost char = qubit 1 , i.e. AS DOCUMENTED): = 512 / 1024
```

The same legend is printed on all seven certificates in `chow_certificates.txt`. Worse, the
residual `Z` and `CZ` lists *in the same code block* use the opposite (1-based, LSB-first)
convention, so the block is internally inconsistent. This is the one hand-checkable object
carrying the headline result; as documented, a referee's hand-check **fails**. Fix the legend
(or reverse the strings) and state the convention once for the whole block.

### D2 — **Theorem 12's induction is missing one line** (must fix)

"Restricting to `W_0` annihilates the first summand, so the cubic part of `f|_{W_0}` is a sum
of `r−1` such products and `R_3(D|_{W_0}) ≤ r−1`." But `R_3` was *defined* (Theorem 8(c)) to
count triples that are **linearly independent**, and a triple independent on `F_2^s` can
become dependent on the hyperplane `W_0`. The patch is one sentence: if
`L_{t1},L_{t2},L_{t3}` span `≤ 2` dimensions on `W_0` then over `F_2` their product has degree
`≤ 2` there (`L^2 = L`, and `L_1L_2(L_1+L_2) = L_1L_2 + L_1L_2 = 0`), so it simply drops out
of the cubic part and the count only decreases. Add it. Separately, the induction runs over
*arbitrary* cubic Boolean functions on arbitrary F_2-spaces while the theorem is stated only
for `f = tr(x^7)`; state it as a lemma for general cubics and then specialise.

### D3 — **the "single most quotable sentence" is self-contradictory as written** (must fix)

> *"No change of basis whatsoever can prepare `|U_10⟩` with fewer than 10 `CCZ` gates, and 8
> suffice."*

The first clause, read as English, asserts that `|U_10⟩` cannot be prepared with fewer than
10 `CCZ` gates; the second clause asserts it can be prepared with 8. The intended reading —
"no change of basis brings the *monomial* `CCZ` count of `θ(U)` below 10, yet 8 `CCZ` gates
interleaved with CNOTs suffice" — is correct and is a genuinely nice line, but this is exactly
the sentence a hostile referee will screenshot. Rewrite it. The same care is needed for the
last sentence of §8.4 ("no choice of basis … can bring the CCZ count of `θ(U)` down to 8"),
which *is* correctly worded because it says "the CCZ count of `θ(U)`".

### D4 — **six of the seven `R_3` certificates are mislabelled** (should fix)

`step19_certify_chow.py` sets `P = PAPER_BASIS` only when `s == 10`; for every other `s` it
uses `P = [1<<i]`, the **power basis** `1, α, …, α^{s−1}`, which is not self-dual and is not
"the paper's basis" (the paper only exhibits one, for `s = 10`). Yet all seven blocks in
`chow_certificates.txt` print *"linear forms as bitmasks over the paper's self-dual basis
alpha_0..alpha_9"*, and for `s ≠ 10` the V3 line certifies
`θ_{power basis}(U)|+⟩^{⊗s}`, not the protocol's `|U_s⟩`. The **numbers are unaffected**,
because `R_3` is invariant under linear substitution — but the dossier never states that
invariance, and §8.3's sentence "*Every `R_3` upper bound in the table carries a certificate
verified end-to-end at the state-vector level*" is therefore only literally true at `s = 10`.
Add one sentence stating the invariance, and fix the printout.

### D5 — changelog numbering is off by one

§1 item 3 reads "Theorem 9 (kernel polynomial) ⇒ Theorem 10 (`C_min(s) ≥ s(s−4)/6`)". In the
body, the kernel polynomial is **Theorem 10**, the bound is **Corollary 11.1**, and Theorem 9
is the 8-`CCZ` upper bound. §12 item 3 uses the body's numbering. Harmonise.

### D6 — the openness sweep's headline number is not evidenced in the artifact

§12 claims "the **complete Semantic Scholar citation list** of arXiv:2408.07764 (49 citing
records, 2024–2026) was pulled fresh and read title-by-title". There is no such dump in
`campaign/attempts/qldpc-ft-2/`. The nearest artifact in the campaign scratchpad
(`cite_2408.07764.json`, timestamped 00:08, i.e. *before* this round) contains **53** records,
one of them dated 2021. **The conclusion nevertheless survives my own check**: I read all 53
titles; none addresses self-dual-basis selection or `CCZ`-count minimisation for this gate,
and the two nearest items are exactly the ones §12 names. But the printed count "49" is not
reproducible from the artifacts, and for a claim of *openness* the evidence file should ship
with the dossier.

*What I did verify live.* **arXiv:2602.15285** exists (Khoruzhii, Gelß, Pokutta, *Tensor
Decomposition for Non-Clifford Gate Minimization*, 17 Feb 2026). I pulled the full text: it
uses "algebraic thickness" (their §4, Basis Change Optimization) and CP rank exactly as §12
describes, has symplectic Gaussian elimination and flip-graph search, and ships
`github.com/khoruzhii/polytof`. Crucially for the novelty claim, **it proves no lower bounds**
— it is a heuristic-search paper. **arXiv:2512.21874** exists (Cervia–Lamm–Liu–Murairi–Zhu,
*Magic State Distillation using Asymptotically Good Codes on Qudits*, 26 Dec 2025) and is
described accurately. So §12's characterisation of the adjacent literature is honest and, in
my judgement, correctly calibrated — including the concession that `polytof`'s flip-graph
search may beat 8. (My own flag-based annealer could not; but my search is in the same family
as theirs, so this is weak evidence.)

### D7 — soft over-claims (fix the wording, not the content)

* §8.2: *"the value 8 was reached from several independent restarts of two separate runs."*
  The logs show **one** successful restart in each run (`restart 8` in `chow_s10.txt`,
  `restart 7` in `chow_s10b.txt`). Two restarts across two runs. My 6-of-6 fresh-seed
  reproduction is the evidence that makes 8 robust; cite that kind of thing instead.
* §10: *"a hard Rabin guard now aborts the C searchers."* Only `step10_bnb.c` and
  `step12_gl_anneal.c` have Rabin; `step15_glexh.c` and `step16_isotropic.c` still use the old
  surrogate guard `t ∉ {0,1}`. No number is affected — I ran my own Rabin test on **every**
  polynomial in every table (`gf.py` `s = 2..14`, `step18` `s = 2..16`) and all are
  irreducible, and I confirmed the discarded `x^{14}+x^5+x^3+1` is indeed reducible — but the
  sentence overstates.
* §13 item 3: *"the tensor-product bases give `Θ(s³)` counts, and so do polynomial bases and
  normal bases up to `s = 18`."* The `step17` data are non-monotone (polynomial basis: 293 at
  `s = 17`, 281 at `s = 18`, 281 at `s = 16`), and `s ≤ 20` cannot distinguish `Θ(s³)` from,
  say, `Θ(s^{2.5})`. Say "empirically well above `s²`" or drop the `Θ`.
* `kappa_s11.txt` prints "`s=11 max isotropic dim = 6 kappa = 5`" as a completed result, while
  §9.3 correctly records only `κ(11) ≤ 5` because the search did not terminate. The dossier's
  statement is the honest one; the artifact contradicts it and should carry a note.
* §10's third "independent confirmation" is *"two from-scratch reimplementations by the
  hostile referees"*. Those artifacts will not exist in a submitted paper. The reproducibility
  story has to stand on the shipped scripts — which it does; I am now a third such
  reimplementation and agree byte for byte. But do not put referees' private code in a
  paper's evidence list.

### D8 — framing: "the literal answer to Open Question 3"

Open Question 3, verbatim, asks two things: *how can we **analytically determine*** the
optimal isomorphism, and *can we **efficiently** identify the optimal solution for general
`s`*. Neither is answered. What is answered is the value of the minimum for `s = 10`, by the
route the authors themselves nominate as the available fallback. §5's framing box says this
plainly and well, and §13 item 5 repeats it — that is exactly right. But the word "literal" in
Result 2's headline and the abstract's "**answer that question exactly**" are one notch
stronger than §5 permits, and a committee reading only the abstract will feel misled when they
reach §5. Suggested wording: *"we determine the quantity Open Question 3 asks about for
`s = 10` — the minimum over all 6 684 672 self-dual bases is 34 — by executing the exhaustive
search the authors themselves nominate; the analytic and general-`s` halves remain open, and
we give evidence (Theorem 5) that the analytic half is hard."*

---

## 3. What I could not break

For the record, these are the attacks I ran that **failed**:

| attack | result |
|---|---|
| independent exhaustive enumeration, permuted DFS order, `s = 5..10` | identical histograms, min 34, 20 minimisers, max 86 |
| independent recomputation of the paper's Appendix from the tex | 10/20/70, all 100 indices match |
| 12 fresh seeds + deep runs on the Chow search at `s = 10` | never below 8; reached 8 from 6/6 fresh seeds |
| 6 fresh seeds on the `C_min` search at `s = 10` | never below 16 |
| my own peel+SGE decomposer + my own state-vector certifier on **my own** basis | 8 factors, residual degree 2, **0/1024** amplitude error |
| independent rank census of `D_v` over all `2^s−1` elements, `s = 3..11` | table reproduced exactly; bound sharp for `s ≥ 4` |
| independent matroid-greedy `W(s)` | 12, 12, 28, 32, 54, 60, 88 — identical |
| independent exhaustive max-isotropic search `s = 4..7` + a census upper-bound proof `s = 6..11` + witness re-verification | `κ = 1,1,2,3,3,3,4` confirmed twice over; `κ(10) = 4` solid |
| Theorem 6 on 75 fresh random self-dual bases at `s = 11,12,13`, and the non-self-dual control | 0 violations; 101/200 violations without self-duality |
| independent Rabin test on every field polynomial in every table | all irreducible; the discarded `polys[14]` confirmed reducible |
| every source citation against `main.tex` | exact, including line 993 and the verbatim OQ3 text |
| existence and content of arXiv:2602.15285 and arXiv:2512.21874 | both real; §12's description of both is accurate; KGP proves no lower bounds |

---

## 4. Verdict table

| claim | verdict |
|---|---|
| Theorem 1 — objective is the cubic ANF part of `tr(x^7)`; closed forms | **CONFIRMED** |
| Theorem 2 — `M(s)/s!` = 6 684 672; `tr(α_i)=1`; `Σα_i=1` | **CONFIRMED** |
| Theorem 3 — `min = 34` (20 minimisers), `max = 86`, full histogram, explicit certificate | **CONFIRMED** (3rd independent reimplementation) |
| Theorem 4 — tensor-product self-dual bases | **CONFIRMED** |
| Theorem 5 — self-dual normal bases are not optimal; `10 | N_CCZ` | **CONFIRMED** |
| Theorem 6 — `N_CCZ ≡ s (mod 2)`, all self-dual bases, all `s ≥ 2` | **CONFIRMED** |
| Theorem 7 / Cor. 7.1 — parity of the total gate count | **CONFIRMED** |
| Conjecture 1 (mod 4) and its equivalent form | **CONFIRMED as stated** (theorem `5 ≤ s ≤ 10`; conjecture beyond) |
| Theorem 8 — Clifford reframing, `R_3 ≤ C_min` | **CONFIRMED** |
| Theorem 9 — `R_3(10) ≤ 8`, certified | **CONFIRMED** (math); **GAP** in the printed legend (D1) |
| Theorem 10 — kernel polynomial, `rank D_v ≥ s−4` / `s−3` | **CONFIRMED**, and sharp |
| Theorem 11 + Cor. 11.1 — `C_min(s) ≥ ⌈s(s−4)/6⌉`, `C_min(10) ≥ 10`, `Ω(s²)` | **CONFIRMED** |
| Cor. 11.2 — `C_min(5)=C_min(6)=2`, `C_min(7)=5` | **CONFIRMED** (independently of their B&B) |
| Theorem 12 — `R_3 ≥ κ`; `dim W ≤ (s+4)/2`; `κ(10)=4` | **GAP** (one missing line, D2); the *statement* and all `κ` values **CONFIRMED** |
| Cor. 11.3 — separation `R_3 < C_min`, `s = 7..11` | **CONFIRMED** |
| §11 — `÷8.75` overhead, `×8.75` threshold lower bound | **CONFIRMED** against the tex |
| §12 — openness of OQ3; adjacent-literature calibration | **CONFIRMED** (conclusion); **GAP** in the shipped evidence (D6) |
| Headline / abstract framing | **GAP** — D1, D3, D8 must be fixed |

---

## 5. Should this be submitted?

**Not as it stands — but the distance to "yes" is about an hour of editing, not any new
mathematics.**

The substance is strong, and stronger than I expected going in. The exhaustive `34` is
certified beyond reasonable doubt by three independent implementations. The `8` is real: I
built my own certificate for it from my own search. And the lower bounds — Theorem 10's
kernel polynomial, Theorem 11's link-graph counting, and the resulting
`C_min(s) = Ω(s²)` with matching exact values at `s = 5,6,7` — are correct, clean, and the
part of this dossier that a QIP audience will actually want. The dossier is also unusually
honest about its own limits: §12 concedes the framework is not new, §13 lists seven real
limitations, and §5 quotes the clause of Open Question 3 that most undercuts its own novelty
story. That is the behaviour of a document one can trust.

Blocking items, in order:

1. **D1** — fix the inverted bit-order legend on the 8-`CCZ` certificate (and on all seven in
   `chow_certificates.txt`). This is the paper's central hand-checkable object and it
   currently cannot be checked as documented.
2. **D3** — rewrite the "most quotable sentence". As written it is self-contradictory, and it
   is the sentence most likely to be quoted back at the authors.
3. **D2** — add the missing line to Theorem 12's induction and restate it as a lemma for
   general cubic forms.
4. **D4** — state the linear-substitution invariance of `R_3`, and fix the `s ≠ 10`
   certificate labels.
5. **D8** — soften "the literal answer to Open Question 3" / "answer that question exactly" to
   match what §5 already says correctly.
6. **D5, D6, D7** — cosmetic, but D6 (ship the citation dump) matters for an openness claim.

With those six done I would be comfortable seeing this go out. Without D1 and D3 I would not.
