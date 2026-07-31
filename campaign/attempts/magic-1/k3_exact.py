"""
EXACT determination of lambda*_3 = inf over n and over triples of linearly
independent n-qubit stabilizer states of lambda_min(Gram).

Rigid facts used (proved in audition.md, Prop. 1):
  For distinct stabilizer states |s>,|s'>:  <s|s'> = zeta_8^m * 2^{-nu/2}
  with nu a positive integer (nu >= 1) and zeta_8 = e^{i pi/4}.
Hence for a triple, after conjugating by a diagonal unitary (which does not
change eigenvalues), the Gram matrix is

    G(a,b,c,phi) = [[1, x, y e^{-i phi}], [x, 1, z], [y e^{i phi}, z, 1]]
    x = 2^{-a/2}, z = 2^{-c/2}, y = 2^{-b/2},  phi in (pi/4) Z,

with a,b,c >= 1 integers (or an entry may be exactly 0, i.e. nu = infinity).
Since lambda_min >= 1 - (x+y+z), any triple with min(a,b,c) >= 9 has
lambda_min >= 1 - 3*2^{-4.5} > 0.86, so a,b,c <= 8 suffices for the minimum.

This enumeration gives a rigorous LOWER bound on lambda*_3 (every genuine Gram
matrix occurs among the patterns).  Matched against an explicit realisation
found by search over 4-qubit stabilizer states, it determines lambda*_3 exactly.
"""
import itertools
import numpy as np
import sympy as sp

NUMAX = 14          # nu = infinity encoded as 0 amplitude
TOL = 1e-11

vals = [0.0] + [2.0 ** (-a / 2) for a in range(1, NUMAX + 1)]
labels = ["inf"] + [str(a) for a in range(1, NUMAX + 1)]

best = (np.inf, None)
records = []
for ia, x in enumerate(vals):
    for ib, y in enumerate(vals):
        for ic, z in enumerate(vals):
            if x + y + z < 0.5:      # then lambda_min > 0.5, irrelevant
                continue
            for m in range(8):
                phi = np.pi * m / 4
                G = np.array([[1, x, y * np.exp(-1j * phi)],
                              [x, 1, z],
                              [y * np.exp(1j * phi), z, 1]], dtype=complex)
                w = np.linalg.eigvalsh(G)
                if w[0] > TOL:
                    records.append((w[0], labels[ia], labels[ib], labels[ic], m))
                    if w[0] < best[0]:
                        best = (w[0], (labels[ia], labels[ib], labels[ic], m))
records.sort()
print("Ten smallest attainable lambda_min over ARITHMETIC PATTERNS (k=3):")
for r in records[:10]:
    print(f"  lambda_min={r[0]:.12f}  nu12={r[1]:>3} nu13={r[2]:>3} nu23={r[3]:>3}"
          f"  phase=exp(i*pi*{r[4]}/4)")

lam, pat = best
print(f"\nARITHMETIC LOWER BOUND  lambda*_3 >= {lam:.15f}   pattern {pat}")

# exact value with sympy for the minimising pattern
a, b, c, m = pat
x = sp.Rational(1, 1) / sp.sqrt(2) ** int(a)
y = sp.Rational(1, 1) / sp.sqrt(2) ** int(b)
z = sp.Rational(1, 1) / sp.sqrt(2) ** int(c)
ph = sp.exp(sp.I * sp.pi * m / 4)
G = sp.Matrix([[1, x, y / ph], [x, 1, z], [y * ph, z, 1]])
p = sp.factor(sp.simplify(sp.expand(G.charpoly(sp.Symbol('t')).as_expr())))
print("\nexact char. poly:", p)
roots = sp.nroots(sp.Poly(sp.expand(G.charpoly(sp.Symbol('t')).as_expr()),
                          sp.Symbol('t')), n=25)
print("exact eigenvalues:", roots)
print("det G =", sp.simplify(G.det()))
