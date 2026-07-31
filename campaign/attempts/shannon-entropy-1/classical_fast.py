"""
Independent, faster classical search + verification of the counterexample to the
"sup |Delta I| = g_r(delta)" guess.

Two independent methods:
  (A) dense random multistart + Nelder-Mead/SLSQP on the full simplex parametrisation
  (B) exact evaluation of hand-built candidate families

Natural logs.  Fixed seeds.
"""
import numpy as np
from scipy.optimize import minimize
import itertools

EPS = 1e-15


def H(p):
    p = np.asarray(p, float).ravel()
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


# ---------- (B) explicit verification of the reported optimum ----------
def verify_reported():
    P = np.array([[0.0, 0.129761], [0.870239, 0.0]])
    Q = np.array([[0.02478, 0.079761], [0.870239, 0.02522]])
    print('reported pair: TV =', tv(P, Q))
    print('  I_P =', MI(P), ' I_Q =', MI(Q), ' Delta =', MI(P) - MI(Q))
    print('  g_2(0.05) =', g_K(0.05, 2), '  g_4(0.05) =', g_K(0.05, 4))


# ---------- family: P = (0,q,1-q,0), Q = (a, q-delta, 1-q, b), a+b=delta -----
def family_val(params, delta):
    q, frac = params
    q = np.clip(q, 1e-9, 1 - 1e-9)
    frac = np.clip(frac, 0.0, 1.0)
    a = frac * delta
    b = (1 - frac) * delta
    if q - delta < -1e-12:
        return -1e9
    P = np.array([[0.0, q], [1 - q, 0.0]])
    Q = np.array([[a, max(q - delta, 0.0)], [1 - q, b]])
    return MI(P) - MI(Q)


def optimise_family(delta, seed=0):
    rng = np.random.default_rng(seed)
    best = (-np.inf, None)
    for _ in range(400):
        x0 = np.array([rng.uniform(delta, 1.0), rng.uniform()])
        res = minimize(lambda x: -family_val(x, delta), x0, method='Nelder-Mead',
                       options={'xatol': 1e-12, 'fatol': 1e-14, 'maxiter': 5000})
        v = -res.fun
        if v > best[0]:
            best = (v, res.x)
    return best


# ---------- (A) full-space multistart ----------
def full_search(dX, dY, delta, n_starts=200, seed=11):
    rng = np.random.default_rng(seed)
    n = dX * dY

    def unpack(v):
        z1 = v[:n] - v[:n].max()
        z2 = v[n:] - v[n:].max()
        e1, e2 = np.exp(z1), np.exp(z2)
        return (e1 / e1.sum()).reshape(dX, dY), (e2 / e2.sum()).reshape(dX, dY)

    best = (-np.inf, None)
    for _ in range(n_starts):
        v0 = rng.normal(scale=2.5, size=2 * n)
        res = minimize(lambda v: -(MI(unpack(v)[0]) - MI(unpack(v)[1])), v0,
                       constraints=[{'type': 'ineq', 'fun': lambda v: delta - tv(*unpack(v))}],
                       method='SLSQP', options={'maxiter': 300, 'ftol': 1e-13})
        P, Q = unpack(res.x)
        if tv(P, Q) <= delta + 1e-9:
            val = MI(P) - MI(Q)
            if val > best[0]:
                best = (val, (P, Q))
    return best


if __name__ == '__main__':
    verify_reported()
    print()
    print(f'{"delta":>6} {"family(2x2)":>12} {"full 2x2":>10} {"g_2":>10} {"g_4":>10} {"argmax(q,frac)":>24}')
    for delta in [0.02, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6]:
        fv, fx = optimise_family(delta, seed=int(1e4 * delta))
        full, PQ = full_search(2, 2, delta, n_starts=120, seed=int(1e4 * delta) + 3)
        print(f'{delta:6.2f} {fv:12.6f} {full:10.6f} {g_K(delta,2):10.6f} {g_K(delta,4):10.6f}   q={fx[0]:.6f} frac={fx[1]:.6f}', flush=True)
