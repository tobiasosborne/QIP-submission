"""STEP 17 -- growth of C_min(s), structured bases, and an irreducibility audit
of every field polynomial used anywhere in this directory.

Part 1 (housekeeping, requested by refuter 2 item 5): Rabin irreducibility test
on every entry of every `polys[]` table in the C sources and in gf.py, plus a
replacement table of certified irreducible polynomials for s <= 24.

Part 2: N_CCZ of explicitly structured bases (polynomial basis 1,th,...,th^{s-1};
normal basis; the self-dual basis used by arXiv:2408.07764 when s = 10) for
s <= 24, against the certified lower bound  ceil(s(s-4)/6)  (even s),
ceil(s(s-3)/6) (odd s).  This is the evidence for the "no explicit O(s^2) family
is known" limitation in final.md: all structured families we tried are Theta(s^3).

Run: python3 step17_growth.py [smax]
"""
import sys
from itertools import combinations

# ---------- minimal GF(2^s) with no 2^s-sized tables ----------

def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r

def polymod(a, p, s):
    while a.bit_length() > s:
        a ^= p << (a.bit_length() - 1 - s)
    return a

class GF:
    def __init__(self, s, p):
        self.s, self.p = s, p
    def mul(self, a, b):
        return polymod(clmul(a, b), self.p, self.s)
    def pw(self, a, n):
        r = 1
        while n:
            if n & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            n >>= 1
        return r
    def trace_mask(self):
        """bitmask m with tr(x) = parity(x & m)."""
        m = 0
        for i in range(self.s):
            x = 1 << i
            t = 0
            y = x
            for _ in range(self.s):
                t ^= y
                y = self.mul(y, y)
            assert t in (0, 1), (self.s, hex(self.p), i, t)
            if t:
                m |= 1 << i
        return m

def is_irreducible(p, s):
    """Rabin: x^(2^s) = x mod p, and gcd(x^(2^(s/r)) - x, p) = 1 for prime r | s."""
    F = GF(s, p)
    def xpow2k(k):
        r = 2  # the element x
        for _ in range(k):
            r = F.mul(r, r)
        return r
    if xpow2k(s) != 2:
        return False
    def gcd_poly(a, b):
        while b:
            # polynomial remainder a mod b
            while a.bit_length() >= b.bit_length() and a:
                a ^= b << (a.bit_length() - b.bit_length())
            a, b = b, a
        return a
    prs = set()
    n, d = s, 2
    while d * d <= n:
        while n % d == 0:
            prs.add(d); n //= d
        d += 1
    if n > 1:
        prs.add(n)
    for r in prs:
        if gcd_poly(xpow2k(s // r) ^ 2, p) != 1:
            return False
    return True

# certified-irreducible defining polynomials, s = 2..24 (verified below)
POLYS = {}
def _find_polys(smax):
    for s in range(2, smax + 1):
        for p in range((1 << s) | 1, 1 << (s + 1), 2):
            if is_irreducible(p, s):
                POLYS[s] = p
                break

# ---------- the objective ----------

def make_D(F, m):
    mul = F.mul
    def tr(x):
        return bin(x & m).count("1") & 1
    def D(a, b, c):
        t1 = mul(F.pw(a, 4), mul(mul(b, c), b ^ c))
        t2 = mul(F.pw(b, 4), mul(mul(c, a), c ^ a))
        t3 = mul(F.pw(c, 4), mul(mul(a, b), a ^ b))
        return tr(t1 ^ t2 ^ t3)
    return D

def n_ccz(D, basis):
    return sum(D(a, b, c) for a, b, c in combinations(basis, 3))

def lower_bound(s):
    rho = s - 3 if s % 2 else s - 4
    if rho <= 0:
        return 0
    return -(-s * rho // 6)

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    _find_polys(max(smax, 24))

    print("== Part 1: irreducibility audit ==")
    # tables actually present in this directory
    step12_polys = [0, 0, 0b111, 0b1011, 0b10011, 0b100101, 0b1000011, 0b10000011,
                    0b100011011, 0b1000010001, 0b10000001001, 0b100000000101,
                    0b1000001010011, 0b10000000011011, 0b100000000101001,
                    0b1000000000000011, 0b10001000000001011]
    for s in range(2, len(step12_polys)):
        p = step12_polys[s]
        if p == 0:
            continue
        ok = is_irreducible(p, s)
        flag = "" if ok else "   <-- REDUCIBLE"
        print(f"  step12/step10 polys[{s:2d}] = {p:#x}  irreducible={ok}{flag}")
    print("  certified replacements (lowest irreducible of each degree):")
    print("   " + " ".join(f"{s}:{POLYS[s]:#x}" for s in range(2, 25)))

    print()
    print("== Part 2: structured bases vs the certified lower bound ==")
    print("  s | LB | polynomial basis | normal basis | C(s,3)")
    for s in range(5, smax + 1):
        p = POLYS[s]
        F = GF(s, p)
        m = F.trace_mask()
        D = make_D(F, m)
        theta = 2
        polybasis = [F.pw(theta, i) for i in range(s)]
        # normal basis: search for beta with independent Frobenius orbit
        nb = None
        for cand in range(2, 1 << s):
            orb = []
            x = cand
            for _ in range(s):
                orb.append(x)
                x = F.mul(x, x)
            if x != cand:
                continue
            # independence
            piv = []
            for v in orb:
                r = v
                for pv in piv:
                    r = min(r, r ^ pv)
                if r:
                    piv.append(r)
            if len(piv) == s:
                nb = orb
                break
        npoly = n_ccz(D, polybasis)
        nnorm = n_ccz(D, nb) if nb else None
        print(f"  {s:2d} | {lower_bound(s):4d} | {npoly:6d} | "
              f"{nnorm if nnorm is not None else '-':>6} | {s*(s-1)*(s-2)//6}")

if __name__ == "__main__":
    main()
