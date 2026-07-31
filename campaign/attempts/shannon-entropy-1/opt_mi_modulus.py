"""
Numerical search for the sharp uniform continuity modulus of quantum mutual information.

Maximize  I(A:B)_rho - I(A:B)_sigma   subject to  T(rho,sigma) = (1/2)||rho-sigma||_1 <= delta,
over bipartite states rho, sigma on C^{dA} (x) C^{dB}.

Conjecture under test (natural logs throughout):
    sup = g_{r^2}(delta),  r = min(dA,dB),
    g_K(delta) = h2(delta) + delta*log(K-1)   for delta <= 1-1/K,   = log K  after.

Usage: python3 opt_mi_modulus.py
Seeds fixed. Independent cross-check in check_mi_modulus.py.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh, logm

np.set_printoptions(precision=6, suppress=True)

EPS = 1e-12


def vn_entropy(rho):
    w = eigh(rho, eigvals_only=True)
    w = np.clip(w, 0.0, None)
    w = w[w > EPS]
    return float(-np.sum(w * np.log(w)))


def ptrace(rho, dA, dB, keep):
    r = rho.reshape(dA, dB, dA, dB)
    if keep == 'A':
        return np.einsum('ibjb->ij', r)
    else:
        return np.einsum('aiaj->ij', r)


def mutual_info(rho, dA, dB):
    return vn_entropy(ptrace(rho, dA, dB, 'A')) + vn_entropy(ptrace(rho, dA, dB, 'B')) - vn_entropy(rho)


def trace_dist(rho, sigma):
    w = eigh(rho - sigma, eigvals_only=True)
    return 0.5 * float(np.sum(np.abs(w)))


def vec_to_state(x, n):
    """x: 2*n*n reals -> density matrix M M^dagger / tr."""
    M = (x[:n * n] + 1j * x[n * n:]).reshape(n, n)
    R = M @ M.conj().T
    return R / np.trace(R).real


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


def optimize(dA, dB, delta, n_starts=40, seed=0, maxiter=600):
    n = dA * dB
    rng = np.random.default_rng(seed)

    def unpack(z):
        return vec_to_state(z[:2 * n * n], n), vec_to_state(z[2 * n * n:], n)

    def negobj(z):
        rho, sig = unpack(z)
        return -(mutual_info(rho, dA, dB) - mutual_info(sig, dA, dB))

    def con(z):
        rho, sig = unpack(z)
        return delta - trace_dist(rho, sig)

    best = (-np.inf, None)
    for s in range(n_starts):
        z0 = rng.normal(size=4 * n * n)
        res = minimize(negobj, z0, constraints=[{'type': 'ineq', 'fun': con}],
                       method='SLSQP', options={'maxiter': maxiter, 'ftol': 1e-12})
        rho, sig = unpack(res.x)
        td = trace_dist(rho, sig)
        if td <= delta + 1e-7:
            val = mutual_info(rho, dA, dB) - mutual_info(sig, dA, dB)
            if val > best[0]:
                best = (val, (rho, sig))
    return best


def analytic_family(dA, dB, delta):
    """Conjectured extremiser: sigma = maximally entangled Phi on A x B0 (dim r),
    rho = (1-t)Phi + t/(r^2-1) (P - Phi), t = min(delta, 1-1/r^2).  Returns (value, rho, sigma).
    NOTE: this is the *sigma -> rho* direction, value = I(sigma)-I(rho); we report it as the
    achievable |Delta I|."""
    r = min(dA, dB)
    n = dA * dB
    # maximally entangled on A_0 x B_0 with A_0 = span(0..r-1) of A, B_0 = span(0..r-1) of B
    v = np.zeros(n, dtype=complex)
    for i in range(r):
        v[i * dB + i] = 1.0 / np.sqrt(r)
    Phi = np.outer(v, v.conj())
    P = np.zeros((n, n), dtype=complex)
    for i in range(r):
        for j in range(r):
            P[i * dB + j, i * dB + j] = 1.0
    t = min(delta, 1 - 1.0 / r ** 2)
    rho = (1 - t) * Phi + t / (r ** 2 - 1) * (P - Phi)
    return mutual_info(Phi, dA, dB) - mutual_info(rho, dA, dB), Phi, rho


if __name__ == '__main__':
    for (dA, dB) in [(2, 2), (2, 3), (3, 3)]:
        r = min(dA, dB)
        print(f'\n=== dA={dA}, dB={dB}, r={r}, conjecture g_(r^2) ===')
        print(f'{"delta":>7} {"numeric sup":>13} {"g_{r^2}":>12} {"analytic fam":>13} {"AFW/Winter-ish":>15}')
        for delta in [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]:
            val, pair = optimize(dA, dB, delta, n_starts=30, seed=1234 + int(100 * delta))
            gval = g_K(delta, r ** 2)
            afam, _, _ = analytic_family(dA, dB, delta)
            winter = 2 * delta * np.log(r) + 2 * (1 + delta) * h2(delta / (1 + delta))
            print(f'{delta:7.2f} {val:13.6f} {gval:12.6f} {afam:13.6f} {winter:15.6f}')
