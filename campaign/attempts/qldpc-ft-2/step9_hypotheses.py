"""STEP 9 -- structural hypotheses about the 20 optimal bases of F_1024.

H1: is some minimiser a scalar multiple of a Frobenius-stable set,
    B = theta * {beta^{2^i}} ?
H2: is some minimiser a tensor-product basis  {u_i w_j}  with (u_i) a self-dual
    basis of F_4/F_2 and (w_j) a self-dual basis of F_32/F_2?
    (Such products are always self-dual - proved in the writeup.)
H3: what N_CCZ do all tensor-product bases give?
H4: what N_CCZ do all self-dual NORMAL bases give?  (already: 70)
"""
import sys, os, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF2m, n_ccz, n_cz, n_z, is_self_dual

F = GF2m(10)
q = 1024
here = os.path.dirname(os.path.abspath(__file__))
mins = []
for line in open(os.path.join(here, "min34_s10.txt")):
    lhs, rhs = line.split("|")
    mins.append(tuple(sorted(map(int, rhs.split()))))

def frob_set(B):
    return tuple(sorted(F.mul(x, x) for x in B))

# ---- H1
print("H1: minimiser = theta * (Frobenius-stable set)?")
hits = 0
for B in mins:
    for th in range(1, q):
        C = tuple(sorted(F.mul(th, x) for x in B))
        if frob_set(C) == C:
            hits += 1
            print("   yes:", B, "theta =", th)
            break
print("   hits:", hits, "/", len(mins))

# ---- subfields
F32 = [x for x in range(q) if F.pow(x, 32) == x]
F4 = [x for x in range(q) if F.pow(x, 4) == x]
print("\n|F_32| =", len(F32), " |F_4| =", len(F4))

def selfdual_bases_of_subfield(elts, m):
    """all unordered self-dual bases of the subfield F_{2^m} w.r.t. the
    ABSOLUTE trace of F_1024 restricted (= trace of the subfield times [F:K]?);
    we instead use the subfield's own absolute trace, computed directly."""
    def subtr(x):
        t = 0
        y = x
        for _ in range(m):
            t ^= y
            y = F.mul(y, y)
        return t
    good = [x for x in elts if x and subtr(F.mul(x, x)) == 1]
    out = []
    def rec(b, start):
        if len(b) == m:
            out.append(tuple(b))
            return
        for x in good:
            if x <= (b[-1] if b else 0):
                continue
            if all(subtr(F.mul(x, y)) == 0 for y in b):
                b.append(x); rec(b, 0); b.pop()
    rec([], 0)
    return out

sd4 = selfdual_bases_of_subfield(F4, 2)
sd32 = selfdual_bases_of_subfield(F32, 5)
print("self-dual bases of F_4/F_2 :", sd4)
print("self-dual bases of F_32/F_2:", len(sd32))

print("\nH2/H3: tensor-product bases {u_i w_j}")
prods = []
for U in sd4:
    for Wb in sd32:
        B = tuple(sorted(F.mul(u, w) for u in U for w in Wb))
        assert len(set(B)) == 10
        sd = is_self_dual(F, list(B))
        prods.append((B, sd, n_z(F, list(B)), n_cz(F, list(B)), n_ccz(F, list(B))))
for B, sd, a, b, c in prods:
    print(f"   self-dual={sd}  (N_Z,N_CZ,N_CCZ)=({a},{b},{c})  B={B}")
pset = set(p[0] for p in prods)
print("   any product basis among the 20 minimisers?", bool(pset & set(mins)))

# ---- H5: how does the paper's basis / normal bases sit?
print("\nfull distribution recap (from exhaustive search): min 34 (20 bases), "
      "normal bases 70, max 86.")
