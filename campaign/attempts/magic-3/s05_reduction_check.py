"""
s05_reduction_check.py

Numerically VERIFIES the algebraic reduction of Claim 2/3 of audition.md, and
then studies the variety  V = { (Z,Z') : Z ^ Z' = T }.

Part 1 (verification of the moment analysis).
  Take xi_1,xi_2,xi_3 distinct nonzero, e_k the elementary symmetric functions,
  g_2 = 1/e_3, g_1 = -g_2 e_1/2, eta_i = g_2 xi_i^2 + g_1 xi_i, and nu_i the
  Lagrange weights with  sum_i nu_i f(xi_i) = f(0)  for deg f <= 2.
  Take Z,Z' random in Lambda^2 C^8 and N_i = xi_i Z + eta_i Z'.
  CLAIM:  sum_i nu_i exp(N_i)  has degree-0 part 1, degree-2 part 0 and
  degree-4 part exactly  Z ^ Z'.
  (This is the general solution of the constraints  m00=1, m10=m01=m20=m02=0,
   m11=1 imposed by  Phi_0 = 1, Phi_2 = 0  in the pencil basis of roots.)

Part 2 (verification of the converse):  take a random pencil X,Y and random
  a,b; N_1=X,N_2=Y,N_3=aX+bY, nu = (-a,-b,1)/(1-a-b).  Check that
  sum nu_i exp(N_i) has degree-0 = 1, degree-2 = 0, and that its degree-4 part
  is  Z^Z' for the roots Z,Z' of the binary quadratic
  a(a-1)x^2 + 2ab xy + b(b-1) y^2 (suitably scaled).

Part 3: solve Z^Z' = T by ALS, inspect one solution, compute dim of V.
Seed 20260731.
"""
import numpy as np
from fast8 import exp_wedge_vec, PAIRS, EIDX, POS, PHI_E, pf_sub
from fermi import subsets_of_size

rng = np.random.default_rng(20260731)
n = 8
SUBS4 = subsets_of_size(n, 4)
I4 = {x: i for i, x in enumerate(SUBS4)}
A_MASK, B_MASK = 0b00001111, 0b11110000

def LZ_matrix(z):
    Z = np.zeros((n, n), dtype=complex)
    for t, (i, j) in enumerate(PAIRS):
        Z[i, j] = z[t]; Z[j, i] = -z[t]
    L = np.zeros((70, 28), dtype=complex)
    for r, x in enumerate(SUBS4):
        i, j, k, l = [q for q in range(n) if (x >> q) & 1]
        for c, (p, q) in enumerate(PAIRS):
            v = 0
            if (p, q) == (k, l): v += Z[i, j]
            if (p, q) == (j, l): v -= Z[i, k]
            if (p, q) == (j, k): v += Z[i, l]
            if (p, q) == (i, j): v += Z[k, l]
            if (p, q) == (i, k): v -= Z[j, l]
            if (p, q) == (i, l): v += Z[j, k]
            L[r, c] = v
    return L

T4 = np.zeros(70, dtype=complex); T4[I4[A_MASK]] = 1; T4[I4[B_MASK]] = 1

def deg_parts(v):
    return {k: v[POS[k]] for k in (1, 2, 3, 4)}

def lagrange_weights(xi):
    """nu with sum nu_i f(xi_i) = f(0) for deg f <= 2."""
    V = np.vstack([xi ** k for k in range(3)])       # 3x3
    return np.linalg.solve(V, np.array([1, 0, 0], dtype=complex))

print("=== Part 1: moment parametrisation ===")
for trial in range(3):
    xi = rng.normal(size=3) + 1j * rng.normal(size=3)
    e1 = xi.sum(); e2 = xi[0]*xi[1]+xi[0]*xi[2]+xi[1]*xi[2]; e3 = xi.prod()
    g2 = 1 / e3; g1 = -g2 * e1 / 2
    eta = g2 * xi ** 2 + g1 * xi
    nu = lagrange_weights(xi)
    z = rng.normal(size=28) + 1j * rng.normal(size=28)
    zp = rng.normal(size=28) + 1j * rng.normal(size=28)
    psi = sum(nu[i] * exp_wedge_vec(xi[i] * z + eta[i] * zp) for i in range(3))
    d = deg_parts(psi)
    zz = LZ_matrix(z) @ zp
    print("  deg0 = %.3e (want 1)  |deg2| = %.3e  |deg4 - Z^Z'| = %.3e" %
          (abs(psi[EIDX[0]]), np.linalg.norm(d[1]), np.linalg.norm(d[2] - zz)))
    # also print the moment checks
    m = lambda j, k: np.sum(nu * xi ** j * eta ** k)
    print("     m20=%.2e m02=%.2e m11=%.6f" % (abs(m(2, 0)), abs(m(0, 2)), abs(m(1, 1))))

print()
print("=== Part 2: the (X,Y,a,b) chart maps into the same family ===")
for trial in range(3):
    X = rng.normal(size=28) + 1j * rng.normal(size=28)
    Y = rng.normal(size=28) + 1j * rng.normal(size=28)
    a = rng.normal() + 1j * rng.normal(); b = rng.normal() + 1j * rng.normal()
    s = 1 / (1 - a - b)
    nu = np.array([-a * s, -b * s, s])
    N = [X, Y, a * X + b * Y]
    psi = sum(nu[i] * exp_wedge_vec(N[i]) for i in range(3))
    d = deg_parts(psi)
    # roots of C2 = a(a-1)x^2 + 2ab xy + b(b-1)y^2 ; write C2 = 2 L1 L2
    A_, B_, C_ = a*(a-1), 2*a*b, b*(b-1)
    disc = np.sqrt(B_**2 - 4*A_*C_ + 0j)
    r1 = (-B_ + disc) / (2*C_)   # x/y roots => L = (x - r y)?  use factorisation
    r2 = (-B_ - disc) / (2*C_)
    # C2(x,y) = A x^2 + B xy + C y^2 = C (x - r1 y)(x - r2 y)?? check
    # Actually A x^2+Bxy+Cy^2 = A(x-s1 y)(x-s2 y) with s1 s2 = C/A, s1+s2=-B/A
    s1 = (-B_ + disc) / (2*A_); s2 = (-B_ - disc) / (2*A_)
    # then C2(X,Y) = A (X - s1 Y)^(X - s2 Y) *2 ... careful with symmetric prod:
    # (alpha X + beta Y)^(gamma X + delta Y) contributions
    Z1 = X - s1 * Y; Z2 = A_ * (X - s2 * Y)
    zz = LZ_matrix(Z1) @ Z2
    print("  deg0=%.3e |deg2|=%.3e  |deg4 - Z1^Z2| = %.3e" %
          (abs(psi[EIDX[0]]), np.linalg.norm(d[1]), np.linalg.norm(d[2] - zz)))

print()
print("=== Part 3: the variety V = {Z^Z' = T} ===")
def als(T, iters=300, scale=1.0):
    z = rng.normal(scale=scale, size=28) + 1j * rng.normal(scale=scale, size=28)
    for it in range(iters):
        L = LZ_matrix(z); zp, *_ = np.linalg.lstsq(L, T, rcond=None)
        L2 = LZ_matrix(zp); z, *_ = np.linalg.lstsq(L2, T, rcond=None)
    return np.linalg.norm(LZ_matrix(z) @ zp - T) ** 2, z, zp

best = np.inf
for _ in range(40):
    r, z, zp = als(T4)
    if r < best: best, bz, bzp = r, z, zp
print("  best ||Z^Z' - T||^2 = %.3e" % best)
np.save("Zsol.npy", np.vstack([bz, bzp]))

# refine with Newton on the 70 equations
from scipy.optimize import least_squares
def res(p):
    z = p[:28] + 1j*p[56:84]; zp = p[28:56] + 1j*p[84:112]
    d = LZ_matrix(z) @ zp - T4
    return np.concatenate([d.real, d.imag])
p0 = np.concatenate([bz.real, bzp.real, bz.imag, bzp.imag])
sol = least_squares(res, p0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
print("  after Newton refine: residual^2 = %.3e" % np.sum(sol.fun**2))
z = sol.x[:28] + 1j*sol.x[56:84]; zp = sol.x[28:56] + 1j*sol.x[84:112]

def to_mat(v):
    Z = np.zeros((n, n), dtype=complex)
    for t, (i, j) in enumerate(PAIRS):
        Z[i, j] = v[t]; Z[j, i] = -v[t]
    return Z
print("  Pf(Z) = %s   Pf(Z') = %s" % (pf_sub(z, 255), pf_sub(zp, 255)))
print("  Pf(Z_A)=%s Pf(Z_B)=%s Pf(Z'_A)=%s Pf(Z'_B)=%s" %
      (pf_sub(z, A_MASK), pf_sub(z, B_MASK), pf_sub(zp, A_MASK), pf_sub(zp, B_MASK)))
print("  rank Z = %d, rank Z' = %d" % (np.linalg.matrix_rank(to_mat(z), tol=1e-8),
                                        np.linalg.matrix_rank(to_mat(zp), tol=1e-8)))
# dimension of V at this point
D = np.hstack([LZ_matrix(zp), LZ_matrix(z)])     # differential wrt (dz,dzp)
r = np.linalg.matrix_rank(D, tol=1e-7)
print("  rank of differential of (Z,Z')->Z^Z' at the solution: %d  => dim_C V >= %d"
      % (r, 56 - r))
