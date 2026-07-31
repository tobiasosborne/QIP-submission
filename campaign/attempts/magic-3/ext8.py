"""ext8.py -- full exterior algebra on 8 modes (Lambda^* C^8, dim 256),
with the so(16) spinor action, written so that it works with *exact*
Fraction/sympy entries as well as with numpy complex.

Basis convention: a subset S of {0,...,7} is stored as a bitmask; the basis
vector e_S is e_{i_1}^...^e_{i_k} with i_1 < ... < i_k.
A general element is a length-256 array (numpy, dtype complex or object).

so(16) acts on Lambda^* C^8 = spinor space by
    Lambda^2 V   :  X ^ .            (creation-creation, a^dag a^dag)
    gl(V)        :  E_ab -> e_a ^ iota_b   (a^dag_a a_b)
    Lambda^2 V^* :  iota_xi          (annihilation-annihilation, a a)
"""
import numpy as np
import itertools

N_MODES = 8
DIM = 1 << N_MODES


def popcount(x):
    return bin(x).count('1')


PC = [popcount(x) for x in range(DIM)]
EVEN_MASKS = [x for x in range(DIM) if PC[x] % 2 == 0]
DEG = {k: [x for x in range(DIM) if PC[x] == k] for k in range(N_MODES + 1)}


def _sign_merge(S, T):
    """sign of e_S ^ e_T  (0 if overlapping)."""
    if S & T:
        return 0
    sgn = 1
    # count inversions: for each bit t in T, number of bits in S greater than t
    for t in range(N_MODES):
        if (T >> t) & 1:
            # bits of S strictly greater than t must hop over
            hi = S >> (t + 1)
            sgn *= (-1) ** popcount(hi)
    return sgn


# precomputed wedge sign table for basis elements
WSIGN = np.zeros((DIM, DIM), dtype=np.int8)
for S in range(DIM):
    for T in range(DIM):
        WSIGN[S, T] = _sign_merge(S, T)


def wedge(a, b):
    """wedge of two full elements (length-256 arrays)."""
    out = np.zeros(DIM, dtype=a.dtype if a.dtype == object else np.result_type(a, b))
    for S in np.nonzero(a)[0]:
        aS = a[S]
        if aS == 0:
            continue
        for T in np.nonzero(b)[0]:
            s = WSIGN[S, T]
            if s:
                out[S | T] += s * aS * b[T]
    return out


def basis(S, dtype=complex):
    v = np.zeros(DIM, dtype=dtype)
    v[S] = 1
    return v


def iota_i(i, a):
    """contraction with e_i^*  (an antiderivation)."""
    out = np.zeros_like(a)
    bit = 1 << i
    for S in np.nonzero(a)[0]:
        if S & bit:
            sgn = (-1) ** popcount(S & (bit - 1))
            out[S ^ bit] += sgn * a[S]
    return out


def wedge_i(i, a):
    """e_i ^ a."""
    out = np.zeros_like(a)
    bit = 1 << i
    for S in np.nonzero(a)[0]:
        if not (S & bit):
            sgn = (-1) ** popcount(S & (bit - 1))
            out[S | bit] += sgn * a[S]
    return out


PAIRS = [(i, j) for i in range(N_MODES) for j in range(i + 1, N_MODES)]
PIDX = {p: t for t, p in enumerate(PAIRS)}


def two_form(z, dtype=complex):
    """z: length-28 coefficients on PAIRS -> element of Lambda^2."""
    v = np.zeros(DIM, dtype=dtype)
    for t, (i, j) in enumerate(PAIRS):
        v[(1 << i) | (1 << j)] += z[t]
    return v


def iota_xi(z, a):
    """C_xi = sum_{i<j} z_ij  iota_i iota_j    (an element of so(16))."""
    out = np.zeros_like(a)
    for t, (i, j) in enumerate(PAIRS):
        if z[t] == 0:
            continue
        out = out + z[t] * iota_i(i, iota_i(j, a))
    return out


def gl_action(g, a):
    """g in gl(8) (8x8) acting as a derivation on Lambda^*."""
    out = np.zeros_like(a)
    for p in range(N_MODES):
        for q in range(N_MODES):
            if g[p][q] == 0:
                continue
            out = out + g[p][q] * wedge_i(p, iota_i(q, a))
    return out


def exp_nilpotent(op, a, nmax=12):
    """exp(op) applied to a, for a nilpotent op given as a callable."""
    term = a
    out = a.copy()
    for k in range(1, nmax + 1):
        term = op(term)
        if not np.any(term):
            break
        out = out + term / k if a.dtype != object else out + term * (1.0 / k)
        if a.dtype == object:
            pass
    return out


def exp_op(op, a, nmax=12, one=None):
    """exp(op)a computed exactly: sum_k op^k a / k!  (op nilpotent)."""
    from fractions import Fraction
    out = a.copy()
    term = a.copy()
    for k in range(1, nmax + 1):
        term = op(term)
        if not np.any(term):
            break
        if a.dtype == object:
            out = out + term * Fraction(1, np.math.factorial(k)) if False else out + np.array(
                [t / _fact(k) for t in term], dtype=object)
        else:
            out = out + term / _fact(k)
    return out


_FACT = [1]
for _k in range(1, 25):
    _FACT.append(_FACT[-1] * _k)


def _fact(k):
    return _FACT[k]


def exp_wedge_form(N):
    """exp^wedge(N) for N a full Lambda^2 element (length-256)."""
    out = np.zeros(DIM, dtype=N.dtype)
    out[0] = 1
    term = np.zeros(DIM, dtype=N.dtype)
    term[0] = 1
    for k in range(1, 5):
        term = wedge(term, N)
        out = out + term / _fact(k) if N.dtype != object else out + np.array(
            [t / _fact(k) for t in term], dtype=object)
    return out


def grade(a, k):
    """the degree-k part, as a full length-256 array."""
    out = np.zeros_like(a)
    for S in DEG[k]:
        out[S] = a[S]
    return out


def grade_vec(a, k):
    """the degree-k part as a vector in the ordered basis DEG[k]."""
    return np.array([a[S] for S in DEG[k]])


# ---------------------------------------------------------------- Phi
def make_Phi(dtype=complex):
    A = 0b00001111
    B = 0b11110000
    v = np.zeros(DIM, dtype=dtype)
    v[0] = 1
    v[A] = 1
    v[B] = 1
    v[A | B] = 1
    return v


MASK_A = 0b00001111
MASK_B = 0b11110000


# --------------------------------------------- gl(8) action on Lambda^4
def gl_matrix_on_deg(k, dtype=float):
    """the 64 matrices  E_ab  acting on Lambda^k, as a (dim_k, 64) 'columns' builder."""
    cols = []
    for p in range(N_MODES):
        for q in range(N_MODES):
            g = [[0] * N_MODES for _ in range(N_MODES)]
            g[p][q] = 1
            cols.append(g)
    return cols
