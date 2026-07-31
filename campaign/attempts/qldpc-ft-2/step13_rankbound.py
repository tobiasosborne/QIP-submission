"""STEP 13 -- rigorous lower bound on C_min(s) = min over ALL bases B of F_{2^s}/F_2
of the number of degree-3 ANF monomials of f(x)=tr(x^7) in basis B.

Method (see final.md, Theorem "contraction-rank lower bound"):
  For v in F_{2^s} let D_v(b,c) := D(v,b,c), an alternating F_2-bilinear form on
  F_{2^s}; put r(v) := rank D_v (always even, and r(v) <= s-1 since v in ker D_v).
  For any basis B = (a_0..a_{s-1}) the matrix of D_{a_i} in the basis B is the
  adjacency matrix of the "link" graph  G_i = { {j,k} : D(a_i,a_j,a_k)=1 },
  so  #edges(G_i) >= r(a_i)/2, and  sum_i #edges(G_i) = 3 N_CCZ(B).  Hence
        N_CCZ(B) >= (1/6) sum_i r(a_i) >= (1/6) W(s),
  W(s) := minimum weight of an F_2-basis of F_{2^s} for the weight function r(.).
  W(s) is computed EXACTLY by the matroid greedy algorithm.

Outputs: rank spectrum of r(.), W(s), the resulting certified lower bound,
and the per-basis check for the known certificates.

Run: python3 step13_rankbound.py [smax]
"""
import sys, itertools
from gf import GF2m, trilinear_D, n_ccz

def rank_f2(rows, s):
    piv = []
    rk = 0
    for r in rows:
        for p in piv:
            r = min(r, r ^ p)
        if r:
            piv.append(r)
            rk += 1
    return rk

def contraction_ranks(F):
    """r(v) = rank of the alternating form (b,c) -> D(v,b,c), for every v."""
    s = F.s
    q = F.q
    E = [1 << i for i in range(s)]          # any basis works for the rank
    # precompute D(v, e_i, e_j) fast via the 7-term Moebius formula
    f = F.f7
    ranks = [0] * q
    for v in range(1, q):
        rows = []
        for i in range(s):
            a = E[i]
            row = 0
            for j in range(s):
                b = E[j]
                d = (f[v ^ a ^ b] ^ f[v ^ a] ^ f[v ^ b] ^ f[a ^ b]
                     ^ f[v] ^ f[a] ^ f[b])
                row |= d << j
            rows.append(row)
        ranks[v] = rank_f2(rows, s)
    return ranks

def greedy_min_weight_basis(ranks, s, q):
    """matroid greedy: minimum-weight basis of F_2^s for weights ranks[v]."""
    order = sorted(range(1, q), key=lambda v: ranks[v])
    piv = []
    chosen = []
    for v in order:
        r = v
        for p in piv:
            r = min(r, r ^ p)
        if r:
            piv.append(r)
            chosen.append(v)
            if len(chosen) == s:
                break
    assert len(chosen) == s
    return chosen, sum(ranks[v] for v in chosen)

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    print("s | rank spectrum r(v) (value:count) | W(s) | lower bound ceil(W/6)")
    results = {}
    for s in range(5, smax + 1):
        F = GF2m(s)
        ranks = contraction_ranks(F)
        spec = {}
        for v in range(1, F.q):
            spec[ranks[v]] = spec.get(ranks[v], 0) + 1
        chosen, W = greedy_min_weight_basis(ranks, s, F.q)
        lb = -(-W // 6)
        results[s] = (spec, W, lb, chosen)
        print(f"s={s:2d} | " + " ".join(f"{k}:{spec[k]}" for k in sorted(spec))
              + f" | W={W} | LB={lb}")
    print()
    print("min-weight bases (certificates for W(s)):")
    for s in sorted(results):
        spec, W, lb, chosen = results[s]
        F = GF2m(s)
        ranks_chosen = [None]
        print(f"  s={s}: {chosen}  N_CCZ of this basis = {n_ccz(F, chosen)}")
    return results

if __name__ == "__main__":
    main()
