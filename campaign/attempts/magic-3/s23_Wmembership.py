"""s23_Wmembership.py -- decide whether  Omega = (exp(C_xi).Phi)~_4  lies in
W = { Z ^ Z' : Z, Z' in Lambda^2 C^8 }.

Method: alternating least squares (each half-step is an exact linear solve,
because Z |-> Z^Z' is linear in each argument) followed by a complex
Levenberg-Marquardt polish.  Many restarts, several scales.

Also: the normal-form family  Omega_{a,b,c} = a e_A + b e_B + c Theta,
Theta = (1/2) m_I ^ m_I,  m_I = sum_i e_i ^ e_{i+4}, which has the same
gl(8)-stabiliser dimension 15, is tested the same way.
"""
import numpy as np
import sys
from scipy.optimize import least_squares
from ext8 import DIM, DEG, PAIRS, make_Phi, iota_xi, wedge, wedge_i, iota_i, two_form, _fact

D4 = DEG[4]
I4 = {S: a for a, S in enumerate(D4)}

WT4 = np.zeros((70, 28, 28))
for c, (i, j) in enumerate(PAIRS):
    for d, (k, l) in enumerate(PAIRS):
        S, T = (1 << i) | (1 << j), (1 << k) | (1 << l)
        if S & T:
            continue
        u = np.zeros(DIM); u[S] = 1
        v = np.zeros(DIM); v[T] = 1
        WT4[I4[S | T], c, d] += wedge(u, v)[S | T]
WT4c = WT4.astype(complex)


def wedge_ZZ(z, zp):
    return np.einsum('rcd,c,d->r', WT4c, z, zp)


def LZ(z):
    return np.einsum('rcd,c->rd', WT4c, z)


def RZ(zp):
    return np.einsum('rcd,d->rc', WT4c, zp)


def exp_iota(z, a, nmax=6):
    out = a.copy(); term = a.copy()
    for k in range(1, nmax + 1):
        term = iota_xi(z, term)
        if not np.any(term):
            break
        out = out + term / _fact(k)
    return out


def exp_wedge_by(Xfull, a):
    out = a.copy(); term = a.copy()
    for k in range(1, 5):
        term = wedge(Xfull, term)
        if not np.any(term):
            break
        out = out + term / _fact(k)
    return out


def normalise(Psi):
    Psi = Psi / Psi[0]
    X = np.zeros(DIM, dtype=complex)
    for S in DEG[2]:
        X[S] = -Psi[S]
    return exp_wedge_by(X, Psi)


def als(Om, rng, iters=4000, tol=1e-30):
    z = rng.normal(size=28) + 1j * rng.normal(size=28)
    zp = rng.normal(size=28) + 1j * rng.normal(size=28)
    prev = np.inf
    for it in range(iters):
        zp = np.linalg.lstsq(LZ(z), Om, rcond=None)[0]
        z = np.linalg.lstsq(RZ(zp), Om, rcond=None)[0]
        # rebalance the scaling gauge
        s = (np.linalg.norm(zp) / max(np.linalg.norm(z), 1e-300)) ** 0.5
        z, zp = z * s, zp / s
        if it % 50 == 0:
            r = np.linalg.norm(wedge_ZZ(z, zp) - Om) ** 2
            if abs(prev - r) < tol * max(1.0, r):
                break
            prev = r
    return z, zp, np.linalg.norm(wedge_ZZ(z, zp) - Om) ** 2


def lm_polish(Om, z0, zp0):
    def resid(p):
        z = p[:28] + 1j * p[56:84]; zp = p[28:56] + 1j * p[84:112]
        d = wedge_ZZ(z, zp) - Om
        return np.concatenate([d.real, d.imag])

    def jac(p):
        z = p[:28] + 1j * p[56:84]; zp = p[28:56] + 1j * p[84:112]
        Jc = np.hstack([LZ(zp).T.T * 0 + RZ(zp), LZ(z)])
        return np.vstack([np.hstack([Jc.real, -Jc.imag]),
                          np.hstack([Jc.imag, Jc.real])])
    p0 = np.concatenate([z0.real, zp0.real, z0.imag, zp0.imag])
    r = least_squares(resid, p0, jac=jac, method='lm', xtol=1e-15, ftol=1e-15,
                      gtol=1e-15, max_nfev=20000)
    return 2 * r.cost, r.x


def test(Om, rng, name, ntry=30):
    Om = Om / np.linalg.norm(Om)
    best = np.inf
    for t in range(ntry):
        z, zp, r = als(Om, rng)
        r2, p = lm_polish(Om, z, zp)
        best = min(best, r2, r)
    print("   %-42s  min ||Z^Z' - Omega||^2 / ||Omega||^2 = %.3e" % (name, best))
    return best


def theta_and_mI():
    mI = np.zeros(DIM, dtype=complex)
    for i in range(4):
        mI[(1 << i) | (1 << (i + 4))] = 1.0
    Theta = 0.5 * wedge(mI, mI)
    return mI, Theta


def main():
    rng = np.random.default_rng(2027)
    Phi = make_Phi()
    mI, Theta = theta_and_mI()
    eA = np.zeros(DIM, dtype=complex); eA[0b00001111] = 1
    eB = np.zeros(DIM, dtype=complex); eB[0b11110000] = 1

    print("=" * 74)
    print("CALIBRATION: things known to be in W, and a random 4-form")
    print("=" * 74)
    z = rng.normal(size=28) + 1j * rng.normal(size=28)
    zp = rng.normal(size=28) + 1j * rng.normal(size=28)
    test(wedge_ZZ(z, zp), rng, "Omega = Z^Z' (random, known in W)", ntry=8)
    test(np.array([(eA + eB)[S] for S in D4]), rng, "Omega = T = e_A + e_B (in W, Claim 7)", ntry=8)
    test(np.array([Theta[S] for S in D4]), rng, "Omega = Theta = (1/2) m_I^m_I (in W)", ntry=8)
    w = rng.normal(size=70) + 1j * rng.normal(size=70)
    test(w, rng, "Omega random in Lambda^4 (NOT in W)", ntry=8)

    print()
    print("=" * 74)
    print("THE NORMAL-FORM FAMILY  Omega_{a,b,c} = a e_A + b e_B + c Theta")
    print("=" * 74)
    for (a, b, c) in [(1, 1, 0), (1, 1, 1), (1, 1, 2), (1, -1, 1), (1, 2, 3), (0, 1, 1)]:
        Om = np.array([(a * eA + b * eB + c * Theta)[S] for S in D4])
        test(Om, rng, "a,b,c = %s" % ((a, b, c),), ntry=12)

    print()
    print("=" * 74)
    print("THE ACTUAL FAMILY  Omega = (exp(C_xi) Phi)~_4")
    print("=" * 74)
    for trial in range(4):
        xi = rng.integers(-2, 3, size=28).astype(float)
        Psi = exp_iota(xi, Phi)
        if abs(Psi[0]) < 1e-10:
            continue
        Pt = normalise(Psi)
        Om = np.array([Pt[S] for S in D4])
        test(Om, rng, "xi trial %d (Psi_0 = %+g)" % (trial, Psi[0].real), ntry=12)


if __name__ == "__main__":
    main()
