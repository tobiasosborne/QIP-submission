#!/usr/bin/env python3
"""(a) Kwapien row at scale 16; (b) the Metropolis c^2 blow-up (Open Problem 1);
(c) the H^infty discriminating test for the Pick characterisation."""
import numpy as np
from mpmath import mp, mpf, matrix, eig, sqrt as msqrt, exp as mexp

# ------------------------------------------------------------------ (a)
class Mult:
    def __init__(self, E):
        nu = E[:, None] - E[None, :]
        ea = np.exp(-np.abs(nu) / 2)
        self.fminus = np.where(nu >= 0, ea, 1.0) / (1.0 + ea)
        ay = np.abs(nu) / 4.0
        self.fc = np.exp(-ay) / (1.0 + np.exp(-2.0 * ay))
        self.fS = 0.5 * np.tanh(nu / 4.0)

def n2(M):
    return float(np.sqrt(np.max(np.linalg.eigvalsh(M.conj().T @ M))))

print("Kwapien-Pelczynski witness, d = 1025")
m = 512
d = 2 * m + 1
k = np.arange(-m, m + 1, dtype=float)
idx = np.arange(d)
with np.errstate(divide="ignore", invalid="ignore"):
    A = 1.0 / (idx[:, None] - idx[None, :])
A[~np.isfinite(A)] = 0.0
A = A.astype(complex)
nA = n2(A); nA2 = nA ** 2
print("  ||A|| =", nA, " (GCDK: <= pi)")
for scale in (0.25, 1.0, 4.0, 16.0):
    mu = Mult(scale * k)
    B = mu.fminus * A
    D = B.conj().T @ B
    G = mu.fc * D
    SA = mu.fS * A
    comm = SA @ A - A @ SA
    print(f"  scale {scale:5.2f}: ||S^-A||/||A|| = {n2(B)/nA:.4f}   ||D||/||A^dA|| = {n2(D)/nA2:.4f}"
          f"   comm = {n2(comm)/nA2:.4f}   target = {n2(G)/nA2:.4f}")

# ------------------------------------------------------------------ (b)
print("\nOpen Problem 1: c^2 = sup ||Gamma^{-1/2} diag(m) Gamma diag(m) Gamma^{-1/2}||")
mp.dps = 300

def c2_value(nodes, mfun):
    n = len(nodes)
    G = matrix(n, n)
    for i in range(n):
        for j in range(n):
            G[i, j] = 2 * msqrt(nodes[i] * nodes[j]) / (nodes[i] + nodes[j])
    mm = [mfun(x) for x in nodes]
    M = matrix(n, n)
    for i in range(n):
        for j in range(n):
            M[i, j] = mm[i] * G[i, j] * mm[j]
    # generalised eigenvalues of M v = t G v  ==  ||G^{-1/2} M G^{-1/2}||
    L = mp.cholesky(G)
    Li = mp.inverse(L)
    S = Li * M * Li.T
    ev = mp.eigsy(S, eigvals_only=True)
    return max(abs(e) for e in ev)

lam = mpf(1)
for n in (4, 8, 12, 16, 24, 32):
    nodes = [mexp(mpf(-2) + mpf(4) * i / (n - 1)) for i in range(n)]
    cM = c2_value(nodes, lambda x: min(mpf(1), x / lam))
    cG = c2_value(nodes, lambda x: x / (x + lam))
    print(f"  n = {n:3d}:  Metropolis c^2 = {mp.nstr(cM, 6):>14}    Glauber control = {mp.nstr(cG, 8)}")

# ------------------------------------------------------------------ (c)
print("\nPick characterisation: discriminating test in the disc coordinate")
mp.dps = 30
rng = np.random.default_rng(20260801)

def pick_min_eig(psi, trials=4000, dim=4):
    worst = 0.0
    for _ in range(trials):
        w = rng.uniform(-0.999, 0.999, dim)
        G = np.sqrt(np.outer(1 - w**2, 1 - w**2)) / (1 - np.outer(w, w))
        p = psi(w)
        P = (1 - np.outer(p, p)) * G
        worst = min(worst, float(np.min(np.linalg.eigvalsh(P))))
    return worst

for name, psi in (("Glauber (1+w)/2", lambda w: (1 + w) / 2),
                  ("w", lambda w: w),
                  ("w^2", lambda w: w**2),
                  ("Blaschke (w-0.3)/(1-0.3w)", lambda w: (w - 0.3) / (1 - 0.3 * w)),
                  ("1 - w^2  (sup 1 on (-1,1), H-inf norm 2)", lambda w: 1 - w**2),
                  ("(1 - w^2)/2", lambda w: (1 - w**2) / 2),
                  ("1.02(1+w)/2", lambda w: 1.02 * (1 + w) / 2),
                  ("Metropolis min(1,(1+w)/(1-w))", lambda w: np.minimum(1, (1 + w) / (1 - w)))):
    print(f"  {name:45s} min lambda_min = {pick_min_eig(psi):.4f}")
