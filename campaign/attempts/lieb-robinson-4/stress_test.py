"""
lieb-robinson-4 / Conjecture DC  --  NUMERICS 3

Stress test of THEOREM 1 of audition.md against the *worst case* the classical
argument has to survive: a purely ferromagnetic interaction on a 4x4 patch of
Z^2 whose terms are exactly saturating the norm  ||Psi||_b = Cint  and which
therefore maximises correlation build-up.  We scan beta from 0 up to well past
beta* = 1/(10 Cint) and report

    ratio(beta) = Cov_mu(X;Y) / [ 8 * alpha/(1-alpha) * sum_{x in X,y in Y} e^{-b d(x,y)} ]

with alpha = 4 beta Cint e^{4 beta Cint}.  The theorem asserts ratio <= 1 for all
beta with alpha < 1 (in particular beta <= 1/(10 Cint), where alpha = 0.5967).
We also print the beta at which alpha first reaches 1 (beta_alpha=1) and the
observed ratio there, and the empirical decay rate of Cov in dist(X,Y).

Independent cross-check: the exact Gibbs marginals are computed twice, once by
full 2^16 enumeration and once by exact summation over the complementary spins
using a different (transfer-free, mask-based) code path.

Fixed seed: 20260731.
"""

import itertools
import numpy as np

SEED = 20260731
rng = np.random.default_rng(SEED)

L = 4
sites = [(i, j) for i in range(L) for j in range(L)]
N = len(sites)
idx = {s: k for k, s in enumerate(sites)}
d1 = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
DIST = np.array([[d1(a, b) for b in sites] for a in sites])
diam = lambda Z: max(DIST[a, b] for a in Z for b in Z)


def ferro_interaction(b, Cint):
    """All pairs {x,y} with J_{xy} = J0 e^{-b d(x,y)}, ferromagnetic (U = -J s_x s_y).
    Normalised so that ||Psi||_b = Cint exactly."""
    terms = []
    for x in range(N):
        for y in range(x + 1, N):
            terms.append(((x, y), -np.exp(-b * DIST[x, y])))
    acc = np.zeros(N)
    for Z, J in terms:
        w = len(Z) * abs(J) * np.exp(b * diam(Z))
        for x in Z:
            acc[x] += w
    s = Cint / acc.max()
    return [(Z, J * s) for Z, J in terms]


def all_configs():
    c = np.arange(2 ** N, dtype=np.int64)
    bits = ((c[:, None] >> np.arange(N)[None, :]) & 1).astype(np.int8)
    return 1 - 2 * bits


S = all_configs()


def energy(terms):
    E = np.zeros(S.shape[0])
    for Z, J in terms:
        pr = np.ones(S.shape[0])
        for i in Z:
            pr = pr * S[:, i]
        E += J * pr
    return E


def joint_A(mu, X, Y):
    ix = np.zeros(S.shape[0], dtype=np.int64)
    for t, i in enumerate(X):
        ix += ((1 - S[:, i]) // 2).astype(np.int64) << t
    iy = np.zeros(S.shape[0], dtype=np.int64)
    for t, i in enumerate(Y):
        iy += ((1 - S[:, i]) // 2).astype(np.int64) << t
    P = np.bincount(ix * (2 ** len(Y)) + iy, weights=mu,
                    minlength=2 ** (len(X) + len(Y)))
    return P.reshape(2 ** len(X), 2 ** len(Y))


def joint_B(mu, X, Y):
    """Independent implementation: mask-and-compare, no bit packing."""
    nA, nB = 2 ** len(X), 2 ** len(Y)
    P = np.zeros((nA, nB))
    patA = [np.array([1 - 2 * ((a >> t) & 1) for t in range(len(X))]) for a in range(nA)]
    patB = [np.array([1 - 2 * ((b >> t) & 1) for t in range(len(Y))]) for b in range(nB)]
    colX, colY = S[:, list(X)], S[:, list(Y)]
    for a in range(nA):
        ma = np.all(colX == patA[a][None, :], axis=1)
        for b in range(nB):
            mb = np.all(colY == patB[b][None, :], axis=1)
            P[a, b] = mu[ma & mb].sum()
    return P


def cov_sup(P):
    M = P - np.outer(P.sum(1), P.sum(0))
    best = 0.0
    for signs in itertools.product([-1, 1], repeat=M.shape[0]):
        best = max(best, np.abs(np.array(signs, dtype=float) @ M).sum())
    return best


if __name__ == "__main__":
    b, Cint = 1.0, 1.0
    terms = ferro_interaction(b, Cint)
    E = energy(terms)
    X = [idx[(0, 0)], idx[(0, 1)]]
    Y = [idx[(3, 2)], idx[(3, 3)]]
    geom = sum(np.exp(-b * DIST[x, y]) for x in X for y in Y)
    print(f"ferromagnetic all-pairs model, b={b}, Cint={Cint}, "
          f"X={X}, Y={Y}, dist={min(DIST[x,y] for x in X for y in Y)}, geom={geom:.4e}")
    print(f"{'beta':>8} {'alpha':>9} {'Cov':>12} {'bound':>12} {'ratio':>11}")
    checked_B = False
    for beta in [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0, 1.5, 2.0, 3.0]:
        w = np.exp(-beta * (E - E.min()))
        mu = w / w.sum()
        P = joint_A(mu, X, Y)
        if not checked_B:
            assert np.max(np.abs(P - joint_B(mu, X, Y))) < 1e-12, "joint mismatch"
            checked_B = True
        cov = cov_sup(P)
        alpha = 4 * beta * Cint * np.exp(4 * beta * Cint)
        if alpha < 1:
            bound = 8 * alpha / (1 - alpha) * geom
            print(f"{beta:8.3f} {alpha:9.4f} {cov:12.4e} {bound:12.4e} {cov/bound:11.3e}")
        else:
            print(f"{beta:8.3f} {alpha:9.4f} {cov:12.4e} {'--- alpha>=1, theorem silent ---':>26}")
    # beta at which alpha = 1
    from scipy.optimize import brentq
    ba = brentq(lambda bt: 4 * bt * Cint * np.exp(4 * bt * Cint) - 1, 1e-6, 10)
    print(f"\nalpha(beta)=1 at beta = {ba:.6f}; theorem's stated beta* = 1/(10 Cint) = {1/(10*Cint):.6f}")

    # empirical decay rate check at beta = beta*
    beta = 1 / (10 * Cint)
    w = np.exp(-beta * (E - E.min()))
    mu = w / w.sum()
    print("\ndecay of Cov({x0},{y}) in d(x0,y) at beta=beta*:")
    x0 = idx[(0, 0)]
    for y in [idx[(0, 1)], idx[(0, 2)], idx[(0, 3)], idx[(1, 3)], idx[(2, 3)], idx[(3, 3)]]:
        P = joint_A(mu, [x0], [y])
        c = cov_sup(P)
        print(f"  d={DIST[x0,y]}  Cov={c:.4e}  e^{{-b d}}={np.exp(-b*DIST[x0,y]):.4e}"
              f"  ratio={c/np.exp(-b*DIST[x0,y]):.4e}")
