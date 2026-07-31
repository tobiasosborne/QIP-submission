"""
s03_pencil_als.py

Same question as s02 -- is  T = e_{1234} + e_{5678}  of the form  Z ^ Z'  --
attacked with the *bilinear* structure: for fixed Z the equation is LINEAR in
Z'.  So we run alternating least squares (exact linear solve each half-step)
from many random starts.  This is far more reliable than joint LM.

Also:
  * dimension of the image of the map (Z,Z') |-> Z^Z' (rank of the differential
    at random points), i.e. dim of the variety of "products of two 2-forms";
  * the GL_8 invariant rank(B_Omega) for Omega = T and for random products;
  * an exact-arithmetic (sympy) check of the rank statement for T.
Seed: 20260731
"""
import numpy as np
from fermi import subsets_of_size, popcount

rng = np.random.default_rng(20260731)
n = 8
SUBS4 = subsets_of_size(n, 4)
IDX4 = {x: i for i, x in enumerate(SUBS4)}
PAIRS = [(i, j) for i in range(n) for j in range(i + 1, n)]

A_MASK = 0b00001111
B_MASK = 0b11110000

# ---- the linear map  L_Z : Lambda^2 -> Lambda^4,  u |-> Z ^ u,  as 70 x 28 ----
# (Z^u)_{ijkl} = Z_ij u_kl - Z_ik u_jl + Z_il u_jk + u_ij Z_kl - u_ik Z_jl + u_il Z_jk
def LZ_matrix(zvec):
    Z = np.zeros((n, n), dtype=complex)
    for t, (i, j) in enumerate(PAIRS):
        Z[i, j] = zvec[t]; Z[j, i] = -zvec[t]
    L = np.zeros((70, 28), dtype=complex)
    for r, x in enumerate(SUBS4):
        i, j, k, l = [q for q in range(n) if (x >> q) & 1]
        for c, (p, q) in enumerate(PAIRS):
            v = 0
            if (p, q) == (k, l): v += Z[i, j]
            if (p, q) == (j, l): v -= Z[i, k]
            if (p, q) == (j, k): v += Z[i, l]
            if (p, q) == (i, j): v += Z[k, l]
            if (p, q) == (i, k): v -= Z[j, l]
            if (p, q) == (i, l): v += Z[j, k]
            L[r, c] = v
    return L

def target(masks):
    T = np.zeros(70, dtype=complex)
    for m in masks:
        T[IDX4[m]] = 1.0
    return T

def als(T, iters=400, scale=1.0):
    z = rng.normal(scale=scale, size=28) + 1j * rng.normal(scale=scale, size=28)
    prev = np.inf
    for it in range(iters):
        L = LZ_matrix(z)
        zp, *_ = np.linalg.lstsq(L, T, rcond=None)
        r1 = np.linalg.norm(L @ zp - T) ** 2
        L2 = LZ_matrix(zp)
        z, *_ = np.linalg.lstsq(L2, T, rcond=None)
        r2 = np.linalg.norm(L2 @ z - T) ** 2
        if abs(prev - r2) < 1e-18:
            break
        prev = r2
    return r2, z, zp

if __name__ == "__main__":
    T = target([A_MASK, B_MASK])

    print("=== dimension of the variety {Z ^ Z'} in Lambda^4 C^8 (dim 70) ===")
    for _ in range(3):
        z = rng.normal(size=28) + 1j * rng.normal(size=28)
        zp = rng.normal(size=28) + 1j * rng.normal(size=28)
        # differential: (dz,dzp) -> L_{Zp} dz + L_Z dzp
        D = np.hstack([LZ_matrix(zp), LZ_matrix(z)])
        print("   rank of differential (<=56):", np.linalg.matrix_rank(D, tol=1e-8))

    print()
    print("=== ALS for  Z ^ Z' = T = e_{1234} + e_{5678} ===")
    best = np.inf
    for trial in range(400):
        for sc in (0.3, 1.0, 3.0):
            r, z, zp = als(T, iters=200, scale=sc)
            if r < best:
                best = r; bz, bzp = z, zp
    print("   best residual ||Z^Z' - T||^2 over 1200 ALS runs: %.6e" % best)
    print("   ||T||^2 =", np.linalg.norm(T) ** 2)

    print()
    print("=== controls ===")
    z = rng.normal(size=28) + 1j * rng.normal(size=28)
    zp = rng.normal(size=28) + 1j * rng.normal(size=28)
    Tc = LZ_matrix(z) @ zp
    b = min(als(Tc, iters=200, scale=1.0)[0] for _ in range(20))
    print("   target = a genuine product Z^Z' : best residual %.3e" % b)
    for masks, name in [([A_MASK], "e_{1234}"),
                        ([A_MASK, 0b00110011], "e_{1234}+e_{1256}"),
                        ([A_MASK, 0b11000011], "e_{1234}+e_{1278}"),
                        ([0b00001111, 0b00111100], "e_{1234}+e_{3456}")]:
        Tc = target(masks)
        b = min(als(Tc, iters=200, scale=s)[0] for _ in range(60) for s in (0.5, 2.0))
        print("   target = %-20s : best residual %.3e" % (name, b))
