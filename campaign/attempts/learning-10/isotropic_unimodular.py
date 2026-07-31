"""
learning-10, follow-up experiment: what survives the kill?

The Majorana counterexample (majorana_counterexample.py) uses a maximally ANTI-commuting
Pauli support.  The only sub-question that survives is the ISOTROPIC case:

  If supp(U) consists of pairwise COMMUTING Weyl operators, then <supp(U)> is isotropic,
  a Clifford maps it into the Z-type subspace, and U becomes a diagonal unitary
  diag(u(x))_{x in F_2^m} with |u(x)| = 1.  Pauli sparsity/dimension of U then equal the
  Fourier sparsity/dimension of the UNIMODULAR function u : F_2^m -> U(1).

So the surviving question is exactly:
  (Q) is the Fourier dimension of a unimodular u : F_2^m -> U(1) bounded by
      O(sqrt(s) polylog s) in its Fourier sparsity s?
Sanyal 2019 answers this for the BOOLEAN restriction u : F_2^m -> {+1,-1}.

This script measures, for small m, the minimum Fourier sparsity of a full-dimensional
  (a) Boolean  function F_2^m -> {+-1}         (exhaustive, exact)
  (b) unimodular function F_2^m -> U(1)        (support enumeration + numerical solve)
If (b) is much sparser than (a) at small m, (Q) is probably false too.

Seeded; reproducible.
"""

import itertools
import numpy as np
from scipy.optimize import least_squares

SEED = 20260731
RNG = np.random.default_rng(SEED)


def f2_rank(vectors):
    rows = [list(map(int, v)) for v in vectors]
    if not rows:
        return 0
    m = len(rows)
    ncol = len(rows[0])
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
    return r


def hadamard(m):
    """2^m x 2^m matrix H[x, alpha] = (-1)^{alpha . x}, rows indexed by x."""
    H = np.array([[1.0]])
    for _ in range(m):
        H = np.block([[H, H], [H, -H]])
    return H


def bits(i, m):
    return tuple((i >> (m - 1 - j)) & 1 for j in range(m))


# ------------------------------------------------------- (a) Boolean, exhaustive
def boolean_min_sparsity(m):
    """min Fourier sparsity over Boolean f : F_2^m -> {+-1} with FULL Fourier dimension m."""
    H = hadamard(m)
    N = 2 ** m
    best = None
    best_f = None
    for code in range(2 ** N):
        f = np.array([1 - 2 * ((code >> i) & 1) for i in range(N)], dtype=float)
        fh = H @ f / N
        sup = [bits(a, m) for a in range(N) if abs(fh[a]) > 1e-12]
        if f2_rank(sup) == m:
            if best is None or len(sup) < best:
                best = len(sup)
                best_f = (f.copy(), sorted(sup))
    return best, best_f


# --------------------------------------- (b) unimodular, support enumeration + solve
def unimodular_feasible(support, m, n_starts=40, tol=1e-9):
    """Is there a with supp(a) = support and |sum_a a_alpha (-1)^{alpha.x}| = 1 for all x?
    Returns (feasible, best_residual, coefficients or None)."""
    N = 2 ** m
    S = list(support)
    A = np.array([[(-1.0) ** (sum(al[j] * bits(x, m)[j] for j in range(m)) % 2)
                   for al in S] for x in range(N)])  # N x |S|

    def resid(p):
        a = p[:len(S)] + 1j * p[len(S):]
        v = A @ a
        return np.abs(v) ** 2 - 1.0

    best = np.inf
    best_a = None
    for _ in range(n_starts):
        p0 = RNG.normal(scale=1.0 / np.sqrt(len(S)), size=2 * len(S))
        sol = least_squares(resid, p0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        r = np.max(np.abs(resid(sol.x)))
        if r < best:
            best = r
            best_a = sol.x[:len(S)] + 1j * sol.x[len(S):]
    if best < 1e-8:
        # require every coefficient genuinely nonzero (support exactly S)
        if np.min(np.abs(best_a)) > 1e-6:
            return True, best, best_a
        return False, best, best_a
    return False, best, best_a


def unimodular_min_sparsity(m, smax, n_starts=40, verbose=True):
    N = 2 ** m
    alphas = [bits(a, m) for a in range(N)]
    for s in range(1, smax + 1):
        found = None
        for S in itertools.combinations(alphas, s):
            if f2_rank(S) != m:
                continue
            ok, res, a = unimodular_feasible(S, m, n_starts=n_starts)
            if ok:
                found = (S, a, res)
                break
        if found is not None:
            if verbose:
                print(f"    m={m}: FEASIBLE at s={s}, support={found[0]}")
                print(f"           coeffs={np.round(found[1], 4)}  max|res|={found[2]:.2e}")
            return s, found
        if verbose:
            print(f"    m={m}: s={s} infeasible (all spanning supports)")
    return None, None


if __name__ == "__main__":
    print("=" * 78)
    print("(a) Boolean: min Fourier sparsity of a FULL-dimensional f : F_2^m -> {+-1}")
    print("=" * 78)
    for m in [1, 2, 3, 4]:
        b, info = boolean_min_sparsity(m)
        print(f"  m={m}: min sparsity = {b}   (example support {info[1]})")

    print()
    print("=" * 78)
    print("(b) Unimodular: min Fourier sparsity of a FULL-dim u : F_2^m -> U(1)")
    print("=" * 78)
    for m, smax in [(1, 3), (2, 5), (3, 7)]:
        print(f"  --- m={m} ---")
        s, info = unimodular_min_sparsity(m, smax, n_starts=60)
        print(f"  m={m}: minimum unimodular sparsity with full dimension = {s}")

    print()
    print("=" * 78)
    print("(c) m=4: is any spanning support of size <= 6 feasible?")
    print("=" * 78)
    m = 4
    N = 16
    alphas = [bits(a, m) for a in range(N)]
    for s in [4, 5, 6]:
        cands = [S for S in itertools.combinations(alphas, s) if f2_rank(S) == m]
        hits = 0
        best_res = np.inf
        for S in cands:
            ok, res, a = unimodular_feasible(S, m, n_starts=12)
            best_res = min(best_res, res)
            if ok:
                hits += 1
                print(f"    FEASIBLE s={s}: {S}, coeffs {np.round(a,4)}")
                break
        print(f"    s={s}: {len(cands)} spanning supports tested, feasible: {hits}, "
              f"best max|res| = {best_res:.3e}")
