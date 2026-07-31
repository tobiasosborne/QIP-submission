"""
s06_core.py  -- the core numerical study.  (fast, vectorised)

PART 1  verification of the moment parametrisation (Claim 3).
PART 2  the variety V = {(Z,Z') : Z^Z' = T} : nonempty, dimension.
PART 3  on V, the rank of the 28x4 matrix  [Z^3, Z^2 Z', Z Z'^2, Z'^3]
        (Claim 4 says a rank-3 decomposition forces rank <= 3).
PART 4  a search for points of V with that rank <= 3.
PART 5  full search  min || sum_i nu_i exp(xi_i Z + eta_i Z') - Phi ||^2.
Seed 20260731.
"""
import numpy as np, sys, time
from scipy.optimize import least_squares
from fast8 import (exp_wedge_vec, wedge_ZZ, LZ, T4, wedge3, PHI_E, POS, EIDX,
                   pf_sub, SUBS4L, I4)

rng = np.random.default_rng(20260731)

def cvec(k):
    return rng.normal(size=k) + 1j * rng.normal(size=k)

# ------------------------------------------------------------------ PART 1
def lagrange_weights(xi):
    V = np.vstack([xi ** k for k in range(3)])
    return np.linalg.solve(V, np.array([1, 0, 0], dtype=complex))

def part1():
    print("=== PART 1: moment parametrisation of the 3 atoms ===")
    for _ in range(4):
        xi = cvec(3)
        e1, e3 = xi.sum(), xi.prod()
        g2 = 1 / e3; g1 = -g2 * e1 / 2
        eta = g2 * xi ** 2 + g1 * xi
        nu = lagrange_weights(xi)
        z, zp = cvec(28), cvec(28)
        psi = sum(nu[i] * exp_wedge_vec(xi[i] * z + eta[i] * zp) for i in range(3))
        zz = wedge_ZZ(z, zp)
        print("   a_0=%.12f  |deg2|=%.2e  |deg4 - Z^Z'|=%.2e" %
              (psi[EIDX[0]].real, np.linalg.norm(psi[POS[1]]),
               np.linalg.norm(psi[POS[2]] - zz)))
    print("   (confirms: m00=1, m10=m01=m20=m02=0, m11=1 is the general solution)")
    # and the general (X,Y,a,b) chart lands in the same family
    print("   chart check (X,Y,a,b):")
    for _ in range(3):
        X, Y = cvec(28), cvec(28)
        a, b = complex(*rng.normal(size=2)), complex(*rng.normal(size=2))
        s = 1 / (1 - a - b)
        nu = np.array([-a * s, -b * s, s]); N = [X, Y, a * X + b * Y]
        psi = sum(nu[i] * exp_wedge_vec(N[i]) for i in range(3))
        print("     a_0=%.12f  |deg2|=%.2e" % (psi[EIDX[0]].real,
                                               np.linalg.norm(psi[POS[1]])))

# ------------------------------------------------------------------ PART 2
def als(T, iters=300, scale=1.0):
    z = scale * cvec(28)
    for _ in range(iters):
        zp, *_ = np.linalg.lstsq(LZ(z), T, rcond=None)
        z, *_ = np.linalg.lstsq(LZ(zp), T, rcond=None)
    return np.linalg.norm(wedge_ZZ(z, zp) - T) ** 2, z, zp

def refineV(z, zp):
    def res(p):
        a = p[:28] + 1j * p[56:84]; b = p[28:56] + 1j * p[84:112]
        d = wedge_ZZ(a, b) - T4
        return np.concatenate([d.real, d.imag])
    p0 = np.concatenate([z.real, zp.real, z.imag, zp.imag])
    s = least_squares(res, p0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
    return (s.x[:28] + 1j * s.x[56:84], s.x[28:56] + 1j * s.x[84:112],
            np.sum(s.fun ** 2))

def part2():
    print("\n=== PART 2: V = {Z^Z' = T} ===")
    sols = []
    for t in range(12):
        r, z, zp = als(T4, iters=250, scale=[0.3, 1.0, 3.0][t % 3])
        z, zp, r2 = refineV(z, zp)
        sols.append((r2, z, zp))
    sols.sort(key=lambda s: s[0])
    print("   residuals of 12 ALS+Newton runs:", " ".join("%.1e" % s[0] for s in sols[:6]))
    r2, z, zp = sols[0]
    D = np.hstack([LZ(zp), LZ(z)])
    rk = np.linalg.matrix_rank(D, tol=1e-7)
    print("   at best solution: rank of differential = %d  => dim_C V = %d" % (rk, 56 - rk))
    print("   Pf(Z)=%.4f%+.4fj  Pf(Z')=%.4f%+.4fj" %
          (pf_sub(z, 255).real, pf_sub(z, 255).imag,
           pf_sub(zp, 255).real, pf_sub(zp, 255).imag))
    np.save("V_solution.npy", np.vstack([z, zp]))
    return z, zp

# ------------------------------------------------------------------ PART 3/4
def cubic_matrix(z, zp):
    """28 x 4 matrix with columns Z^3, Z^2 Z', Z Z'^2, Z'^3."""
    return np.column_stack([wedge3(z, z, z), wedge3(z, z, zp),
                            wedge3(z, zp, zp), wedge3(zp, zp, zp)])

def part34(z, zp):
    print("\n=== PART 3: the cubic-dependence obstruction on V ===")
    M = cubic_matrix(z, zp)
    sv = np.linalg.svd(M, compute_uv=False)
    print("   singular values of [Z^3,Z^2Z',ZZ'^2,Z'^3] at a generic point of V:")
    print("   ", np.array2string(sv, precision=4))
    rk = int(np.sum(sv > 1e-9 * max(sv[0], 1e-30)))
    print("   => numerical rank = %d  (so dim I_3 = ker = %d)" % (rk, 4 - rk))

    print("\n=== PART 4: search on V for rank([...]) <= 3 ===")
    def res(p):
        a = p[:28] + 1j * p[56:84]; b = p[28:56] + 1j * p[84:112]
        d = wedge_ZZ(a, b) - T4
        M = cubic_matrix(a, b)
        # smallest singular value as extra residual (scaled)
        s = np.linalg.svd(M, compute_uv=False)
        return np.concatenate([d.real, d.imag, [s[-1] / max(s[0], 1e-12)]])
    best = np.inf
    t0 = time.time()
    k = 0
    while time.time() - t0 < 90:
        p0 = np.concatenate([rng.normal(size=112)])
        s = least_squares(res, p0, method='lm', xtol=1e-14, ftol=1e-14,
                          gtol=1e-14, max_nfev=4000)
        k += 1
        c = np.sum(s.fun ** 2)
        if c < best:
            best = c; bp = s.x
    a = bp[:28] + 1j * bp[56:84]; b = bp[28:56] + 1j * bp[84:112]
    M = cubic_matrix(a, b); sv = np.linalg.svd(M, compute_uv=False)
    print("   %d starts; best total residual^2 = %.3e" % (k, best))
    print("   ||Z^Z'-T||^2 = %.3e ; sigma_min/sigma_max of cubic matrix = %.3e" %
          (np.linalg.norm(wedge_ZZ(a, b) - T4) ** 2, sv[-1] / sv[0]))
    return a, b

# ------------------------------------------------------------------ PART 5
def part5(budget=120.0):
    print("\n=== PART 5: full pencil search  sum nu_i exp(xi_i Z + eta_i Z') = Phi ===")
    # unknowns: z (28), zp (28), xi (3), eta (3), nu (3)  -> 65 complex
    NP = 65
    def res(p):
        c = p[:NP] + 1j * p[NP:]
        z = c[:28]; zp = c[28:56]; xi = c[56:59]; eta = c[59:62]; nu = c[62:65]
        psi = sum(nu[i] * exp_wedge_vec(xi[i] * z + eta[i] * zp) for i in range(3))
        d = psi - PHI_E
        return np.concatenate([d.real, d.imag])
    best = np.inf; k = 0; t0 = time.time()
    while time.time() - t0 < budget:
        p0 = rng.normal(scale=1.0, size=2 * NP)
        s = least_squares(res, p0, method='lm', xtol=1e-14, ftol=1e-14,
                          gtol=1e-14, max_nfev=3000)
        k += 1; c = np.sum(s.fun ** 2)
        if c < best:
            best = c; bp = s.x
    print("   %d starts, best ||sum - Phi||^2 = %.6e   (||Phi||^2 = 4)" % (k, best))
    return best

if __name__ == "__main__":
    part1()
    z, zp = part2()
    part34(z, zp)
    part5(float(sys.argv[1]) if len(sys.argv) > 1 else 120.0)
