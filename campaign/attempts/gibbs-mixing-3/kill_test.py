"""KILL TEST (dossier criterion (a)): does the ratio R = ||S_c[(S^-A)^dag S^-A]|| / ||A||^2
concentrate/cap near a clean value, or does it grow with d?

Strategy:
 1. cross-check the two independent implementations on random data;
 2. random search over (E, A) for several d;
 3. local maximisation (scipy) from random starts, for d = 2..8;
 4. dependence of the maximum on d.
"""
import numpy as np
from scipy.optimize import minimize
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import ratio, ratio_v2

rng = np.random.default_rng(20260731)

print("=== 0. cross-check implementation 1 vs 2 (analytic multipliers vs quadrature) ===")
for d in [2, 3, 5]:
    for trial in range(3):
        E = rng.normal(0, 3, d)
        A = rng.normal(0, 1, (d, d)) + 1j * rng.normal(0, 1, (d, d))
        r1 = ratio(E, A)
        r2 = ratio_v2(E, A)
        print(f"  d={d} trial={trial}: multiplier={r1:.12f} quadrature={r2:.12f} diff={abs(r1-r2):.2e}")

print()
print("=== 0b. analytic sanity case: H = 0 (all energies equal) => R = 1/8 exactly ===")
for d in [2, 4, 7]:
    A = rng.normal(0, 1, (d, d)) + 1j * rng.normal(0, 1, (d, d))
    print(f"  d={d}: R={ratio(np.zeros(d), A):.12f}  (expected 0.125)")

print()
print("=== 0c. analytic sanity case: d=2, A=e_1 e_2^dag, E=(0,T), T->infty => R -> 1/2 ===")
A = np.array([[0.0, 1.0], [0.0, 0.0]], dtype=complex)
for T in [1, 2, 5, 10, 20, 50, 100]:
    print(f"  T={T:6}: R={ratio([0.0, T], A):.12f}")


def unpack(p, d):
    E = np.concatenate([[0.0], p[:d - 1]])
    a = p[d - 1:]
    A = (a[: d * d] + 1j * a[d * d:]).reshape(d, d)
    return E, A


def negR(p, d):
    E, A = unpack(p, d)
    n = np.linalg.norm(A, 2)
    if n < 1e-12:
        return 0.0
    return -ratio(E, A)


print()
print("=== 1. random search + local maximisation over (E, A), per dimension ===")
results = {}
for d in [2, 3, 4, 5, 6, 8]:
    best = -1
    bestp = None
    for start in range(60):
        p0 = np.concatenate([rng.normal(0, 8, d - 1), rng.normal(0, 1, 2 * d * d)])
        res = minimize(negR, p0, args=(d,), method="Nelder-Mead",
                       options={"maxiter": 40000, "maxfev": 40000, "xatol": 1e-10, "fatol": 1e-12})
        # polish with BFGS
        res2 = minimize(negR, res.x, args=(d,), method="Powell",
                        options={"maxiter": 40000, "maxfev": 40000, "xtol": 1e-12, "ftol": 1e-14})
        r = -min(res.fun, res2.fun)
        if r > best:
            best = r
            bestp = res2.x if res2.fun < res.fun else res.x
    results[d] = (best, bestp)
    E, A = unpack(bestp, d)
    xc = ratio_v2(E, A) if (E.max()-E.min()) < 60 else float("nan")
    print(f"  d={d}: best R = {best:.10f}   (cross-check v2 [nan if spread>60]: {xc:.10f})")
    print(f"        energies (sorted, shifted): {np.sort(E) - np.min(E)}")

np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kill_test_best.npy"),
        np.array([results[d][0] for d in [2, 3, 4, 5, 6, 8]]))

print()
print("=== 2. summary: does max_d R grow with d? ===")
for d in [2, 3, 4, 5, 6, 8]:
    print(f"  d={d}: {results[d][0]:.10f}")
