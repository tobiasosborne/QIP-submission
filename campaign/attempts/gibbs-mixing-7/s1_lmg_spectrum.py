"""
S1: Transverse-field Curie-Weiss (mean-field TFIM) in the maximal-spin sector.

H = -(1/n) sum_{i<j} Z_i Z_j - h sum_i X_i
  = -(M^2 - n)/(2n) - h X_tot ,   M = sum_i Z_i,  X_tot = sum_i X_i.

In a total-spin-s irrep (S_z |m> = m |m>, m = -s..s):
   M      -> 2 S_z
   X_tot  -> 2 S_x = S_+ + S_-
   H_s    = -(2/n) S_z^2 + 1/2 - h (S_+ + S_-)
Tridiagonal:  diag(m)      = -(2/n) m^2 + 1/2
              offdiag(m,m+1) = -h * sqrt(s(s+1) - m(m+1))

Checks performed:
  (a) every eigenvector's |amplitude|^2 distribution over m is EXACTLY symmetric
      under m -> -m  (parity P = prod_i X_i acts as the reflection R: |m> -> |-m>)
  (b) ground-state tunneling splitting Delta = E_1 - E_0 decays exponentially in n
  (c) A10 := <E_1| M |E_0> / n  ->  m*(h) = sqrt(1-h^2)   (T=0 mean-field magnetisation)
      (this is exactly <E_1| sigma^z_i |E_0> for every site i, by permutation symmetry)

Fixed seed: no randomness used.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
import json, sys

def Hs_tridiag(n, s, h):
    m = np.arange(-s, s + 1.0)
    d = -(2.0 / n) * m**2 + 0.5
    mm = m[:-1]
    e = -h * np.sqrt(s * (s + 1) - mm * (mm + 1))
    return d, e, m

def run(n, h, k=6):
    s = n / 2.0
    d, e, m = Hs_tridiag(n, s, h)
    w, v = eigh_tridiagonal(d, e, select='i', select_range=(0, k - 1))
    # parity check on ground state
    par_err = max(np.max(np.abs(np.abs(v[:, j]) - np.abs(v[::-1, j]))) for j in range(k))
    Mop = 2.0 * m
    A10 = float(v[:, 1] @ (Mop * v[:, 0]) / n)
    Mdiag0 = float(v[:, 0] @ (Mop * v[:, 0]) / n)
    M2_0 = float(v[:, 0] @ (Mop**2 * v[:, 0]) / n**2)
    return dict(n=n, h=h, E=w.tolist(), Delta=float(w[1] - w[0]),
                Delta2=float(w[3] - w[2]), A10=A10, Mdiag0=Mdiag0,
                sqrtM2=float(np.sqrt(M2_0)), parity_err=float(par_err))

if __name__ == "__main__":
    out = []
    for h in [0.2, 0.4, 0.6]:
        for n in [20, 40, 60, 80, 100, 150, 200, 300, 400, 600, 800, 1200]:
            out.append(run(n, h))
    mstar = lambda h: np.sqrt(1 - h**2)
    print(f"{'h':>5} {'n':>5} {'Delta':>12} {'-ln(D)/n':>10} {'A10':>9} {'m*=sq(1-h^2)':>13} "
          f"{'sqrt<M^2>/n':>12} {'<M>/n':>9} {'par_err':>9}")
    for r in out:
        print(f"{r['h']:5.2f} {r['n']:5d} {r['Delta']:12.4e} "
              f"{-np.log(max(r['Delta'],1e-300))/r['n']:10.5f} {r['A10']:9.5f} "
              f"{mstar(r['h']):13.5f} {r['sqrtM2']:12.5f} {r['Mdiag0']:9.2e} {r['parity_err']:9.2e}")
    json.dump(out, open(__file__.replace('.py', '_out.json'), 'w'), indent=1)
