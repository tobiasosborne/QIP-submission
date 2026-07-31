"""
Explicit 2x2 counterexample for the Metropolis variant (literal reading:
inner map S^{[sqrt gamma_M]} with multiplier min(1, e^{-nu/2}), outer map S_c
with kernel 1/(2 cosh(nu/4))).

d=2, E=(0,T), x=(1,X), X=e^{T/2}>=1.  Multipliers:
  m_{11}=m_{12}=m_{22}=1,  m_{21}=1/X.
  Sc: diagonal 1/2, off-diagonal sqrt(X)/(1+X).
Parameterise A = U(alpha) diag(1,sig) V(beta)^T, sig in [0,1] (so ||A||=1),
U,V planar rotations.  Exhaustive grid over (X, alpha, beta, sig) then refine.
Complex A is also sampled to confirm real A suffices.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(2718281)


def ratM(X, A):
    x = np.array([1.0, X])
    m = np.minimum(1.0, x[None, :] / x[:, None])
    B = m * A
    D = B.conj().T @ B
    off = np.sqrt(X) / (1.0 + X)
    Sc = np.array([[0.5, off], [off, 0.5]])
    G = Sc * D
    return np.linalg.eigvalsh(G).max() / np.linalg.norm(A, 2) ** 2


def rot(a):
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


def build(alpha, beta, sig):
    return rot(alpha) @ np.diag([1.0, sig]) @ rot(beta).T


print("=== coarse grid over (X, alpha, beta, sig), real A ===")
best = (0, None)
Xs = np.exp(np.linspace(0, 6, 25))
As = np.linspace(0, np.pi, 25)
Bs = np.linspace(0, np.pi, 25)
Ss = np.linspace(0, 1, 11)
for X in Xs:
    for al in As:
        for be in Bs:
            for sg in Ss:
                A = build(al, be, sg)
                r = ratM(X, A)
                if r > best[0]:
                    best = (r, (X, al, be, sg))
print(f"  grid best = {best[0]:.10f} at X={best[1][0]:.4f}, "
      f"alpha={best[1][1]:.4f}, beta={best[1][2]:.4f}, sig={best[1][3]:.3f}")

print()
print("=== refine (Nelder-Mead) ===")


def neg(p):
    X = np.exp(p[0])
    if X < 1:
        X = 1.0 / X
    return -ratM(X, build(p[1], p[2], np.clip(p[3], 0, 1)))


p0 = np.array([np.log(best[1][0]), best[1][1], best[1][2], best[1][3]])
res = minimize(neg, p0, method="Nelder-Mead",
               options={"maxiter": 200000, "maxfev": 200000, "xatol": 1e-13, "fatol": 1e-15})
X = np.exp(res.x[0]); X = X if X >= 1 else 1 / X
A = build(res.x[1], res.x[2], np.clip(res.x[3], 0, 1))
print(f"  refined sup(d=2, Metropolis) = {-res.fun:.12f}")
print(f"  X = {X:.10f}   (T = {2*np.log(X):.10f})")
np.set_printoptions(precision=10, suppress=True)
print("  A =\n", A, "  ||A|| =", np.linalg.norm(A, 2))
print("  ratio recomputed:", ratM(X, A))

print()
print("=== a clean nearby rational-ish witness ===")
for (Xw, Aw, name) in [
    (4.0, np.array([[0.0, 1.0], [1.0, 0.0]]), "X=4, A=sigma_x"),
    (4.0, np.array([[1.0, 1.0], [0.0, 1.0]]) / np.linalg.norm(np.array([[1.0, 1.0], [0.0, 1.0]]), 2),
     "X=4, A=[[1,1],[0,1]] normalised"),
    (round(X, 4), np.round(A, 6) / np.linalg.norm(np.round(A, 6), 2), "rounded optimiser"),
]:
    print(f"  {name}: ratio = {ratM(Xw, Aw):.12f}")

print()
print("=== does allowing complex A help? (random search around the optimum) ===")
bestc = -1
for _ in range(20000):
    Ac = A + 0.3 * (rng.normal(0, 1, (2, 2)) + 1j * rng.normal(0, 1, (2, 2)))
    Xc = X * np.exp(rng.normal(0, 0.3))
    r = ratM(Xc, Ac)
    if r > bestc:
        bestc = r
print(f"  best complex-perturbed ratio: {bestc:.10f}  (real optimum {-res.fun:.10f})")
