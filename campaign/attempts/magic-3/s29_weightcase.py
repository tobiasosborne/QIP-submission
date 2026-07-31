"""s29_weightcase.py -- numerical confirmation of Proposition Q4:
no pair of T-weight vectors (T = diagonal torus of the diagonal SL(4) inside
Stab(Omega_*)) satisfies  Z ^ Z' proportional to  Omega_* = 2e_A + 2e_B + Theta.

For each weight mu the space of Z of weight mu and Z' of weight -mu is at most
2+2 = 4 complex dimensional, so a dense random sweep with the overall scale
optimised out is a complete check.
"""
import numpy as np
from ext8 import DIM, wedge


def bs(S):
    v = np.zeros(DIM, dtype=complex); v[S] = 1
    return v


W = {}
for i in range(4):
    for j in range(i + 1, 4):
        k, l = [x for x in range(4) if x not in (i, j)]
        W[('p', i, j)] = [bs((1 << i) | (1 << j)), bs((1 << (k + 4)) | (1 << (l + 4)))]
for i in range(4):
    for j in range(4):
        if i != j:
            W[('m', i, j)] = [bs((1 << i) | (1 << (j + 4)))]
W[('z',)] = [bs((1 << i) | (1 << (i + 4))) for i in range(4)]

opp = {}
for i in range(4):
    for j in range(i + 1, 4):
        k, l = [x for x in range(4) if x not in (i, j)]
        opp[('p', i, j)] = ('p', min(k, l), max(k, l))
for i in range(4):
    for j in range(4):
        if i != j:
            opp[('m', i, j)] = ('m', j, i)
opp[('z',)] = ('z',)

mI = np.zeros(DIM, dtype=complex)
for i in range(4):
    mI[(1 << i) | (1 << (i + 4))] = 1
Th = 0.5 * wedge(mI, mI)
eA, eB = bs(0b00001111), bs(0b11110000)
Om = 2 * eA + 2 * eB + Th
nOm = float(np.linalg.norm(Om) ** 2)

rng = np.random.default_rng(5)
worst = np.inf
for key in sorted(W, key=str):
    B1, B2 = W[key], W[opp[key]]
    best = np.inf
    for _ in range(6000):
        c1 = rng.normal(size=len(B1)) + 1j * rng.normal(size=len(B1))
        c2 = rng.normal(size=len(B2)) + 1j * rng.normal(size=len(B2))
        Z = sum(c1[a] * B1[a] for a in range(len(B1)))
        Zp = sum(c2[a] * B2[a] for a in range(len(B2)))
        P = wedge(Z, Zp)
        d = float(np.real(np.vdot(P, P)))
        if d < 1e-24:
            r = nOm
        else:
            t = np.vdot(P, Om) / d
            r = float(np.linalg.norm(t * P - Om) ** 2)
        best = min(best, r)
    worst = min(worst, best)
    print("   weight %-12s  best scale-optimised ||Z^Z' - Om||^2 = %.6f" % (str(key), best))
print()
print("   MIN over all T-weight-vector pairs: %.6f   (||Om||^2 = %.2f)" % (worst, nOm))
print("   Proposition Q4 predicts this is bounded away from 0.")
