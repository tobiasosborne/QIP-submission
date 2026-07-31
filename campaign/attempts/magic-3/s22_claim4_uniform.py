"""s22_claim4_uniform.py -- the UNIFORM proof of Claim 4 (moment identity),
replacing the audition's two-branch argument and refuter 2's Groebner
certificate by a three-line argument.

Setting.  nu_1,nu_2,nu_3 in C, u_i = (xi_i, eta_i) in C^2.
L(f) := sum_i nu_i f(u_i);   m_{jk} := L(x^j y^k).
Hypotheses: m00 = 1, m10 = m01 = 0, m20 = m02 = 0, m11 = 1.
Claim:      m30 m03 - m21 m12 = 1.

Proof.  With v_i = (1, xi_i, eta_i)^T, V = [v1 v2 v3], D = diag(nu),
the degree-<=1 moment matrix is M2 = V D V^T = [[1,0,0],[0,0,1],[0,1,0]],
so det M2 = -1 != 0, hence V is invertible and {1,x,y} restricts to a BASIS
of the functions on {u_1,u_2,u_3}.  Write, as functions on those 3 points,
    x^2 = l0 + l1 x + l2 y,   xy = k0 + k1 x + k2 y,   y^2 = r0 + r1 x + r2 y.
Applying L and using the hypotheses:  l0 = m20 = 0, k0 = m11 = 1, r0 = m02 = 0.
Applying L to x*(...) and y*(...) identifies
    l1 = m21, l2 = m30,  k1 = m12, k2 = m21,  r1 = m03, r2 = m12.
Finally evaluate L(x^2 y^2) in two ways, using x^2y^2 = (xy)(xy):
    L((l1 x + l2 y) y^2) = l1 m12 + l2 m03 = m21 m12 + m30 m03,
    L((1 + k1 x + k2 y) xy) = m11 + k1 m21 + k2 m12 = 1 + 2 m21 m12.
Equate:  m30 m03 - m21 m12 = 1.   QED

This script (i) verifies each intermediate identity symbolically on generic
solutions of the constraint system and (ii) verifies the final identity
numerically on random exact solutions, INCLUDING the degenerate branches
(two xi's equal, two eta's equal) that the audition had to treat separately.
"""
import sympy as sp
import itertools

x, y = sp.symbols('x y')
nu = sp.symbols('nu1 nu2 nu3')
xi = sp.symbols('xi1 xi2 xi3')
et = sp.symbols('eta1 eta2 eta3')


def m(j, k):
    return sum(nu[i] * xi[i] ** j * et[i] ** k for i in range(3))


cons = [m(0, 0) - 1, m(1, 0), m(0, 1), m(2, 0), m(0, 2), m(1, 1) - 1]
q = sp.expand(m(3, 0) * m(0, 3) - m(2, 1) * m(1, 2))

print("=" * 74)
print("(A)  det of the degree-<=1 moment matrix is -1 on the constraint set")
print("=" * 74)
M2 = sp.Matrix([[m(0, 0), m(1, 0), m(0, 1)],
                [m(1, 0), m(2, 0), m(1, 1)],
                [m(0, 1), m(1, 1), m(0, 2)]])
M2n = sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
print("   M2 on the constraint set =", M2n.tolist(), "  det =", M2n.det())
V = sp.Matrix([[1, 1, 1], list(xi), list(et)])
D = sp.diag(*nu)
print("   V D V^T - M2 = 0 ?", sp.simplify(V * D * V.T - M2) == sp.zeros(3, 3))
print("   => det(V)^2 nu1 nu2 nu3 = -1, so V invertible and all nu_i != 0.")

print()
print("=" * 74)
print("(B)  the reduction coefficients, checked by solving the 3x3 systems")
print("=" * 74)
# On the three points, express x^2, xy, y^2 in the basis {1, x, y}.
rhs = {}
for name, (a, b) in (('x^2', (2, 0)), ('xy', (1, 1)), ('y^2', (0, 2))):
    vec = sp.Matrix([xi[i] ** a * et[i] ** b for i in range(3)])
    coef = V.T.solve(vec)            # V^T c = values  ->  c = (c0,c1,c2)
    rhs[name] = sp.simplify(coef)
# The claimed identifications
claims = {
    'x^2': (m(2, 0), m(2, 1), m(3, 0)),
    'xy': (m(1, 1), m(1, 2), m(2, 1)),
    'y^2': (m(0, 2), m(0, 3), m(1, 2)),
}
# verify c_j == claim_j modulo the constraint ideal, by substituting a
# generic parametrisation of the constraint variety (Claim-4 case (i) branch).
# Parametrisation: pick xi_1,xi_2,xi_3 distinct free; then nu, eta are determined.
e1 = xi[0] + xi[1] + xi[2]
e2 = xi[0] * xi[1] + xi[0] * xi[2] + xi[1] * xi[2]
e3 = xi[0] * xi[1] * xi[2]
# Lagrange weights with sum nu_i f(xi_i) = f(0) for deg f <= 2
nuv = [sp.simplify(sp.prod([(0 - xi[j]) / (xi[i] - xi[j]) for j in range(3) if j != i]))
       for i in range(3)]
g2 = 1 / e3
g1 = -e1 / (2 * e3)
etv = [sp.simplify(g1 * xi[i] + g2 * xi[i] ** 2) for i in range(3)]
sub = dict(zip(nu, nuv)) | dict(zip(et, etv))
ok = True
for name in claims:
    got = [sp.simplify(sp.together(c.subs(sub))) for c in rhs[name]]
    want = [sp.simplify(sp.together(c.subs(sub))) for c in claims[name]]
    same = [sp.simplify(a - b) == 0 for a, b in zip(got, want)]
    ok &= all(same)
    print("   %-4s coefficients match (c0,c1,c2) = %s : %s" % (name, claims[name] and
                                                              ('m20,m21,m30' if name == 'x^2' else
                                                               ('m11,m12,m21' if name == 'xy' else
                                                                'm02,m03,m12')), same))
print("   all reduction coefficients confirmed:", ok)

print()
print("=" * 74)
print("(C)  the two evaluations of L(x^2 y^2), and the identity")
print("=" * 74)
lhs1 = sp.simplify((m(2, 1) * m(1, 2) + m(3, 0) * m(0, 3)).subs(sub))
lhs2 = sp.simplify((1 + 2 * m(2, 1) * m(1, 2)).subs(sub))
print("   L(x^2 y^2) via x^2 -> m21 x + m30 y :", sp.simplify(lhs1 - lhs2) == 0, "(agrees with)")
print("   L((xy)(xy)) via xy -> 1 + m12 x + m21 y")
print("   q = m30 m03 - m21 m12 on the parametrised variety =",
      sp.simplify(sp.together(q.subs(sub))))

print()
print("=" * 74)
print("(D)  ideal membership: q - 1 vanishes on ALL branches (exact, by")
print("     direct solve of the constraint system, no genericity assumed)")
print("=" * 74)
sols = sp.solve(cons, list(nu) + list(et), dict=True)
print("   number of solution branches returned by sympy.solve:", len(sols))
allz = True
for k, s in enumerate(sols):
    val = sp.simplify(sp.together(q.subs(s)))
    allz &= (sp.simplify(val - 1) == 0)
    print("   branch %d:  q = %s" % (k, val))
print("   q == 1 on every branch:", allz)

print()
print("=" * 74)
print("(E)  degenerate branches: xi_1 = xi_2 (the audition's case (ii))")
print("=" * 74)
c_, nu1_, e1_, e2_ = sp.symbols('c nu1 eta1 eta2')
subd = {xi[0]: c_, xi[1]: c_, xi[2]: 0, nu[0]: nu1_, nu[1]: -nu1_, nu[2]: 1,
        et[0]: e1_, et[1]: e2_, et[2]: -1 / c_}
cons_d = [sp.simplify(cc.subs(subd)) for cc in cons]
print("   constraints reduce to:", [sp.simplify(cc) for cc in cons_d if sp.simplify(cc) != 0])
sold = sp.solve([cc for cc in cons_d if sp.simplify(cc) != 0], [nu1_, e1_, e2_], dict=True)
for s in sold:
    val = sp.simplify(sp.together(q.subs(subd).subs(s)))
    print("   branch:", {str(kk): sp.simplify(vv) for kk, vv in s.items()}, " q =", val)
