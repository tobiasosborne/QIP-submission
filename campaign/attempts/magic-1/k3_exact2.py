"""
lambda*_3 : exact treatment.

Constraints used (all proved in audition.md):
 (P1) for distinct stabilizer states <s|s'> = zeta_8^m 2^{-nu/2}, nu in Z_{>=1},
      or <s|s'> = 0;
 (P2) nu-triangle inequality: if <s_i|s_l> != 0 then nu_il <= nu_ij + nu_jl.
Only eigenvalues matter, and conjugating G by a diagonal unitary removes all but
one phase, the "triangle phase" phi = arg(G_12 G_23 / G_13) in (pi/4)Z.

Enumerating every pattern compatible with (P1)+(P2) gives a rigorous LOWER bound
on lambda*_3.  (Necessary conditions only -> the true value can only be larger.)
"""
import numpy as np, sympy as sp

TOL = 1e-11
NUMAX = 40


def lam(n12, n13, n23, m):
    x = 0.0 if n12 is None else 2.0 ** (-n12 / 2)
    y = 0.0 if n13 is None else 2.0 ** (-n13 / 2)
    z = 0.0 if n23 is None else 2.0 ** (-n23 / 2)
    G = np.array([[1, x, y * np.exp(-1j * np.pi * m / 4)],
                  [x, 1, z],
                  [y * np.exp(1j * np.pi * m / 4), z, 1]], dtype=complex)
    return np.linalg.eigvalsh(G)[0]


records = []
# case A: all three overlaps non-zero, triangle inequality in all 3 directions
for n12 in range(1, NUMAX + 1):
    for n13 in range(1, NUMAX + 1):
        for n23 in range(1, NUMAX + 1):
            if n12 > n13 + n23 or n13 > n12 + n23 or n23 > n12 + n13:
                continue
            for m in range(8):
                v = lam(n12, n13, n23, m)
                if v > TOL:
                    records.append((v, (n12, n13, n23, m), "all-nonzero"))
# case B: exactly one overlap zero (say nu23 = inf); no constraint links survive
for n12 in range(1, NUMAX + 1):
    for n13 in range(1, NUMAX + 1):
        for m in range(8):
            v = lam(n12, n13, None, m)
            if v > TOL:
                records.append((v, (n12, n13, None, m), "one-zero"))
# case C: two or three overlaps zero -> block diagonal, lambda_min >= 1 - 2^{-1/2}
records.append((1 - 2 ** -0.5, (1, None, None, 0), "two-zero"))

records.sort(key=lambda r: r[0])
print("Twelve smallest patterns compatible with (P1)+(P2):")
for r in records[:12]:
    print(f"  lambda_min={r[0]:.12f}   (nu12,nu13,nu23,phase*pi/4)={r[1]}  [{r[2]}]")

best = records[0]
print(f"\nRIGOROUS LOWER BOUND:  lambda*_3 >= {best[0]:.15f}  from pattern {best[1]}")

n12, n13, n23, m = best[1]
x = 1 / sp.sqrt(2) ** n12
y = 1 / sp.sqrt(2) ** n13
z = 1 / sp.sqrt(2) ** n23
ph = sp.exp(sp.I * sp.pi * sp.Rational(m, 4))
G = sp.Matrix([[1, x, y / ph], [x, 1, z], [y * ph, z, 1]])
t = sp.Symbol('t')
cp = sp.expand(G.charpoly(t).as_expr())
print("char poly:", sp.nsimplify(sp.simplify(cp)))
print("exact roots:", [sp.nsimplify(r, [sp.sqrt(2)]) for r in sp.solve(cp, t)])
print("numeric roots:", sp.nroots(sp.Poly(cp, t), n=20))
print("det G =", sp.nsimplify(sp.simplify(G.det())))
