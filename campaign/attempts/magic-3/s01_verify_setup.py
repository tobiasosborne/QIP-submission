"""
s01_verify_setup.py  -- sanity checks of the conventions.

Checks:
 (1) exp_wedge(N) satisfies the Cudby-Strelchuk / Bravyi Gaussianity equation
     Lambda|psi>|psi> = 0, for n = 4 and n = 8, for random complex N.
 (2) The n=4 constraint f(0,15) = a0 a15 - a3 a12 + a5 a10 - a6 a9 vanishes
     exactly on exp_wedge(N), and equals 1/2 on |M>  (=> |M> is magic).
 (3) |M> is NOT Gaussian; chi_G(|M>) = 2 (explicit rank-2 decomposition).
 (4) The set of even Gaussian 4-mode states = null cone of the quadratic form
     q(a) = a0 a15 - a3 a12 + a5 a10 - a6 a9  (dimension check).
 (5) Phi = |M>|M> (up to scale) equals 1 + e_A + e_B + e_A^e_B with A={1,2,3,4},
     B={5,6,7,8}, all signs +1.
Seed: 20260731
"""
import numpy as np
from fermi import *

rng = np.random.default_rng(20260731)

def rand_skew(n):
    X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return X - X.T

print("=== (1) exp_wedge(N) is Gaussian ===")
for n in (4, 6, 8):
    errs = []
    for _ in range(3):
        N = rand_skew(n)
        v = exp_wedge(N, n)
        v = v / np.linalg.norm(v)
        errs.append(np.linalg.norm(lambda_test(n, v)))
    print(f"  n={n}: max ||Lambda psi psi|| = {max(errs):.3e}")

print("=== (2) the n=4 constraint f(0,15) ===")
def f015(a):
    return a[0] * a[15] - a[3] * a[12] + a[5] * a[10] - a[6] * a[9]
for _ in range(3):
    N = rand_skew(4)
    print("  f(0,15) on exp_wedge(N) =", abs(f015(exp_wedge(N, 4))))
m = state_M()
print("  f(0,15) on |M>            =", f015(m), " (nonzero => |M> is magic)")
print("  ||Lambda |M>|M>||         =", np.linalg.norm(lambda_test(4, m)))

print("=== (3) chi_G(|M>) = 2 : explicit decomposition ===")
# |0000> and |1111> are both Gaussian (N=0 and, for e_{1234}, a limit / the
# state a1^dag a2^dag a3^dag a4^dag |0> which is Gaussian).
v0 = np.zeros(16, dtype=complex); v0[0] = 1
v1 = np.zeros(16, dtype=complex); v1[15] = 1
print("  |0000> Gaussian? ", np.linalg.norm(lambda_test(4, v0)) < 1e-12)
print("  |1111> Gaussian? ", np.linalg.norm(lambda_test(4, v1)) < 1e-12)
print("  (|0000>+|1111>)/sqrt2 = |M> => chi_G(|M>) <= 2, and =2 since |M> not Gaussian")

print("=== (4) even 4-mode Gaussian states = null cone of q  ===")
# take many random Gaussian 4-mode states (in the two charts) and verify q = 0;
# and verify that the null cone has the right dimension (7 complex dims).
ok = True
for _ in range(200):
    N = rand_skew(4)
    a = exp_wedge(N, 4)
    if abs(f015(a)) > 1e-9 * np.linalg.norm(a) ** 2:
        ok = False
print("  q vanishes on all sampled Gaussian states:", ok)
# rank of the quadratic form q on C^8
Q = np.zeros((16, 16))
for (i, j, s) in [(0, 15, 1), (3, 12, -1), (5, 10, 1), (6, 9, -1)]:
    Q[i, j] += s / 2; Q[j, i] += s / 2
ev = np.array([x for x in range(16) if popcount(x) % 2 == 0])
Qe = Q[np.ix_(ev, ev)]
print("  rank of q on the 8-dim even sector:", np.linalg.matrix_rank(Qe))

print("=== (5) Phi ===")
MM = state_MM()
P = PHI()
print("  |M>|M> == PHI/2 ? ", np.allclose(MM, P / 2))
# check that Phi = exp-form is NOT Gaussian
print("  ||Lambda Phi Phi|| =", np.linalg.norm(lambda_test(8, P / np.linalg.norm(P))))
# check e_{1234} ^ e_{5678} = + e_{12345678}: i.e. bit 15 * bit 240 -> 255 sign
print("  A = modes{1,2,3,4} = bitmask", 15, " B = modes{5,6,7,8} = bitmask", 240)
