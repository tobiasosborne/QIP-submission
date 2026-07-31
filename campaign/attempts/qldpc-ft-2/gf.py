"""Shared GF(2^s) utilities for the qldpc-ft-2 audition.

Field: F_2[a]/(p(a)) with p the Conway-free choice matching arXiv:2408.07764,
which uses alpha^10 = 1 + alpha^3, i.e. p(x) = x^10 + x^3 + 1.

Elements are python ints; bit i = coefficient of a^i.
"""
import itertools

# default primitive polynomials x^s + ... (as int bitmasks of degree s)
DEFAULT_POLY = {
    2: 0b111,           # x^2+x+1
    3: 0b1011,          # x^3+x+1
    4: 0b10011,         # x^4+x+1
    5: 0b100101,        # x^5+x^2+1
    6: 0b1000011,       # x^6+x+1
    7: 0b10000011,      # x^7+x+1
    8: 0b100011011,     # x^8+x^4+x^3+x+1
    9: 0b1000010001,    # x^9+x^4+1
    10: 0b10000001001,  # x^10+x^3+1  (matches the paper: alpha^10 = 1 + alpha^3)
    11: 0b100000000101, # x^11+x^2+1
    12: 0b1000001010011,# x^12+x^6+x^4+x+1
    13: 0b10000000011011, # x^13+x^4+x^3+x+1
    14: 0b100000000100001, # x^14+x^5+1   (certified irreducible, step17)
}


class GF2m:
    def __init__(self, s, poly=None):
        self.s = s
        self.q = 1 << s
        self.poly = poly if poly is not None else DEFAULT_POLY[s]
        assert self.poly >> s == 1
        self._build()

    def mul(self, a, b):
        s, poly = self.s, self.poly
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> s & 1:
                a ^= poly
        return r

    def pow(self, a, n):
        r = 1
        while n:
            if n & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            n >>= 1
        return r

    def _build(self):
        q = self.q
        # trace table
        self.tr = [0] * q
        for x in range(q):
            t = 0
            y = x
            for _ in range(self.s):
                t ^= y
                y = self.mul(y, y)
            # t must lie in F_2 (i.e. be 0 or 1)
            assert t in (0, 1), (x, t)
            self.tr[x] = t
        # f(x) = tr(x^7)
        self.f7 = [self.tr[self.pow(x, 7)] for x in range(q)]

    def is_irreducible_check(self):
        """the polynomial is irreducible iff every nonzero elt is invertible;
        cheap surrogate: x has multiplicative order dividing q-1 and the map
        y -> x*y is a bijection for every nonzero x."""
        q = self.q
        for a in range(1, q):
            seen = set(self.mul(a, b) for b in range(q))
            if len(seen) != q:
                return False
        return True


def trilinear_D(F, a, b, c):
    """third-order Moebius/ANF coefficient of f7 at the triple (a,b,c):
       D(a,b,c) = sum_{S subseteq {a,b,c}} f7(sum S)."""
    f = F.f7
    return (f[a ^ b ^ c] ^ f[a ^ b] ^ f[a ^ c] ^ f[b ^ c] ^ f[a] ^ f[b] ^ f[c])


def n_ccz(F, basis):
    """number of degree-3 ANF monomials of f7 expressed in the given basis."""
    n = 0
    for i, j, k in itertools.combinations(range(len(basis)), 3):
        n ^= 0
        n += trilinear_D(F, basis[i], basis[j], basis[k])
    return n


def n_cz(F, basis):
    f = F.f7
    n = 0
    for i, j in itertools.combinations(range(len(basis)), 2):
        a, b = basis[i], basis[j]
        n += f[a ^ b] ^ f[a] ^ f[b]
    return n


def n_z(F, basis):
    return sum(F.f7[a] for a in basis)


def is_self_dual(F, basis):
    s = F.s
    if len(basis) != s:
        return False
    for i in range(s):
        for j in range(s):
            want = 1 if i == j else 0
            if F.tr[F.mul(basis[i], basis[j])] != want:
                return False
    return True
