"""STEP 20 -- independent Python re-verification of the certificates that the C
programs emit, so that no headline number rests on a single implementation.

Checks, for s = 5..10:
  (1) the maximum totally D-isotropic subspaces found by step16_isotropic.c:
      correct span dimension, and D(a,b,c) = 0 on ALL triples of the span;
  (2) the exhaustive-search witnesses of step15_glexh.c (C_min(5), C_min(6),
      C_min(7)): really bases, with the stated number of degree-3 ANF monomials;
  (3) the 20 minimisers of Theorem 3 in min34_s10.txt: self-dual, N_CCZ = 34.

Run: python3 step20_verify_witnesses.py
"""
import itertools, os
from gf import GF2m, trilinear_D, n_ccz, n_cz, n_z, is_self_dual

ISOTROPIC = {5: [2, 4, 9, 16], 6: [1, 2, 4, 56], 7: [1, 2, 4, 120],
             8: [1, 2, 32, 92, 144], 9: [12, 22, 37, 70, 134, 258],
             10: [1, 8, 36, 66, 130, 258]}
CMIN_WITNESS = {5: ([1, 2, 4, 16, 25], 2), 6: ([3, 5, 8, 17, 40, 51], 2),
                7: ([112, 18, 4, 82, 1, 81, 120], 5)}


def span(vecs):
    out = {0}
    for v in vecs:
        out |= {x ^ v for x in out}
    return out


def rank(vecs):
    piv = []
    for r in vecs:
        for p in piv:
            r = min(r, r ^ p)
        if r:
            piv.append(r); piv.sort(reverse=True)
    return len(piv)


print("(1) totally D-isotropic subspaces (from step16_isotropic.c)")
for s, w in sorted(ISOTROPIC.items()):
    F = GF2m(s)
    el = span(w)
    d = len(el).bit_length() - 1
    bad = sum(1 for a in el for b in el for c in el if trilinear_D(F, a, b, c))
    print(f"   s={s:2d}  dim={d} (claimed {len(w)})  violating triples={bad}  "
          f"kappa={s-d}  {'OK' if d == len(w) and bad == 0 else 'FAIL'}")

print("(2) C_min witnesses (from step15_glexh.c / step12_gl_anneal.c)")
for s, (B, want) in sorted(CMIN_WITNESS.items()):
    F = GF2m(s)
    got = n_ccz(F, B)
    print(f"   s={s:2d}  basis={B}  rank={rank(list(B))}  N_CCZ={got} (claimed {want})  "
          f"{'OK' if got == want and rank(list(B)) == s else 'FAIL'}")

print("(3) the 20 minimisers of Theorem 3")
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "min34_s10.txt")
F = GF2m(10)
rows = [l for l in open(path).read().split("\n") if "|" in l]
ok = 0
for l in rows:
    B = [int(x) for x in l.split("|")[1].split()]
    if is_self_dual(F, B) and n_ccz(F, B) == 34:
        ok += 1
print(f"   {ok}/{len(rows)} rows are self-dual with N_CCZ = 34  "
      f"{'OK' if ok == len(rows) == 20 else 'FAIL'}")
