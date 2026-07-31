"""
final_discriminant.py -- downstream check: build the GCDK parent Hamiltonian
(= discriminant matrix) D of the purified Gibbs state EXACTLY, for the very
model GCDK use in their spectral-gap section (main.tex sec:spectral_gap),
and compare its true operator norm against

  (a) our bound            ||D|| <= (1/4)||T|| + ||T^dag[I]||               [Claim 5]
  (b) GCDK's bound         ||D|| <= (1/4)||T|| + 2*C_pub*||T^dag[I]||       [C_pub ~ 961]
  (c) the naive eq:ScD bnd ||D|| <= (1/4)||T|| + (3/4 + L)*||T^dag[I]||

Model (GCDK, sec:spectral_gap):
  Lambda = chain of n qubits, H a (2-)local Hamiltonian,
  T[.] = sum_{a in Lambda} sum_{alpha in [3]} sigma^a_alpha [.] sigma^a_alpha .
  (beta is absorbed into H throughout, exactly as in the paper.)

Conventions (main.tex l.805-809, 869, 1060, 2059-2065):
  nu = E_i - E_j for the (i,j) entry in the H-eigenbasis
  S^-[M]_ij  = M_ij / (1 + e^{nu/2})
  S_c[M]_ij  = M_ij / (2 cosh(nu/4))
  D          = sum_{a,alpha} (S^-[A])^dag S^-[A]
  bfD        = sum_{a,alpha} S_c[A] (x) conj(S_c[A]) - S_c[D] (x) I - I (x) conj(S_c[D])
  bfT        = sum_{a,alpha} A (x) conj(A)
  row-major vec: vec(M X N) = (M (x) N^T) vec(X), so bfD is the vectorisation
  of  X -> sum S_c[A] X S_c[A]^dag - S_c[D] X - X S_c[D].

Sanity: bfD is Hermitian, its top eigenvalue is 0, and vec(sqrt(rho)) is the
corresponding eigenvector (frustration-free parent Hamiltonian of the
purification).  All three are checked.
"""
import numpy as np
from itertools import product

np.set_printoptions(precision=6, suppress=True, linewidth=160)
rng = np.random.default_rng(20260731)

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = [SX, SY, SZ]


def onsite(op, a, n):
    out = np.array([[1.0 + 0j]])
    for k in range(n):
        out = np.kron(out, op if k == a else I2)
    return out


def hamiltonian(n, kind, rng, beta):
    """(k,l)-local Hamiltonian on a chain, beta absorbed."""
    H = np.zeros((2 ** n, 2 ** n), dtype=complex)
    if kind == "tfim":
        for a in range(n - 1):
            H += onsite(SZ, a, n) @ onsite(SZ, a + 1, n)
        for a in range(n):
            H += 0.7 * onsite(SX, a, n)
    elif kind == "heis-random":
        for a in range(n - 1):
            for al in range(3):
                H += rng.normal() * onsite(PAULI[al], a, n) @ onsite(PAULI[al], a + 1, n)
        for a in range(n):
            for al in range(3):
                H += 0.5 * rng.normal() * onsite(PAULI[al], a, n)
    return beta * H


class Multipliers:
    def __init__(self, H):
        E, V = np.linalg.eigh(H)
        self.E, self.V = E, V
        nu = E[:, None] - E[None, :]
        with np.errstate(over="ignore"):
            self.fminus = 1.0 / (1.0 + np.exp(np.clip(nu / 2, -700, 700)))
        ay = np.abs(nu) / 4.0
        self.fc = np.exp(-ay) / (1.0 + np.exp(-2.0 * ay))

    def _apply(self, F, M):
        Me = self.V.conj().T @ M @ self.V
        return self.V @ (F * Me) @ self.V.conj().T

    def Sminus(self, M):
        return self._apply(self.fminus, M)

    def Sc(self, M):
        return self._apply(self.fc, M)


def build(n, kind, beta, rng):
    H = hamiltonian(n, kind, rng, beta)
    mu = Multipliers(H)
    d = 2 ** n
    A_list = [onsite(PAULI[al], a, n) for a in range(n) for al in range(3)]

    # T^dag[I] and bfT
    TdagI = sum(A.conj().T @ A for A in A_list)
    bfT = sum(np.kron(A, A.conj()) for A in A_list)

    # D and bfD
    D = np.zeros((d, d), dtype=complex)
    term1 = np.zeros((d * d, d * d), dtype=complex)
    for A in A_list:
        B = mu.Sminus(A)
        D += B.conj().T @ B
        ScA = mu.Sc(A)
        term1 += np.kron(ScA, ScA.conj())
    ScD = mu.Sc(D)
    bfD = term1 - np.kron(ScD, np.eye(d)) - np.kron(np.eye(d), ScD.conj())

    # sanity: hermiticity, top eigenvalue 0, eigenvector vec(sqrt(rho))
    herm = np.max(np.abs(bfD - bfD.conj().T))
    rho = mu.V @ np.diag(np.exp(-mu.E)) @ mu.V.conj().T
    rho /= np.trace(rho).real
    sqrt_rho = mu.V @ np.diag(np.sqrt(np.exp(-mu.E) / np.sum(np.exp(-mu.E)))) @ mu.V.conj().T
    v = sqrt_rho.reshape(-1)                     # row-major vec
    ff = np.linalg.norm(bfD @ v) / np.linalg.norm(v)

    ev = np.linalg.eigvalsh((bfD + bfD.conj().T) / 2)
    top = ev[-1]
    gap = -np.sort(ev)[::-1][1]                  # -(second largest) = spectral gap of -bfD
    return dict(n=n, normD=np.abs(ev).max(), top=top, gap=gap, herm=herm, ff=ff,
                normT=np.linalg.norm(bfT, 2), normTdagI=np.linalg.norm(TdagI, 2),
                normScD=np.linalg.norm(ScD, 2))


C_PUB = 960.89       # final_constants.py, reading R2
L_1e6 = 1 + np.log(1 + 1e6) / np.pi


print("=" * 100)
print("Exact parent Hamiltonian (discriminant) of the GCDK coherent Glauber sampler")
print("=" * 100)
print(f"{'model':16s} {'n':>2s} {'beta':>5s} {'||T||':>8s} {'||TdI||':>8s} "
      f"{'||bfD||':>9s} {'gap':>8s} | {'OURS':>9s} {'naive':>9s} {'GCDK':>10s} | {'herm':>8s} {'FF':>8s}")
rows = []
for kind in ["tfim", "heis-random"]:
    for n in [1, 2, 3, 4]:
        for beta in [0.2, 1.0, 3.0]:
            r = build(n, kind, beta, np.random.default_rng(1000 * n + int(10 * beta)))
            ours = 0.25 * r["normT"] + r["normTdagI"]
            naive = 0.25 * r["normT"] + (0.75 + L_1e6) * r["normTdagI"]
            gcdk = 0.25 * r["normT"] + 2 * C_PUB * r["normTdagI"]
            rows.append((kind, n, beta, r, ours, naive, gcdk))
            print(f"{kind:16s} {n:2d} {beta:5.1f} {r['normT']:8.4f} {r['normTdagI']:8.4f} "
                  f"{r['normD']:9.4f} {r['gap']:8.4f} | {ours:9.4f} {naive:9.2f} {gcdk:10.1f} "
                  f"| {r['herm']:8.1e} {r['ff']:8.1e}")

print()
print("Checks:  herm = ||bfD - bfD^dag||   (must be ~0)")
print("         FF   = ||bfD vec(sqrt(rho))||/||vec(sqrt(rho))||  (frustration-freeness, must be ~0)")
print(f"         max over all rows: herm = {max(r[3]['herm'] for r in rows):.2e},"
      f"  FF = {max(r[3]['ff'] for r in rows):.2e}")
print(f"         top eigenvalue of bfD (must be 0): max = {max(r[3]['top'] for r in rows):.2e}")

print()
print("=" * 100)
print("Tightness of the three bounds  (||bfD|| / bound)")
print("=" * 100)
print(f"{'model':16s} {'n':>2s} {'beta':>5s} {'||bfD||/OURS':>13s} {'||bfD||/naive':>14s} {'||bfD||/GCDK':>13s}")
for kind, n, beta, r, ours, naive, gcdk in rows:
    print(f"{kind:16s} {n:2d} {beta:5.1f} {r['normD']/ours:13.4f} {r['normD']/naive:14.5f} "
          f"{r['normD']/gcdk:13.3e}")

print()
print("=" * 100)
print("The single quantity that carries the constant: ||S_c[D]|| / ||T^dag[I]||   (bound: 1/2)")
print("=" * 100)
worst = 0.0
for kind, n, beta, r, *_ in rows:
    q = r["normScD"] / r["normTdagI"]
    worst = max(worst, q)
print(f"  max over all {len(rows)} instances = {worst:.6f}   (<= 1/2 : {worst <= 0.5})")
print(f"  published certificate for the same quantity: {C_PUB:.1f}")
print(f"  naive eq:ScD certificate at b||H||=1e6     : {0.375 + L_1e6/2:.4f}")

print()
print("=" * 100)
print("||T|| and ||T^dag[I]|| for the Pauli model: closed forms 3n, 3n")
print("=" * 100)
for kind, n, beta, r, *_ in rows:
    if kind == "tfim" and beta == 1.0:
        print(f"  n={n}: ||T|| = {r['normT']:.6f} (3n = {3*n}),  "
              f"||T^dag[I]|| = {r['normTdagI']:.6f} (3n = {3*n})")
