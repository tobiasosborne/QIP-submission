"""
S2: EXACT Davies generator of the mean-field TFIM restricted to the maximal-spin
(fully symmetric) sector, and its spectral gap.

Setting.  H = -(1/n) sum_{i<j} Z_i Z_j - h sum_i X_i.  On the symmetric subspace S
(total spin s=n/2) permutation symmetry gives the EXACT identities
        P_S sigma^z_i P_S = M/n = 2 S_z / n ,      P_S sigma^x_i P_S = X_tot/n = 2 S_x / n
for every site i.  Hence the sector-preserving part of the Davies generator built from
the 2n single-site jumps {sigma^z_i, sigma^x_i} is the Davies generator on S with the two
collective jumps A^z = 2S_z/n, A^x = 2S_x/n, each counted n times.

Because H has (generically) a simple spectrum on S, the exact Davies generator splits:
  * populations p_i = rho_ii obey the classical Markov chain
        R(j->i) = n * sum_a gamma(E_i-E_j) |A^a_ij|^2      (i != j)
    which is reversible w.r.t. the Gibbs weights e^{-beta E_i}/Z ;
  * every coherence rho_kl (k != l) decays independently at rate
        Gamma_kl = (1/2)(Gamma_k + Gamma_l) + (n gamma(0)/2) sum_a (A^a_kk - A^a_ll)^2 ,
    Gamma_k = sum_{i != k} R(k->i).
Therefore  gap(Davies|_S) = min( gap(population chain) , min_{k<l} Gamma_kl ).

gamma(nu) = 1/(1+e^{beta nu})  satisfies gamma(-nu) = e^{beta nu} gamma(nu) (KMS).

No randomness.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigh
import json

def eigsystem(n, h):
    """Full eigenbasis of H on the maximal-spin sector, built from exact parity blocks."""
    s = n // 2
    m = np.arange(-s, s + 1.0)
    d_full = -(2.0 / n) * m**2 + 0.5
    c = lambda mm: -h * np.sqrt(s * (s + 1) - mm * (mm + 1.0))
    d_e = np.array([d_full[s + k] for k in range(0, s + 1)])
    e_e = np.array([np.sqrt(2.0) * c(0.0)] + [c(float(k)) for k in range(1, s)])
    d_o = np.array([d_full[s + k] for k in range(1, s + 1)])
    e_o = np.array([c(float(k)) for k in range(1, s)])
    we, ve = eigh_tridiagonal(d_e, e_e)
    wo, vo = eigh_tridiagonal(d_o, e_o)
    N = n + 1
    V = np.zeros((N, N)); E = np.zeros(N); par = np.zeros(N, dtype=int)
    col = 0
    for j in range(len(we)):                       # even (R-symmetric) vectors
        v = np.zeros(N); v[s] = ve[0, j]
        for k in range(1, s + 1):
            v[s + k] = ve[k, j] / np.sqrt(2); v[s - k] = ve[k, j] / np.sqrt(2)
        V[:, col] = v; E[col] = we[j]; par[col] = +1; col += 1
    for j in range(len(wo)):                       # odd (R-antisymmetric) vectors
        v = np.zeros(N)
        for k in range(1, s + 1):
            v[s + k] = vo[k - 1, j] / np.sqrt(2); v[s - k] = -vo[k - 1, j] / np.sqrt(2)
        V[:, col] = v; E[col] = wo[j]; par[col] = -1; col += 1
    o = np.argsort(E)
    return E[o], V[:, o], par[o], s

def collective_ops(n, s):
    m = np.arange(-s, s + 1.0)
    Az = np.diag(2 * m / n)
    Sx = np.zeros((n + 1, n + 1))
    for k in range(n):
        mm = m[k]
        Sx[k + 1, k] = Sx[k, k + 1] = 0.5 * np.sqrt(s * (s + 1) - mm * (mm + 1))
    return Az, 2 * Sx / n

def davies(n, h, beta):
    E, V, par, s = eigsystem(n, h)
    Az, Ax = collective_ops(n, s)
    az = V.T @ Az @ V
    ax = V.T @ Ax @ V
    N = n + 1
    dE = E[:, None] - E[None, :]                 # dE[i,j] = E_i - E_j
    # gamma(nu)=1/(1+e^{beta nu}) computed stably
    x = beta * dE
    gam = np.where(x > 0, np.exp(-x) / (1.0 + np.exp(-np.abs(x))),
                   1.0 / (1.0 + np.exp(-np.abs(x))))
    W = n * gam * (az**2 + ax**2)                # W[i,j] = R(j->i)
    np.fill_diagonal(W, 0.0)
    Gam = W.sum(axis=0)                          # total escape rate from j
    # symmetrise with pi: S_ij = W_ij sqrt(pi_j/pi_i); use log weights (no underflow)
    lp = -beta * (E - E.min())
    half = 0.5 * (lp[None, :] - lp[:, None])     # log sqrt(pi_j/pi_i)
    Ssym = W * np.exp(np.clip(half, -700, 700)) - np.diag(Gam)
    Ssym = 0.5 * (Ssym + Ssym.T)                 # should already be symmetric
    ev = np.sort(eigh(Ssym, eigvals_only=True))
    pop_gap = -ev[-2]
    # detailed-balance residual (sanity check)
    Wpi = W * np.exp(np.clip(lp[None, :] - lp.max(), -700, 0))
    db = np.max(np.abs(Wpi - Wpi.T)) / max(np.max(np.abs(Wpi)), 1e-300)
    # coherence decay rates
    dz = np.diag(az); dx = np.diag(ax)
    Gkl = 0.5 * (Gam[:, None] + Gam[None, :]) + \
          (n * 0.5 / (1 + 1.0)) * ((dz[:, None] - dz[None, :])**2 + (dx[:, None] - dx[None, :])**2)
    iu = np.triu_indices(N, 1)
    coh_min = Gkl[iu].min()
    return dict(n=n, h=h, beta=beta, pop_gap=float(pop_gap), coh_min=float(coh_min),
                gap=float(min(pop_gap, coh_min)), Gam01=float(Gkl[0, 1]),
                Gam0=float(Gam[0]), db_resid=float(db),
                A10=float(az[0, 1]))

if __name__ == "__main__":
    res = []
    print(f"{'h':>5} {'beta':>5} {'n':>5} {'pop_gap':>12} {'min_coh':>12} {'GAP':>12} "
          f"{'Gamma_01':>11} {'|A10|':>8} {'dbres':>9}")
    for h in [0.3, 0.5]:
        for beta in [2.0, 5.0]:
            for n in [20, 40, 80, 160, 320, 640]:
                r = davies(n, h, beta); res.append(r)
                print(f"{h:5.2f} {beta:5.1f} {n:5d} {r['pop_gap']:12.5e} {r['coh_min']:12.5e} "
                      f"{r['gap']:12.5e} {r['Gam01']:11.4e} {abs(r['A10']):8.5f} {r['db_resid']:9.2e}")
    json.dump(res, open('s2_davies_top_sector_out.json', 'w'), indent=1)
