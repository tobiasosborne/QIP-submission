"""
The Metropolis variant: replace S^- by S^{[sqrt(gamma_M)]}, multiplier
  h(nu) = min(1, e^{-nu/2})  i.e.  h_{ij} = min(1, x_j/x_i).
GCDK (2405.20322, line 2168) assert the same O(.) bound holds; the sharp
constant is not conjectured there.  Two questions:
  (Q1) does our Pick-matrix criterion hold for Metropolis?  (predicted: NO)
  (Q2) is the sharp constant still 1/2, or larger?
"""
import numpy as np
from scipy.optimize import minimize
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

rng = np.random.default_rng(161803)


def gram(x):
    return 2 * np.sqrt(np.outer(x, x)) / (x[:, None] + x[None, :])


def ratio_M(E, A):
    x = np.exp(np.asarray(E, float) / 2)
    h = np.minimum(1.0, x[None, :] / x[:, None])
    B = h * A
    D = B.conj().T @ B
    M = (np.sqrt(np.outer(x, x)) / (x[:, None] + x[None, :])) * D
    return np.linalg.norm(M, 2) / np.linalg.norm(A, 2) ** 2


print("=== Q1: Pick matrix [(1 - m_i m_j) Gamma_ij] with m_i = min(1, x_i/lam) ===")
bad = 0
for trial in range(2000):
    d = int(rng.integers(2, 7))
    x = np.exp(rng.uniform(-6, 6, d))
    lam = float(np.exp(rng.uniform(-6, 6)))
    m = np.minimum(1.0, x / lam)
    P = (1 - np.outer(m, m)) * gram(x)
    if np.linalg.eigvalsh(P).min() < -1e-10 * max(1, np.abs(P).max()):
        bad += 1
print(f"  Pick matrix NOT PSD in {bad}/2000 random samples "
      f"-> our per-k contraction argument does not transfer verbatim.")
# explicit tiny counterexample
x = np.array([2.0, 0.5]); lam = 1.0
m = np.minimum(1.0, x / lam)
P = (1 - np.outer(m, m)) * gram(x)
print("  explicit: x=(2,0.5), lam=1 -> m=(1,0.5), Pick =\n", P,
      "\n  eigenvalues:", np.linalg.eigvalsh(P))

print()
print("=== Q2: numerical sup of the Metropolis ratio ===")
GMAX = 6.0


def unpack(p, d):
    g = np.clip(p[: d - 1], -20, GMAX)
    E = np.concatenate([[0.0], np.cumsum(np.exp(g))])
    a = p[d - 1:]
    A = (a[: d * d] + 1j * a[d * d:]).reshape(d, d)
    return E, A


def negF(p, d):
    E, A = unpack(p, d)
    if np.linalg.norm(A, 2) < 1e-10:
        return 0.0
    return -ratio_M(E, A)


for d in [2, 3, 4]:
    best, bp = -1, None
    for _ in range(40):
        p0 = np.concatenate([rng.uniform(-2, GMAX, d - 1), rng.normal(0, 1, 2 * d * d)])
        r = minimize(negF, p0, args=(d,), method="L-BFGS-B",
                     options={"maxiter": 3000, "maxfun": 60000, "ftol": 1e-16})
        if -r.fun > best:
            best, bp = -r.fun, r.x
    E, A = unpack(bp, d)
    print(f"  d={d}: sup ratio_M ~ {best:.12f}   (E spread {E[-1]-E[0]:.2f})")
    if best > 0.5 + 1e-9:
        np.set_printoptions(precision=5, suppress=True, linewidth=150)
        print("    >>> EXCEEDS 1/2. E =", E, "\n    |A| =\n", np.abs(A / np.linalg.norm(A, 2)))
