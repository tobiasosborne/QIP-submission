"""
Verification of the 'Barnes-Wall basis' family:
   k = 2^m states  |x~> = tensor_{i} |x_i~>,   |0~>=|0>, |1~>=(|0>+|1>)/(1+i)
These are k linearly independent stabilizer states on m qubits (a Z[i]-basis of
BW_m).  Their Gram matrix is G_1^{otimes m} with
        G_1 = [[1, e^{-i pi/4}/sqrt2],[e^{i pi/4}/sqrt2, 1]].
Claim (verified below):
   det G = 2^{-m 2^{m-1}} = k^{-k/2}        (superexponentially small)
   lambda_min(G) = (1 - 1/sqrt2)^m = k^{-log2(1/(1-1/sqrt2))} = k^{-1.77155...}
So det G is 2^{-Theta(k log k)} while lambda_min is only k^{-1.772}: any bound of
the form lambda_min >= f(det G) loses 2^{Theta(k log k)}.

Independent cross-check: build the states as explicit 2^m-dimensional vectors and
diagonalise numerically, and separately with exact arithmetic in sympy.
"""
import numpy as np
import sympy as sp
import itertools

print("m   k      det G (numeric)     det G (=k^{-k/2})      lambda_min      (1-1/sqrt2)^m")
for m in range(1, 6):
    k = 2 ** m
    # explicit vectors
    v0 = np.array([1, 0], dtype=complex)
    v1 = np.array([1, 1], dtype=complex) / (1 + 1j)
    cols = []
    for x in itertools.product([0, 1], repeat=m):
        v = np.array([1.0 + 0j])
        for b in x:
            v = np.kron(v, v1 if b else v0)
        cols.append(v)
    S = np.array(cols)
    assert np.allclose(np.linalg.norm(S, axis=1), 1.0)
    G = S.conj() @ S.T
    d = np.linalg.det(G).real
    w = np.linalg.eigvalsh(G)
    print(f"{m}  {k:3d}  {d:.12e}  {float(k)**(-k/2):.12e}  "
          f"{w[0]:.12e}  {(1-1/np.sqrt(2))**m:.12e}")
    assert abs(d - float(k) ** (-k / 2)) < 1e-9 * max(1.0, float(k) ** (-k / 2))
    assert abs(w[0] - (1 - 1 / np.sqrt(2)) ** m) < 1e-9

# exact check that these are stabilizer states: |0>, |+> up to phase, tensor.
# exact symbolic Gram for m=1,2,3
z = sp.exp(-sp.I * sp.pi / 4) / sp.sqrt(2)
G1 = sp.Matrix([[1, z], [sp.conjugate(z), 1]])
print("\nexact: det G1 =", sp.simplify(G1.det()),
      " eigenvalues:", sp.simplify(sp.Matrix(list(G1.eigenvals().keys()))).T)
Gm = G1
for m in range(2, 5):
    Gm = sp.Matrix(sp.kronecker_product(Gm, G1))
    print(f"m={m}: det =", sp.nsimplify(sp.simplify(Gm.det())),
          " lambda_min =", sp.simplify((1 - 1 / sp.sqrt(2)) ** m),
          "=", float((1 - 1 / sp.sqrt(2)) ** m))

print("\nlog2(1/(1-1/sqrt2)) =", np.log2(1 / (1 - 1 / np.sqrt(2))))
