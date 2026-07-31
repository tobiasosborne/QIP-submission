"""
fig1_filters.py  --  data for Figure 1 ("the two filters and the Pick criterion").

Panel (a): the two detailed-balance filter functions on the Bohr axis nu,
             Glauber     sqrt(gamma_G(nu)) = 1/(1+e^{nu/2})        [ = the multiplier of S^- ]
             Metropolis  sqrt(gamma_M(nu)) = min(1, e^{-nu/2})     [ = the multiplier of S^M ]
           together with the outer multiplier of GCDK's S_c,  1/(2 cosh(nu/4)).
           (Dictionary re-derived in final.md section 1 from arXiv:2405.20322 main.tex
           l.591, 869, 1053, 1060, 2076.)

Panel (b): the Pick matrix that drives the proof,
             P_ij = (1 - m_i m_j) * Gamma_ij ,   Gamma_ij = 2 sqrt(x_i x_j)/(x_i + x_j),
           with  m_i = x_i/(lambda + x_i)   (Glauber, Lemma 2: P = Delta (J + lambda C) Delta >= 0)
           and   m_i = min(1, x_i/lambda)   (Metropolis, Theorem 8: P is NOT PSD in general).
           Node set x = (2, 1/2), i.e. exactly the witness of Theorem 8; lambda swept over
           [1/20, 20].  lambda_min(P) is computed by numpy.linalg.eigvalsh in float64 and
           cross-checked in exact rational arithmetic at the two witness points lambda = 1, 2.

Also computes, for the caption, the failure frequency of the Metropolis Pick criterion over
random node sets (fixed seed), reproducing the protocol of metropolis.py (dossier: 1207/2000).

Outputs (comma-separated, one header line):
    data/fig1_filters.csv    nu, fG, fM, fc
    data/fig1_pick.csv       lam, mineig_G, mineig_M
    data/fig1_summary.csv    key, value           (numbers quoted in the caption)

Run:  python3 src/fig1_filters.py      (cwd = campaign/paper/figures)
"""
import os
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, os.pardir, "data")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- panel (a)
nu = np.linspace(-10.0, 10.0, 801)
fG = np.exp(-np.logaddexp(0.0, nu / 2.0))          # 1/(1+e^{nu/2}), overflow-free
fM = np.exp(np.minimum(0.0, -nu / 2.0))            # min(1, e^{-nu/2})
a = np.abs(nu) / 4.0
fc = np.exp(-a) / (1.0 + np.exp(-2.0 * a))         # 1/(2 cosh(nu/4))

with open(os.path.join(OUT, "fig1_filters.csv"), "w") as fh:
    fh.write("nu,fG,fM,fc\n")
    for row in zip(nu, fG, fM, fc):
        fh.write("%.10g,%.12g,%.12g,%.12g\n" % row)

# ---------------------------------------------------------------- panel (b)
X = np.array([2.0, 0.5])                            # the Theorem 8 node set
GAMMA = 2.0 * np.sqrt(np.outer(X, X)) / (X[:, None] + X[None, :])


def pick(lam, weight):
    if weight == "G":
        m = X / (lam + X)
    else:
        m = np.minimum(1.0, X / lam)
    return (1.0 - np.outer(m, m)) * GAMMA


lam = np.exp(np.linspace(np.log(0.05), np.log(20.0), 601))
eg = np.array([np.linalg.eigvalsh(pick(l, "G"))[0] for l in lam])
em = np.array([np.linalg.eigvalsh(pick(l, "M"))[0] for l in lam])

with open(os.path.join(OUT, "fig1_pick.csv"), "w") as fh:
    fh.write("lam,mineig_G,mineig_M\n")
    for row in zip(lam, eg, em):
        fh.write("%.10g,%.12g,%.12g\n" % row)

# exact-rational cross-check of Theorem 8 at lambda = 1 and lambda = 2, in the
# congruent rational coordinates Q_ij = 2(1 - m_i m_j)/(x_i + x_j) (same inertia as P).
xq = [Fraction(2), Fraction(1, 2)]
detQ = {}
for L in (Fraction(1), Fraction(2)):
    mq = [min(Fraction(1), xi / L) for xi in xq]
    Q = [[2 * (1 - mq[i] * mq[j]) / (xq[i] + xq[j]) for j in range(2)] for i in range(2)]
    detQ[str(L)] = Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]

# ------------------------------------------- Metropolis Pick-failure frequency
rng = np.random.default_rng(20260731)
NSAMP, DIM, fail = 2000, 3, 0
for _ in range(NSAMP):
    x = np.exp(rng.uniform(-3.0, 3.0, DIM))
    l = float(np.exp(rng.uniform(-3.0, 3.0)))
    G = 2.0 * np.sqrt(np.outer(x, x)) / (x[:, None] + x[None, :])
    m = np.minimum(1.0, x / l)
    if np.linalg.eigvalsh((1.0 - np.outer(m, m)) * G)[0] < -1e-12:
        fail += 1
# same sweep for Glauber weights: must never fail (Lemma 2)
failG = 0
for _ in range(NSAMP):
    x = np.exp(rng.uniform(-3.0, 3.0, DIM))
    l = float(np.exp(rng.uniform(-3.0, 3.0)))
    G = 2.0 * np.sqrt(np.outer(x, x)) / (x[:, None] + x[None, :])
    m = x / (l + x)
    if np.linalg.eigvalsh((1.0 - np.outer(m, m)) * G)[0] < -1e-12:
        failG += 1

METRO_WITNESS = 49.0 / 128.0 + 3.0 * np.sqrt(1649.0) / 640.0

rows = [
    ("mineig_M_min", float(em.min())),
    ("mineig_M_at_lam2", float(np.linalg.eigvalsh(pick(2.0, "M"))[0])),
    ("mineig_G_min", float(eg.min())),
    ("detQ_lam1_exact_num", float(detQ["1"].numerator)),
    ("detQ_lam1_exact_den", float(detQ["1"].denominator)),
    ("detQ_lam2_exact_num", float(detQ["2"].numerator)),
    ("detQ_lam2_exact_den", float(detQ["2"].denominator)),
    ("metropolis_pick_failures", float(fail)),
    ("metropolis_pick_samples", float(NSAMP)),
    ("glauber_pick_failures", float(failG)),
    ("glauber_pick_samples", float(NSAMP)),
    ("metropolis_exact_witness", METRO_WITNESS),
    ("glauber_sharp_constant", 0.5),
]
with open(os.path.join(OUT, "fig1_summary.csv"), "w") as fh:
    fh.write("key,value\n")
    for k, v in rows:
        fh.write("%s,%.12g\n" % (k, v))

print("fig1: min eig of Metropolis Pick matrix over the sweep = %.6f (at lambda=2: %.6f)"
      % (em.min(), np.linalg.eigvalsh(pick(2.0, "M"))[0]))
print("fig1: exact det Q  lambda=1: %s   lambda=2: %s   (Theorem 8)"
      % (detQ["1"], detQ["2"]))
print("fig1: Glauber min eig over sweep = %.3e (>= 0 by Lemma 2)" % eg.min())
print("fig1: Metropolis Pick criterion fails in %d/%d random d=3 samples; Glauber %d/%d"
      % (fail, NSAMP, failG, NSAMP))
print("fig1: exact 2x2 Metropolis witness 49/128 + 3*sqrt(1649)/640 = %.16f" % METRO_WITNESS)
print("fig1: wrote fig1_filters.csv, fig1_pick.csv, fig1_summary.csv")
