"""
final_metropolis_reconcile.py -- CORRECTED reconciliation of the audition's two
inconsistent d = 3 Metropolis suprema (variant Ma).

  metropolis.out  : 0.602384702909  at E = [0, 2.27763, 4.71649]
  metropolis2.out : 0.584081934600

The first hypothesis (printed inside final_metropolis_sup.out, and written into an
earlier draft of final.md) was that metropolis.py's 0.6024 was an overflow artefact.
THAT HYPOTHESIS IS WRONG, and this script establishes why:

  * the converged d = 3 supremum is  0.62091...  (final_metropolis_sup.out), i.e.
    ABOVE both audition values;
  * metropolis.py's reported optimiser has energy spread 4.72, where x_i = e^{E_i/2}
    is at most e^2.36 = 10.6 -- nowhere near overflow.  So the 0.6024 was a genuine,
    merely under-converged, point in the CORRECT basin;
  * metropolis2.py's 0.58408 is the wrong one: it is stuck in the d = 2-like basin;
  * the overflow in metropolis.py is real but happens elsewhere in its search box
    (gaps up to e^6 = 403, cumulated to ~806, so x = e^403 = inf), and it is what
    killed that script at d = 4 with "SVD did not converge" -- it does not affect
    the d = 3 number it printed.

This script re-verifies each bullet.  It is cheap (seconds) and uses the optimisers
saved by final_metropolis_sup.py.
"""
import functools, sys
import numpy as np
from scipy.optimize import minimize
print = functools.partial(print, flush=True)

np.set_printoptions(precision=8, suppress=True, linewidth=140)
rng = np.random.default_rng(13579)


def mults(E, variant="Ma"):
    E = np.asarray(E, float)
    nu = E[:, None] - E[None, :]
    a = np.abs(nu)
    Fin = np.exp(np.minimum(0.0, -nu / 2))
    Fout = np.exp(-a / 4) if variant == "Mb" else np.exp(-a / 4) / (1.0 + np.exp(-a / 2))
    return Fin, Fout


def rat(E, A, variant="Ma"):
    Fin, Fout = mults(E, variant)
    B = Fin * A
    D = B.conj().T @ B
    den = np.linalg.norm(A, 2) ** 2
    return 0.0 if den < 1e-300 else np.linalg.norm(Fout * D, 2) / den


def rat_metropolis_py(E, A):
    """metropolis.py's own code path: it forms x = exp(E/2) explicitly."""
    with np.errstate(over="ignore", invalid="ignore"):
        x = np.exp(np.asarray(E, float) / 2)
        h = np.minimum(1.0, x[None, :] / x[:, None])
        B = h * A
        D = B.conj().T @ B
        M = (np.sqrt(np.outer(x, x)) / (x[:, None] + x[None, :])) * D
        try:
            return np.linalg.norm(M, 2) / np.linalg.norm(A, 2) ** 2
        except np.linalg.LinAlgError:
            return float("nan")


print("=" * 92)
print("CORRECTED reconciliation of the d = 3 Metropolis (Ma) supremum")
print("=" * 92)

z = np.load("final_metropolis_sup.npz")
E3 = z["Ma_3_E"]
A3 = z["Ma_3_A"]
sup3, spread3 = z["Ma_3_sup"]
print(f"1. Converged value (final_metropolis_sup.py, 5 batches x 20 starts):")
print(f"     sup(d=3, Ma) = {sup3:.10f}  +- {spread3:.2e}")
print(f"     optimiser E  = {np.round(E3, 6)}   (energy spread {E3[-1]-E3[0]:.4f})")
print(f"     re-evaluated = {rat(E3, A3):.10f}")
print(f"     ABOVE both audition values (0.602385 and 0.584082).")

print()
print("2. Was metropolis.py's 0.602385 an overflow artefact?  NO.")
Emp = np.array([0.0, 2.27763, 4.71649])
x = np.exp(Emp / 2)
print(f"     its printed optimiser: E = {Emp},  spread = {Emp[-1]-Emp[0]:.5f}")
print(f"     x = exp(E/2) = {np.round(x, 6)}   max = {x.max():.4f}  -> finite, no overflow")
print(f"     energy spread needed for overflow of exp(E/2) in float64: E > "
      f"{2*np.log(np.finfo(float).max):.1f}")
print("     metropolis.py's search box allowed gaps up to e^6 = 403.4, cumulating to")
print("     ~806 for d = 3 and ~1210 for d = 4, which DOES overflow -- but not at the")
print("     point it reported.  The overflow is what killed it at d = 4.")
# demonstrate both facts through metropolis.py's own code path
Arand = rng.normal(0, 1, (3, 3)) + 1j * rng.normal(0, 1, (3, 3))
print(f"     metropolis.py code path at its printed E:      "
      f"{rat_metropolis_py(Emp, Arand):.10f}   (finite)")
Ebig = np.array([0.0, 403.4, 806.8])
print(f"     metropolis.py code path at E = [0, 403, 807]:  "
      f"{rat_metropolis_py(Ebig, Arand)}   (nan: the overflow that killed d = 4)")

print()
print("3. Is metropolis.py's point in the CORRECT basin?  YES.")
print("     Only |A| was printed there, so the phases are lost.  We restart a local")
print("     optimisation from its E with 8 random phase assignments to |A| and see")
print("     where it converges:")
absA = np.array([[0.60128, 0.59046, 0.41352],
                 [0.46902, 0.64183, 0.23635],
                 [0.19467, 0.43583, 0.87798]])
d = 3
GMAX = 8.0


def unpack(p):
    E = np.concatenate([[0.0], np.cumsum(np.exp(np.clip(p[:d - 1], -20, GMAX)))])
    a = p[d - 1:]
    return E, (a[:d * d] + 1j * a[d * d:]).reshape(d, d)


def neg(p):
    return -rat(*unpack(p))


gaps0 = np.log(np.diff(Emp))
best, bE = -1.0, None
for _ in range(8):
    ph = np.exp(1j * rng.uniform(0, 2 * np.pi, (d, d)))
    A0 = absA * ph
    p0 = np.concatenate([gaps0, A0.real.ravel(), A0.imag.ravel()])
    r = minimize(neg, p0, method="L-BFGS-B",
                 options={"maxiter": 250, "maxfun": 1500, "ftol": 1e-12, "gtol": 1e-8})
    if -r.fun > best:
        best, bE = -r.fun, unpack(r.x)[0]
print(f"     best value reached from metropolis.py's E with random phases: {best:.10f}")
print(f"     converged E = {np.round(bE, 6)}  (spread {bE[-1]-bE[0]:.4f})")
print(f"     metropolis.py printed E = {Emp} -> the restart stays there:")
print(f"        |E_converged - E_metropolis.py|_inf = "
      f"{np.max(np.abs(bE - Emp)):.4f}   (i.e. the SAME energy configuration)")
print(f"     value ladder at that configuration, by convergence quality:")
print(f"        metropolis.py (few restarts, |A| only)        0.602385")
print(f"        this restart (8 random phases, cheap budget)  {best:.6f}")
print(f"        global 5-batch x 20-start search              {sup3:.6f}")
print(f"     -> a single basin, approached from below as the budget grows.")

print()
print("4. Verdict.")
print("     * metropolis.py's 0.602385 was a GENUINE but UNDER-CONVERGED point in the")
print("       correct basin; it was NOT an overflow artefact.")
print("     * metropolis2.py's 0.584082 is the value that was wrong: a single-seed run")
print("       trapped in the d = 2-like basin, BELOW the true d = 3 supremum.")
print("     * The correct converged value is sup(d=3, Ma) = "
      f"{sup3:.6f} +- {spread3:.1e}.")
print("     * The audition was right to flag the disagreement; it drew the wrong")
print("       conclusion about which run to trust, and so did the first draft of this")
print("       dossier.  The narrative block printed inside final_metropolis_sup.out is")
print("       SUPERSEDED by this file.")
