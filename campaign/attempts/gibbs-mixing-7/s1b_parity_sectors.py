"""
S1b: parity-resolved diagonalisation of the mean-field TFIM top spin sector.

Parity P = prod_i X_i acts on the maximal-spin irrep as the reflection R:|m> -> |-m>.
[H,P]=0 exactly, so H block-diagonalises into R-even and R-odd blocks; each block is
tridiagonal and its eigenvectors are numerically well conditioned even when the two
blocks have (exponentially) nearly equal lowest eigenvalues.

Outputs
  Delta = E_0^{odd} - E_0^{even}                     (tunnelling splitting; mpmath, 300 digits)
  A10   = <E_1| M |E_0>/n = <E_1| sigma^z_i |E_0>    (exact identity: P_S sigma^z_i P_S = M/n)
  m*    = sqrt(1-h^2)  T=0 mean-field magnetisation  (independent analytic cross-check)

No randomness.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
import mpmath as mp
import json

def blocks(n, h):
    """Return (d_even,e_even), (d_odd,e_odd) as float arrays, plus s."""
    s = n // 2                      # n even -> integer s
    m = np.arange(-s, s + 1.0)
    d_full = -(2.0 / n) * m**2 + 0.5
    c = lambda mm: -h * np.sqrt(s * (s + 1) - mm * (mm + 1.0))
    # even (symmetric) block: basis |0>, (|m>+|-m>)/sqrt2 for m=1..s
    d_e = np.array([d_full[s + k] for k in range(0, s + 1)])
    e_e = np.array([np.sqrt(2.0) * c(0.0)] + [c(float(k)) for k in range(1, s)])
    # odd (antisymmetric) block: basis (|m>-|-m>)/sqrt2 for m=1..s
    d_o = np.array([d_full[s + k] for k in range(1, s + 1)])
    e_o = np.array([c(float(k)) for k in range(1, s)])
    return (d_e, e_e), (d_o, e_o), s

def sturm_count(d, e, lam):
    """# eigenvalues < lam of the symmetric tridiagonal (d,e), mpmath arithmetic."""
    cnt = 0
    q = d[0] - lam
    if q < 0: cnt += 1
    for i in range(1, len(d)):
        if q == 0: q = mp.mpf(10) ** (-mp.mp.dps + 5)
        q = d[i] - lam - e[i - 1] ** 2 / q
        if q < 0: cnt += 1
    return cnt

def lowest_eig_mp(d, e, lo, hi, dps=300):
    mp.mp.dps = dps
    d = [mp.mpf(float(x)) for x in d]
    e = [mp.mpf(float(x)) for x in e]
    lo, hi = mp.mpf(lo), mp.mpf(hi)
    for _ in range(int(3.4 * dps) + 40):
        mid = (lo + hi) / 2
        if sturm_count(d, e, mid) >= 1: hi = mid
        else: lo = mid
    return (lo + hi) / 2

def run(n, h, dps=300):
    (d_e, e_e), (d_o, e_o), s = blocks(n, h)
    we, ve = eigh_tridiagonal(d_e, e_e, select='i', select_range=(0, 1))
    wo, vo = eigh_tridiagonal(d_o, e_o, select='i', select_range=(0, 1))
    lo = min(we[0], wo[0]) - 5.0
    hi = min(we[1], wo[1]) - 1e-9
    Ee = lowest_eig_mp(d_e, e_e, lo, hi, dps)
    Eo = lowest_eig_mp(d_o, e_o, lo, hi, dps)
    Delta = abs(Eo - Ee)
    # A10 = <E1|M|E0>/n with |E0> even, |E1> odd, M=2S_z
    # even vec ve[:,0] has components on |0>,(|k>+|-k>)/sqrt2 ; odd vo[:,0] on (|k>-|-k>)/sqrt2
    # <v_k| M |u_k> = 2k ; <v_k|M|u_0>=0 ; so <E1|M|E0> = sum_k 2k * vo[k-1,0]*ve[k,0]
    k = np.arange(1, s + 1.0)
    A10 = float(np.sum(2 * k * vo[:, 0] * ve[1:, 0]) / n)
    return dict(n=n, h=h, Delta=float(mp.nstr(Delta, 12)),
                lnDelta_over_n=float(mp.log(Delta) / n), A10=A10,
                mstar=float(np.sqrt(1 - h**2)))

if __name__ == "__main__":
    res = []
    print(f"{'h':>5} {'n':>5} {'Delta':>14} {'-ln(Delta)/n':>13} {'|A10|':>9} {'m*':>8}")
    for h in [0.3, 0.5, 0.7]:
        for n in [20, 40, 60, 80, 120, 160, 200, 300]:
            r = run(n, h); res.append(r)
            print(f"{h:5.2f} {n:5d} {r['Delta']:14.5e} {-r['lnDelta_over_n']:13.6f} "
                  f"{abs(r['A10']):9.5f} {r['mstar']:8.5f}")
    json.dump(res, open('s1b_parity_sectors_out.json', 'w'), indent=1)
