"""
s02_pencil.py

THE REDUCTION (see audition.md, Claim 2).  If
      Phi = 1 + e_A + e_B + e_{A u B}   (A={1,2,3,4}, B={5,6,7,8})
is a combination of three even Gaussian states all of which have nonzero
vacuum amplitude, then there must exist Z, Z' in Lambda^2 C^8 with

      Z ^ Z'  =  T := e_{1234} + e_{5678}   in Lambda^4 C^8.

This script:
  (a) solves  min || Z^Z' - T ||^2  over (Z,Z') in (Lambda^2 C^8)^2 by
      Levenberg-Marquardt from many random starts;
  (b) as a control, solves the same problem for targets that ARE of the form
      Z^Z' (random), and for T' = e_{1234} + e_{1256} etc.;
  (c) computes the GL_8-invariant  rank of the symmetric form
      B_Omega(u,v) = u ^ v ^ Omega on Lambda^2 C^8 (28-dim) for the various
      Omega, which is the analytic obstruction.
Seed: 20260731
"""
import numpy as np
from scipy.optimize import least_squares
from fermi import subsets_of_size, wedge4, popcount

rng = np.random.default_rng(20260731)
n = 8
SUBS4 = subsets_of_size(n, 4)
IDX4 = {x: i for i, x in enumerate(SUBS4)}
PAIRS = [(i, j) for i in range(n) for j in range(i + 1, n)]  # 28

A_MASK = 0b00001111   # modes 1,2,3,4
B_MASK = 0b11110000   # modes 5,6,7,8

def skew_from_vec(v):
    Z = np.zeros((n, n), dtype=complex)
    for t, (i, j) in enumerate(PAIRS):
        Z[i, j] = v[t]; Z[j, i] = -v[t]
    return Z

def target(masks):
    T = np.zeros(len(SUBS4), dtype=complex)
    for m in masks:
        T[IDX4[m]] = 1.0
    return T

def resid(p, T):
    z = p[:28] + 1j * p[28:56]
    zp = p[56:84] + 1j * p[84:112]
    w = wedge4(skew_from_vec(z), skew_from_vec(zp))
    d = w - T
    return np.concatenate([d.real, d.imag])

def solve(T, ntries=200, scale=1.0):
    best = np.inf; bestp = None
    for _ in range(ntries):
        p0 = rng.normal(scale=scale, size=112)
        r = least_squares(resid, p0, args=(T,), method='lm', xtol=1e-15,
                          ftol=1e-15, gtol=1e-15, max_nfev=20000)
        c = np.sum(r.fun ** 2)
        if c < best:
            best = c; bestp = r.x
    return best, bestp

# ---------------------------------------------------------------- (c) invariant
def B_form(Om):
    """28x28 symmetric matrix  B(u,v) = (u ^ v ^ Omega) / e_[8],  Omega given by
    its 70 coordinates on the 4-subsets."""
    Om_d = {SUBS4[i]: Om[i] for i in range(len(SUBS4))}
    M = np.zeros((28, 28), dtype=complex)
    full = (1 << n) - 1
    for a, (i, j) in enumerate(PAIRS):
        for b, (k, l) in enumerate(PAIRS):
            m1 = (1 << i) | (1 << j)
            m2 = (1 << k) | (1 << l)
            if m1 & m2:
                continue
            rest = full ^ m1 ^ m2
            if popcount(rest) != 4:
                continue
            # sign of e_i^e_j^e_k^e_l^e_rest  relative to e_1^...^e_8
            perm = [i, j, k, l] + [q for q in range(n) if (rest >> q) & 1]
            sgn = 1
            pp = perm[:]
            for x in range(len(pp)):
                for y in range(x + 1, len(pp)):
                    if pp[x] > pp[y]:
                        sgn = -sgn
            M[a, b] = sgn * Om_d[rest]
    return M

if __name__ == "__main__":
    T = target([A_MASK, B_MASK])
    print("=== invariant: rank of B_Omega on Lambda^2 C^8 (28x28) ===")
    print("  Omega = T = e_A + e_B                 : rank",
          np.linalg.matrix_rank(B_form(T), tol=1e-9))
    for trial in range(3):
        Z = skew_from_vec(rng.normal(size=28) + 1j * rng.normal(size=28))
        Zp = skew_from_vec(rng.normal(size=28) + 1j * rng.normal(size=28))
        print("  Omega = random Z ^ Z'                 : rank",
              np.linalg.matrix_rank(B_form(wedge4(Z, Zp)), tol=1e-9))
    # a degenerate control: Z' = Z
    Z = skew_from_vec(rng.normal(size=28) + 1j * rng.normal(size=28))
    print("  Omega = Z ^ Z (Z random, nondegenerate): rank",
          np.linalg.matrix_rank(B_form(wedge4(Z, Z)), tol=1e-9))
    # rank-deficient products
    Zs = np.zeros((n, n), dtype=complex)
    Zs[0, 1] = 1; Zs[1, 0] = -1; Zs[2, 3] = 1; Zs[3, 2] = -1
    Zt = np.zeros((n, n), dtype=complex)
    Zt[4, 5] = 1; Zt[5, 4] = -1; Zt[6, 7] = 1; Zt[7, 6] = -1
    print("  Omega = (e12+e34)^(e56+e78)           : rank",
          np.linalg.matrix_rank(B_form(wedge4(Zs, Zt)), tol=1e-9))

    print()
    print("=== (a) least squares  min ||Z^Z' - T||^2,  T = e_A + e_B ===")
    best, bp = solve(T, ntries=300, scale=1.0)
    print("  best residual over 300 starts (scale 1):   %.6e" % best)
    best2, _ = solve(T, ntries=100, scale=3.0)
    print("  best residual over 100 starts (scale 3):   %.6e" % best2)

    print("=== (b) controls ===")
    Z = skew_from_vec(rng.normal(size=28) + 1j * rng.normal(size=28))
    Zp = skew_from_vec(rng.normal(size=28) + 1j * rng.normal(size=28))
    Tc = wedge4(Z, Zp)
    b, _ = solve(Tc, ntries=30)
    print("  target = random Z^Z'      -> best residual %.3e (expect ~0)" % b)
    Tc2 = target([A_MASK, 0b00110011])   # e_{1234} + e_{1256}
    b2, _ = solve(Tc2, ntries=60)
    print("  target = e_{1234}+e_{1256} -> best residual %.3e" % b2)
    Tc3 = target([A_MASK])               # single decomposable
    b3, _ = solve(Tc3, ntries=60)
    print("  target = e_{1234}          -> best residual %.3e" % b3)
