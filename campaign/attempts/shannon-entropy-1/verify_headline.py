"""
Final, self-contained verification of the two headline numerical claims.

(1) COUNTEREXAMPLE.  d = 4, delta = 1/1000.  Explicit diagonal (classical) states
    rho, sigma on C^4 (x) C^4 with T(rho,sigma) = delta and
        I(A:B)_rho - I(A:B)_sigma  >  h2(delta) + delta*log(d^2-1) = g_{16}(delta).
    Computed in exact rational arithmetic (Fraction) fed to 80-digit mpmath logs,
    and independently in numpy float64.

(2) SHARPNESS of the fixed-marginal theorem.  d = 3, several delta: the pair
    sigma = Phi (maximally entangled), rho = (1-t)Phi + t/(d^2-1)(1 - Phi)
    has T = t = min(delta, 1-1/d^2), equal marginals, and
        I_sigma - I_rho = h2(t) + t*log(d^2-1) = g_{d^2}(delta).
"""
from fractions import Fraction as F
from mpmath import mp, mpf, log as mlog
import numpy as np
from scipy.linalg import eigh

mp.dps = 80


def H_exact(vals):
    s = mpf(0)
    for v in vals:
        if v > 0:
            x = mpf(v.numerator) / mpf(v.denominator)
            s -= x * mlog(x)
    return s


def MI_exact(cells, d):
    rows = [F(0)] * d
    cols = [F(0)] * d
    for (i, j), v in cells.items():
        rows[i] += v
        cols[j] += v
    return H_exact(rows) + H_exact(cols) - H_exact(list(cells.values()))


def counterexample(d, delta):
    """delta a Fraction.  Returns (cells_rho, cells_sigma)."""
    a = (1 - delta) / (d - 1)
    m = d * (d - 1)
    b = delta / m
    P = {(0, 0): delta}
    Q = {}
    for i in range(1, d):
        P[(i, i)] = a
        Q[(i, i)] = a
    for i in range(d):
        for j in range(d):
            if i != j:
                Q[(i, j)] = b
    return P, Q


def tv_exact(P, Q, d):
    tot = F(0)
    for i in range(d):
        for j in range(d):
            tot += abs(P.get((i, j), F(0)) - Q.get((i, j), F(0)))
    return tot / 2


def h2m(t):
    return -t * mlog(t) - (1 - t) * mlog(1 - t)


def gKm(delta, K):
    if delta <= 1 - mpf(1) / K:
        return h2m(delta) + delta * mlog(K - 1)
    return mlog(K)


# --------- numpy cross-check ----------
def MI_np(M):
    def Hf(p):
        p = p[p > 0]
        return float(-np.sum(p * np.log(p)))
    return Hf(M.sum(1)) + Hf(M.sum(0)) - Hf(M.ravel())


print('=== (1) COUNTEREXAMPLE ===')
for d, den in [(4, 1000), (3, 1000), (5, 200), (3, 200)]:
    delta = F(1, den)
    P, Q = counterexample(d, delta)
    assert sum(P.values()) == 1 and sum(Q.values()) == 1
    tv = tv_exact(P, Q, d)
    dm = mpf(delta.numerator) / mpf(delta.denominator)
    val = MI_exact(P, d) - MI_exact(Q, d)
    g = gKm(dm, d * d)
    Pn = np.zeros((d, d)); Qn = np.zeros((d, d))
    for k, v in P.items(): Pn[k] = float(v)
    for k, v in Q.items(): Qn[k] = float(v)
    val_np = MI_np(Pn) - MI_np(Qn)
    print(f'd={d}, delta=1/{den}:  T(rho,sigma)={tv} (exact)')
    print(f'   Delta I  = {mp.nstr(val, 15)}   (numpy: {val_np:.15f})')
    print(f'   g_(d^2)  = {mp.nstr(g, 15)}')
    print(f'   excess   = {mp.nstr(val - g, 8)}   -> {"VIOLATION" if val > g else "no violation"}')

print()
print('=== (2) sharpness of the fixed-marginal bound (quantum, d=3) ===')
d = 3
for delta in [0.05, 0.2, 0.5, 0.888]:
    t = min(delta, 1 - 1.0 / d ** 2)
    n = d * d
    v = np.zeros(n);
    for i in range(d): v[i * d + i] = 1 / np.sqrt(d)
    Phi = np.outer(v, v)
    rho = (1 - t) * Phi + t / (d * d - 1) * (np.eye(n) - Phi)

    def vn(x):
        w = eigh(x, eigvals_only=True); w = w[w > 1e-14]
        return float(-np.sum(w * np.log(w)))

    def mi(x):
        r = x.reshape(d, d, d, d)
        return vn(np.einsum('ibjb->ij', r)) + vn(np.einsum('aiaj->ij', r)) - vn(x)

    T = 0.5 * np.abs(eigh(Phi - rho, eigvals_only=True)).sum()
    h2 = 0.0 if t in (0, 1) else -t * np.log(t) - (1 - t) * np.log(1 - t)
    g = h2 + t * np.log(d * d - 1) if delta <= 1 - 1.0 / d ** 2 else 2 * np.log(d)
    print(f'delta={delta}:  T={T:.10f}   I_Phi - I_rho = {mi(Phi)-mi(rho):.12f}   g_(d^2)={g:.12f}')
