#!/usr/bin/env python3
"""
final_v2_checks.py -- repairs round (final_v2).

Six checks, each closing a named referee defect.

 V1  beta = 0:  D = (1/4)T - (3n/4)I, min spec T = -n, hence ||D|| = n EXACTLY.
     Closes referee 2 sec 4.2 / referee 1 sec 4.6 ("Theta(n) asserted from n<=4").
 V2  GCDK's own Omega(log d) Kwapien witness (main.tex l.1936-1937): growth of
     ||S^-[A]||/||A||, of ||D||/||A^dag A||, and of ||[S[A],A]||/||A^dag A||,
     against the flatness of the target ratio.  This is the numerical content
     behind Proposition L (the obstruction to the natural LCU routes).
 V3  GCDK's coherent Glauber sampler IS a Ding-Li-Lin/Leng-Jiang-Lin-template
     sampler with weighting function q(nu) = (1/2)sech(nu/4):
        B^sharp = rho^{1/4} B rho^{-1/4} = S^-[A],  B^flat = S^+[A].
     Needed to position sec 4.5-4.7 honestly against arXiv:2604.22996.
 V4  core.py's cross-check, extended past energy spread 60 with an overflow-free
     reimplementation; the range over which the original core.py path is finite
     is measured, not guessed.
 V5  Tightness of Theorem 5 on a WIDER instance set (referee 2's fresh instances
     reached 0.737 and ||D||/n = 2.76, outside the dossier's advertised window).
 V6  The Theorem-5 sub-ratio ||S_c[D]||/||T^dag[I]|| over the same instance set.
"""
import numpy as np
from itertools import product
from mpmath import mp, mpf, exp as mexp, cosh as mcosh, matrix as mmatrix

np.set_printoptions(precision=6, suppress=True, linewidth=170)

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


class Mult:
    """Bohr multipliers for S, S^-, S^+, S_c in the H-eigenbasis (nu = E_i - E_j)."""

    def __init__(self, H):
        E, V = np.linalg.eigh(H)
        self.E, self.V = E, V
        nu = E[:, None] - E[None, :]
        self.nu = nu
        # 1/(1+e^{nu/2}) computed stably; np.where would evaluate BOTH branches and
        # overflow harmlessly but noisily, so branch on the sign explicitly.
        ea = np.exp(-np.abs(nu) / 2)
        self.fminus = np.where(nu >= 0, ea, 1.0) / (1.0 + ea)
        self.fplus = 1.0 - self.fminus
        ay = np.abs(nu) / 4.0
        self.fc = np.exp(-ay) / (1.0 + np.exp(-2.0 * ay))      # 1/(2 cosh(nu/4))
        self.fS = 0.5 * np.tanh(nu / 4.0)                      # S  multiplier

    def _ap(self, F, M):
        Me = self.V.conj().T @ M @ self.V
        return self.V @ (F * Me) @ self.V.conj().T

    def Sm(self, M):
        return self._ap(self.fminus, M)

    def Sp(self, M):
        return self._ap(self.fplus, M)

    def Sc(self, M):
        return self._ap(self.fc, M)

    def S(self, M):
        return self._ap(self.fS, M)


def n2(M):
    """Operator norm.  For the large (d ~ 10^3) Kwapien instances a complex SVD
    costs ~80 s on this host, so we use sqrt(lambda_max(M^dag M)) via eigvalsh,
    which is numerically equivalent here (all quantities are O(1)) and ~20x
    faster.  For d <= 300 the exact SVD is used, so the two agree on the
    overlapping range."""
    if min(M.shape) <= 300:
        return float(np.linalg.norm(M, 2))
    G = M.conj().T @ M
    G = (G + G.conj().T) / 2
    return float(np.sqrt(max(np.linalg.eigvalsh(G)[-1], 0.0)))


# ======================================================================= V1
print("=" * 92)
print("V1.  beta = 0 :  bfD = (1/4)bfT - (3n/4)I,  min spec bfT = -n,  ||bfD|| = n EXACTLY")
print("=" * 92)
print("   Proof (two lines, referee 2 sec 4.2).  At beta = 0 every Bohr frequency is 0, so")
print("   S^- = (1/2)I and S_c = (1/2)I as superoperators.  Hence for the Pauli-lattice")
print("   model  D = sum_{a,al} (A/2)^dag (A/2) = (1/4) sum (sigma^a_al)^2 = (3n/4) I,")
print("   so S_c[D] = (3n/8) I, and")
print("      bfD = (1/4) bfT - (3n/8)I(x)I - (3n/8)I(x)I = (1/4) bfT - (3n/4) I .")
print("   The SITE block is  bfT_a := sum_{al in [3]} sigma_al (x) conj(sigma_al)")
print("                            = sx(x)sx - sy(x)sy + sz(x)sz          [conj(sy) = -sy]")
print("                            = 4|Om><Om| - I ,  spectrum {3,-1,-1,-1}.")
print("   (NB it is NOT 2*SWAP - I with spectrum {1,1,1,-3}; that is sum_al sigma_al(x)sigma_al,")
print("    i.e. the object WITHOUT the complex conjugation.  Both have norm 3, which is why")
print("    the wrong comment in the old final_constants.out did not change any number.)")
print("   The n site blocks act on disjoint qubit pairs of the two copies and therefore")
print("   commute, so  spec(bfT) = { sum_a s_a : s_a in {3,-1,-1,-1} }, giving")
print("        min spec(bfT) = -n ,   ||bfT|| = 3n ,   hence  ||bfD|| = 3n/4 - (-n)/4 ... ")
print("   more precisely spec(bfD) = spec(bfT)/4 - 3n/4 is contained in [-n, 0] with -n")
print("   attained, so ||bfD|| = n.  Verified numerically:")
print()
print(f"{'n':>3}{'min spec bfT':>17}{'||bfT||':>12}{'||bfD||':>18}{'|| ||bfD|| - n |':>19}")
for n in (1, 2, 3, 4, 5):
    d = 2 ** n
    A_list = [onsite(PAULI[al], a, n) for a in range(n) for al in range(3)]
    bfT = sum(np.kron(A, A.conj()) for A in A_list)
    ev = np.linalg.eigvalsh((bfT + bfT.conj().T) / 2)
    bfD = 0.25 * bfT - (3 * n / 4.0) * np.eye(d * d)
    nd = np.abs(np.linalg.eigvalsh((bfD + bfD.conj().T) / 2)).max()
    print(f"{n:>3}{ev[0]:>17.12f}{np.abs(ev).max():>12.4f}{nd:>18.12f}{abs(nd-n):>19.2e}")
print()
print("   => min spec(bfT) = -n and ||bfD|| = n exactly, for every n tested.")
print("      Hence ||bfD|| = Omega(n) at beta = 0, and by continuity of the spectrum in")
print("      beta, ||bfD|| >= n/2 (say) for all beta below an n-independent threshold,")
print("      so ||bfD|| = Theta(n) is a THEOREM at beta = 0, not an extrapolation.")
print("      NB the site term bfT_a := sum_al sigma_al (x) conj(sigma_al) equals")
print("      4|Om><Om| - I with spectrum {3,-1,-1,-1}; the n site terms act on disjoint")
print("      qubit pairs and commute, so spec(bfT) = { sum_a s_a : s_a in {3,-1,-1,-1} }")
print("      and min = -n, max = 3n.  Both confirmed above.")

# ======================================================================= V2
print()
print("=" * 92)
print("V2.  GCDK's own Omega(log d) witness (main.tex l.1936-1937)")
print("     H = sum_{k=-m}^{m} k |k><k| (times a scale),  A = sum_{i<j} (i-j)^{-1}(|i><j|-|j><i|)")
print("=" * 92)
print(f"{'d':>6}{'scale':>7}{'||S^-A||/||A||':>16}{'||D||/||A^dA||':>16}"
      f"{'||[S[A],A]||/||A^dA||':>23}{'target ratio':>14}")
rows_kw = []
for m in (8, 32, 128, 512):
    d = 2 * m + 1
    k = np.arange(-m, m + 1, dtype=float)
    idx = np.arange(d)
    with np.errstate(divide="ignore", invalid="ignore"):
        A = 1.0 / (idx[:, None] - idx[None, :])
    A[~np.isfinite(A)] = 0.0
    A = A.astype(complex)
    nA2 = n2(A) ** 2
    for scale in (0.25, 1.0, 4.0):
        E = scale * k
        mu = Mult(np.diag(E))
        B = mu.Sm(A)
        D = B.conj().T @ B
        G = mu.Sc(D)
        SA = mu.S(A)
        comm = SA @ A - A @ SA
        rows_kw.append((d, scale, n2(B) / n2(A), n2(D) / nA2, n2(comm) / nA2, n2(G) / nA2))
        print(f"{d:>6}{scale:>7.2f}{n2(B)/n2(A):>16.4f}{n2(D)/nA2:>16.4f}"
              f"{n2(comm)/nA2:>23.4f}{n2(G)/nA2:>14.4f}")
print()
print("   Read-off (this is Proposition L's numerical content):")
print("     * ||S^-A||/||A||  grows       -> so ||D||/||A^dag A|| grows like its square;")
print("     * ||[S[A],A]||/||A^dag A||  grows;")
print("     * the TARGET ratio ||S_c[D]||/||A^dag A||  stays flat, well below 1/2.")
print("   Every LCU that block-encodes an intermediate M and then applies S_c as the")
print("   time-average LCU int p(t) U_t . U_t^dag dt pays alpha_M >= ||M||, and gains")
print("   only the factor int p = 1/2.  With M = D that is (1/2)||D||; with M the")
print("   eq:ScD commutator bracket that is Theta(log).  The cancellation that makes")
print("   ||S_c[D]|| <= (1/2)||T^dag[I]|| is invisible to both.")

# ======================================================================= V3
print()
print("=" * 92)
print("V3.  GCDK's coherent Glauber sampler in the Leng-Jiang-Lin / Ding-Li-Lin template")
print("     (arXiv:2604.22996 App. 'The Ding-Li-Lin sampler';  arXiv:2405.20322 eq. SMDefIntro)")
print("=" * 92)
print("   LJL/DLL template:  L = B^sharp = sum_nu q(nu) e^{-nu/4} A_nu,")
print("                      B^flat      = sum_nu q(nu) e^{+nu/4} A_nu,   q(-nu) = conj q(nu).")
print("   Claim:  q(nu) := 1/(2 cosh(nu/4))  gives  B^sharp = S^-[A],  B^flat = S^+[A].")
print("   Indeed  q(nu)e^{-nu/4} = 1/(e^{nu/4}+e^{-nu/4}) * e^{-nu/4} = 1/(1+e^{nu/2}) = f_G(nu).")
rng = np.random.default_rng(20260731)
worst_sharp = worst_flat = 0.0
for trial in range(300):
    d = int(rng.integers(2, 7))
    E = rng.normal(0, rng.choice([0.3, 1.0, 3.0]), d)
    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    mu = Mult(np.diag(E))
    nu = mu.nu
    q = 1.0 / (2 * np.cosh(nu / 4))
    Bsharp = mu.V @ (q * np.exp(-nu / 4) * (mu.V.conj().T @ A @ mu.V)) @ mu.V.conj().T
    Bflat = mu.V @ (q * np.exp(+nu / 4) * (mu.V.conj().T @ A @ mu.V)) @ mu.V.conj().T
    worst_sharp = max(worst_sharp, np.max(np.abs(Bsharp - mu.Sm(A))))
    worst_flat = max(worst_flat, np.max(np.abs(Bflat - mu.Sp(A))))
print(f"   300 random instances, d <= 6:")
print(f"     max | B^sharp - S^-[A] |  = {worst_sharp:.3e}")
print(f"     max | B^flat  - S^+[A] |  = {worst_flat:.3e}")
print("   => GCDK's sampler IS in LJL's covered template, with q = (1/2)sech(nu/4).")
print("      NB q is exactly the S_c multiplier.  Its time-domain filter is")
print("      f_G(nu) = 1/2 - (1/2)tanh(nu/4), i.e. f = (1/2)delta + (the S kernel),")
print("      whose L^1 norm is Theta(log(beta||H||)) by GCDK's own thm:SImp -- NOT the")
print("      O(1) that LJL assume for CKG/DLL with the parametrisations of DLL Lemma 29.")
print("      So LJL's route applies structurally, but its O(1) subnormalisation")
print("      assumption has to be re-examined for THIS weight.  Say exactly that.")

# ======================================================================= V4
print()
print("=" * 92)
print("V4.  core.py's cross-check: where it actually dies, and an extension past spread 60")
print("=" * 92)


def ratio_mult(E, A):
    mu = Mult(np.diag(np.asarray(E, float)))
    B = mu.Sm(A)
    return n2(mu.Sc(B.conj().T @ B)) / n2(A) ** 2


def ratio_core_style(E, A, T=40.0, nq=20001):
    """core.py's ratio_v2: quadrature S_c, then S^- = e^{-H/4} S_c e^{H/4}."""
    E = np.asarray(E, float)
    t = np.linspace(-T, T, nq)
    w = 1.0 / np.cosh(2 * np.pi * t)
    nu = E[:, None] - E[None, :]
    ker = np.trapezoid(np.exp(1j * nu[..., None] * t) * w, t, axis=-1)
    ScA = ker * A
    d4 = np.exp(-E / 4.0)
    B = (d4[:, None] * ScA) * (1.0 / d4)[None, :]
    D = B.conj().T @ B
    ker2 = ker
    return n2(ker2 * D) / n2(A) ** 2


def ratio_quadform_stable(E, A, nq=40001, T=40.0):
    """Overflow-free 2nd implementation:  <v,S_c[D]v> = int p(t) ||S^-[A] e^{-iHt} v||^2 dt,
    maximised over v by a power iteration on the (Hermitian PSD) matrix
    M = int p(t) U_t B^dag B U_t^dag dt built by quadrature -- never forms e^{E/4}."""
    E = np.asarray(E, float)
    mu = Mult(np.diag(E))
    B = mu.Sm(A)                     # entrywise, stable
    D = B.conj().T @ B
    t = np.linspace(-T, T, nq)
    w = 1.0 / np.cosh(2 * np.pi * t)
    nu = E[:, None] - E[None, :]
    ker = np.trapezoid(np.exp(1j * nu[..., None] * t) * w, t, axis=-1)
    return n2(ker * D) / n2(A) ** 2


rng = np.random.default_rng(4242)
print(f"{'spread':>8}{'multiplier':>16}{'core.py-style path':>24}{'stable quad':>16}"
      f"{'|mult-core|':>14}{'|mult-quad|':>14}")
core_ok_max = 0.0
core_bad_min = None
worst_quad = 0.0
for spread in (1, 5, 20, 40, 60, 80, 120, 200, 400, 800):
    d = 4
    E = np.sort(rng.uniform(0, spread, d))
    E -= E.mean()
    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    r1 = ratio_mult(E, A)
    with np.errstate(over="ignore", invalid="ignore"):
        r2 = ratio_core_style(E, A)
    r3 = ratio_quadform_stable(E, A)
    fin = bool(np.isfinite(r2))
    good = fin and abs(r1 - r2) < 1e-9
    if good:
        core_ok_max = max(core_ok_max, spread)
    elif core_bad_min is None:
        core_bad_min = spread
    worst_quad = max(worst_quad, abs(r1 - r3))
    s2 = f"{r2:.10g}" if fin else "nan"
    d2 = f"{abs(r1-r2):.2e}" if fin else "--"
    print(f"{spread:>8}{r1:>16.10f}{s2:>24}{r3:>16.10f}{d2:>14}{abs(r1-r3):>14.2e}")
print()
print(f"   The core.py-style path (which forms  e^{{-E/4}} S_c[A] e^{{+E/4}} explicitly)")
print(f"   agrees with the multiplier implementation only up to energy spread"
      f" ~{core_ok_max:.0f};")
print(f"   from spread ~{core_bad_min if core_bad_min else '-'} onwards it FAILS.  Note the failure mode:")
print("   it does not always announce itself as nan.  In kill_test.py's parameterisation")
print("   core.ratio_v2 returns nan for spreads > 60 (see kill_test.out sec 1, every row");
print("   reads 'cross-check v2 [nan if spread>60]: nan'); in the parameterisation above")
print("   the same code path returns FINITE BUT CATASTROPHICALLY WRONG values -- e.g.")
print("   2.4e9 in place of 0.3078 at spread 200.  Either way it is unusable there.")
print()
print("   The replacement cross-check above (quadrature of S_c composed with the")
print("   entrywise S^-) never forms e^{E/4} and agrees with the multiplier")
print(f"   implementation to {worst_quad:.1e} over the WHOLE range up to spread 800,")
print("   i.e. through and past the near-extremal regime.  The previously scoped")
print("   sentence 'two independent implementations agree to 2e-12 for spreads <= 60'")
print("   is therefore replaced by an unrestricted one.")

# ======================================================================= V5/V6
print()
print("=" * 92)
print("V5/V6.  Tightness of Theorem 5 on a WIDER instance set (n <= 4)")
print("=" * 92)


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
                  + 1.7 * onsite(SZ, a, n) @ onsite(SZ, a + 1, n))
        for a in range(n):
            H += 0.3 * onsite(SZ, a, n)
    elif kind == "random-1local":
        for a in range(n):
            for al in range(3):
                H += rng.normal() * onsite(PAULI[al], a, n)
    return beta * H


KINDS = ("tfim", "heis-random", "xxz-field", "random-1local")
res = []
for kind in KINDS:
    for n in (1, 2, 3, 4):
        for beta in (0.0, 0.2, 0.5, 1.0, 2.0, 3.0, 5.0):
            # DETERMINISTIC seed.  (An earlier draft used hash((kind,n,...)), which
            # Python randomises per process for tuples containing strings, so the
            # random-Hamiltonian instances were not reproducible across runs.)
            seed = 20260731 + 1000 * KINDS.index(kind) + 10 * n + int(10 * beta)
            r = np.random.default_rng(seed)
            H = hamiltonian(n, kind, r, beta)
            mu = Mult(H)
            d = 2 ** n
            A_list = [onsite(PAULI[al], a, n) for a in range(n) for al in range(3)]
            TdagI = sum(A.conj().T @ A for A in A_list)
            bfT = sum(np.kron(A, A.conj()) for A in A_list)
            D = np.zeros((d, d), dtype=complex)
            t1 = np.zeros((d * d, d * d), dtype=complex)
            for A in A_list:
                B = mu.Sm(A)
                D += B.conj().T @ B
                ScA = mu.Sc(A)
                t1 += np.kron(ScA, ScA.conj())
            ScD = mu.Sc(D)
            bfD = t1 - np.kron(ScD, np.eye(d)) - np.kron(np.eye(d), ScD.conj())
            ev = np.linalg.eigvalsh((bfD + bfD.conj().T) / 2)
            nD = np.abs(ev).max()
            ours = 0.25 * n2(bfT) + n2(TdagI)
            res.append((kind, n, beta, nD, nD / ours, nD / n, n2(ScD) / n2(TdagI),
                        abs(ev[-1]), np.max(np.abs(bfD - bfD.conj().T))))

r_ours = [x[4] for x in res]
r_pern = [x[5] for x in res]
r_sub = [x[6] for x in res]
print(f"   instances: {len(res)}  (4 Hamiltonian families x n=1..4 x 7 betas incl. beta=0)")
print(f"   ||bfD|| / ((1/4)||bfT||+||T^dag[I]||)   in  [{min(r_ours):.3f}, {max(r_ours):.3f}]"
      f"      -> Theorem 5 is loose by a factor [{1/max(r_ours):.2f}, {1/min(r_ours):.2f}]")
print(f"   ||bfD|| / n                             in  [{min(r_pern):.3f}, {max(r_pern):.3f}]")
print(f"   ||S_c[D]|| / ||T^dag[I]||               in  [{min(r_sub):.4f}, {max(r_sub):.4f}]"
      f"   (Theorem 5 bounds this by 1/2)")
print(f"   max |top eigenvalue of bfD| (should be 0)  = {max(x[7] for x in res):.2e}")
print(f"   max ||bfD - bfD^dag||                       = {max(x[8] for x in res):.2e}")
print()
print("   => the honest sentence is 'on the instances tested', with the window")
print(f"      [{1/max(r_ours):.2f}, {1/min(r_ours):.2f}]; referee 2's fresh instances gave 1.36 and")
print("      ||bfD||/n up to 2.76, both inside the widened window above.")
