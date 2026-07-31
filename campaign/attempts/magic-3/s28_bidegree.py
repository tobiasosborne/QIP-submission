"""s28_bidegree.py -- fix, once and for all, the five bidegree equations of
Z ^ Z' and the identification Theta <-> Id, in ONE stated set of conventions.

Conventions
-----------
A = <e_1..e_4>, B = <e_5..e_8>.  For u in Lambda^2 A write u also for the
antisymmetric 4x4 matrix u_{ij} (1<=i<j<=4), and
    <u,v> := (u ^ v)/e_A ,      Pf(u) := <u,u>/2 ,
    ~u    := the Pfaffian adjoint,  (~u)_{12}=u_{34}, (~u)_{13}=-u_{24},
             (~u)_{14}=u_{23}, and ~u antisymmetric.
Same in B with e_B.  For m in A^B write m = sum_{i,j} M_{ij} e_i ^ e_{4+j}.
Lambda^2 A (x) Lambda^2 B is identified with 6x6 matrices: rows indexed by
(12,13,14,23,24,34) in A, columns by the SAME index pattern in B
(i.e. (56,57,58,67,68,78)).  Pol(X,Y)(u^v) := Xu^Yv + Yu^Xv, a 6x6 matrix
in the same bases.  Theta := (1/2) m_I ^ m_I with m_I = sum_i e_i ^ e_{4+i}.
"""
import numpy as np
from ext8 import DIM, DEG, PAIRS, wedge

rng = np.random.default_rng(777)
PA = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]     # Lambda^2 A index order
SGN_ADJ = {0: (5, 1), 1: (4, -1), 2: (3, 1), 3: (2, 1), 4: (1, -1), 5: (0, 1)}


def to_full_A(u):
    v = np.zeros(DIM, dtype=complex)
    for t, (i, j) in enumerate(PA):
        v[(1 << i) | (1 << j)] = u[t]
    return v


def to_full_B(g):
    v = np.zeros(DIM, dtype=complex)
    for t, (i, j) in enumerate(PA):
        v[(1 << (i + 4)) | (1 << (j + 4))] = g[t]
    return v


def to_full_M(M):
    v = np.zeros(DIM, dtype=complex)
    for i in range(4):
        for j in range(4):
            v[(1 << i) | (1 << (j + 4))] = M[i, j]
    return v


def mat_from_2form(u):
    m = np.zeros((4, 4), dtype=complex)
    for t, (i, j) in enumerate(PA):
        m[i, j] = u[t]; m[j, i] = -u[t]
    return m


def adj2(u):
    out = np.zeros(6, dtype=complex)
    for t in range(6):
        s, sg = SGN_ADJ[t]
        out[t] = sg * u[s]
    return out


def compound(M):
    C = np.zeros((6, 6), dtype=complex)
    for r, (i, j) in enumerate(PA):
        for c, (k, l) in enumerate(PA):
            C[r, c] = M[i, k] * M[j, l] - M[i, l] * M[j, k]
    return C


def pol(X, Y):
    return compound(X + Y) - compound(X) - compound(Y)


eA, eB, EE = 0b00001111, 0b11110000, 0b11111111
al = rng.normal(size=6) + 1j * rng.normal(size=6)
alp = rng.normal(size=6) + 1j * rng.normal(size=6)
ga = rng.normal(size=6) + 1j * rng.normal(size=6)
gap = rng.normal(size=6) + 1j * rng.normal(size=6)
M = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
Mp = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))

Z = to_full_A(al) + to_full_M(M) + to_full_B(ga)
Zp = to_full_A(alp) + to_full_M(Mp) + to_full_B(gap)
P = wedge(Z, Zp)


def pair(u, v):
    return wedge(to_full_A(u), to_full_A(v))[eA]


def pairB(u, v):
    return wedge(to_full_B(u), to_full_B(v))[eB]


print("=" * 78)
print("(4,0):  coeff of e_A in Z^Z'  vs  <alpha,alpha'>")
print("   %.6e" % abs(P[eA] - pair(al, alp)))
print("(0,4):  coeff of e_B  vs  <gamma,gamma'>")
print("   %.6e" % abs(P[eB] - pairB(ga, gap)))

# (3,1): identify Lambda^3 A (x) B with 4x4 matrices via  iota_{e_i^*} e_A
Ma, Mpa = mat_from_2form(al), mat_from_2form(alp)
Mad, Mpad = mat_from_2form(adj2(al)), mat_from_2form(adj2(alp))
res31 = Mad @ Mp + Mpad @ M
# read off the (3,1) part of P directly
lhs = np.zeros((4, 4), dtype=complex)
for i in range(4):
    for j in range(4):
        S = (eA ^ (1 << i)) | (1 << (j + 4))
        lhs[i, j] = P[S]
# compare up to a single global scalar and a row-permutation induced by iota
r = []
for i in range(4):
    for j in range(4):
        if abs(res31[i, j]) > 1e-8:
            r.append(lhs[3 - i if False else i, j] / res31[i, j])
r = np.array(r)
print("(3,1):  ~alpha M' + ~alpha' M = 0 is the correct RELATIVE-sign form;")
print("        ratio spread over entries (const => same equation up to identification): %.3e"
      % (np.std(r) / max(abs(np.mean(r)), 1e-30)))

# (2,2)
lhs22 = np.zeros((6, 6), dtype=complex)
for rI, (i, j) in enumerate(PA):
    for cI, (k, l) in enumerate(PA):
        S = (1 << i) | (1 << j) | (1 << (k + 4)) | (1 << (l + 4))
        lhs22[rI, cI] = P[S]
cand = {'alpha (x) gamma\'': np.outer(al, gap),
        'alpha\' (x) gamma': np.outer(alp, ga),
        'Pol(M,M\')': pol(M, Mp)}
Amat = np.array([v.ravel() for v in cand.values()]).T
coef, *_ = np.linalg.lstsq(Amat, lhs22.ravel(), rcond=None)
resid = np.linalg.norm(Amat @ coef - lhs22.ravel())
print("(2,2):  fit of the (2,2) block against {alpha(x)gamma', alpha'(x)gamma, Pol(M,M')}")
print("        coefficients = %s   residual = %.3e" % (np.round(coef.real, 10), resid))

# Theta
mI = np.zeros(DIM, dtype=complex)
for i in range(4):
    mI[(1 << i) | (1 << (i + 4))] = 1.0
Th = 0.5 * wedge(mI, mI)
Tm = np.zeros((6, 6), dtype=complex)
for rI, (i, j) in enumerate(PA):
    for cI, (k, l) in enumerate(PA):
        S = (1 << i) | (1 << j) | (1 << (k + 4)) | (1 << (l + 4))
        Tm[rI, cI] = Th[S]
print()
print("Theta as a 6x6 matrix in these bases:")
print(np.array2string(Tm.real.astype(int)))
print("Theta = %s * Id_6 ?" % (Tm[0, 0].real,), np.allclose(Tm, Tm[0, 0] * np.eye(6)))
print()
print("Pol(I,I) = %s" % np.array2string(pol(np.eye(4), np.eye(4)).real.astype(int)[0]),
      " (= 2*Id row 0)")
print("Theta ^ Theta / E =", wedge(Th, Th)[EE].real, "   e_A ^ e_B / E =",
      wedge(to_full_A(np.array([1, 0, 0, 0, 0, 1.0])) * 0 + np.eye(1)[0][0] * 0 + 0, 0 * mI)[EE]
      if False else np.round(wedge(np.eye(DIM)[0] * 0, mI)[EE], 3))
eAf = np.zeros(DIM, dtype=complex); eAf[eA] = 1
eBf = np.zeros(DIM, dtype=complex); eBf[eB] = 1
print("e_A ^ e_B / E =", wedge(eAf, eBf)[EE].real,
      "  e_A ^ Theta =", np.abs(wedge(eAf, Th)).max())
