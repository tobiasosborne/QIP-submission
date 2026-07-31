"""STEP 8 -- the symmetry group of the problem.

Aut := { M in O(Q) : f o M = f },  where Q(x,y)=tr(xy) is the trace form and
f(x)=tr(x^7).  Aut acts on the set of self-dual bases preserving N_Z, N_CZ,
N_CCZ and indeed the whole gate decomposition.  We compute |Aut| exactly by
backtracking: M is an ordered self-dual basis image (beta_i) of a reference
ordered self-dual basis (alpha_i) such that the ANF coefficients agree.

Contains Gal(F_q/F_2) = <Frobenius> of order s.  Question: is it larger?

Run: python3 step8_aut.py [s]
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF2m, trilinear_D, is_self_dual

s = int(sys.argv[1]) if len(sys.argv) > 1 else 10
F = GF2m(s)
q = F.q
tr, mul, f = F.tr, F.mul, F.f7


def any_self_dual_basis():
    basis = []
    good = [x for x in range(1, q) if tr[mul(x, x)] == 1]

    def rec():
        if len(basis) == s:
            return True
        for x in good:
            if all(tr[mul(x, y)] == 0 for y in basis):
                basis.append(x)
                if rec():
                    return True
                basis.pop()
        return False
    assert rec()
    return basis


A = any_self_dual_basis()
print("reference ordered self-dual basis:", A)

# reference ANF coefficients
a1 = [f[A[i]] for i in range(s)]
a2 = {(i, j): f[A[i] ^ A[j]] ^ f[A[i]] ^ f[A[j]] for i, j in itertools.combinations(range(s), 2)}
a3 = {(i, j, k): trilinear_D(F, A[i], A[j], A[k]) for i, j, k in itertools.combinations(range(s), 3)}

count = 0
B = []


def rec(d):
    global count
    if d == s:
        count += 1
        return
    for x in range(1, q):
        if tr[mul(x, x)] != 1 or f[x] != a1[d]:
            continue
        ok = True
        for i in range(d):
            if tr[mul(x, B[i])] != 0:
                ok = False
                break
            if (f[x ^ B[i]] ^ f[x] ^ f[B[i]]) != a2[(i, d)]:
                ok = False
                break
        if not ok:
            continue
        for i, j in itertools.combinations(range(d), 2):
            if trilinear_D(F, B[i], B[j], x) != a3[(i, j, d)]:
                ok = False
                break
        if not ok:
            continue
        B.append(x)
        rec(d + 1)
        B.pop()


rec(0)
print(f"|Aut| = {count}   (Frobenius group has order {s})")
print("Aut / Frobenius index =", count / s)
