"""
S3: independent brute-force cross-checks on the full 2^n Hilbert space (small n).

Checks
 (1) H built from Pauli matrices == the collective form -(M^2-n)/(2n) - h X_tot.
 (2) P_S sigma^z_i P_S = M/n and P_S sigma^x_i P_S = X_tot/n  on the symmetric subspace
     (the exact identity used by S2).
 (3) restriction of H to the symmetric subspace == the tridiagonal H_s of S1/S2.
 (4) every eigenvector of the FULL H has an exactly symmetric distribution of the
     total magnetisation M  (consequence of [H, prod_i X_i] = 0). Checked via
     <psi| M |psi> = 0 for all eigenvectors when the spectrum is simple in each
     parity block; we test the weaker, degeneracy-proof statement
        Tr[Pi_lambda M] = 0  for every spectral projector Pi_lambda.
 (5) full-space exact-Davies population-chain gap (all 2n single-site jumps) for
     n = 8, 10 -- an independent check that S2's Theta(1) gap is not an artifact of
     restricting to the maximal-spin sector.

No randomness.
"""
import numpy as np
from scipy.linalg import eigh
import itertools, json

I2 = np.eye(2); Z = np.diag([1.0, -1.0]); X = np.array([[0.0, 1.0], [1.0, 0.0]])

def op(n, i, P):
    out = np.array([[1.0]])
    for k in range(n):
        out = np.kron(out, P if k == i else I2)
    return out

def build(n, h):
    Zs = [op(n, i, Z) for i in range(n)]
    Xs = [op(n, i, X) for i in range(n)]
    H = np.zeros((2**n, 2**n))
    for i in range(n):
        for j in range(i + 1, n):
            H -= Zs[i] @ Zs[j] / n
    for i in range(n):
        H -= h * Xs[i]
    return H, Zs, Xs

def sym_basis(n):
    """orthonormal basis of the permutation-symmetric subspace, ordered by m=n,n-2,...,-n"""
    cols = []
    for k in range(n + 1):                       # k = number of 1s (spin down)
        v = np.zeros(2**n)
        for pos in itertools.combinations(range(n), k):
            idx = 0
            for p in pos: idx |= (1 << (n - 1 - p))
            v[idx] = 1.0
        cols.append(v / np.linalg.norm(v))
    return np.array(cols).T                      # 2^n x (n+1)

def main():
    rep = {}
    for n in [4, 6, 8]:
        h = 0.37
        H, Zs, Xs = build(n, h)
        M = sum(Zs); Xtot = sum(Xs)
        Hcoll = -(M @ M - n * np.eye(2**n)) / (2 * n) - h * Xtot
        e1 = np.max(np.abs(H - Hcoll))
        B = sym_basis(n)
        PS = B @ B.T
        e2 = max(np.max(np.abs(PS @ Zs[i] @ PS - PS @ M @ PS / n)) for i in range(n))
        e2b = max(np.max(np.abs(PS @ Xs[i] @ PS - PS @ Xtot @ PS / n)) for i in range(n))
        # tridiagonal H_s from S2 conventions, m = n, n-2, ..., -n  <-> S_z = m/2
        s = n / 2.0
        mm = np.arange(s, -s - 1, -1.0)          # S_z eigenvalues descending
        d = -(2.0 / n) * mm**2 + 0.5
        Hs = np.diag(d)
        for k in range(n):
            a, b = mm[k], mm[k + 1]              # a = b+1
            Hs[k, k + 1] = Hs[k + 1, k] = -h * np.sqrt(s * (s + 1) - b * (b + 1))
        e3 = np.max(np.abs(B.T @ H @ B - Hs))
        # spectral projectors: Tr[Pi M] = 0
        w, v = eigh(H)
        e4 = 0.0
        i = 0
        while i < len(w):
            j = i
            while j + 1 < len(w) and w[j + 1] - w[i] < 1e-9: j += 1
            Q = v[:, i:j + 1]
            e4 = max(e4, abs(np.trace(Q.T @ M @ Q)))
            i = j + 1
        rep[f"n={n}"] = dict(H_vs_collective=float(e1), PS_sigmaz_vs_M_over_n=float(e2),
                             PS_sigmax_vs_Xtot_over_n=float(e2b),
                             H_restricted_vs_tridiag=float(e3), max_TrPiM=float(e4))
        print(f"n={n}: |H-Hcoll|={e1:.2e}  |PS s^z_i PS - M/n|={e2:.2e} "
              f" |PS s^x_i PS - Xtot/n|={e2b:.2e}  |H|_S - H_s|={e3:.2e}  max|Tr[Pi M]|={e4:.2e}")

    # (5) full-space Davies population chain gap
    print("\nfull-Hilbert-space exact-Davies population-chain gap (all 2n single-site jumps):")
    print(f"{'n':>4} {'h':>5} {'beta':>5} {'pop_gap':>12}")
    for n in [6, 8, 10]:
        h, beta = 0.37, 2.0
        H, Zs, Xs = build(n, h)
        w, v = eigh(H)
        N = 2**n
        W = np.zeros((N, N))
        for A in Zs + Xs:
            a = v.T @ A @ v
            W += a**2
        dE = w[:, None] - w[None, :]
        x = beta * dE
        gam = np.where(x > 0, np.exp(-x) / (1 + np.exp(-np.abs(x))), 1 / (1 + np.exp(-np.abs(x))))
        W = W * gam
        np.fill_diagonal(W, 0.0)
        Gam = W.sum(axis=0)
        lp = -beta * (w - w.min())
        Ssym = W * np.exp(np.clip(0.5 * (lp[None, :] - lp[:, None]), -700, 700)) - np.diag(Gam)
        Ssym = 0.5 * (Ssym + Ssym.T)
        ev = np.sort(eigh(Ssym, eigvals_only=True))
        rep[f"fullgap_n={n}"] = float(-ev[-2])
        print(f"{n:4d} {h:5.2f} {beta:5.1f} {-ev[-2]:12.5e}")
    json.dump(rep, open('s3_bruteforce_check_out.json', 'w'), indent=1)

if __name__ == "__main__":
    main()
