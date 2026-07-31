"""KILL TEST, part 2: hard search for R > 1/2.

Objective F(E,A) = lambda_max(S_c[(S^-A)^dag S^-A]) / ||A||^2.
Parameterisation: E_1 = 0, E_{i+1} = E_i + exp(g_i) (ordered, positive gaps);
A free complex.  L-BFGS-B with numerical gradients, many random restarts.
Seeded for reproducibility.
"""
import numpy as np
from scipy.optimize import minimize
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import ratio

rng = np.random.default_rng(11235813)

GMAX = 6.0   # exp(6) ~ 403 max single gap; total spread up to ~ d*403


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
    return -ratio(E, A)


print("dim   best_R            max_gap_spread")
overall = {}
for d in [2, 3, 4, 5, 6, 7, 8, 10]:
    best, bestp = -1.0, None
    nstart = 40 if d <= 6 else 20
    for _ in range(nstart):
        p0 = np.concatenate([rng.uniform(-2, GMAX, d - 1),
                             rng.normal(0, 1, 2 * d * d)])
        res = minimize(negF, p0, args=(d,), method="L-BFGS-B",
                       options={"maxiter": 3000, "maxfun": 60000, "ftol": 1e-16, "gtol": 1e-12})
        if -res.fun > best:
            best, bestp = -res.fun, res.x
    E, A = unpack(bestp, d)
    overall[d] = (best, E, A)
    print(f"{d:3d}   {best:.14f}   spread={E[-1]-E[0]:.3f}")

print()
print("=== does any run exceed 1/2? ===")
for d, (b, E, A) in overall.items():
    print(f"  d={d}: R-1/2 = {b-0.5:+.3e}")

np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kill_test2.npz"),
         **{f"E{d}": overall[d][1] for d in overall},
         **{f"A{d}": overall[d][2] for d in overall},
         **{f"R{d}": overall[d][0] for d in overall})

print()
print("=== structure of the d=4 optimiser (M and A in the H-eigenbasis) ===")
b, E, A = overall[4]
A = A / np.linalg.norm(A, 2)
r, M, D, B = ratio(E, A, return_M=True)
np.set_printoptions(precision=4, suppress=True, linewidth=160)
print("E =", E)
print("|A| =\n", np.abs(A))
print("|M| =\n", np.abs(M))
print("eig(M) =", np.linalg.eigvalsh(M))
