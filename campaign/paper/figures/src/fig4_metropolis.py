"""
fig4_metropolis.py  --  data for Figure 4 ("the constant 1/2 is Glauber-specific").

Re-runs the dossier's extremal search (final_metropolis_sup.py is imported and its `batch`
worker reused verbatim, with the SAME seeds, so the numbers reproduce final_metropolis_sup.out)
for three weight families, d = 2,3,4,5:

  G   Glauber      inner 1/(1+e^{nu/2})   outer 1/(2 cosh(nu/4))    [ sup = 1/2, THEOREM 3 ]
  Ma  Metropolis, literal reading of GCDK main.tex l.2168:
      inner min(1,e^{-nu/2}),  outer 1/(2 cosh(nu/4))  (their S_c is left unchanged)
  Mb  Metropolis, self-consistent reading:
      inner min(1,e^{-nu/2}),  outer e^{-|nu|/4} = rho^{-1/4} S^{[sqrt gamma]} rho^{1/4}
      (this column is K(gamma_M), since gamma_M(0)^{3/2} = 1)

Protocol (unchanged from the dossier): 5 independent batches per (variant, d), each 20 random
L-BFGS-B starts plus a Nelder-Mead polish of the batch winner.  Reported value = max over the
5 batch maxima; reported error bar = (max - min) over the 5 batch maxima, i.e. an honest
OPTIMISER CONVERGENCE spread, not a statistical error.  Three significant digits are all that
this protocol supports and all that the figure shows.

Also emitted: the exact algebraic 2x2 witness of Theorem 9,
  H = diag(0, ln 16), A = (1/sqrt2)[[1,-1],[1,1]]  =>  ||S_c[D]|| = 49/128 + 3 sqrt(1649)/640
                                                                  = 0.5731619422273152 > 1/2,
computed here in exact rational/surd arithmetic (Fraction + mpmath) AND by the same float code
path used for the searches, as a consistency check.

Outputs:
    data/fig4_suprema.csv    d, G, G_err, Ma, Ma_err, Mb, Mb_err
    data/fig4_witness.csv    d, value          (the certified point above 1/2)

Run:  python3 src/fig4_metropolis.py     (cwd = campaign/paper/figures; ~5 min, 5 processes)
"""
import os
import sys
from fractions import Fraction
from multiprocessing import Pool

import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, os.pardir, "data")
DOSSIER = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir, os.pardir,
                                       "attempts", "gibbs-mixing-3"))
sys.path.insert(0, DOSSIER)
os.makedirs(OUT, exist_ok=True)

import final_metropolis_sup as fms            # noqa: E402  (heavy code is under __main__)

SEEDS = [101, 202, 303, 404, 505]
DIMS = [2, 3, 4, 5]
OFFSET = {"Ma": 0, "Mb": 13, "G": 29}         # Ma/Mb offsets are the dossier's

if __name__ == "__main__":
    res = {}
    for v in ("G", "Ma", "Mb"):
        for d in DIMS:
            jobs = [(d, v, s + 7919 * d + OFFSET[v], 20) for s in SEEDS]
            with Pool(len(jobs)) as pool:
                rows = pool.map(fms.batch, jobs)
            vals = np.array([r[3] for r in rows])
            res[(v, d)] = (vals.max(), vals.max() - vals.min())
            print("fig4: %-3s d=%d  sup = %.10f  +- %.2e" % (v, d, vals.max(),
                                                             vals.max() - vals.min()), flush=True)

    with open(os.path.join(OUT, "fig4_suprema.csv"), "w") as fh:
        fh.write("d,G,G_err,Ma,Ma_err,Mb,Mb_err\n")
        for d in DIMS:
            fh.write("%d,%.10f,%.3e,%.10f,%.3e,%.10f,%.3e\n"
                     % (d, res[("G", d)][0], res[("G", d)][1],
                        res[("Ma", d)][0], res[("Ma", d)][1],
                        res[("Mb", d)][0], res[("Mb", d)][1]))

    # ------------------------------------------------ exact Theorem 9 witness
    x = [Fraction(1), Fraction(4)]                       # H = diag(0, ln 16)
    m = [[min(Fraction(1), x[i] / x[k]) for i in range(2)] for k in range(2)]
    A = [[Fraction(1), Fraction(-1)], [Fraction(1), Fraction(1)]]      # times 1/sqrt2
    B = [[m[k][i] * A[k][i] for i in range(2)] for k in range(2)]      # times 1/sqrt2
    D = [[sum(B[k][i] * B[k][j] for k in range(2)) / 2 for j in range(2)] for i in range(2)]
    G = [[D[i][j] * Fraction(1) * (Fraction(1, 2) if i == j else Fraction(2, 5))
          for j in range(2)] for i in range(2)]           # sqrt(x_i x_j)/(x_i+x_j): 1/2, 2/5
    tr, det = G[0][0] + G[1][1], G[0][0] * G[1][1] - G[0][1] * G[1][0]
    mp.mp.dps = 40
    lam = mp.mpf(tr.numerator) / tr.denominator / 2 + mp.sqrt(
        (mp.mpf(tr.numerator) / tr.denominator / 2) ** 2 - mp.mpf(det.numerator) / det.denominator)
    closed = mp.mpf(49) / 128 + 3 * mp.sqrt(1649) / 640
    Efl, Afl = np.array([0.0, np.log(16.0)]), np.array([[1.0, -1.0], [1.0, 1.0]]) / np.sqrt(2)
    flt = fms.rat(Efl, Afl, "Ma")
    assert abs(lam - closed) < mp.mpf("1e-30"), (lam, closed)
    assert abs(float(closed) - flt) < 1e-14, (closed, flt)
    print("fig4: exact 2x2 witness: tr = %s, det = %s" % (tr, det))
    print("fig4: ||S_c[D]|| = 49/128 + 3 sqrt(1649)/640 = %s" % mp.nstr(closed, 17))
    print("fig4: same via the float search code path      = %.16f" % flt)

    with open(os.path.join(OUT, "fig4_witness.csv"), "w") as fh:
        fh.write("d,value\n2,%.10f\n" % float(closed))

    print("fig4: Glauber column is a THEOREM (kappa(d) = 1/2 exactly); the G rows above are the")
    print("      matching numerical anchors -- max excess over 1/2 = %+.2e"
          % max(res[("G", d)][0] - 0.5 for d in DIMS))
    print("fig4: wrote fig4_suprema.csv, fig4_witness.csv")
