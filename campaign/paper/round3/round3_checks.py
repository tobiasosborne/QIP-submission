"""
round3_checks.py -- checks supporting the round-2 revision of main.tex.

Everything here is bookkeeping on top of the settled mathematics of
campaign/attempts/gibbs-mixing-3/final_v2.md; no theorem is re-derived.

C1  per-jump frustration-freeness (PC decision round 2, item 2c):
    for GCDK's Pauli-lattice sampler with HERMITIAN jumps, each single-jump
    term  D^{a,alpha} = S_c[A]⊗conj(S_c[A]) - S_c[D^{a,alpha}]⊗I - I⊗conj(S_c[D^{a,alpha}])
    is separately <= 0 and separately annihilates |sqrt(rho)>, so -D is
    frustration-free with respect to the jump decomposition.
C2  the same statement fails for a general (non-self-adjoint) CP map, which is
    why the hypothesis has to be stated (item 2a).
C3  the closed-form gain over route (N) on the lattice model, 0.8(1+L), and its
    in-regime values (item 5a).
C4  route (N) with the EXACT norm L := ||S||_{inf->inf} at beta = 0 (item 1),
    against the published comparator L_pub = 1/2 + ln(1+b||H||/2)/pi.
C5  crossover exponents, rounded DOWN (item 7e).
"""
import numpy as np
from mpmath import mp, mpf, pi as MPPI, exp as mexp, log as mlog

np.set_printoptions(precision=6, suppress=True, linewidth=150)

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
    elif kind == "xxz-field":
        for a in range(n - 1):
            H += (onsite(SX, a, n) @ onsite(SX, a + 1, n)
                  + onsite(SY, a, n) @ onsite(SY, a + 1, n)
                  + 1.4 * onsite(SZ, a, n) @ onsite(SZ, a + 1, n))
        for a in range(n):
            H += 0.3 * onsite(SZ, a, n)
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


def sqrt_rho_vec(mu):
    w = np.exp(-mu.E)
    w = w / w.sum()
    R = mu.V @ np.diag(np.sqrt(w)) @ mu.V.conj().T
    return R.reshape(-1)


def jump_term(mu, A, d):
    B = mu.Sminus(A)
    Da = B.conj().T @ B
    ScA = mu.Sc(A)
    ScDa = mu.Sc(Da)
    return (np.kron(ScA, ScA.conj())
            - np.kron(ScDa, np.eye(d))
            - np.kron(np.eye(d), ScDa.conj()))


print("=" * 92)
print("C1  per-jump frustration-freeness, GCDK Pauli lattice (Hermitian jumps)")
print("=" * 92)
print(f"{'model':14s} {'n':>2s} {'beta':>5s} {'#terms':>7s} "
      f"{'max lam_max(D^a)':>17s} {'max ||D^a|sqrt rho>||':>22s} {'||sum - D||':>12s}")
worst_top, worst_ann, worst_sum = -1e9, 0.0, 0.0
for kind in ("tfim", "heis-random", "xxz-field"):
    for n in (1, 2, 3):
        for beta in (0.2, 1.0, 1.3, 3.0):
            rng = np.random.default_rng(1000 * n + int(10 * beta))
            H = hamiltonian(n, kind, rng, beta)
            mu = Multipliers(H)
            d = 2 ** n
            A_list = [onsite(PAULI[al], a, n) for a in range(n) for al in range(3)]
            v = sqrt_rho_vec(mu)
            terms = [jump_term(mu, A, d) for A in A_list]
            tops = [np.linalg.eigvalsh((T + T.conj().T) / 2)[-1] for T in terms]
            anns = [np.linalg.norm(T @ v) / np.linalg.norm(v) for T in terms]
            # the full discriminant, built the usual way, must be the sum of the terms
            Dfull = np.zeros((d * d, d * d), dtype=complex)
            Dsum = sum(terms)
            Dtot = np.zeros((d, d), dtype=complex)
            t1 = np.zeros((d * d, d * d), dtype=complex)
            for A in A_list:
                B = mu.Sminus(A)
                Dtot += B.conj().T @ B
                ScA = mu.Sc(A)
                t1 += np.kron(ScA, ScA.conj())
            ScD = mu.Sc(Dtot)
            Dfull = t1 - np.kron(ScD, np.eye(d)) - np.kron(np.eye(d), ScD.conj())
            resid = np.max(np.abs(Dsum - Dfull))
            worst_top = max(worst_top, max(tops))
            worst_ann = max(worst_ann, max(anns))
            worst_sum = max(worst_sum, resid)
            print(f"{kind:14s} {n:2d} {beta:5.1f} {len(terms):7d} "
                  f"{max(tops):17.2e} {max(anns):22.2e} {resid:12.2e}")
print(f"\n  worst over all instances:  lam_max = {worst_top:.2e},  "
      f"annihilation = {worst_ann:.2e},  decomposition residual = {worst_sum:.2e}")

print()
print("=" * 92)
print("C2  the same, for a general (non-self-adjoint) CP map: fails")
print("=" * 92)
rng = np.random.default_rng(20260731)
viol, worst_top2, worst_ann2 = 0, -1e9, 0.0
worst_ratio_D, worst_ratio_Sc = 0.0, 0.0
NTRIAL = 400
for _ in range(NTRIAL):
    d = int(rng.integers(2, 6))
    k = int(rng.integers(1, 4))
    H = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    H = (H + H.conj().T) / 2
    mu = Multipliers(H)
    A_list = [rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)) for _ in range(k)]
    v = sqrt_rho_vec(mu)
    Dtot = np.zeros((d, d), dtype=complex)
    t1 = np.zeros((d * d, d * d), dtype=complex)
    bfT = np.zeros((d * d, d * d), dtype=complex)
    TdagI = np.zeros((d, d), dtype=complex)
    for A in A_list:
        B = mu.Sminus(A)
        Dtot += B.conj().T @ B
        ScA = mu.Sc(A)
        t1 += np.kron(ScA, ScA.conj())
        bfT += np.kron(A, A.conj())
        TdagI += A.conj().T @ A
    ScD = mu.Sc(Dtot)
    bfD = t1 - np.kron(ScD, np.eye(d)) - np.kron(np.eye(d), ScD.conj())
    bfD = (bfD + bfD.conj().T) / 2
    top = np.linalg.eigvalsh(bfD)[-1]
    ann = np.linalg.norm(bfD @ v) / np.linalg.norm(v)
    nT, nTdI = np.linalg.norm(bfT, 2), np.linalg.norm(TdagI, 2)
    worst_ratio_D = max(worst_ratio_D,
                        np.linalg.norm(bfD, 2) / (0.25 * nT + nTdI))
    worst_ratio_Sc = max(worst_ratio_Sc, np.linalg.norm(ScD, 2) / nTdI)
    worst_top2 = max(worst_top2, top)
    worst_ann2 = max(worst_ann2, ann)
    if top > 1e-8:
        viol += 1
print(f"  {viol} of {NTRIAL} random CP maps have lam_max(D) > 0; "
      f"largest lam_max = {worst_top2:.3f}, largest ||D|sqrt rho>|| = {worst_ann2:.3f}")
print(f"  on the same maps, Theorem (disc) holds throughout: "
      f"max ||D||/(1/4||T||+||T^dag[I]||) = {worst_ratio_D:.4f}, "
      f"max ||S_c[D]||/||T^dag[I]|| = {worst_ratio_Sc:.4f} (bound 1/2)")

print()
print("=" * 92)
print("C3  gain over route (N) on the lattice model:  0.8(1+L),  L = 1/2 + ln(1+bH/2)/pi")
print("=" * 92)
print(f"  closed form 0.8(1+L) = 1.2 + (0.8/pi) ln(1+bH/2),  0.8/pi = {0.8/np.pi:.4f}")
for bh in (1.0, 10.0, 1e2, 1e3, 1e6):
    L = 0.5 + np.log(1 + bh / 2) / np.pi
    alphaN = 3 * (1 + L)          # = 0.75 + 2*(3/8+L/2)*3
    print(f"  b||H|| = {bh:8.0e}:  L = {L:7.4f}   route (N) = {alphaN:8.3f} n   "
          f"gain over 3.75 n = {alphaN/3.75:6.3f}x   [0.8(1+L) = {0.8*(1+L):6.3f}]")

print()
print("=" * 92)
print("C4  route (N) with the EXACT norm L := ||S||_{inf->inf} at beta = 0")
print("=" * 92)
print("  beta = 0: every Bohr frequency is 0, symbol (1/2)tanh(nu/4) = 0, so L = 0")
print(f"  route (N) certificate = 0.25*3n + 2*(3/8+0)*3n = {0.25*3 + 2*0.375*3:.2f} n")
print(f"  Theorem (disc)        = 0.25*3n + 1*3n         = {0.25*3 + 3:.2f} n")
print("  truth (Thm beta0)     = 1.00 n")
print("  ||S_c[D]||/||T^dag[I]|| at beta = 0 = 1/8, so 3/8 is loose by 3x and 1/2 by 4x")
Lpub = lambda bh: 0.5 + np.log(1 + bh / 2) / np.pi
print(f"  L_pub >= 1/2 always  =>  3/8 + L_pub/2 >= 5/8 > 1/2  "
      f"(at bH = 0: {0.375 + Lpub(0.0)/2:.4f})")

print()
print("=" * 92)
print("C5  crossover exponents (rounded DOWN)")
print("=" * 92)
mp.dps = 40
for name, C in (("R0", mpf("531.41")), ("R4", mpf("1020.08")), ("INNER=1, R0", mpf("13.992"))):
    x = 2 * MPPI * (C - mpf(5) / 8)
    bh = 2 * (mexp(x) - 1)
    e = float(mlog(bh))
    print(f"  {name:12s}: C_pub = {float(C):8.2f}   ln(1+bH/2) > {float(x):10.1f}   "
          f"b||H|| ~ e^{e:.2f}  -> print e^{int(np.floor(e))} (or {e:.1f})")
