"""EXACT verification of the Metropolis counterexample.

d = 2,  H = diag(0, ln 16)  (so x = (1,4)),  A = (1/sqrt2)[[1,-1],[1,1]] (a rotation,
||A|| = 1, ||A^dag A|| = 1).

Inner map: S^{[sqrt gamma_M]},  multiplier min(1, e^{-nu/2}) = min(1, x_i/x_k) at entry (k,i).
Outer map: S_c,  multiplier sqrt(x_i x_j)/(x_i+x_j).

Claim: || S_c[(S^M[A])^dag S^M[A]] || = 49/128 + 3 sqrt(1649)/640 = 0.5731619... > 1/2.
Verified three ways: exact rationals (fractions/sympy), floating point multipliers,
and quadrature of the time-integral representation of S_c.
"""
import numpy as np
import sympy as sp

# ---------- exact symbolic ----------
X = sp.Integer(4)
x = [sp.Integer(1), X]
c = sp.Rational(1, 1) / sp.sqrt(2)
A = sp.Matrix([[c, -c], [c, c]])
m = sp.Matrix(2, 2, lambda k, i: sp.Min(1, sp.Rational(x[i], x[k])))
B = sp.Matrix(2, 2, lambda k, i: m[k, i] * A[k, i])
D = B.T * B
Sc = sp.Matrix(2, 2, lambda i, j: sp.sqrt(x[i] * x[j]) / (x[i] + x[j]))
G = sp.Matrix(2, 2, lambda i, j: Sc[i, j] * D[i, j])
print("m =", m.tolist())
print("B =", sp.simplify(B).tolist())
print("D =", sp.simplify(D).tolist())
print("G =", sp.simplify(G).tolist())
ev = [sp.simplify(e) for e in G.eigenvals()]
lam = sp.Max(*ev)
lam = sp.nsimplify(sp.simplify(lam))
print("eigenvalues of G:", ev)
print("lambda_max =", sp.simplify(lam), "=", sp.N(lam, 20))
target = sp.Rational(49, 128) + 3 * sp.sqrt(1649) / 640
print("claimed closed form 49/128 + 3 sqrt(1649)/640 =", sp.N(target, 20))
print("difference =", sp.simplify(sp.N(lam - target, 30)))
print("||A^dag A|| = ", sp.simplify((A.T * A)), " -> norm 1")
print("EXCEEDS 1/2 by", sp.N(lam - sp.Rational(1, 2), 20))

# ---------- floating point, independent code path ----------
print()
E = np.array([0.0, np.log(16.0)])
Af = np.array([[1.0, -1.0], [1.0, 1.0]]) / np.sqrt(2)
nu = E[:, None] - E[None, :]
mf = np.minimum(1.0, np.exp(-nu / 2))
Bf = mf * Af
Df = Bf.conj().T @ Bf
Scf = np.exp(-np.abs(nu) / 4) / (1 + np.exp(-np.abs(nu) / 2))
Gf = Scf * Df
print("float lambda_max =", np.linalg.eigvalsh(Gf).max(),
      "  ||A||^2 =", np.linalg.norm(Af, 2) ** 2)

# ---------- quadrature of S_c[Y] = int Y(t)/cosh(2 pi t) dt ----------
t = np.linspace(-60, 60, 800001)
w = 1 / np.cosh(2 * np.pi * t)
ker = np.trapezoid(np.exp(1j * nu[..., None] * t[None, None, :]) * w[None, None, :], t, axis=-1)
Gq = ker * Df
print("quadrature lambda_max =", np.linalg.eigvalsh(Gq).max().real)
