"""STEP 14 -- verification of the two new analytic ingredients of final.md.

(A) KERNEL POLYNOMIAL (Theorem 9 of final.md).  For v != 0 the kernel of the
    alternating form D_v(b,c) = D(v,b,c) is exactly the root space of the
    LINEARISED polynomial

      Phi_v(b) = v^2 b + (v + v^8) b^2 + (v^2 + v^16) b^8 + v^8 b^16 ,

    whose 2-degree is 2^4; hence dim ker D_v <= 4 and rank D_v >= s-4
    (>= s-3 for odd s, the rank of an alternating form being even).
    Checks: (i) z(a,b)^4 = Phi_a(b) identically; (ii) ker D_v = roots of Phi_v;
    (iii) the rank spectrum of D_. for every nonzero v.

(B) MOD-2 THEOREM (Theorem 6 of final.md).  For every self-dual basis,
    N_CCZ = s (mod 2), because N_CCZ = s + R (mod 2) with
    R = sum_i tr(alpha_i^5) = trace of the F_2-linear operator x -> x^4, = 0
    for s >= 3.  Checks: R = 0 and N_CCZ = s (mod 2) on random self-dual bases,
    and the equivalent statement N_Z + N_CZ = 0 (mod 2).

Run: python3 step14_kernel_poly.py [smax_A] [smax_B]
"""
import sys, random
from gf import GF2m, trilinear_D, n_ccz, n_cz, n_z, is_self_dual


def dual_basis(F):
    """d_i with tr(d_i e_j) = delta_ij, e_j = 1<<j."""
    s = F.s
    M = [0] * s
    Tag = [0] * s
    for i in range(s):
        r = 0
        for j in range(s):
            r |= F.tr[F.mul(1 << i, 1 << j)] << j
        M[i] = r
        Tag[i] = 1 << i
    for c in range(s):
        p = next(r for r in range(c, s) if (M[r] >> c) & 1)
        M[c], M[p] = M[p], M[c]
        Tag[c], Tag[p] = Tag[p], Tag[c]
        for r in range(s):
            if r != c and (M[r] >> c) & 1:
                M[r] ^= M[c]
                Tag[r] ^= Tag[c]
    return Tag


def zval(F, DUAL, a, b):
    z = 0
    for i in range(F.s):
        if trilinear_D(F, a, b, 1 << i):
            z ^= DUAL[i]
    return z


def phi(F, v, b):
    p, m = F.pow, F.mul
    return (m(p(v, 2), b) ^ m(v ^ p(v, 8), p(b, 2))
            ^ m(p(v, 2) ^ p(v, 16), p(b, 8)) ^ m(p(v, 8), p(b, 16)))


def rank_and_kernel(F, v):
    s = F.s
    rows = []
    for j in range(s):
        r = 0
        for k in range(s):
            r |= trilinear_D(F, v, 1 << j, 1 << k) << k
        rows.append(r)
    piv = []
    for r in rows:
        for p in piv:
            r = min(r, r ^ p)
        if r:
            piv.append(r)
    return len(piv)


def random_self_dual(F, rng):
    s, q = F.s, F.q
    ok_x = [x for x in range(1, q) if F.tr[F.mul(x, x)] == 1]
    while True:
        basis = []
        good = True
        for _ in range(s):
            cand = [x for x in ok_x if all(F.tr[F.mul(x, y)] == 0 for y in basis)]
            if not cand:
                good = False
                break
            basis.append(rng.choice(cand))
        if good and is_self_dual(F, basis):
            return basis


def main():
    smaxA = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    smaxB = int(sys.argv[2]) if len(sys.argv) > 2 else 13
    rng = random.Random(20260801)

    print("== (A) kernel polynomial, rank spectrum, bound rank >= s-4 ==")
    print("  s | z^4=Phi mismatches | rank spectrum of D_v | min rank | s-4 | ker=roots?")
    for s in range(3, smaxA + 1):
        F = GF2m(s)
        DUAL = dual_basis(F)
        bad = 0
        for _ in range(300):
            a = rng.randrange(1, F.q)
            b = rng.randrange(1, F.q)
            if F.pow(zval(F, DUAL, a, b), 4) != phi(F, a, b):
                bad += 1
        spec = {}
        for v in range(1, F.q):
            r = rank_and_kernel(F, v)
            spec[r] = spec.get(r, 0) + 1
        # kernel = root space of Phi, checked on a random sample of v
        kok = True
        for v in rng.sample(range(1, F.q), min(30, F.q - 1)):
            roots = sum(1 for b in range(F.q) if phi(F, v, b) == 0)
            if roots != 1 << (s - rank_and_kernel(F, v)):
                kok = False
        print(f"  {s:2d} | {bad:3d} | {dict(sorted(spec.items()))} | "
              f"{min(spec)} | {s-4} | {kok}")

    print()
    print("== (B) N_CCZ = s (mod 2) for self-dual bases; R = sum tr(a_i^5) ==")
    print("  s | #bases | R | N_CCZ mod 2 | s mod 2 | (N_Z+N_CZ) mod 2")
    for s in range(2, smaxB + 1):
        F = GF2m(s)
        nb = 40 if s <= 10 else 10
        Rs, mods, zcz = set(), set(), set()
        for _ in range(nb):
            B = random_self_dual(F, rng)
            R = 0
            for a in B:
                R ^= F.tr[F.pow(a, 5)]
            Rs.add(R)
            mods.add(n_ccz(F, B) % 2)
            zcz.add((n_z(F, B) + n_cz(F, B)) % 2)
        print(f"  {s:2d} | {nb:5d} | {sorted(Rs)} | {sorted(mods)} | {s % 2} | {sorted(zcz)}")


if __name__ == "__main__":
    main()
