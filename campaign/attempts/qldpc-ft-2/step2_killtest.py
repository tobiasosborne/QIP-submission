"""STEP 2 -- KILL TESTS.

(b) Is N_CCZ(B) independent of the self-dual basis B?  (If yes the open
    question is vacuous.)  We sample random self-dual bases of F_1024 and
    histogram N_CCZ.

(a) How big is the search space?  We compute the exact number of *unordered*
    self-dual bases of F_{2^s}/F_2 from the recursion derived in the writeup
    and cross-check it against the paper's quoted 6 684 672 for s = 10, and
    against a brute-force enumeration for small s.

seed = 20260731 (fixed).
"""
import random, itertools, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF2m, trilinear_D, n_ccz, n_cz, n_z, is_self_dual

random.seed(20260731)


def random_self_dual_basis(F, rng):
    """uniform-ish random self-dual basis by randomized backtracking."""
    s, q = F.s, F.q
    tr, mul = F.tr, F.mul
    basis = []

    def cands(basis):
        out = []
        for x in range(1, q):
            if tr[mul(x, x)] != 1:
                continue
            if all(tr[mul(x, y)] == 0 for y in basis):
                out.append(x)
        return out

    def rec(basis):
        if len(basis) == s:
            return list(basis)
        c = cands(basis)
        rng.shuffle(c)
        for x in c:
            basis.append(x)
            r = rec(basis)
            if r is not None:
                return r
            basis.pop()
        return None

    return rec([])


def count_self_dual_unordered(s):
    """N_ordered(s) = prod over levels; unordered = N_ordered / s!.
       level n contributes 2^{n-1}   if n even
                           2^{n-1}-1 if n odd and n>1
                           1         if n == 1"""
    N = 1
    for n in range(1, s + 1):
        if n == 1:
            f = 1
        elif n % 2 == 0:
            f = 2 ** (n - 1)
        else:
            f = 2 ** (n - 1) - 1
        N *= f
    import math
    return N, N // math.factorial(s), N % math.factorial(s)


def brute_count(F):
    """brute-force count of unordered self-dual bases (small s only)."""
    s, q = F.s, F.q
    tr, mul = F.tr, F.mul
    good = [x for x in range(1, q) if tr[mul(x, x)] == 1]
    cnt = 0
    def rec(basis, start):
        nonlocal cnt
        if len(basis) == s:
            cnt += 1
            return
        for x in good:
            if x <= (basis[-1] if basis else 0):
                continue
            if all(tr[mul(x, y)] == 0 for y in basis):
                basis.append(x)
                rec(basis, 0)
                basis.pop()
    rec([], 0)
    return cnt


print("=== (a) search-space size ===")
for s in range(2, 11):
    tot, un, rem = count_self_dual_unordered(s)
    print(f"  s={s:2d}  ordered={tot:>16d}  unordered={un:>12d}  (remainder {rem})")
print("  paper quotes 6684672 unordered self-dual bases for s=10.")

print("\n  brute-force cross-check of the count for small s:")
for s in [2, 3, 4, 5, 6, 7]:
    Fs = GF2m(s)
    b = brute_count(Fs)
    _, un, _ = count_self_dual_unordered(s)
    print(f"    s={s}: brute={b:8d}  formula={un:8d}  {'OK' if b == un else 'MISMATCH'}")

print("\n=== (b) basis dependence of N_CCZ for s=10 ===")
F = GF2m(10)
hist = collections.Counter()
hist_cz = collections.Counter()
hist_z = collections.Counter()
best, best_b = 10 ** 9, None
NS = 300
for t in range(NS):
    B = random_self_dual_basis(F, random)
    assert is_self_dual(F, B)
    v = n_ccz(F, B)
    hist[v] += 1
    hist_cz[n_cz(F, B)] += 1
    hist_z[n_z(F, B)] += 1
    if v < best:
        best, best_b = v, list(B)
print(f"  {NS} random self-dual bases of F_1024")
print("  N_CCZ histogram:", dict(sorted(hist.items())))
print("  N_CZ  histogram:", dict(sorted(hist_cz.items())))
print("  N_Z   histogram:", dict(sorted(hist_z.items())))
print("  min N_CCZ seen  :", best, "at basis", best_b)
print("  => N_CCZ is basis-DEPENDENT" if len(hist) > 1 else "  => N_CCZ is CONSTANT (problem vacuous)")
