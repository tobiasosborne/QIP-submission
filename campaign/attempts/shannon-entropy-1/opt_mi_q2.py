"""
Quantum search for sup { I(A:B)_rho - I(A:B)_sigma : T(rho,sigma) <= delta }, dA=dB=2 (and 2x3, 3x3).

Compares against the candidate sharp modulus g_{r^2}(delta), r = min(dA,dB).
Flushed output; fixed seeds; analytic gradients not used (small dimension).
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh

EPS = 1e-13


def vn(rho):
    w = eigh(rho, eigvals_only=True)
    w = w[w > EPS]
    return float(-np.sum(w * np.log(w)))


def ptrA(rho, dA, dB):
    return np.einsum('ibjb->ij', rho.reshape(dA, dB, dA, dB))


def ptrB(rho, dA, dB):
    return np.einsum('aiaj->ij', rho.reshape(dA, dB, dA, dB))


def MI(rho, dA, dB):
    return vn(ptrA(rho, dA, dB)) + vn(ptrB(rho, dA, dB)) - vn(rho)


def T(a, b):
    return 0.5 * float(np.abs(eigh(a - b, eigvals_only=True)).sum())


def state(x, n):
    M = (x[:n * n] + 1j * x[n * n:]).reshape(n, n)
    R = M @ M.conj().T
    return R / np.trace(R).real


def h2(t):
    return 0.0 if t <= 0 or t >= 1 else float(-t * np.log(t) - (1 - t) * np.log(1 - t))


def g_K(d, K):
    if K <= 1:
        return 0.0
    return h2(d) + d * np.log(K - 1) if d <= 1 - 1.0 / K else float(np.log(K))


def search(dA, dB, delta, n_starts, seed):
    n = dA * dB
    rng = np.random.default_rng(seed)

    def up(v):
        return state(v[:2 * n * n], n), state(v[2 * n * n:], n)

    def f(v):
        r, s = up(v)
        return -(MI(r, dA, dB) - MI(s, dA, dB))

    def c(v):
        r, s = up(v)
        return delta - T(r, s)

    best = (-np.inf, None)
    for _ in range(n_starts):
        v0 = rng.normal(size=4 * n * n)
        res = minimize(f, v0, constraints=[{'type': 'ineq', 'fun': c}], method='SLSQP',
                       options={'maxiter': 250, 'ftol': 1e-12})
        r, s = up(res.x)
        if T(r, s) <= delta + 1e-8:
            val = MI(r, dA, dB) - MI(s, dA, dB)
            if val > best[0]:
                best = (val, (r, s))
    return best


if __name__ == '__main__':
    dims = [(2, 2), (2, 3), (2, 4), (3, 3)]
    if len(sys.argv) > 1:
        dims = [tuple(int(t) for t in sys.argv[1].split('x'))]
    for (dA, dB) in dims:
        r = min(dA, dB)
        ns = 60 if dA * dB <= 6 else 25
        print(f'\n=== dA={dA} dB={dB} r={r} ===', flush=True)
        print(f'{"delta":>6} {"numeric":>11} {"g_{r^2}":>11} {"exceeds?":>9}', flush=True)
        for delta in [0.05, 0.1, 0.2, 0.3, 0.5, 0.7]:
            val, pair = search(dA, dB, delta, ns, seed=555 + int(1000 * delta))
            gg = g_K(delta, r * r)
            flag = 'YES' if val > gg + 1e-6 else ''
            print(f'{delta:6.2f} {val:11.6f} {gg:11.6f} {flag:>9}', flush=True)
            if flag:
                np.save(f'ce_q_{dA}{dB}_{int(100*delta)}.npy', np.array(pair))
