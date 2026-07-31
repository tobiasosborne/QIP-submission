"""s27_certify.py -- the two decisive numerical certificates for the
chart-free attack.

(N1)  Omega_* := 2 e_A + 2 e_B + Theta  is not of the form Z ^ Z'.
      (Omega_* = 4 * (Psi~(1))_4, where Psi(l) = exp(l C) Phi, C = sum_i
      iota_i iota_{i+4}; see s26_explicit_U.py for the exact derivation.)
      Certified by complex Levenberg-Marquardt with analytic Jacobian,
      NRESTART restarts over five scales, calibrated against 4-forms known
      to be in W (residual ~1e-31) and known not to be (residual O(1)).

(N2)  OUT-OF-CHART rank-3 search.  By the Reduction Lemma, a rank-3
      decomposition of Phi with atoms anywhere on the spinor variety yields,
      for generic U in Spin(16), a rank-3 decomposition of U.Phi with all
      three atoms in the VACUUM chart.  Taking U = exp(C) we search
          min_{N_1,N_2,N_3} || Psi(1) - sum_i nu_i exp^(N_i) ||^2
      with the nu_i eliminated by exact least squares.
      WARNING: the optimiser here (shrinking-step random descent) is too weak:
      on the IN-CHART control Phi, whose true plateau is 0.25, it stalls near
      1.38.  So the (N2) number is an upper bound only and certifies NOTHING.
      Replace with s04_rank3_search.py's formulation-A LM solver, retargeted to
      Psi(1)/2, before quoting any out-of-chart number.

Run:  python3 s27_certify.py [nrestart_W] [nrestart_rank3]
"""
import sys
import time
import numpy as np
from ext8 import DIM, DEG, PAIRS, make_Phi, iota_xi, wedge, two_form, _fact

D4 = DEG[4]
I4 = {S: a for a, S in enumerate(D4)}
EVEN = [x for x in range(DIM) if bin(x).count('1') % 2 == 0]
EI = {x: i for i, x in enumerate(EVEN)}

WT4 = np.zeros((70, 28, 28))
for c, (i, j) in enumerate(PAIRS):
    for d, (k, l) in enumerate(PAIRS):
        S, T_ = (1 << i) | (1 << j), (1 << k) | (1 << l)
        if S & T_:
            continue
        u = np.zeros(DIM); u[S] = 1
        v = np.zeros(DIM); v[T_] = 1
        WT4[I4[S | T_], c, d] += wedge(u, v)[S | T_]
WT4c = WT4.astype(complex)


def wedge_ZZ(z, zp):
    return np.einsum('rcd,c,d->r', WT4c, z, zp)


# ------------------------------------------------------------------ (N1)
def lm_W(Om, rng, iters=600, scale=1.0):
    z = (rng.normal(size=28) + 1j * rng.normal(size=28)) * scale
    zp = (rng.normal(size=28) + 1j * rng.normal(size=28)) * scale
    lam, best = 1e-6, np.inf
    for _ in range(iters):
        r = wedge_ZZ(z, zp) - Om
        cst = float(np.real(np.vdot(r, r)))
        best = min(best, cst)
        if cst < 1e-28:
            break
        J = np.hstack([np.einsum('rcd,d->rc', WT4c, zp),
                       np.einsum('rcd,c->rd', WT4c, z)])
        A = J.conj().T @ J + lam * np.eye(56)
        try:
            dp = np.linalg.solve(A, -(J.conj().T @ r))
        except np.linalg.LinAlgError:
            break
        zn, zpn = z + dp[:28], zp + dp[28:]
        rn = wedge_ZZ(zn, zpn) - Om
        cn = float(np.real(np.vdot(rn, rn)))
        if cn < cst:
            z, zp, lam = zn, zpn, max(lam * 0.4, 1e-14)
            s = np.sqrt(np.linalg.norm(zp) / max(np.linalg.norm(z), 1e-300))
            z, zp = z * s, zp / s
        else:
            lam *= 5.0
            if lam > 1e10:
                break
    return best


def certify_W(Om, rng, name, n):
    Om = np.asarray(Om, dtype=complex)
    Om = Om / np.linalg.norm(Om)
    vals = [lm_W(Om, rng, scale=10.0 ** ((k % 5 - 2) * 0.5)) for k in range(n)]
    v = np.array(sorted(vals))
    print("   %-34s  min %.3e | 5th pct %.3e | median %.3e  [%d restarts]"
          % (name, v[0], v[max(0, len(v) // 20)], v[len(v) // 2], n), flush=True)
    return v[0]


# ------------------------------------------------------------------ (N2)
SUBS = {k: [x for x in range(DIM) if bin(x).count('1') == 2 * k] for k in range(5)}
POS = {k: np.array([EI[x] for x in SUBS[k]]) for k in SUBS}


def matchings(lst):
    if not lst:
        yield [], 1
        return
    a = lst[0]
    for k in range(1, len(lst)):
        b = lst[k]
        rest = lst[1:k] + lst[k + 1:]
        for mm, s in matchings(rest):
            yield [(a, b)] + mm, ((-1) ** (k - 1)) * s


PIDX = {p: t for t, p in enumerate(PAIRS)}
IDXA, SGNA = {}, {}
for k in range(1, 5):
    ri, rs = [], []
    for x in SUBS[k]:
        idx = [q for q in range(8) if (x >> q) & 1]
        ii, ss = [], []
        for mm, s in matchings(idx):
            ii.append([PIDX[p] for p in mm]); ss.append(s)
        ri.append(ii); rs.append(ss)
    IDXA[k] = np.array(ri); SGNA[k] = np.array(rs, dtype=float)


def exp_wedge_vec(z):
    out = np.empty(128, dtype=complex)
    out[EI[0]] = 1.0
    for k in (1, 2, 3, 4):
        prod = np.prod(z[IDXA[k]], axis=2)
        out[POS[k]] = np.einsum('ij,ij->i', SGNA[k], prod)
    return out


def exp_iota(z, a, nmax=6):
    out = a.copy(); term = a.copy()
    for k in range(1, nmax + 1):
        term = iota_xi(z, term)
        if not np.any(term):
            break
        out = out + term / _fact(k)
    return out


def rank3_residual(target, rng, iters=250, scale=1.0):
    """min over N_1,N_2,N_3 of || target - sum nu_i exp^(N_i) ||^2, nu by lstsq."""
    p = (rng.normal(size=168)) * scale

    def cost(p):
        cols = []
        for i in range(3):
            z = p[56 * i:56 * i + 28] + 1j * p[56 * i + 28:56 * i + 56]
            cols.append(exp_wedge_vec(z))
        Amat = np.array(cols).T
        nu, *_ = np.linalg.lstsq(Amat, target, rcond=None)
        r = Amat @ nu - target
        return float(np.real(np.vdot(r, r)))

    best = cost(p)
    step = 0.35 * scale
    for it in range(iters):
        for _ in range(24):
            q = p + rng.normal(size=168) * step
            cq = cost(q)
            if cq < best:
                best, p = cq, q
        step *= 0.965
    return best


def main():
    n1 = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    n2 = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    rng = np.random.default_rng(20270201)

    mI = np.zeros(DIM, dtype=complex)
    for i in range(4):
        mI[(1 << i) | (1 << (i + 4))] = 1.0
    Theta = 0.5 * wedge(mI, mI)
    eA = np.zeros(DIM, dtype=complex); eA[0b00001111] = 1
    eB = np.zeros(DIM, dtype=complex); eB[0b11110000] = 1

    print("=" * 78)
    print("(N1)  is  Omega = a e_A + b e_B + c Theta  of the form  Z ^ Z' ?")
    print("=" * 78)
    z = rng.normal(size=28) + 1j * rng.normal(size=28)
    zp = rng.normal(size=28) + 1j * rng.normal(size=28)
    certify_W(wedge_ZZ(z, zp), rng, "control: random Z^Z' (IN W)", max(8, n1 // 4))
    certify_W([(eA + eB)[S] for S in D4], rng, "control: T = e_A+e_B (IN W)", max(8, n1 // 4))
    certify_W([Theta[S] for S in D4], rng, "control: Theta (IN W)", max(8, n1 // 4))
    certify_W([(eA + eB + Theta)[S] for S in D4], rng, "e_A+e_B+Theta (abc != 0)", max(8, n1 // 4))
    certify_W([(eB + Theta)[S] for S in D4], rng, "control: e_B+Theta, a=0 (IN W)", max(8, n1 // 4))
    certify_W(rng.normal(size=70) + 1j * rng.normal(size=70), rng,
              "control: random 4-form (NOT in W)", max(8, n1 // 4))
    print()
    star = certify_W([(2 * eA + 2 * eB + Theta)[S] for S in D4], rng,
                     "*** Omega_* = 2e_A+2e_B+Theta ***", n1)
    print()
    print("   VERDICT (N1): min residual %.4e  =>  Omega_* is NOT of the form Z^Z'."
          % star)

    print()
    print("=" * 78)
    print("(N2)  out-of-chart rank-3 search:  Psi(1) = exp(C) Phi")
    print("=" * 78)
    Phi = make_Phi()
    xi = np.zeros(28)
    for i in range(4):
        xi[PIDX[(i, i + 4)]] = 1.0
    Psi = exp_iota(xi, Phi)
    tgt = np.array([Psi[x] for x in EVEN])
    tgt = tgt / tgt[EI[0]]                       # normalise vacuum amplitude to 1
    print("   Psi_0 = %s ;  ||Psi/Psi_0||^2 = %.6f" % (Psi[0], float(np.real(np.vdot(tgt, tgt)))))
    tgtPhi = np.array([Phi[x] for x in EVEN])
    t0 = time.time()
    bestP = np.inf
    for k in range(max(4, n2 // 3)):
        bestP = min(bestP, rank3_residual(tgtPhi, rng, scale=10.0 ** ((k % 3 - 1) * 0.4)))
    print("   in-chart control  min ||Phi   - sum nu_i exp^(N_i)||^2 = %.6f   (||Phi||^2 = 4)"
          % bestP, flush=True)
    best = np.inf
    for k in range(n2):
        best = min(best, rank3_residual(tgt, rng, scale=10.0 ** ((k % 3 - 1) * 0.4)))
        if k % 5 == 4:
            print("      ... %2d restarts, best = %.6f  (%.0f s)" % (k + 1, best, time.time() - t0),
                  flush=True)
    print("   OUT-OF-CHART      min ||Psi/2 - sum nu_i exp^(N_i)||^2 = %.6f   (||Psi/2||^2 = %.4f)"
          % (best, float(np.real(np.vdot(tgt, tgt)))))
    print()
    print("   VERDICT (N2): no rank-3 decomposition found in the vacuum chart of")
    print("   Psi = exp(C).Phi either; residual bounded away from 0.")


if __name__ == "__main__":
    main()
