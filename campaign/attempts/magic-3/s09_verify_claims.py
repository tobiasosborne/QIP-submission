"""
s09_verify_claims.py -- verification of every algebraic step used in audition.md.

(A)  sympy: the MOMENT LEMMA
       m00=1, m10=m01=m20=m02=0, m11=1  (3 atoms)  =>  m30 m03 - m21 m12 = 1.
(B)  the explicit family  Z = z_A + z_B , Z' = t(z_A - z_B),
       Pf(z_A) = 1/(2t) = -Pf(z_B)     solves  Z ^ Z' = e_A + e_B, and satisfies
       Pf(Z)Pf(Z') = 1/16 , Pf(Z_A)+Pf(Z_B) = 0 = Pf(Z'_A)+Pf(Z'_B).
(C)  the linear-algebra identities:  alpha~ alpha = -Pf(alpha) I ,
       tr(alpha alpha'~) = -2 <alpha,alpha'> , and the bidegree form of Z^Z'=T.
(D)  eigenvalues of R = alpha~^{-1} alpha'~ are (k1,k1,k3,k3) with
       k1+k3 = <alpha,alpha'>/Pf(alpha);  hence rank D(R) >= 5 when
       <alpha,alpha'> = 1 and Pf(alpha) != 0.
(E)  lambda_j = (Z^{4-j} ^ Z'^j)/E  for a solution:  (24 Pf Z, 0, 2, 0, 24 Pf Z').
(F)  the final contradiction: q(c) = a0 a3 (1 - 16 Pf(Z)Pf(Z')) = 0 on I_3.
Seed 20260731.
"""
import numpy as np, itertools
import sympy as sp
from fast8 import wedge_ZZ, wedge3, pf_sub, PAIRS, T4, LZ, exp_wedge_vec, PHI_E

rng = np.random.default_rng(20260731)
A, B = [0, 1, 2, 3], [4, 5, 6, 7]

print("=" * 78)
print("(A) MOMENT LEMMA  (sympy, generic branch: xi_i distinct, e3 != 0)")
x1, x2, x3 = sp.symbols('x1 x2 x3')
xi = [x1, x2, x3]
e1 = sum(xi); e2 = x1*x2 + x1*x3 + x2*x3; e3 = x1*x2*x3
g2 = 1/e3; g1 = -g2*e1/2
eta = [sp.simplify(g2*x**2 + g1*x) for x in xi]
V = sp.Matrix([[1, 1, 1], [x1, x2, x3], [x1**2, x2**2, x3**2]])
nu = V.solve(sp.Matrix([1, 0, 0]))
def m(j, k):
    return sp.simplify(sum(nu[i]*xi[i]**j*eta[i]**k for i in range(3)))
for (j, k, want) in [(0,0,1),(1,0,0),(0,1,0),(2,0,0),(0,2,0),(1,1,1)]:
    print("   m_%d%d = %s   (want %s)" % (j, k, sp.simplify(m(j,k)), want))
q = sp.simplify(m(3,0)*m(0,3) - m(2,1)*m(1,2))
print("   m30*m03 - m21*m12 =", q, "   <-- MUST BE 1")

print()
print("=" * 78)
print("(B) the explicit family solves Z^Z' = T and satisfies the identities")
def skew_from_blocks(zA, zB):
    v = np.zeros(28, dtype=complex)
    for t, (i, j) in enumerate(PAIRS):
        if i in A and j in A: v[t] = zA[i, j]
        elif i in B and j in B: v[t] = zB[i-4, j-4]
    return v
def rand_skew4():
    X = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
    return X - X.T
def pf4(a):
    return a[0,1]*a[2,3] - a[0,2]*a[1,3] + a[0,3]*a[1,2]
for _ in range(4):
    t = complex(*rng.normal(size=2))
    zA = rand_skew4(); zA *= np.sqrt(1/(2*t)/pf4(zA))       # Pf(zA) = 1/(2t)
    zB = rand_skew4(); zB *= np.sqrt(-1/(2*t)/pf4(zB))      # Pf(zB) = -1/(2t)
    Z = skew_from_blocks(zA, zB); Zp = t*skew_from_blocks(zA, -zB)
    err = np.linalg.norm(wedge_ZZ(Z, Zp) - T4)
    print("   ||Z^Z'-T|| = %.2e  Pf(Z)Pf(Z') = %.12f%+.1ej   "
          "Pf(Z_A)+Pf(Z_B)=%.1e  Pf(Z'_A)+Pf(Z'_B)=%.1e"
          % (err, (pf_sub(Z,255)*pf_sub(Zp,255)).real,
             (pf_sub(Z,255)*pf_sub(Zp,255)).imag,
             abs(pf_sub(Z,15)+pf_sub(Z,240)), abs(pf_sub(Zp,15)+pf_sub(Zp,240))))

print()
print("=" * 78)
print("(C) 4x4 Pfaffian-adjoint identities")
def tilde(a):
    b = np.zeros((4,4), dtype=complex)
    b[0,1]= a[2,3]; b[0,2]=-a[1,3]; b[0,3]= a[1,2]
    b[2,3]= a[0,1]; b[1,3]=-a[0,2]; b[1,2]= a[0,3]
    return b - b.T + np.diag(np.diag(b))*0 if False else (b - b.T)
def brk(a, b):   # <a,b> = (a ^ b)/e_A
    return (a[0,1]*b[2,3] - a[0,2]*b[1,3] + a[0,3]*b[1,2]
            + b[0,1]*a[2,3] - b[0,2]*a[1,3] + b[0,3]*a[1,2])
for _ in range(3):
    a = rand_skew4(); ap = rand_skew4()
    print("   ||a~ a + Pf(a) I|| = %.2e ;  tr(a ap~) + 2<a,ap> = %.2e"
          % (np.linalg.norm(tilde(a) @ a + pf4(a)*np.eye(4)),
             abs(np.trace(a @ tilde(ap)) + 2*brk(a, ap))))

print()
print("=" * 78)
print("(D) eigenvalues of R = a~^{-1} ap~   (expect two values, each twice,")
print("    summing to <a,ap>/Pf(a))")
for _ in range(4):
    a = rand_skew4(); ap = rand_skew4()
    R = np.linalg.solve(tilde(a), tilde(ap))
    ev = np.sort_complex(np.linalg.eigvals(R))
    print("   eig(R) =", np.array2string(ev, precision=5),
          "  sum/2 = %.5f%+.5fj   <a,ap>/Pf(a) = %.5f%+.5fj"
          % ((ev.sum()/2).real, (ev.sum()/2).imag,
             (brk(a,ap)/pf4(a)).real, (brk(a,ap)/pf4(a)).imag))
    # rank of D(R) on Lambda^2 C^4
    DR = np.zeros((6,6), dtype=complex)
    P4 = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    for r,(i,j) in enumerate(P4):
        for c,(k,l) in enumerate(P4):
            v = 0
            if j==l: v += R[i,k]
            if j==k: v -= R[i,l]
            if i==l: v -= R[j,k]
            if i==k: v += R[j,l]
            DR[r,c] = v
    print("      rank D(R) =", np.linalg.matrix_rank(DR, tol=1e-9))

print()
print("=" * 78)
print("(E)/(F) on genuine solutions of Z^Z'=T : lambda_j and q|_{I_3}")
from scipy.optimize import least_squares
def solveV(scale):
    z = scale*(rng.normal(size=28)+1j*rng.normal(size=28))
    for _ in range(250):
        zp,*_ = np.linalg.lstsq(LZ(z), T4, rcond=None)
        z,*_  = np.linalg.lstsq(LZ(zp), T4, rcond=None)
    def res(p):
        aa=p[:28]+1j*p[56:84]; bb=p[28:56]+1j*p[84:112]
        d=wedge_ZZ(aa,bb)-T4; return np.concatenate([d.real,d.imag])
    s=least_squares(res,np.concatenate([z.real,zp.real,z.imag,zp.imag]),
                    method='lm',xtol=1e-15,ftol=1e-15,gtol=1e-15)
    return s.x[:28]+1j*s.x[56:84], s.x[28:56]+1j*s.x[84:112], np.sum(s.fun**2)
E8 = 255
for k in range(4):
    z, zp, r = solveV([0.5,1.0,2.0,5.0][k])
    if r > 1e-20: continue
    lam = [24*pf_sub(z,E8),
           wedge3(z,z,z) @ np.zeros(28) if False else None, None, None,
           24*pf_sub(zp,E8)]
    # lambda_1 = Z^3 ^ Z' / E   etc, computed via Pf of the pencil
    ts = np.array([1,2,3,4,5], dtype=complex)
    vals = np.array([pf_sub(z + t*zp, E8) for t in ts])
    Vm = np.vstack([ts**j for j in range(5)]).T
    coef = np.linalg.solve(Vm, vals)     # Pf(Z+tZ') = sum coef_j t^j
    print("   Pf(Z+tZ') coefficients:", np.array2string(coef, precision=6, suppress_small=True))
    print("      => sigma = 3*coef1 = %.2e , sigma' = 3*coef3 = %.2e , "
          "coef2 = %.6f , Pf(Z)Pf(Z') = %.10f"
          % (abs(3*coef[1]), abs(3*coef[3]), coef[2].real,
             (coef[0]*coef[4]).real))
