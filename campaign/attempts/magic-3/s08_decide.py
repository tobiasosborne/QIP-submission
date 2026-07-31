"""
s08_decide.py -- the decisive computation.

By Claims 1-3 (audition.md) a rank-3 Gaussian decomposition of Phi with all
three states in the vacuum chart is EQUIVALENT to the following data:

  * (Z,Z') in V = {Z ^ Z' = T},  T = e_{1234}+e_{5678};
  * a cubic  c = (m30, m21, m12, m03)  lying in the kernel  I_3  of
        (m30,m21,m12,m03) |-> m30 Z^3 + 3 m21 Z^2Z' + 3 m12 ZZ'^2 + m03 Z'^3
    (numerically dim I_3 = 2 on all of V);
  * the normalisation   m30*m03 - m21*m12 = 1   [Lemma: forced by
    m00=1, m10=m01=m20=m02=0, m11=1 for 3 atoms];
  * the top equation    sum_i nu_i Pf(N_i) = 1 .

Given (m30,m21,m12,m03) the atoms are reconstructed by
   e1 = 2 m21,  e3 = m30,  e2 = m21^2 - m12*m30,
   xi_i = roots of t^3 - e1 t^2 + e2 t - e3,
   eta_i = (xi_i^2 - (e1/2) xi_i)/e3,
   nu = Lagrange weights with sum nu_i f(xi_i) = f(0) for deg f <= 2.

So: intersect the 2-plane I_3 with the affine quadric m30 m03 - m21 m12 = 1
(a conic's worth = 1 complex parameter), and on that curve solve the single
scalar equation sum nu_i Pf(N_i) = 1.  If a common solution exists we have a
rank-3 decomposition (conjecture FALSE); the script then verifies it directly.
Seed 20260731.
"""
import numpy as np
from scipy.optimize import least_squares
from fast8 import (wedge_ZZ, LZ, T4, wedge3, pf_sub, exp_wedge_vec, PHI_E)

rng = np.random.default_rng(20260731)

def cvec(k): return rng.normal(size=k) + 1j * rng.normal(size=k)

def als_refine(scale=1.0, iters=250):
    z = scale * cvec(28)
    for _ in range(iters):
        zp, *_ = np.linalg.lstsq(LZ(z), T4, rcond=None)
        z, *_ = np.linalg.lstsq(LZ(zp), T4, rcond=None)
    def res(p):
        a = p[:28] + 1j * p[56:84]; b = p[28:56] + 1j * p[84:112]
        d = wedge_ZZ(a, b) - T4
        return np.concatenate([d.real, d.imag])
    s = least_squares(res, np.concatenate([z.real, zp.real, z.imag, zp.imag]),
                      method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15)
    return (s.x[:28] + 1j * s.x[56:84], s.x[28:56] + 1j * s.x[84:112],
            np.sum(s.fun ** 2))

def kernel_I3(z, zp):
    M = np.column_stack([wedge3(z, z, z), 3 * wedge3(z, z, zp),
                         3 * wedge3(z, zp, zp), wedge3(zp, zp, zp)])
    U, S, Vh = np.linalg.svd(M)
    k = int(np.sum(S > 1e-8 * S[0]))
    return Vh[k:].conj().T, S            # columns span the kernel

def atoms_from_c(c):
    m30, m21, m12, m03 = c
    e1 = 2 * m21; e3 = m30; e2 = m21 ** 2 - m12 * m30
    xi = np.roots([1, -e1, e2, -e3]).astype(complex)
    eta = (xi ** 2 - (e1 / 2) * xi) / e3
    V = np.vstack([xi ** k for k in range(3)])
    nu = np.linalg.solve(V, np.array([1, 0, 0], dtype=complex))
    return xi, eta, nu

def top_eq(z, zp, c):
    """sum_i nu_i Pf(N_i) - 1 ; must vanish."""
    xi, eta, nu = atoms_from_c(c)
    tot = 0
    for i in range(3):
        N = xi[i] * z + eta[i] * zp
        tot += nu[i] * pf_sub(N, 255)
    return tot - 1

def full_residual(z, zp, c):
    xi, eta, nu = atoms_from_c(c)
    psi = sum(nu[i] * exp_wedge_vec(xi[i] * z + eta[i] * zp) for i in range(3))
    return np.linalg.norm(psi - PHI_E) ** 2

print("Deciding: does a rank-3 decomposition exist in the vacuum chart?")
print("=" * 78)
results = []
for trial in range(8):
    z, zp, r = als_refine(scale=[0.3, 1.0, 3.0][trial % 3])
    if r > 1e-20:
        continue
    K, S = kernel_I3(z, zp)
    d = K.shape[1]
    print("\n--- point %d of V (||Z^Z'-T||^2=%.1e), dim I_3 = %d" % (trial, r, d))
    if d != 2:
        print("    unexpected dim I_3, skipping"); continue
    u, v = K[:, 0], K[:, 1]
    # quadratic form  q(alpha,beta) = (a u + b v)_30 (..)_03 - (..)_21 (..)_12
    def qform(al, be):
        c = al * u + be * v
        return c[0] * c[3] - c[1] * c[2]
    # coefficients of q(al,be) = A al^2 + B al be + C be^2
    A = qform(1, 0); C = qform(0, 1); B = qform(1, 1) - A - C
    print("    conic  q(al,be) = %.4g al^2 + %.4g al be + %.4g be^2  (need q = 1)"
          % (abs(A), abs(B), abs(C)))
    if max(abs(A), abs(B), abs(C)) < 1e-12:
        print("    *** q vanishes identically on I_3 -> NO valid cubic -> NO rank-3"
              " decomposition through this point of V")
        results.append(("q==0", None))
        continue
    # parametrise the conic q = 1 and solve the top equation on it
    def g(t):
        """point of I_3 with q = 1, parametrised by t (beta/alpha = t)."""
        den = A + B * t + C * t * t
        if abs(den) < 1e-14:
            return None
        al = 1 / np.sqrt(den)
        return al * u + al * t * v
    def F(tv):
        t = tv[0] + 1j * tv[1]
        c = g(t)
        if c is None:
            return [1e3, 1e3]
        val = top_eq(z, zp, c)
        return [val.real, val.imag]
    best = None
    for _ in range(80):
        t0 = rng.normal(size=2) * 2
        s = least_squares(F, t0, xtol=1e-14, ftol=1e-14, gtol=1e-14)
        v2 = np.sum(s.fun ** 2)
        if best is None or v2 < best[0]:
            best = (v2, s.x)
    print("    best |sum nu Pf(N) - 1|^2 on the conic: %.4e" % best[0])
    t = best[1][0] + 1j * best[1][1]
    c = g(t)
    if c is not None:
        fr = full_residual(z, zp, c)
        print("    -> full residual ||sum nu_i exp(N_i) - Phi||^2 = %.4e" % fr)
        results.append((best[0], fr))

print("\n" + "=" * 78)
print("summary:", results)
