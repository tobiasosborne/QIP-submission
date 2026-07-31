"""s21_wtest.py -- (a) verify exp(C_xi) is a genuine Spin(16) element
(it maps pure even spinors to pure even spinors);
(b) decide numerically whether Omega = (exp(C_xi)Phi)~_4 lies in
    W = { Z ^ Z' : Z,Z' in Lambda^2 C^8 };
(c) if it does, run the FULL degree-3 / degree-4 obstruction for the
    transported state Psi.
"""
import numpy as np
from scipy.optimize import least_squares
from ext8 import (DIM, DEG, PAIRS, make_Phi, iota_xi, wedge, wedge_i, iota_i,
                  two_form, grade_vec, _fact, N_MODES)

D4 = DEG[4]
D6 = DEG[6]
I4 = {S: a for a, S in enumerate(D4)}
I6 = {S: a for a, S in enumerate(D6)}

# ---- wedge tensors in the ext8 ordering -----------------------------------
WT4 = np.zeros((70, 28, 28))
for c, (i, j) in enumerate(PAIRS):
    for d, (k, l) in enumerate(PAIRS):
        S, T = (1 << i) | (1 << j), (1 << k) | (1 << l)
        if S & T:
            continue
        u = np.zeros(DIM); u[S] = 1
        v = np.zeros(DIM); v[T] = 1
        w = wedge(u, v)
        WT4[I4[S | T], c, d] += w[S | T]
WT4c = WT4.astype(complex)

W6 = np.zeros((28, 28, 28, 28))
for c, (i, j) in enumerate(PAIRS):
    for d, (k, l) in enumerate(PAIRS):
        for e, (m, n) in enumerate(PAIRS):
            S = (1 << i) | (1 << j); T = (1 << k) | (1 << l); Uu = (1 << m) | (1 << n)
            if S & T or (S | T) & Uu:
                continue
            a = np.zeros(DIM); a[S] = 1
            b = np.zeros(DIM); b[T] = 1
            cc = np.zeros(DIM); cc[Uu] = 1
            w = wedge(wedge(a, b), cc)
            W6[I6[S | T | Uu], c, d, e] += w[S | T | Uu]
W6c = W6.astype(complex)


def wedge_ZZ(z, zp):
    return np.einsum('rcd,c,d->r', WT4c, z, zp)


def wedge3(z1, z2, z3):
    return np.einsum('rabc,a,b,c->r', W6c, z1, z2, z3)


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


# ---------------- (a) purity test ------------------------------------------
def annihilator_dim(psi):
    """dim of { (u,v) in C^8 x C^8 : sum_i u_i a_i psi + sum_i v_i a_i^dag psi = 0 }."""
    cols = []
    for i in range(N_MODES):
        cols.append(iota_i(i, psi))
    for i in range(N_MODES):
        cols.append(wedge_i(i, psi))
    Mx = np.array(cols).T
    return 16 - np.linalg.matrix_rank(Mx, tol=1e-9 * max(1.0, np.abs(Mx).max()))


def test_purity(rng):
    print("=" * 74)
    print("(a) exp(C_xi) in Spin(16): maps pure even spinors to pure even spinors")
    print("=" * 74)
    ok = True
    for _ in range(6):
        z = rng.normal(size=28) + 1j * rng.normal(size=28)
        Nf = two_form(z)
        g = np.zeros(DIM, dtype=complex); g[0] = 1
        term = g.copy()
        for k in range(1, 5):
            term = wedge(Nf, term)
            g = g + term / _fact(k)
        d0 = annihilator_dim(g)
        xi = rng.normal(size=28) + 1j * rng.normal(size=28)
        gU = exp_iota(xi, g)
        d1 = annihilator_dim(gU)
        ok &= (d0 == 8 and d1 == 8)
        print("   dim Ann(exp^(N)) = %d ;  dim Ann(exp(C_xi) exp^(N)) = %d" % (d0, d1))
    print("   -> all 8 (maximal isotropic): exp(C_xi) preserves the spinor variety.", ok)
    return ok


# ---------------- (b) is Omega in W ? --------------------------------------
def solve_ZZ(Om4, rng, ntry=25, verbose=True):
    """least squares for Z ^ Z' = Om4 (70 complex eqs, 56 complex unknowns)."""
    def resid(p):
        z = p[:28] + 1j * p[56:84]
        zp = p[28:56] + 1j * p[84:112]
        d = wedge_ZZ(z, zp) - Om4
        return np.concatenate([d.real, d.imag])

    def jac(p):
        z = p[:28] + 1j * p[56:84]
        zp = p[28:56] + 1j * p[84:112]
        Jz = np.einsum('rcd,d->rc', WT4c, zp)       # d/dz
        Jzp = np.einsum('rcd,c->rd', WT4c, z)       # d/dz'
        Jc = np.hstack([Jz, Jzp])                   # 70 x 56 complex
        top = np.hstack([Jc.real, -Jc.imag])
        bot = np.hstack([Jc.imag, Jc.real])
        return np.vstack([top, bot])

    best = np.inf; bp = None
    for t in range(ntry):
        sc = 10 ** rng.uniform(-0.5, 0.5)
        p0 = rng.normal(size=112) * sc
        r = least_squares(resid, p0, jac=jac, method='lm', xtol=1e-15,
                          ftol=1e-15, gtol=1e-15, max_nfev=6000)
        v = 2 * r.cost
        if v < best:
            best, bp = v, r.x
    return best, bp


def main():
    rng = np.random.default_rng(11223344)
    test_purity(rng)

    Phi = make_Phi()
    print()
    print("=" * 74)
    print("(b) is  Omega = (exp(C_xi)Phi)~_4  in  W = {Z^Z'} ?")
    print("=" * 74)
    rows = []
    for trial in range(4):
        xi = rng.integers(-2, 3, size=28).astype(float)
        Psi = exp_iota(xi, Phi)
        if abs(Psi[0]) < 1e-10:
            continue
        Pt = normalise(Psi)
        Om4 = np.array([Pt[S] for S in D4])
        nrm = np.linalg.norm(Om4)
        best, bp = solve_ZZ(Om4 / nrm, rng, ntry=20)
        print("   trial %d: ||Omega|| = %.4g ;  min ||Z^Z' - Omega/||Omega|| ||^2 = %.3e"
              % (trial, nrm, best))
        rows.append((xi, Pt, Om4, best, bp))
    return rows


if __name__ == "__main__":
    main()
