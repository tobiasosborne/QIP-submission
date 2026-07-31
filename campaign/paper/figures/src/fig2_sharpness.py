"""
fig2_sharpness.py  --  data for Figure 2 ("the constant 1/2 is optimal and is not attained").

The extremal family of Theorem 3: d = 2, H = diag(0, T), A = |1><2|, x = (1, X), X = e^{T/2}.
Then S_c[(S^-[A])^dag S^-[A]] has the single entry (1/2) X^2/(1+X)^2, so

        r(T) = (1/2) e^T / (1 + e^{T/2})^2 ,        r(0) = 1/8 = kappa(1),
        r(T) -> 1/2 strictly from below as T -> oo   (sup = 1/2 not attained).

Panel (a) is r(T) on T in [0, 30].
Panel (b) is the deficit 1/2 - r(T) on log scale out to T = 200, evaluated at 60 decimal
digits with mpmath (float64 underflows the deficit below T ~ 75), with the four anchors
T = 10, 50, 100, 200 marked.

Both panels are cross-checked against the *general* (d-dimensional, unrestricted A)
maximiser: the L-BFGS-B search of the dossier's kill_test2.py protocol is re-run here for
d = 2,...,8,10 with fixed seeds, and the resulting max ratios are written out; every one
must sit at 1/2 to ~1e-13 and never above it by more than one ulp.

Outputs:
    data/fig2_family.csv      T, r          (panel a, float64)
    data/fig2_deficit.csv     T, deficit    (panel b, mpmath 60 digits)
    data/fig2_anchors.csv     T, deficit    (the four quoted anchors, mpmath 60 digits)
    data/fig2_dimsearch.csv   d, maxratio, excess    (unrestricted search, for the caption)

Run:  python3 src/fig2_sharpness.py     (cwd = campaign/paper/figures)
"""
import os
import sys

import numpy as np
import mpmath as mp
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, os.pardir, "data")
DOSSIER = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir, os.pardir,
                                       "attempts", "gibbs-mixing-3"))
sys.path.insert(0, DOSSIER)
os.makedirs(OUT, exist_ok=True)

mp.mp.dps = 60


def r_exact(T):
    """(1/2) X^2/(1+X)^2 with X = e^{T/2}, at the current mpmath precision."""
    X = mp.e ** (mp.mpf(T) / 2)
    return (X * X) / (2 * (1 + X) ** 2)


# ---------------------------------------------------------------- panel (a)
Ts = np.linspace(0.0, 30.0, 601)
with open(os.path.join(OUT, "fig2_family.csv"), "w") as fh:
    fh.write("T,r\n")
    for T in Ts:
        fh.write("%.10g,%.14g\n" % (T, float(r_exact(T))))

# ---------------------------------------------------------------- panel (b)
Td = np.linspace(0.0, 200.0, 801)
with open(os.path.join(OUT, "fig2_deficit.csv"), "w") as fh:
    fh.write("T,deficit\n")
    for T in Td:
        fh.write("%.10g,%.6e\n" % (T, mp.mpf(0.5) - r_exact(T)))

ANCH = [10, 50, 100, 200]
with open(os.path.join(OUT, "fig2_anchors.csv"), "w") as fh:
    fh.write("T,deficit\n")
    for T in ANCH:
        fh.write("%d,%.6e\n" % (T, mp.mpf(0.5) - r_exact(T)))

# ------------------------------------------- unrestricted maximisation over (E, A)
# Same objective and parametrisation as the dossier's kill_test2.py, fixed seeds.
def mults(E):
    E = np.asarray(E, float)
    nu = E[:, None] - E[None, :]
    Fm = np.exp(-np.logaddexp(0.0, nu / 2.0))            # 1/(1+e^{nu/2})
    ay = np.abs(nu) / 4.0
    Fc = np.exp(-ay) / (1.0 + np.exp(-2.0 * ay))         # 1/(2 cosh(nu/4))
    return Fm, Fc


def ratio(E, A):
    Fm, Fc = mults(E)
    B = Fm * A
    D = B.conj().T @ B
    den = np.linalg.norm(A, 2) ** 2
    if den < 1e-300 or not np.isfinite(den):
        return 0.0
    return np.linalg.norm(Fc * D, 2) / den


def unpack(p, d, gmax):
    E = np.concatenate([[0.0], np.cumsum(np.exp(np.clip(p[:d - 1], -20, gmax)))])
    a = p[d - 1:]
    return E, (a[:d * d] + 1j * a[d * d:]).reshape(d, d)


rows = []
for d in (2, 3, 4, 5, 6, 7, 8, 10):
    rng = np.random.default_rng(4242 + d)
    gmax = 6.0
    best = -1.0
    for _ in range(24):
        p0 = np.concatenate([rng.uniform(-1.0, 5.0, d - 1), rng.normal(0, 1, 2 * d * d)])
        res = minimize(lambda p: -ratio(*unpack(p, d, gmax)), p0, method="L-BFGS-B",
                       options={"maxiter": 400, "maxfun": 200 * (2 * d * d + d),
                                "ftol": 1e-14, "gtol": 1e-10})
        best = max(best, -res.fun)
    rows.append((d, best, best - 0.5))
    print("fig2: d=%2d  max ratio = %.14f   excess over 1/2 = %+.3e" % (d, best, best - 0.5))

with open(os.path.join(OUT, "fig2_dimsearch.csv"), "w") as fh:
    fh.write("d,maxratio,excess\n")
    for d, b, e in rows:
        fh.write("%d,%.14f,%.3e\n" % (d, b, e))

print("fig2: r(0) = %s  (= 1/8 = kappa(1))" % mp.nstr(r_exact(0), 20))
for T in ANCH:
    print("fig2: T=%3d  1/2 - r = %s" % (T, mp.nstr(mp.mpf(0.5) - r_exact(T), 6)))
print("fig2: largest excess over 1/2 across the unrestricted search = %+.3e"
      % max(e for _, _, e in rows))
print("fig2: wrote fig2_family.csv, fig2_deficit.csv, fig2_anchors.csv, fig2_dimsearch.csv")
