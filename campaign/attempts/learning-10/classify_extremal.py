"""
learning-10: numerical verification of the CLASSIFICATION of extremal (k = s) unitaries.

CLAIM 5 (audition.md).  Let U = sum_{x in S} a_x W_x be a unitary whose Pauli support S is
LINEARLY INDEPENDENT over F_2 (equivalently k = s), with |S| = s >= 3.  Then the graph
  H = { {x,y} in S : W_x, W_y COMMUTE }
is complete bipartite: S = S_0 u S_1, Weyl operators inside a part anticommute, across the
parts they commute.  And conversely, for every such S the unitaries supported exactly on S
are exactly  U = e^{i phi} (A + iB),  A = sum_{S_0} alpha_x W_x,  B = sum_{S_1} beta_x W_x,
alpha, beta real nonzero, ||alpha||^2 + ||beta||^2 = 1.

TEST: exhaustively enumerate linearly independent supports S in F_2^{2n}\{0} for n = 2, 3
and small s; for each, (i) decide whether H is complete bipartite by a direct graph test,
(ii) decide FEASIBILITY numerically by minimising ||U U^dag - I||_F^2 over complex
coefficients from many random starts and requiring all |a_x| bounded away from 0.
The claim predicts (i) <=> (ii) exactly.

Seeded; reproducible.
"""

import itertools
import numpy as np
from scipy.optimize import least_squares

SEED = 20260731
RNG = np.random.default_rng(SEED)

X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def kron_list(ms):
    out = np.array([[1.0 + 0j]])
    for m in ms:
        out = np.kron(out, m)
    return out


def weyl(x, n):
    a, b = x[:n], x[n:]
    ph = (1j) ** (int(np.dot(np.array(a), np.array(b))) % 4)
    return ph * kron_list([np.linalg.matrix_power(X, int(a[j])) @
                           np.linalg.matrix_power(Z, int(b[j])) for j in range(n)])


def sympl(x, y, n):
    return int(sum(x[i] * y[n + i] + x[n + i] * y[i] for i in range(n)) % 2)


def f2_independent(S):
    rows = [list(v) for v in S]
    m, ncol = len(rows), len(rows[0])
    r = 0
    for c in range(ncol):
        piv = next((i for i in range(r, m) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(m):
            if i != r and rows[i][c]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r == len(S)


def complete_bipartite_commuting(S, n):
    """Is {commuting pairs} a complete bipartite graph on S?
    Equivalent (|S|>=3) to: exists sigma with commute(x,y) <=> sigma(x)!=sigma(y)."""
    r = S[0]
    sigma = {r: 0}
    for v in S[1:]:
        sigma[v] = 1 if sympl(r, v, n) == 0 else 0   # commutes with root -> other part
    for x, y in itertools.combinations(S, 2):
        commute = (sympl(x, y, n) == 0)
        if commute != (sigma[x] != sigma[y]):
            return False, None
    return True, sigma


def feasible(S, n, n_starts=10, tol=1e-9, mintol=1e-3):
    """Is there a unitary with support EXACTLY S?"""
    Ws = [weyl(x, n) for x in S]
    d = 2 ** n
    Id = np.eye(d)

    def resid(p):
        a = p[:len(S)] + 1j * p[len(S):]
        U = sum(c * W for c, W in zip(a, Ws))
        M = U @ U.conj().T - Id
        return np.concatenate([M.real.ravel(), M.imag.ravel()])

    best, best_a = np.inf, None
    for _ in range(n_starts):
        p0 = RNG.normal(scale=1 / np.sqrt(len(S)), size=2 * len(S))
        sol = least_squares(resid, p0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=250)
        a = sol.x[:len(S)] + 1j * sol.x[len(S):]
        r = np.max(np.abs(resid(sol.x)))
        if r < tol and np.min(np.abs(a)) > mintol:
            return True, r, a
        if r < best:
            best, best_a = r, a
    return False, best, best_a


if __name__ == "__main__":
    for n, srange in [(2, [3, 4]), (3, [3, 4, 5])]:
        pts = [v for v in itertools.product([0, 1], repeat=2 * n) if any(v)]
        for s in srange:
            tested = agree = 0
            mism = []
            cands = [S for S in itertools.combinations(pts, s) if f2_independent(S)]
            if len(cands) > 250:      # subsample for the larger cases
                idx = RNG.choice(len(cands), 250, replace=False)
                cands = [cands[i] for i in idx]
            for S in cands:
                cb, sig = complete_bipartite_commuting(list(S), n)
                fe, r, a = feasible(list(S), n)
                tested += 1
                if cb == fe:
                    agree += 1
                else:
                    mism.append((S, cb, fe, r))
            print(f"n={n} s={s}: {tested} independent supports tested, "
                  f"prediction(complete-bipartite) == feasibility in {agree}/{tested} cases")
            for m in mism[:5]:
                print("    MISMATCH:", m)
