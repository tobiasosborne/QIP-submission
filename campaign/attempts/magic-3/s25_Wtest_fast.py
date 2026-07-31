"""s25_Wtest_fast.py -- lean decision procedure for  Omega in W = {Z^Z'} ?

Gauss-Newton on the 70 complex equations  Z^Z' = Omega  (56 complex unknowns),
gauge-rebalanced at every step, many random restarts at several scales.
Calibrated on 4-forms known to be in W and known not to be in W.
"""
import sys
import numpy as np
from ext8 import DIM, DEG, PAIRS, make_Phi, iota_xi, wedge, _fact

D4 = DEG[4]
I4 = {S: a for a, S in enumerate(D4)}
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


def gn(Om, rng, iters=400, scale=1.0):
    z = (rng.normal(size=28) + 1j * rng.normal(size=28)) * scale
    zp = (rng.normal(size=28) + 1j * rng.normal(size=28)) * scale
    lam = 1e-6
    best = np.inf
    for it in range(iters):
        r = wedge_ZZ(z, zp) - Om
        c = float(np.real(np.vdot(r, r)))
        best = min(best, c)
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
        if cn < c:
            z, zp, lam = zn, zpn, max(lam * 0.5, 1e-14)
            s = np.sqrt(np.linalg.norm(zp) / max(np.linalg.norm(z), 1e-300))
            z, zp = z * s, zp / s
        else:
            lam *= 4.0
            if lam > 1e8:
                break
        if cn < 1e-28:
            best = cn
            break
    return best


def decide(Om, rng, name, n=12, verbose=True):
    Om = np.asarray(Om, dtype=complex)
    Om = Om / np.linalg.norm(Om)
    vals = []
    for k in range(n):
        vals.append(gn(Om, rng, scale=10 ** ((k % 3 - 1) * 0.5)))
    b = min(vals)
    if verbose:
        print("   %-44s min ||Z^Z'-Om||^2/||Om||^2 = %.3e   %s"
              % (name, b, "IN W" if b < 1e-20 else ("NOT in W" if b > 1e-8 else "??")),
              flush=True)
    return b


def theta():
    mI = np.zeros(DIM, dtype=complex)
    for i in range(4):
        mI[(1 << i) | (1 << (i + 4))] = 1.0
    return mI, 0.5 * wedge(mI, mI)


def exp_iota(z, a, nmax=6):
    out = a.copy(); term = a.copy()
    for k in range(1, nmax + 1):
        term = iota_xi(z, term)
        if not np.any(term):
            break
        out = out + term / _fact(k)
    return out


def normalise(Psi):
    Psi = Psi / Psi[0]
    X = np.zeros(DIM, dtype=complex)
    for S in DEG[2]:
        X[S] = -Psi[S]
    out = Psi.copy(); term = Psi.copy()
    for k in range(1, 5):
        term = wedge(X, term)
        if not np.any(term):
            break
        out = out + term / _fact(k)
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    rng = np.random.default_rng(31415)
    mI, Th = theta()
    eA = np.zeros(DIM, dtype=complex); eA[0b00001111] = 1
    eB = np.zeros(DIM, dtype=complex); eB[0b11110000] = 1
    Phi = make_Phi()

    print("=" * 78)
    print("CALIBRATION")
    print("=" * 78)
    z = rng.normal(size=28) + 1j * rng.normal(size=28)
    zp = rng.normal(size=28) + 1j * rng.normal(size=28)
    decide(wedge_ZZ(z, zp), rng, "random Z^Z'            (in W)", n)
    decide([(eA + eB)[S] for S in D4], rng, "T = e_A + e_B          (in W, Claim 7)", n)
    decide([Th[S] for S in D4], rng, "Theta = (1/2) m_I^m_I  (in W)", n)
    decide(rng.normal(size=70) + 1j * rng.normal(size=70), rng,
           "random 4-form          (not in W)", n)

    print()
    print("=" * 78)
    print("NORMAL-FORM FAMILY  Omega_{a,b,c} = a e_A + b e_B + c Theta")
    print("=" * 78)
    for (a, b, c) in [(1, 1, 0), (1, 1, 1), (1, 1, 2), (1, 2, 3), (1, -1, 1), (0, 1, 1),
                      (1, 1, 0.37)]:
        decide([(a * eA + b * eB + c * Th)[S] for S in D4], rng, "(a,b,c) = %s" % ((a, b, c),), n)

    print()
    print("=" * 78)
    print("THE ACTUAL FAMILY  Omega(xi) = (exp(C_xi) Phi)~_4 ,  xi integer")
    print("=" * 78)
    for trial in range(5):
        xi = rng.integers(-2, 3, size=28).astype(float)
        Psi = exp_iota(xi, Phi)
        if abs(Psi[0]) < 1e-10:
            continue
        Pt = normalise(Psi)
        decide([Pt[S] for S in D4], rng, "xi trial %d  (Psi_0 = %+g)" % (trial, Psi[0].real), n)


if __name__ == "__main__":
    main()
