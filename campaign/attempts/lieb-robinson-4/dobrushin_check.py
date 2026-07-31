"""
lieb-robinson-4 / Conjecture DC  --  NUMERICS 1

Purpose
-------
Numerically test THEOREM 1 of audition.md:

    For a *classical* (diagonal) interaction Psi on a finite Lambda subset Z^nu with
        ||Psi||_b := sup_x sum_{Z ni x} |Z| ||Psi(Z)|| e^{b diam Z}  <=  Cint,
    and beta <= 1/(10 Cint), the Gibbs measure mu = e^{-beta H}/Z satisfies

        Cov_mu(X;Y) := sup_{|f|<=1 fn of sigma_X, |g|<=1 fn of sigma_Y} |Cov(f,g)|
                    <=  8 * (alpha/(1-alpha)) * sum_{x in X, y in Y} e^{-b d(x,y)}
                                                                            (*)
    where alpha = 4 beta Cint exp(4 beta Cint) < 1.

What this script does
---------------------
Builds random classical many-body interactions (including terms of support size
up to 6, with exponentially-decaying-in-diameter strengths) on a 4x4 patch of
Z^2 with l1 metric, normalises them so that ||Psi||_b == Cint exactly, sets
beta = 1/(10 Cint), enumerates all 2^16 configurations exactly, and computes the
EXACT value of Cov_mu(X;Y) by brute force over all sign patterns f in {+-1}^{S_X},
g in {+-1}^{S_Y} (the supremum over |f|,|g| <= 1 of a bilinear form is attained
at a vertex of the cube).

The joint distributions p(sigma_X, sigma_Y) are computed by TWO independent
implementations (vectorised bincount, and a plain Python accumulation loop) and
checked to agree to 1e-12.

What it does and does not establish
-----------------------------------
It does NOT prove Theorem 1 (that is proved analytically in audition.md).  It is
a consistency check that (i) no arithmetic slip inverted an inequality, and (ii)
the bound is not vacuous / not violated on random instances of the class.

Fixed seed: 20260731.
"""

import itertools
import numpy as np

SEED = 20260731
rng = np.random.default_rng(SEED)

# ---------------------------------------------------------------- lattice ----
L = 4                     # 4 x 4 patch of Z^2
NU = 2
sites = [(i, j) for i in range(L) for j in range(L)]
N = len(sites)
idx = {s: k for k, s in enumerate(sites)}


def d1(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


DIST = np.array([[d1(a, b) for b in sites] for a in sites])


def diam(Z):
    return max(d1(sites[a], sites[b]) for a in Z for b in Z) if len(Z) > 1 else 0


# ------------------------------------------------------------- interaction ---
def random_interaction(b, max_diam=3, n_terms_per_site=8):
    """Return list of (Z as tuple of site indices, J) with U_Z(sigma)=J*prod_{i in Z} sigma_i."""
    terms = {}
    for x in range(N):
        for _ in range(n_terms_per_site):
            r = rng.integers(1, max_diam + 1)
            cand = [y for y in range(N) if DIST[x, y] <= r]
            k = rng.integers(2, min(len(cand), 6) + 1)
            Z = tuple(sorted(rng.choice(cand, size=k, replace=False).tolist()))
            if x not in Z:
                Z = tuple(sorted(set(Z) | {x}))
            # raw strength: exponentially small in diameter (so the norm is finite)
            J = float(rng.normal()) * np.exp(-b * diam(Z))
            terms[Z] = terms.get(Z, 0.0) + J
    return [(Z, J) for Z, J in terms.items() if abs(J) > 0]


def interaction_norm_b(terms, b):
    """||Psi||_b = sup_x sum_{Z ni x} |Z| ||Psi(Z)|| e^{b diam Z}."""
    acc = np.zeros(N)
    for Z, J in terms:
        w = len(Z) * abs(J) * np.exp(b * diam(Z))
        for x in Z:
            acc[x] += w
    return acc.max()


# ------------------------------------------------------------ Gibbs measure --
def all_configs():
    """(2^N, N) array of +-1 spins, config c has spin (-1)^{bit}."""
    c = np.arange(2 ** N, dtype=np.int64)
    bits = ((c[:, None] >> np.arange(N)[None, :]) & 1).astype(np.int8)
    return 1 - 2 * bits


def gibbs(terms, beta, S):
    E = np.zeros(S.shape[0])
    for Z, J in terms:
        pr = np.ones(S.shape[0])
        for i in Z:
            pr = pr * S[:, i]
        E += J * pr
    w = np.exp(-beta * (E - E.min()))
    return w / w.sum()


# ------------------------------------------------- exact Cov(X;Y) by brute ---
def joint_vectorised(mu, S, X, Y):
    ix = np.zeros(S.shape[0], dtype=np.int64)
    for t, i in enumerate(X):
        ix += ((1 - S[:, i]) // 2).astype(np.int64) << t
    iy = np.zeros(S.shape[0], dtype=np.int64)
    for t, i in enumerate(Y):
        iy += ((1 - S[:, i]) // 2).astype(np.int64) << t
    P = np.bincount(ix * (2 ** len(Y)) + iy, weights=mu,
                    minlength=2 ** (len(X) + len(Y)))
    return P.reshape(2 ** len(X), 2 ** len(Y))


def joint_loop(mu, S, X, Y):
    P = np.zeros((2 ** len(X), 2 ** len(Y)))
    for c in range(S.shape[0]):
        a = 0
        for t, i in enumerate(X):
            a |= (1 if S[c, i] == -1 else 0) << t
        bb = 0
        for t, i in enumerate(Y):
            bb |= (1 if S[c, i] == -1 else 0) << t
        P[a, bb] += mu[c]
    return P


def cov_sup(P):
    """sup_{|f|<=1,|g|<=1} |sum_{ab} (P_ab - P_a P_b) f(a) g(b)| ; attained on {+-1}^A x {+-1}^B."""
    M = P - np.outer(P.sum(1), P.sum(0))
    nA, nB = M.shape
    best = 0.0
    for signs in itertools.product([-1, 1], repeat=nA):
        v = np.array(signs, dtype=float) @ M          # length nB
        best = max(best, np.abs(v).sum())             # optimal g = sign(v)
    return best


# --------------------------------------------------------------- main test ---
def run(b, Cint, n_instances=6):
    beta = 1.0 / (10.0 * Cint)
    alpha = 4 * beta * Cint * np.exp(4 * beta * Cint)
    pref = 8.0 * alpha / (1.0 - alpha)
    print(f"b={b}  Cint={Cint}  beta={beta:.6f}  alpha={alpha:.6f}  "
          f"8*alpha/(1-alpha)={pref:.6f}")
    assert alpha < 1.0

    S = all_configs()
    worst = 0.0
    for inst in range(n_instances):
        terms = random_interaction(b)
        nb = interaction_norm_b(terms, b)
        scale = Cint / nb
        terms = [(Z, J * scale) for Z, J in terms]
        assert abs(interaction_norm_b(terms, b) - Cint) < 1e-9
        mu = gibbs(terms, beta, S)

        pairs = [((0,), (idx[(3, 3)],)),
                 ((0, 1), (idx[(3, 2)], idx[(3, 3)])),
                 ((0, 1, 4), (idx[(2, 3)], idx[(3, 2)], idx[(3, 3)])),
                 ((0, 1, 4, 5), (idx[(3, 3)],)),
                 ((idx[(0, 0)], idx[(0, 1)]), (idx[(2, 0)], idx[(2, 1)]))]
        for X, Y in pairs:
            P1 = joint_vectorised(mu, S, list(X), list(Y))
            if inst == 0:
                P2 = joint_loop(mu, S, list(X), list(Y))
                assert np.max(np.abs(P1 - P2)) < 1e-12, "joint mismatch"
            cov = cov_sup(P1)
            rhs = pref * sum(np.exp(-b * DIST[x, y]) for x in X for y in Y)
            ratio = cov / rhs
            worst = max(worst, ratio)
            r = min(DIST[x, y] for x in X for y in Y)
            print(f"  inst{inst} |X|={len(X)} |Y|={len(Y)} dist={r}  "
                  f"Cov={cov:.3e}  bound={rhs:.3e}  ratio={ratio:.3e}")
    print(f"  --> worst Cov/bound ratio = {worst:.4e} (must be <= 1)\n")
    return worst


if __name__ == "__main__":
    w = []
    for b, Cint in [(1.0, 1.0), (1.0, 3.0), (0.5, 2.0), (2.0, 0.5)]:
        w.append(run(b, Cint))
    print("OVERALL worst ratio:", max(w))
    print("PASS" if max(w) <= 1.0 else "FAIL")
