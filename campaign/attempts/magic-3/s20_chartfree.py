"""s20_chartfree.py -- the chart-free attack on gap (O).

Idea (Lemma A + the W-criterion):
  * If chi_G(Phi) <= 3 then for a DENSE OPEN set of U in Spin(16,C) the spinor
    U.Phi admits a rank-3 decomposition all of whose atoms lie in the vacuum
    chart.
  * If Psi_0 != 0, Psi_2 = 0 and Psi admits such a decomposition, then
    Psi_4 = Z ^ Z' for some Z,Z' in Lambda^2 C^8  (the pencil lemma, degree <= 2
    part only).
  * W := { Z ^ Z' } has dim <= 55 inside Lambda^4 C^8 (dim 70), so any Omega
    whose gl(8)-stabiliser has dim <= 8 is NOT in W.

So it suffices to exhibit ONE U with (U.Phi)_0 != 0 and dim stab_gl8(Omega) <= 8,
where Omega is the degree-4 part after translating Psi_2 to zero.

This script does that numerically (float) first; s21 redoes it in exact
rational arithmetic.
"""
import numpy as np
import sys
from ext8 import (DIM, DEG, PAIRS, make_Phi, iota_xi, wedge, wedge_i, iota_i,
                  two_form, grade_vec, exp_wedge_form, _fact, N_MODES)

np.set_printoptions(precision=4, suppress=True)


def exp_iota(z, a, nmax=6):
    """exp(C_xi) a, C_xi nilpotent."""
    out = a.copy()
    term = a.copy()
    for k in range(1, nmax + 1):
        term = iota_xi(z, term)
        if not np.any(term):
            break
        out = out + term / _fact(k)
    return out


def exp_wedge_by(Xfull, a):
    """exp(X ^ .) a  for X in Lambda^2 (full array)."""
    out = a.copy()
    term = a.copy()
    for k in range(1, 5):
        term = wedge(Xfull, term)
        if not np.any(term):
            break
        out = out + term / _fact(k)
    return out


def normalise(Psi):
    """scale so Psi_0 = 1 then translate so Psi_2 = 0.  Returns (Psi~, ok)."""
    if abs(Psi[0]) < 1e-13:
        return None, False
    Psi = Psi / Psi[0]
    # degree-2 part as a Lambda^2 element
    X = np.zeros(DIM, dtype=complex)
    for S in DEG[2]:
        X[S] = -Psi[S]
    return exp_wedge_by(X, Psi), True


def gl_stab_matrix(Omega4):
    """(70 x 64) matrix of  g |-> g.Omega  for g in gl(8), Omega in Lambda^4."""
    cols = []
    for p in range(N_MODES):
        for q in range(N_MODES):
            v = wedge_i(p, iota_i(q, Omega4))
            cols.append(grade_vec(v, 4))
    return np.array(cols).T


def wedge2_jacobian_rank(Zf, Zpf):
    """rank of  (u,v) -> u^Z' + Z^v  : Lambda^2 x Lambda^2 -> Lambda^4."""
    cols = []
    for t, (i, j) in enumerate(PAIRS):
        u = np.zeros(DIM, dtype=complex)
        u[(1 << i) | (1 << j)] = 1
        cols.append(grade_vec(wedge(u, Zpf), 4))
    for t, (i, j) in enumerate(PAIRS):
        v = np.zeros(DIM, dtype=complex)
        v[(1 << i) | (1 << j)] = 1
        cols.append(grade_vec(wedge(Zf, v), 4))
    return np.linalg.matrix_rank(np.array(cols).T, tol=1e-9)


def main():
    rng = np.random.default_rng(20260731)
    Phi = make_Phi()

    print("=" * 74)
    print("PART 0.  dim W  (W = { Z ^ Z' } subset Lambda^4 C^8)")
    print("=" * 74)
    r = []
    for _ in range(5):
        z = rng.normal(size=28) + 1j * rng.normal(size=28)
        zp = rng.normal(size=28) + 1j * rng.normal(size=28)
        r.append(wedge2_jacobian_rank(two_form(z), two_form(zp)))
    print("   rank of the differential of (Z,Z') -> Z^Z' at 5 random points:", r)
    print("   (so dim W >= max = %d; and dim W <= 56 - 1 = 55 because the fibre" % max(r))
    print("    always contains the 1-dimensional orbit (Z,Z') -> (lZ, Z'/l).)")
    print("   => dim W = 55, codim 15 in Lambda^4 C^8 (dim 70).")

    print()
    print("=" * 74)
    print("PART 1.  gl(8)-stabiliser dimensions -- calibration")
    print("=" * 74)
    T = np.zeros(DIM, dtype=complex)
    T[0b00001111] = 1
    T[0b11110000] = 1
    M = gl_stab_matrix(T)
    print("   Omega = T = e_A + e_B :   rank = %2d, dim stab = %2d" %
          (np.linalg.matrix_rank(M, tol=1e-9), 64 - np.linalg.matrix_rank(M, tol=1e-9)))
    for _ in range(3):
        w = rng.normal(size=len(DEG[4])) + 1j * rng.normal(size=len(DEG[4]))
        Om = np.zeros(DIM, dtype=complex)
        for a, S in enumerate(DEG[4]):
            Om[S] = w[a]
        M = gl_stab_matrix(Om)
        rk = np.linalg.matrix_rank(M, tol=1e-9)
        print("   Omega random in Lambda^4     :   rank = %2d, dim stab = %2d" % (rk, 64 - rk))
    z = rng.normal(size=28) + 1j * rng.normal(size=28)
    zp = rng.normal(size=28) + 1j * rng.normal(size=28)
    Om = wedge(two_form(z), two_form(zp))
    M = gl_stab_matrix(Om)
    rk = np.linalg.matrix_rank(M, tol=1e-9)
    print("   Omega = Z^Z' random in W     :   rank = %2d, dim stab = %2d  <-- must be >= 9" %
          (rk, 64 - rk))

    print()
    print("=" * 74)
    print("PART 2.  Psi = exp(C_xi) Phi  for random integer xi")
    print("=" * 74)
    best = None
    for trial in range(12):
        z = rng.integers(-2, 3, size=28).astype(float)
        Psi = exp_iota(z, Phi)
        Pt, ok = normalise(Psi)
        if not ok:
            print("   trial %2d: Psi_0 = 0, skipped" % trial)
            continue
        Om = np.zeros(DIM, dtype=complex)
        for S in DEG[4]:
            Om[S] = Pt[S]
        M = gl_stab_matrix(Om)
        rk = np.linalg.matrix_rank(M, tol=1e-8)
        print("   trial %2d: Psi_0 = %+.4g,  rank = %2d, dim stab_gl8(Omega) = %2d %s"
              % (trial, Psi[0].real, rk, 64 - rk, "  <== NOT in W" if 64 - rk <= 8 else ""))
        if best is None or 64 - rk < best[0]:
            best = (64 - rk, z.copy())
    print()
    if best is not None:
        print("   best: dim stab =", best[0])
        print("   xi =", best[1].astype(int).tolist())
    return best


if __name__ == "__main__":
    main()
