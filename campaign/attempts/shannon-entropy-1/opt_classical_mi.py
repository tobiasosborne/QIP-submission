"""
Classical sharp continuity modulus for mutual information.

Maximize I(X:Y)_P - I(X:Y)_Q  s.t.  TV(P,Q) = (1/2)sum|P-Q| <= delta,
over joint pmfs on [dX] x [dY].

Conjecture under test: sup = g_r(delta), r = min(dX,dY),
  g_K(delta) = h2(delta) + delta log(K-1)  (delta <= 1-1/K),  = log K after.

Fixed seeds.  Natural logarithms.
"""
import sys
import numpy as np
from scipy.optimize import minimize

EPS = 1e-15


def H(p):
    p = np.asarray(p, dtype=float).ravel()
    p = p[p > EPS]
    return float(-np.sum(p * np.log(p)))


def MI(P):
    return H(P.sum(1)) + H(P.sum(0)) - H(P)


def tv(P, Q):
    return 0.5 * float(np.abs(P - Q).sum())


def h2(t):
    if t <= 0 or t >= 1:
        return 0.0
    return float(-t * np.log(t) - (1 - t) * np.log(1 - t))


def g_K(delta, K):
    if K <= 1:
        return 0.0
    if delta <= 1 - 1.0 / K:
        return h2(delta) + delta * np.log(K - 1)
    return float(np.log(K))


def softmax(z, shape):
    z = z - z.max()
    e = np.exp(z)
    return (e / e.sum()).reshape(shape)


def run(dX, dY, delta, n_starts=300, seed=7):
    rng = np.random.default_rng(seed)
    n = dX * dY
    shape = (dX, dY)

    def unpack(v):
        return softmax(v[:n], shape), softmax(v[n:], shape)

    def negobj(v):
        P, Q = unpack(v)
        return -(MI(P) - MI(Q))

    def con(v):
        P, Q = unpack(v)
        return delta - tv(P, Q)

    best = -np.inf
    bestPQ = None
    for _ in range(n_starts):
        v0 = rng.normal(scale=2.0, size=2 * n)
        res = minimize(negobj, v0, constraints=[{'type': 'ineq', 'fun': con}],
                       method='SLSQP', options={'maxiter': 400, 'ftol': 1e-14})
        P, Q = unpack(res.x)
        if tv(P, Q) <= delta + 1e-9:
            val = MI(P) - MI(Q)
            if val > best:
                best, bestPQ = val, (P, Q)
    return best, bestPQ


if __name__ == '__main__':
    for (dX, dY) in [(2, 2), (3, 3), (2, 4), (3, 4), (4, 4)]:
        r = min(dX, dY)
        print(f'\n=== classical dX={dX} dY={dY}  r={r} ===', flush=True)
        print(f'{"delta":>6} {"numeric sup":>12} {"g_r":>10} {"g_{r^2}":>10} {"2*g_r":>10}', flush=True)
        for delta in [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7]:
            val, PQ = run(dX, dY, delta, n_starts=150, seed=1000 + int(1000 * delta))
            print(f'{delta:6.2f} {val:12.6f} {g_K(delta, r):10.6f} {g_K(delta, r*r):10.6f} {2*g_K(delta, r):10.6f}', flush=True)
            if val > g_K(delta, r) + 1e-6:
                P, Q = PQ
                print('   >>> EXCEEDS g_r.  P=\n', np.round(P, 6), '\n   Q=\n', np.round(Q, 6), flush=True)
