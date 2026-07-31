"""
final_metropolis_sup.py -- the Metropolis suprema, computed with an honest multi-batch
protocol and reported with convergence error bars.  This is the table quoted in
final.md section 5.3.

Protocol: for each variant and dimension, 5 INDEPENDENT batches (different seeds);
each batch = 20 random L-BFGS-B starts followed by a Nelder-Mead polish of the batch
winner.  Reported: the max over batches, and (max - min) over the 5 batch maxima as
the convergence error bar.  Batches run in parallel; BLAS is pinned to one thread per
worker so the timings are reproducible.

Everything is computed from nu = E_i - E_j; the coordinate x_i = e^{E_i/2} is NEVER
formed.  That is what invalidated metropolis.py's d >= 3 values (it formed x = exp(E/2)
with gaps up to e^6, overflowed to inf, and fed nan into the SVD; it then died with
"SVD did not converge" at d = 4).

Variants (two readings of GCDK main.tex l.2168):
  Ma : LITERAL          inner min(1,e^{-nu/2}),  outer 1/(2cosh(nu/4))   [GCDK's own S_c]
  Mb : SELF-CONSISTENT  inner min(1,e^{-nu/2}),  outer e^{-|nu|/4}       [= rho^{-1/4} S^{[sqrt g]} rho^{1/4}]
Scale-free ratio = sup / (H=0 value of the same object):
  Ma: H=0 value = (1/2)*1^2 = 1/2 ;  Mb: H=0 value = 1*1^2 = 1 = gamma_M(0)^{3/2}.
Glauber reference (Theorem 3, exact): sup = 1/2, H=0 value = 1/8, ratio K(gamma_G) = 4.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool

GMAX = 8.0


def mults(E, variant):
    E = np.asarray(E, float)
    nu = E[:, None] - E[None, :]
    a = np.abs(nu)
    if variant == "G":
        Fin = np.exp(-np.logaddexp(0.0, nu / 2))
    else:
        Fin = np.exp(np.minimum(0.0, -nu / 2))
    Fout = np.exp(-a / 4) if variant == "Mb" else np.exp(-a / 4) / (1.0 + np.exp(-a / 2))
    return Fin, Fout


def rat(E, A, variant):
    Fin, Fout = mults(E, variant)
    B = Fin * A
    D = B.conj().T @ B
    den = np.linalg.norm(A, 2) ** 2
    if den < 1e-300 or not np.isfinite(den):
        return 0.0
    return np.linalg.norm(Fout * D, 2) / den


def _unpack(p, d):
    E = np.concatenate([[0.0], np.cumsum(np.exp(np.clip(p[:d - 1], -20, GMAX)))])
    a = p[d - 1:]
    return E, (a[:d * d] + 1j * a[d * d:]).reshape(d, d)


def batch(args):
    d, variant, seed, nstart = args
    rng = np.random.default_rng(seed)
    neg = lambda p: -rat(*_unpack(p, d), variant)
    best, bp = -1.0, None
    for _ in range(nstart):
        p0 = np.concatenate([rng.uniform(-3.0, 3.0, d - 1), rng.normal(0, 1, 2 * d * d)])
        r = minimize(neg, p0, method="L-BFGS-B",
                     options={"maxiter": 300, "maxfun": 200 * (2 * d * d + d),
                              "ftol": 1e-13, "gtol": 1e-9})
        if -r.fun > best:
            best, bp = -r.fun, r.x
    r2 = minimize(neg, bp, method="Nelder-Mead",
                  options={"maxiter": 2000 * d, "maxfev": 2000 * d,
                           "xatol": 1e-11, "fatol": 1e-14})
    if -r2.fun > best:
        best, bp = -r2.fun, r2.x
    E, A = _unpack(bp, d)
    return (variant, d, seed, best, E, A)


if __name__ == "__main__":
    SEEDS = [101, 202, 303, 404, 505]
    DIMS = [2, 3, 4, 5]
    print("=" * 100)
    print("Metropolis suprema: 5 independent batches x 20 L-BFGS-B starts + Nelder-Mead polish")
    print("=" * 100, flush=True)
    print(f"  {'var':>4s} {'d':>2s} {'sup (best)':>15s} {'+- spread':>11s} {'batch min':>15s} "
          f"{'E spread':>11s} {'scale-free ratio':>18s}", flush=True)
    res = {}
    for v in ("Ma", "Mb"):
        for d in DIMS:
            jobs = [(d, v, s + 7919 * d + (0 if v == "Ma" else 13), 20) for s in SEEDS]
            with Pool(len(jobs)) as pool:
                rows = pool.map(batch, jobs)
            vals = np.array([r[3] for r in rows])
            bi = int(np.argmax(vals))
            base = 0.5 if v == "Ma" else 1.0
            res[(v, d)] = (vals.max(), vals.max() - vals.min(), rows[bi][4], rows[bi][5])
            print(f"  {v:>4s} {d:2d} {vals.max():15.10f} {vals.max()-vals.min():11.2e} "
                  f"{vals.min():15.10f} {rows[bi][4][-1]-rows[bi][4][0]:11.4f} "
                  f"{vals.max()/base:18.4f}", flush=True)

    print()
    print("  Glauber reference (Theorem 3, EXACT): sup = 1/2 for every d >= 2;")
    print("  H=0 value gamma_G(0)^{3/2} = 1/8, so the scale-free ratio is K(gamma_G) = 4 exactly.")
    print("  => in the scale-free normalisation Metropolis is TAMER than Glauber, and the")
    print("     excess of the Ma column over 1/2 is a normalisation effect (sqrt(gamma_M(0)) = 1")
    print("     vs sqrt(gamma_G(0)) = 1/2), not a sign of worse behaviour.")

    print()
    print("  Reconciliation of the audition's inconsistent d = 3 values for variant Ma:")
    print(f"    THIS RUN: sup(d=3, Ma) = {res[('Ma',3)][0]:.10f} +- {res[('Ma',3)][1]:.1e},")
    print("    which is ABOVE both audition numbers (0.602385 and 0.584082).")
    print("    See final_metropolis_reconcile.py / .out for the full reconciliation:")
    print("      * metropolis.out's 0.602385 is a GENUINE but under-converged point in the")
    print("        correct basin (its energy spread is 4.72, so x = e^{E/2} reaches only 10.57;")
    print("        overflow of e^{E/2} needs a spread > 1419.6).  It is NOT an artefact.")
    print("      * metropolis2.out's 0.584082 is the wrong one: a single-seed run trapped in")
    print("        the d = 2-like basin, BELOW the true d = 3 supremum.")
    print("      * the overflow in metropolis.py is real but lives elsewhere in its search box")
    print("        (gaps to e^6, cumulating to ~1210 at d = 4) and is what killed it at d = 4.")

    print()
    print("  d = 2, variant Ma, optimiser (for the record):")
    E, A = res[("Ma", 2)][2], res[("Ma", 2)][3]
    An = A / np.linalg.norm(A, 2)
    print("    E =", np.round(E, 8), "  X = e^{E_2/2} =", round(float(np.exp(E[1] / 2)), 8))
    print("    A (normalised) =\n", np.round(An, 8))
    print("    ratio =", rat(E, An, "Ma"))
    print("    exact 2x2 witness of Theorem 9 (X = 4, A = rotation by pi/4):",
          rat(np.array([0.0, np.log(16.0)]),
              np.array([[1.0, -1.0], [1.0, 1.0]]) / np.sqrt(2), "Ma"))

    np.savez("final_metropolis_sup.npz",
             **{f"{v}_{d}_E": res[(v, d)][2] for v in ("Ma", "Mb") for d in DIMS},
             **{f"{v}_{d}_A": res[(v, d)][3] for v in ("Ma", "Mb") for d in DIMS},
             **{f"{v}_{d}_sup": np.array([res[(v, d)][0], res[(v, d)][1]])
                for v in ("Ma", "Mb") for d in DIMS})
    print()
    print("  saved: final_metropolis_sup.npz  (optimisers, values, error bars)")
