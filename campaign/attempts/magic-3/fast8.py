"""fast8.py -- vectorised exterior-algebra machinery for n = 8 modes.

exp_wedge_vec(z)_x = Pf(N[x]) where N is the 2-form with coordinates z on the
28 pairs, computed from precomputed perfect matchings, fully vectorised.
"""
import numpy as np
from fermi import subsets_of_size, popcount

n = 8
PAIRS = [(i, j) for i in range(n) for j in range(i + 1, n)]
PIDX = {p: t for t, p in enumerate(PAIRS)}
EVEN = [x for x in range(256) if popcount(x) % 2 == 0]   # 128, ordered by int
EIDX = {x: i for i, x in enumerate(EVEN)}

def matchings(lst):
    if not lst:
        yield [], 1
        return
    a = lst[0]
    for k in range(1, len(lst)):
        b = lst[k]
        rest = lst[1:k] + lst[k + 1:]
        sgn = (-1) ** (k - 1)
        for m, s in matchings(rest):
            yield [(a, b)] + m, sgn * s

# ---- group even subsets by half-size k = |x|/2 ----
SUBS = {k: subsets_of_size(n, 2 * k) for k in range(1, 5)}
POS = {k: np.array([EIDX[x] for x in SUBS[k]]) for k in SUBS}
IDXA, SGNA = {}, {}
for k in SUBS:
    rows_i, rows_s = [], []
    for x in SUBS[k]:
        idx = [q for q in range(n) if (x >> q) & 1]
        ii, ss = [], []
        for m, s in matchings(idx):
            ii.append([PIDX[p] for p in m]); ss.append(s)
        rows_i.append(ii); rows_s.append(ss)
    IDXA[k] = np.array(rows_i)                      # (nsub, nterm, k)
    SGNA[k] = np.array(rows_s, dtype=float)         # (nsub, nterm)
POS0 = EIDX[0]

def exp_wedge_vec(z):
    """z: (28,) complex.  -> (128,) amplitudes on EVEN, a_empty = 1."""
    out = np.empty(128, dtype=complex)
    out[POS0] = 1.0
    for k in (1, 2, 3, 4):
        vals = z[IDXA[k]]                     # (nsub, nterm, k)
        prod = np.prod(vals, axis=2)          # (nsub, nterm)
        out[POS[k]] = np.einsum('ij,ij->i', SGNA[k], prod)
    return out

def pf_sub(z, mask):
    """Pf of the principal submatrix indexed by the bitmask `mask` (even size)."""
    k = popcount(mask) // 2
    if k == 0:
        return 1.0 + 0j
    r = SUBS[k].index(mask)
    return np.dot(SGNA[k][r], np.prod(z[IDXA[k][r]], axis=1))

# Phi in the EVEN ordering, a_empty = 1
PHI_E = np.zeros(128, dtype=complex)
for x in (0, 15, 240, 255):
    PHI_E[EIDX[x]] = 1.0

# index sets for the graded pieces
DEG = {k: POS[k] for k in POS}

# ---------------- wedge tensor:  (Z ^ Z')_r = sum_{c,d} WT[r,c,d] z_c z'_d ----
SUBS4L = SUBS[2]                       # the 70 four-subsets, same order as POS[2]
I4 = {x: i for i, x in enumerate(SUBS4L)}
WT = np.zeros((70, 28, 28))
for r, x in enumerate(SUBS4L):
    i, j, k, l = [q for q in range(n) if (x >> q) & 1]
    for (p1, p2, sg) in (((i, j), (k, l), 1), ((i, k), (j, l), -1), ((i, l), (j, k), 1)):
        a, b = PIDX[p1], PIDX[p2]
        WT[r, a, b] += sg
        WT[r, b, a] += sg
WTc = WT.astype(complex)

def wedge_ZZ(z, zp):
    return np.einsum('rcd,c,d->r', WTc, z, zp)

def LZ(z):
    """70 x 28 matrix of  u |-> Z ^ u."""
    return np.einsum('rcd,c->rd', WTc, z)

T4 = np.zeros(70, dtype=complex)
T4[I4[0b00001111]] = 1.0
T4[I4[0b11110000]] = 1.0

# ---- Lambda^6: (Z ^ Z' ^ Z'')_r for the 28 six-subsets -------------------
SUBS6L = SUBS[3]
I6 = {x: i for i, x in enumerate(SUBS6L)}
import itertools as _it
W6 = np.zeros((28, 28, 28, 28))
for r, x in enumerate(SUBS6L):
    idx = [q for q in range(n) if (x >> q) & 1]
    for m, s in matchings(idx):
        a, b, c = [PIDX[p] for p in m]
        for perm in _it.permutations((a, b, c)):
            W6[r, perm[0], perm[1], perm[2]] += s
W6c = W6.astype(complex)

def wedge3(z1, z2, z3):
    return np.einsum('rabc,a,b,c->r', W6c, z1, z2, z3)
