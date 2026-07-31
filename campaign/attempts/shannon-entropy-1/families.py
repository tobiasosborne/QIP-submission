"""
Targeted families for the mutual-information continuity modulus.

(1) CLASSICAL 2x2 family  F_cl(q,delta):
        P = [[0, q],[1-q, 0]],  Q = [[a, q-delta],[1-q, b]],  a+b=delta.
    Optimised over q and the split (a,b).

(2) QUANTUM dA=dB=2:  general local search seeded from
       - the classical optimum embedded diagonally
       - the maximally entangled 'Weyl-hedge' pair (which gives exactly g_4)
       - a pure entangled |psi_q> vs a hedge supported on its orthocomplement
       - random starts

Outputs the best value found for each delta and compares to g_4 = h2 + delta*log 3.
Fixed seeds; natural logs.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh

EPS = 1e-14


def Hc(p):
    p = np.asarray(p, float).ravel()
    p = p[p > EPS]
    return float(-np.sum(p * np.log(p)))


def MIc(P):
    return Hc(P.sum(1)) + Hc(P.sum(0)) - Hc(P)


def h2(t):
    return 0.0 if t <= 0 or t >= 1 else float(-t * np.log(t) - (1 - t) * np.log(1 - t))


def g_K(d, K):
    if K <= 1:
        return 0.0
    return h2(d) + d * np.log(K - 1) if d <= 1 - 1.0 / K else float(np.log(K))


# ---------------- classical family ----------------
def cl_family(q, frac, delta):
    a, b = frac * delta, (1 - frac) * delta
    if q - delta < 0 or q > 1:
        return -1e9
    P = np.array([[0.0, q], [1 - q, 0.0]])
    Q = np.array([[a, q - delta], [1 - q, b]])
    return MIc(P) - MIc(Q)


def best_classical(delta, seed=0):
    rng = np.random.default_rng(seed)
    best = (-np.inf, None)
    for _ in range(500):
        x0 = np.array([rng.uniform(delta, 1.0), rng.uniform()])
        r = minimize(lambda x: -cl_family(x[0], np.clip(x[1], 0, 1), delta), x0,
                     method='Nelder-Mead', options={'xatol': 1e-13, 'fatol': 1e-15, 'maxiter': 4000})
        if -r.fun > best[0]:
            best = (-r.fun, r.x)
    return best


# ---------------- quantum ----------------
def vn(rho):
    w = eigh(rho, eigvals_only=True)
    w = w[w > 1e-13]
    return float(-np.sum(w * np.log(w)))


def ptrA(rho, dA, dB):
    return np.einsum('ibjb->ij', rho.reshape(dA, dB, dA, dB))


def ptrB(rho, dA, dB):
    return np.einsum('aiaj->ij', rho.reshape(dA, dB, dA, dB))


def MI(rho, dA=2, dB=2):
    return vn(ptrA(rho, dA, dB)) + vn(ptrB(rho, dA, dB)) - vn(rho)


def T(a, b):
    return 0.5 * float(np.abs(eigh(a - b, eigvals_only=True)).sum())


def state_from(x, n):
    M = (x[:n * n] + 1j * x[n * n:]).reshape(n, n)
    R = M @ M.conj().T
    tr = np.trace(R).real
    return R / tr


def chol_params(rho, n, rng):
    """rough inverse: matrix square root as the parametrisation seed."""
    w, V = eigh(rho)
    w = np.clip(w, 1e-9, None)
    M = V @ np.diag(np.sqrt(w)) @ V.conj().T
    return np.concatenate([M.real.ravel(), M.imag.ravel()])


def quantum_search(delta, dA=2, dB=2, seeds_extra=None, n_rand=120, seed=3):
    n = dA * dB
    rng = np.random.default_rng(seed)

    def up(v):
        return state_from(v[:2 * n * n], n), state_from(v[2 * n * n:], n)

    def f(v):
        r, s = up(v)
        return -(MI(r, dA, dB) - MI(s, dA, dB))

    def c(v):
        r, s = up(v)
        return delta - T(r, s)

    starts = []
    if seeds_extra:
        for (r0, s0) in seeds_extra:
            starts.append(np.concatenate([chol_params(r0, n, rng), chol_params(s0, n, rng)]))
    for _ in range(n_rand):
        starts.append(rng.normal(size=4 * n * n))

    best = (-np.inf, None)
    for v0 in starts:
        res = minimize(f, v0, constraints=[{'type': 'ineq', 'fun': c}], method='SLSQP',
                       options={'maxiter': 400, 'ftol': 1e-13})
        r, s = up(res.x)
        if T(r, s) <= delta + 1e-8:
            val = MI(r, dA, dB) - MI(s, dA, dB)
            if val > best[0]:
                best = (val, (r, s))
    return best


def seeds_for(delta, qbest):
    out = []
    # (a) classical optimum embedded
    a = b = delta / 2
    q = qbest
    P = np.array([0.0, q, 1 - q, 0.0])
    Q = np.array([a, max(q - delta, 0), 1 - q, b])
    out.append((np.diag(P).astype(complex), np.diag(Q).astype(complex)))
    # (b) Phi vs Weyl hedge  (gives exactly g_4)
    v = np.zeros(4, complex); v[0] = v[3] = 1 / np.sqrt(2)
    Phi = np.outer(v, v.conj())
    t = min(delta, 0.75)
    hedge = (1 - t) * Phi + t / 3 * (np.eye(4) - Phi)
    out.append((Phi, hedge))
    # (c) pure entangled with Schmidt (q,1-q) vs isotropic hedge
    for qq in [0.1, 0.2, 0.3, 0.4]:
        w = np.zeros(4, complex); w[1] = np.sqrt(qq); w[2] = np.sqrt(1 - qq)
        Psi = np.outer(w, w.conj())
        out.append((Psi, (1 - t) * Psi + t / 3 * (np.eye(4) - Psi)))
    return out


if __name__ == '__main__':
    print(f'{"delta":>6} {"classical2x2":>13} {"quantum2x2":>12} {"g_3":>10} {"g_4":>10} {"q*":>9} {"frac*":>8}', flush=True)
    for delta in [0.02, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.75]:
        cv, cx = best_classical(delta, seed=int(1e4 * delta))
        qv, qpair = quantum_search(delta, seeds_extra=seeds_for(delta, cx[0]), n_rand=80,
                                   seed=int(1e4 * delta) + 7)
        print(f'{delta:6.2f} {cv:13.6f} {qv:12.6f} {g_K(delta,3):10.6f} {g_K(delta,4):10.6f} '
              f'{cx[0]:9.5f} {cx[1]:8.5f}', flush=True)
        if qv > g_K(delta, 4) + 1e-6:
            print('   *** QUANTUM EXCEEDS g_4 ***', flush=True)
            np.save(f'q_ce_{int(1000*delta)}.npy', np.array(qpair))
