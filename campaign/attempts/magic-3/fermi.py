"""
fermi.py -- shared framework for the magic-3 audition.

Conventions (verified against arXiv:2307.12654, Cudby-Strelchuk):

  * n modes, Fock space = exterior algebra Lambda^bullet(C^n), basis e_x for
    x subset of [n] (written as a bitmask int, bit k-1 = mode k).
  * Jordan-Wigner: the paper's computational basis state |x> (x an n-bit
    integer, MSB = qubit 1) corresponds to e_{supp(x)} with coefficient +1,
    where the wedge factors are in increasing mode order.
  * Majorana operators
        c_{2k-1} = (prod_{i<k} Z_i) X_k ,  c_{2k} = (prod_{i<k} Z_i) Y_k
    act as   c_{2k-1} e_x = (-1)^{|x_{<k}|} e_{x xor e_k},
             c_{2k}   e_x = i (-1)^{|x_{<k}|} (-1)^{x_k} e_{x xor e_k}.
  * A state |psi> = sum_x a_x e_x is fermionic-Gaussian iff
        Lambda |psi>|psi> = sum_k (c_k tensor c_k) |psi>|psi> = 0.
  * Even Gaussian states with a_empty != 0 are exactly
        exp_wedge(N) := sum_k N^{wedge k}/k!,  N in Lambda^2 C^n,
    with amplitudes a_x = Pf(N[x]).  (Verified below.)

All seeds are fixed.
"""
import numpy as np
import itertools

# ---------------------------------------------------------------- bit helpers
def popcount(x):
    return bin(x).count('1')

def bits_below(x, k):
    """number of set bits of x at modes 1..k-1  (mode k <-> bit k-1)"""
    return popcount(x & ((1 << (k - 1)) - 1))

def subsets_of_size(n, k):
    return [sum(1 << (i - 1) for i in c) for c in itertools.combinations(range(1, n + 1), k)]

# ------------------------------------------------------------ Majoranas (JW)
def majorana(n, j):
    """2n x ... returns the 2^n x 2^n matrix of c_j, j = 1..2n, in basis e_x
    ordered by integer x."""
    D = 1 << n
    M = np.zeros((D, D), dtype=complex)
    k = (j + 1) // 2          # mode index
    odd = (j % 2 == 1)
    for x in range(D):
        s = (-1) ** bits_below(x, k)
        y = x ^ (1 << (k - 1))
        if odd:
            M[y, x] = s
        else:
            xk = (x >> (k - 1)) & 1
            M[y, x] = 1j * s * ((-1) ** xk)
    return M

def lambda_test(n, psi):
    """returns  sum_k (c_k ⊗ c_k) |psi>|psi>  as a vector of length 4^n."""
    D = 1 << n
    out = np.zeros((D, D), dtype=complex)
    for j in range(1, 2 * n + 1):
        w = majorana(n, j) @ psi
        out += np.outer(w, w)
    return out.reshape(D * D)

# ------------------------------------------------------ exterior algebra ops
def pfaffian(A):
    """Pfaffian of an even-dimensional antisymmetric matrix (recursive expansion)."""
    n = A.shape[0]
    if n == 0:
        return 1.0 + 0j
    if n % 2 == 1:
        return 0.0 + 0j
    if n == 2:
        return A[0, 1]
    tot = 0.0 + 0j
    idx = list(range(1, n))
    for jj, j in enumerate(idx):
        rest = [t for t in idx if t != j]
        sub = A[np.ix_(rest, rest)]
        tot += ((-1) ** jj) * A[0, j] * pfaffian(sub)
    return tot

def exp_wedge(N, n):
    """N: n x n antisymmetric complex matrix (a 2-form).  Returns the 2^n vector
    of amplitudes a_x = Pf(N[x]) (0 for odd |x|)."""
    D = 1 << n
    v = np.zeros(D, dtype=complex)
    for x in range(D):
        if popcount(x) % 2:
            continue
        idx = [i for i in range(n) if (x >> i) & 1]
        if not idx:
            v[x] = 1.0
        else:
            v[x] = pfaffian(N[np.ix_(idx, idx)])
    return v

def wedge4(Z, Zp, n=8):
    """(Z ^ Z')_{ijkl} for i<j<k<l, as a dict/array indexed by the 4-subsets.
    Z, Zp are n x n antisymmetric matrices."""
    subs = subsets_of_size(n, 4)
    out = np.zeros(len(subs), dtype=complex)
    for t, x in enumerate(subs):
        i, j, k, l = [q for q in range(n) if (x >> q) & 1]
        out[t] = (Z[i, j] * Zp[k, l] - Z[i, k] * Zp[j, l] + Z[i, l] * Zp[j, k]
                  + Zp[i, j] * Z[k, l] - Zp[i, k] * Z[j, l] + Zp[i, l] * Z[j, k])
    return out

def wedge_pow(Z, p, n=8):
    """components of Z^{wedge p} on the 2p-subsets: (Z^{^p})_x = p! * Pf(Z[x])."""
    import math
    subs = subsets_of_size(n, 2 * p)
    out = np.zeros(len(subs), dtype=complex)
    for t, x in enumerate(subs):
        idx = [q for q in range(n) if (x >> q) & 1]
        out[t] = math.factorial(p) * pfaffian(Z[np.ix_(idx, idx)])
    return out

# -------------------------------------------------------------- the states
def state_M():
    """|M> = (|0000> + |1111>)/sqrt2 on 4 modes, in the e_x basis."""
    v = np.zeros(16, dtype=complex)
    v[0] = 1 / np.sqrt(2)
    v[15] = 1 / np.sqrt(2)
    return v

def state_MM():
    """|M> ⊗ |M> on 8 modes (unnormalised convention a_empty = 1 used elsewhere)."""
    v = np.zeros(256, dtype=complex)
    for x in (0b00000000, 0b00001111, 0b11110000, 0b11111111):
        v[x] = 0.5
    return v

def PHI():
    """Phi = 1 + e_{1234} + e_{5678} + e_{12345678}, normalised so a_empty = 1.
    NB mode k <-> bit k-1, so {1,2,3,4} = 0b00001111 = 15."""
    v = np.zeros(256, dtype=complex)
    for x in (0, 15, 240, 255):
        v[x] = 1.0
    return v

# ---------------------------------------------------------- even-sector maps
def even_indices(n):
    return [x for x in range(1 << n) if popcount(x) % 2 == 0]
