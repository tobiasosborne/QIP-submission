"""
S4: the RESOLUTION DICHOTOMY.

Two Davies generators on the maximal-spin sector of the mean-field TFIM, with the same
jump operators A^z = 2S_z/n, A^x = 2S_x/n (= P_S sigma^z_i P_S, P_S sigma^x_i P_S) each
counted n times:

  (D)  "infinite resolution": Bohr frequencies taken from the EXACT spectrum of H, so the
       tunnelling doublets (splitting Delta = e^{-c n}) are resolved.
  (F)  "finite resolution":  Bohr frequencies taken from the spectrum of H~, obtained from
       H by collapsing every pair of levels closer than tol (tol >> Delta but << the
       O(1) level spacing).  H~ is the Hamiltonian a sampler with energy resolution
       sigma in (Delta, tol) actually "sees"; the Davies generator of H~ is exactly
       detailed balanced w.r.t. e^{-beta H~}, and ||e^{-beta H}/Z - e^{-beta H~}/Z~||_1
       = O(beta * #doublets * Delta) = e^{-Omega(n)}.

Generator (Lamb shift dropped; does not affect stationarity or the real spectrum's gap):
   L(rho) = n sum_a sum_nu gamma(nu) [ A^a_nu rho A^a_nu^dag - 1/2 {A^a_nu^dag A^a_nu, rho} ]
   A^a_nu = sum_{b,b': E_b - E_b' = nu} P_b A^a P_b'      (P_b = spectral projector)
   gamma(nu) = 1/(1+e^{beta nu})

Reported: spectral gap = min over nonzero eigenvalues of |Re lambda| of the full
Liouvillian superoperator (N^2 x N^2, N = n+1).

No randomness.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal, eig
import json, sys

def eigsystem(n, h):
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
    V = np.zeros((N, N)); E = np.zeros(N)
    col = 0
    for j in range(len(we)):
        v = np.zeros(N); v[s] = ve[0, j]
        for k in range(1, s + 1):
            v[s + k] = ve[k, j] / np.sqrt(2); v[s - k] = ve[k, j] / np.sqrt(2)
        V[:, col] = v; E[col] = we[j]; col += 1
    for j in range(len(wo)):
        v = np.zeros(N)
        for k in range(1, s + 1):
            v[s + k] = vo[k - 1, j] / np.sqrt(2); v[s - k] = -vo[k - 1, j] / np.sqrt(2)
        V[:, col] = v; E[col] = wo[j]; col += 1
    o = np.argsort(E)
    return E[o], V[:, o], s

def jumps_in_eigenbasis(n, h):
    E, V, s = eigsystem(n, h)
    m = np.arange(-s, s + 1.0)
    Az = np.diag(2 * m / n)
    Sx = np.zeros((n + 1, n + 1))
    for k in range(n):
        Sx[k + 1, k] = Sx[k, k + 1] = 0.5 * np.sqrt(s * (s + 1) - m[k] * (m[k] + 1))
    return E, [V.T @ Az @ V, V.T @ (2 * Sx / n) @ V]

def collapse(E, tol):
    """merge levels closer than tol into blocks; return block label per level, block energies"""
    lab = np.zeros(len(E), dtype=int); Eb = [E[0]]; cur = 0
    grp = [[0]]
    for i in range(1, len(E)):
        if E[i] - E[grp[cur][0]] < tol:
            grp[cur].append(i); lab[i] = cur
        else:
            cur += 1; grp.append([i]); lab[i] = cur
    Eb = np.array([np.mean(E[g]) for g in grp])
    return lab, Eb, grp

def liouvillian(n, h, beta, tol):
    """Sparse assembly of the Davies Liouvillian (Lamb shift dropped)."""
    import scipy.sparse as sp
    E, As = jumps_in_eigenbasis(n, h)
    lab, Eb, grp = collapse(E, tol)
    N = len(E)
    nu_tab = {}
    for b in range(len(Eb)):
        for bp in range(len(Eb)):
            nu_tab.setdefault(round(Eb[b] - Eb[bp], 10), []).append((b, bp))
    Id = sp.identity(N, format='csr')
    L = sp.csr_matrix((N * N, N * N))
    for A in As:
        for nu, pairs in nu_tab.items():
            rows, cols, vals = [], [], []
            for (b, bp) in pairs:
                for i in grp[b]:
                    for j in grp[bp]:
                        v = A[i, j]
                        if v != 0.0:
                            rows.append(i); cols.append(j); vals.append(v)
            if not vals: continue
            An = sp.csr_matrix((vals, (rows, cols)), shape=(N, N))
            g = 1.0 / (1.0 + np.exp(np.clip(beta * nu, -700, 700)))
            AdA = (An.T @ An).tocsr()
            L = L + n * g * (sp.kron(An, An, format='csr')
                             - 0.5 * (sp.kron(AdA.T, Id, format='csr')
                                      + sp.kron(Id, AdA, format='csr')))
    return L.toarray(), E, lab, Eb

def gap(n, h, beta, tol):
    L, E, lab, Eb = liouvillian(n, h, beta, tol)
    ev = eig(L, right=False)
    re = np.sort(-ev.real)
    re = re[re > 1e-13]
    ndoub = int(np.sum(np.array([np.sum(lab == b) for b in range(len(Eb))]) > 1))
    return (float(re[0]) if len(re) else 0.0), len(ev) - len(re), ndoub, len(Eb)

if __name__ == "__main__":
    h, beta = 0.5, 2.0
    print(f"h={h} beta={beta}")
    print(f"{'n':>4} {'tol':>8} {'gap':>13} {'#zero modes':>12} {'#doublets':>10} {'#blocks':>8}")
    res = []
    for tol in [0.0, 0.05]:
        for n in [16, 20, 24, 28, 32, 36, 40]:
            g, nz, nd, nb = gap(n, h, beta, tol)
            res.append(dict(n=n, h=h, beta=beta, tol=tol, gap=g, nzero=nz, ndoublets=nd, nblocks=nb))
            print(f"{n:4d} {tol:8.0e} {g:13.5e} {nz:12d} {nd:10d} {nb:8d}", flush=True)
        print()
    json.dump(res, open('s4_resolution_dichotomy_out.json', 'w'), indent=1)
