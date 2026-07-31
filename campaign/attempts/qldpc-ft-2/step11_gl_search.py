"""STEP 11 -- how low can the CCZ count go if we allow ANY basis (i.e. any
CNOT/Clifford conjugation), not just self-dual ones?

Rationale (see audition.md, Claim 5): two self-dual bases differ by an
orthogonal matrix M in O_s(F_2); the induced relabelling of computational basis
states of (C^2)^{ot s} is the CNOT circuit implementing M, a Clifford.  More
generally ANY invertible M in GL_s(F_2) gives a CNOT circuit, so the number of
|CCZ> states actually needed to prepare |U_s> = theta(U)|+>^{ot s} is at most
    min_{M in GL_s(F_2)} #{degree-3 ANF monomials of f7 o M}.
This is <= the self-dual minimum.  We hill-climb over GL_s(F_2).

Fixes applied in the deep-solve round (both defects found by refuter 1):
  * the seed is now 31415926, genuinely DIFFERENT from step12's default 20260731;
  * hill() now tracks the BEST value seen inside each anneal, not the value the
    walk happens to end on (the old version could only over-state the minimum);
  * the output is written to gl_s10_step11.txt so the run is evidenced.

seed = 31415926
"""
import random, sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF2m, trilinear_D, is_self_dual

random.seed(31415926)


def ccz_count(F, basis):
    return sum(trilinear_D(F, basis[i], basis[j], basis[k])
               for i, j, k in itertools.combinations(range(len(basis)), 3))


def all_counts(F, basis):
    s = len(basis)
    f = F.f7
    n1 = sum(f[a] for a in basis)
    n2 = sum(f[basis[i] ^ basis[j]] ^ f[basis[i]] ^ f[basis[j]]
             for i, j in itertools.combinations(range(s), 2))
    return n1, n2, ccz_count(F, basis)


def rank_ok(basis, s):
    rows = list(basis)
    piv = []
    for r in rows:
        for p in piv:
            r = min(r, r ^ p)
        if r:
            piv.append(r)
            piv.sort(reverse=True)
    return len(piv) == s


def hill(F, restarts=40, iters=4000):
    s = F.s
    best_all, best_b = 10 ** 9, None
    for _ in range(restarts):
        # random invertible basis
        while True:
            B = [random.randrange(1, F.q) for _ in range(s)]
            if rank_ok(B, s):
                break
        cur = ccz_count(F, B)
        run_best, run_best_b = cur, list(B)
        T = 1.5
        for it in range(iters):
            i, j = random.sample(range(s), 2)
            old = B[i]
            B[i] = B[i] ^ B[j]
            if not rank_ok(B, s):
                B[i] = old
                continue
            new = ccz_count(F, B)
            if new <= cur or random.random() < pow(2.718, -(new - cur) / max(T, 1e-9)):
                cur = new
            else:
                B[i] = old
            if cur < run_best:
                run_best, run_best_b = cur, list(B)
            T *= 0.999
        if run_best < best_all:
            best_all, best_b = run_best, list(run_best_b)
    return best_all, best_b


if __name__ == "__main__":
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "gl_step11_out.txt"), "w")
    for s in [8, 9, 10]:
        F = GF2m(s)
        v, B = hill(F)
        lines = [
            f"s={s}: best CCZ-monomial count over GL_{s}(F_2) found = {v}   "
            f"(self-dual minimum = { {5:5,6:2,7:7,8:20,9:29,10:34}.get(s,'?') })",
            f"     basis: {B}  (N_Z,N_CZ,N_CCZ) = {all_counts(F, B)}  "
            f"self-dual? {is_self_dual(F, B)}",
        ]
        for L in lines:
            print(L)
            out.write(L + "\n")
    out.close()
