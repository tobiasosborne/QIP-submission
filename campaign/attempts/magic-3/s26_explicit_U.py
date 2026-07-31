"""s26_explicit_U.py -- the explicit one-parameter family of chart changes.

Let  C := sum_{i=1}^{4} iota_i iota_{i+4}  in Lambda^2 V^* subset so(16),
     U_l := exp(l C) in Spin(16,C),   Psi(l) := U_l . Phi.

C commutes with the diagonal SL(4) that acts by g on A = <e_1..e_4> and by
(g^T)^{-1} on B = <e_5..e_8>; that SL(4) also fixes Phi.  Hence Psi(l) is
SL(4)-invariant, and after normalising (Psi_0 = 1, Psi_2 = 0 by a translation
in the chart group) its degree-4 part must lie in the 3-dimensional space of
SL(4)-invariants of Lambda^4 C^8:

        Omega(l) = a(l) e_A + b(l) e_B + c(l) Theta ,   Theta := (1/2) m_I ^ m_I .

Everything here is EXACT (Fraction / sympy).
"""
import sympy as sp
from itertools import combinations

N = 8
MASKS = list(range(1 << N))


def popcount(x):
    return bin(x).count('1')


def sgn_merge(S, T):
    if S & T:
        return 0
    s = 1
    for t in range(N):
        if (T >> t) & 1:
            s *= (-1) ** popcount(S >> (t + 1))
    return s


def wedge(a, b):
    out = {}
    for S, v in a.items():
        for T, w in b.items():
            g = sgn_merge(S, T)
            if g:
                out[S | T] = out.get(S | T, 0) + g * v * w
    return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}


def iota(i, a):
    out = {}
    bit = 1 << i
    for S, v in a.items():
        if S & bit:
            s = (-1) ** popcount(S & (bit - 1))
            out[S ^ bit] = out.get(S ^ bit, 0) + s * v
    return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}


def scal(c, a):
    return {k: sp.expand(c * v) for k, v in a.items() if sp.expand(c * v) != 0}


def add(*xs):
    out = {}
    for a in xs:
        for k, v in a.items():
            out[k] = out.get(k, 0) + v
    return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}


def Cop(a):
    """C = sum_i iota_i iota_{i+4}"""
    out = {}
    for i in range(4):
        t = iota(i, iota(i + 4, a))
        for k, v in t.items():
            out[k] = out.get(k, 0) + v
    return {k: sp.expand(v) for k, v in out.items() if sp.expand(v) != 0}


l = sp.symbols('lambda')

Phi = {0: sp.Integer(1), 0b00001111: sp.Integer(1),
       0b11110000: sp.Integer(1), 0b11111111: sp.Integer(1)}

# Psi = exp(l C) Phi
Psi = dict(Phi)
term = dict(Phi)
for k in range(1, 6):
    term = Cop(term)
    if not term:
        break
    Psi = add(Psi, scal(l ** k / sp.factorial(k), term))

print("=" * 78)
print("Psi(l) = exp(l C) Phi   (exact)")
print("=" * 78)
for d in range(0, 9, 2):
    comp = {S: v for S, v in Psi.items() if popcount(S) == d}
    print("  degree %d: %d nonzero components; e.g. %s" %
          (d, len(comp), sorted([(bin(S)[2:].zfill(8), sp.factor(v)) for S, v in comp.items()])[:3]))

Psi0 = Psi.get(0, sp.Integer(0))
print("\n  Psi_0 =", sp.factor(Psi0))

# normalise: divide by Psi_0, then translate by X = -Psi_2
Psih = scal(1 / Psi0, Psi)
X = {S: -v for S, v in Psih.items() if popcount(S) == 2}
print("  Psi_2 / Psi_0 has %d nonzero components" % len(X))

Pt = dict(Psih)
t = dict(Psih)
for k in range(1, 5):
    t = wedge(X, t)
    if not t:
        break
    Pt = add(Pt, scal(sp.Rational(1, sp.factorial(k)), t))
Pt = {k: sp.simplify(sp.together(v)) for k, v in Pt.items()}

Om = {S: v for S, v in Pt.items() if popcount(S) == 4 and sp.simplify(v) != 0}
print("\n  Omega = (Psi~)_4 has %d nonzero components" % len(Om))

# build e_A, e_B, Theta
eA, eB = 0b00001111, 0b11110000
mI = {}
for i in range(4):
    mI[(1 << i) | (1 << (i + 4))] = sp.Integer(1)
Theta = scal(sp.Rational(1, 2), wedge(mI, mI))
print("  Theta has %d nonzero components (should be 6):" % len(Theta),
      sorted((bin(S)[2:].zfill(8), v) for S, v in Theta.items()))

a = sp.simplify(Om.get(eA, 0))
b = sp.simplify(Om.get(eB, 0))
# c from any Theta component
S0, v0 = sorted(Theta.items())[0]
c = sp.simplify(Om.get(S0, 0) / v0)

print()
print("=" * 78)
print("RESULT")
print("=" * 78)
print("  a(l) =", sp.factor(sp.simplify(a)))
print("  b(l) =", sp.factor(sp.simplify(b)))
print("  c(l) =", sp.factor(sp.simplify(c)))

# check Omega == a e_A + b e_B + c Theta exactly
recon = add({eA: a}, {eB: b}, scal(c, Theta))
diff = add(Om, scal(-1, recon))
diff = {k: sp.simplify(v) for k, v in diff.items()}
diff = {k: v for k, v in diff.items() if v != 0}
print("  Omega - (a e_A + b e_B + c Theta) = ", diff if diff else "0   (EXACT)")

print()
print("  Specialisations:")
for lv in [sp.Integer(1), sp.Integer(2), sp.Rational(1, 2), sp.Integer(-1), sp.Integer(3)]:
    av, bv, cv = [sp.simplify(x.subs(l, lv)) for x in (a, b, c)]
    p0 = sp.simplify(Psi0.subs(l, lv))
    print("    l = %-5s Psi_0 = %-8s (a,b,c) = (%s, %s, %s)   abc = %s"
          % (lv, p0, av, bv, cv, sp.simplify(av * bv * cv)))
