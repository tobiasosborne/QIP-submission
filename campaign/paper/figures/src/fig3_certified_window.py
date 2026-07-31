"""
fig3_certified_window.py  --  data for Figure 3 ("the certified window on GCDK's lattice model").

Model: GCDK's own spectral-gap setting (arXiv:2405.20322, sec:spectral_gap): a chain of n
qubits with T[.] = sum_{a in Lambda} sum_{alpha in [3]} sigma^a_alpha [.] sigma^a_alpha, for
which ||T|| = ||T^dag[I]|| = 3n exactly.  The discriminant (= frustration-free parent
Hamiltonian of |sqrt(rho)>) obeys  ||D|| <= (1/4)||T|| + 2c||T^dag[I]||, where c is a
certificate for ||S_c[D]||/||T^dag[I]||.  Three certificates:

  (T) this work    c = 1/2   (optimal, Theorem 3)          ->  ||D|| <=    3.75 n
  (N) naive        c = 3/8 + L/2, L = 1 + ln(1+b||H||)/pi  ->  ||D|| <=   19.19 n  at b||H|| = 1e6
  (G) published    c = C_pub, OUR RECONSTRUCTION of GCDK's O(.)  ->  ||D|| <= (0.75 + 6 C_pub) n

C_pub is reconstruction-dependent.  FIVE readings of their appendix proof are computed here
(the four of the dossier's final_constants.py plus referee 2's prop:TruncatedIntegral reading
R0), giving C_pub in [647.9, 1243.7]; the band is what the figure plots, and R2 = 960.9 is the
adopted central reading.  GCDK never state a constant -- they write O(.) -- and the figure and
caption must say so.

Certified relative gap: GCDK's thr:spectral_gap_continuous_intro gives Delta >= 1/2 for all
beta < beta*, beta* independent of |Lambda|, so Delta/||D|| >= 1/(2 * certificate).

Measured points: the EXACT parent Hamiltonian on the doubled space (dimension 4^n) is built by
the dossier's final_discriminant.py, which is imported here (its stdout is captured, not
suppressed: it is echoed to data/fig3_discriminant_run.log) and whose 24 instances -- two
Hamiltonian families (TFIM sum sz sz + 0.7 sum sx; random nearest-neighbour Heisenberg-type),
n = 1..4, beta in {0.2, 1, 3} -- provide the measured ||D||.  That module checks hermiticity,
top eigenvalue 0 and frustration-freeness on every instance.

Outputs:
    data/fig3_certificates.csv   n, ours, naive, pub_lo, pub_adopt, pub_hi,
                                 rg_ours, rg_naive, rg_pub_lo, rg_pub_adopt, rg_pub_hi
    data/fig3_measured.csv       n, normD, normD_over_n, beta, family
    data/fig3_readings.csv       reading, C_pub, coeff_of_n, rel_gap_denom, factor_vs_ours
    data/fig3_discriminant_run.log   stdout of final_discriminant.py, for the record

Run:  python3 src/fig3_certified_window.py     (cwd = campaign/paper/figures)
"""
import contextlib
import io
import os
import sys

from mpmath import mp, mpf, exp, log, pi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, os.pardir, "data")
DOSSIER = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir, os.pardir,
                                       "attempts", "gibbs-mixing-3"))
os.makedirs(OUT, exist_ok=True)
mp.dps = 40

# ----------------------------------------------------- C_pub, all five readings
# GCDK's own chain, evaluated exactly: each of the two geometric sums carries the
# factor 1/2 from ||S_c[A]|| <= ||A||/2 that they invoke one line earlier, so the sum is
# (1+e^{1/4})/(2(1-e^{-1/4})) = 5.1628, not their rounded shorthand 5.81.
INNER = (1 + (1 + exp(mpf(1) / 4)) / (2 * (1 - exp(-mpf(1) / 4)))) ** 2   # = 37.9804


def outer(B):
    """sum_{l in Z} e^{-|l|/4} e^{1/4} B(|l|)."""
    tot = mpf(0)
    for l in range(0, 4000):
        tot += (1 if l == 0 else 2) * exp(-mpf(l) / 4) * exp(mpf(1) / 4) * B(l)
    return tot


READINGS = [
    # label, B(|l|)  -- |l|+1 bounds ||H'_lambda|| in their appendix proof
    ("R0", lambda l: 1 + log(1 + (mpf(l) + 1) / 2) / pi),   # prop:TruncatedIntegral (referee 2)
    ("R1", lambda l: 1 + log(mpf(l) + 2) / pi),             # cor:concreteBounds applied to S^pm
    ("R3", lambda l: mpf("1.09") + log(mpf(l) + 2) / pi),   # faithful, cor's own 0.59
    ("R2", lambda l: mpf(3) / 2 + log(mpf(l) + 2) / pi),    # FAITHFUL, adopted
    ("R4", lambda l: 1 + log(mpf(l) + 2)),                  # literal shorthand (dropped 1/pi)
]
CPUB = {lab: INNER * outer(B) for lab, B in READINGS}
C_LO, C_HI, C_AD = min(CPUB.values()), max(CPUB.values()), CPUB["R2"]

# L from inside the proof of GCDK Prop. 5 (the same statement reading R0 uses):
#   ||S||_{inf->inf} <= 1/2 + ln(1 + ||H||/2)/pi
L_1e6 = mpf(1) / 2 + log(1 + mpf("1e6") / 2) / pi
C_NAIVE = mpf(3) / 8 + L_1e6 / 2

# coefficient of n in the certificate for ||D||:  0.75 + 6c   (since ||T|| = ||T^dag[I]|| = 3n)
coef = lambda c: mpf("0.75") + 6 * c
K_OURS, K_NAIVE = coef(mpf(1) / 2), coef(C_NAIVE)
K_LO, K_AD, K_HI = coef(C_LO), coef(C_AD), coef(C_HI)

# ------------------------------------------------------------------ curves
NS = list(range(1, 65))
with open(os.path.join(OUT, "fig3_certificates.csv"), "w") as fh:
    fh.write("n,ours,naive,pub_lo,pub_adopt,pub_hi,"
             "rg_ours,rg_naive,rg_pub_lo,rg_pub_adopt,rg_pub_hi\n")
    for n in NS:
        vals = [K_OURS * n, K_NAIVE * n, K_LO * n, K_AD * n, K_HI * n]
        rg = [1 / (2 * v) for v in vals]
        fh.write("%d," % n + ",".join("%.8g" % float(v) for v in vals + rg) + "\n")

with open(os.path.join(OUT, "fig3_readings.csv"), "w") as fh:
    fh.write("reading,C_pub,coeff_of_n,rel_gap_denom,factor_vs_ours\n")
    for lab, _ in READINGS:
        c = CPUB[lab]
        fh.write("%s,%.4f,%.4f,%.1f,%.1f\n" % (lab, float(c), float(coef(c)),
                                               float(2 * coef(c)), float(coef(c) / K_OURS)))
    fh.write("naive1e6,%.4f,%.4f,%.1f,%.2f\n" % (float(C_NAIVE), float(K_NAIVE),
                                                 float(2 * K_NAIVE), float(K_NAIVE / K_OURS)))
    fh.write("thiswork,0.5000,%.4f,%.1f,1.00\n" % (float(K_OURS), float(2 * K_OURS)))

# ---------------------------------------------- measured ||D||, exact diagonalisation
sys.path.insert(0, DOSSIER)
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    import final_discriminant as fd            # noqa: E402  (module body runs the 24 instances)
with open(os.path.join(OUT, "fig3_discriminant_run.log"), "w") as fh:
    fh.write(_buf.getvalue())

FAMILY = {"tfim": 0, "heis-random": 1}
with open(os.path.join(OUT, "fig3_measured.csv"), "w") as fh:
    fh.write("n,normD,normD_over_n,beta,family\n")
    for kind, n, beta, r, *_ in fd.rows:
        fh.write("%d,%.10g,%.10g,%.3g,%d\n"
                 % (n, r["normD"], r["normD"] / n, beta, FAMILY[kind]))

lo = min(r["normD"] / n for _, n, _, r, *_ in fd.rows)
hi = max(r["normD"] / n for _, n, _, r, *_ in fd.rows)
worst_sc = max(r["normScD"] / r["normTdagI"] for _, _, _, r, *_ in fd.rows)

print("fig3: C_pub readings " + "  ".join("%s=%.1f" % (l, float(CPUB[l])) for l, _ in READINGS))
print("fig3: C_pub band [%.1f, %.1f], adopted R2 = %.1f" % (float(C_LO), float(C_HI), float(C_AD)))
print("fig3: certificate coefficient of n:  ours %.2f | naive(1e6) %.2f | published [%.0f, %.0f]"
      % (float(K_OURS), float(K_NAIVE), float(K_LO), float(K_HI)))
print("fig3: certified relative gap:  1/(%.1f n) | 1/(%.1f n) | 1/(%.0f n) .. 1/(%.0f n)"
      % (float(2 * K_OURS), float(2 * K_NAIVE), float(2 * K_LO), float(2 * K_HI)))
print("fig3: improvement over the published certificate = %.0f .. %.0f x (adopted %.0f x)"
      % (float(K_LO / K_OURS), float(K_HI / K_OURS), float(K_AD / K_OURS)))
print("fig3: measured ||D|| over the 24 instances: [%.3f n, %.3f n]" % (lo, hi))
print("fig3: max ||S_c[D]||/||T^dag[I]|| over the 24 instances = %.6f  (bound 1/2)" % worst_sc)
print("fig3: wrote fig3_certificates.csv, fig3_measured.csv, fig3_readings.csv")
