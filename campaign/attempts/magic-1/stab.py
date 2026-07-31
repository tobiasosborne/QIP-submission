"""
Enumeration of n-qubit stabilizer states as explicit complex vectors.

Parametrisation (Dehaene-De Moor / Van den Nest normal form):
  |s> = |K|^{-1/2} sum_{x in K} i^{ l . x }  (-1)^{ sum_{i<j} Q_ij x_i x_j } | B x + t >
where
  K = F_2^d  (coordinates w.r.t. a chosen basis B of a d-dim subspace of F_2^n),
  l in (Z_4)^d, Q strictly-upper-triangular over F_2, t a coset representative.

Count check: |Stab_n| = 2^n prod_{j=1}^n (2^j + 1):  6, 60, 1080, 36720 for n=1..4.
"""
import itertools
import numpy as np

# ---------------------------------------------------------------- subspaces

def all_subspaces(n):
    """Yield (d, basis) for every linear subspace of F_2^n, basis = list of ints
    in row-reduced echelon form (so each subspace appears exactly once)."""
    for d in range(n + 1):
        if d == 0:
            yield 0, []
            continue
        # choose pivot columns
        for pivots in itertools.combinations(range(n), d):
            free = [c for c in range(n) if c not in pivots]
            # for RREF: row i has 1 at pivots[i], 0 at other pivots,
            # arbitrary entries at free columns that are > pivots[i]
            slots = []
            for i in range(d):
                slots.append([c for c in free if c > pivots[i]])
            total = sum(len(s) for s in slots)
            for bits in itertools.product([0, 1], repeat=total):
                basis = []
                idx = 0
                for i in range(d):
                    v = 1 << (n - 1 - pivots[i])
                    for c in slots[i]:
                        if bits[idx]:
                            v |= 1 << (n - 1 - c)
                        idx += 1
                    basis.append(v)
                yield d, basis


def coset_reps(n, basis):
    """Representatives of F_2^n / span(basis)."""
    d = len(basis)
    span = set([0])
    for b in basis:
        span |= {s ^ b for s in span}
    reps = []
    seen = set()
    for t in range(1 << n):
        if t in seen:
            continue
        reps.append(t)
        seen |= {t ^ s for s in span}
    assert len(reps) == (1 << (n - d))
    return reps


# ---------------------------------------------------------------- states

def stabilizer_states(n):
    """Return an array of shape (M, 2^n) of complex amplitudes, one row per
    stabilizer state (fixed phase convention: amplitude of the lexicographically
    smallest supported basis state is +|K|^{-1/2})."""
    N = 1 << n
    out = []
    IPOW = np.array([1, 1j, -1, -1j], dtype=complex)
    for d, basis in all_subspaces(n):
        D = 1 << d
        # precompute images B x  for x in F_2^d
        xs = np.arange(D)
        img = np.zeros(D, dtype=np.int64)
        xbits = np.zeros((D, d), dtype=np.int64)
        for i in range(d):
            bit = (xs >> i) & 1
            xbits[:, i] = bit
            img ^= bit * basis[i]
        pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
        norm = 1.0 / np.sqrt(D)
        for t in coset_reps(n, basis):
            positions = img ^ t
            for l in itertools.product(range(4), repeat=d):
                lin = (xbits @ np.array(l, dtype=np.int64)) % 4
                for q in itertools.product([0, 1], repeat=len(pairs)):
                    quad = np.zeros(D, dtype=np.int64)
                    for (i, j), c in zip(pairs, q):
                        if c:
                            quad ^= xbits[:, i] * xbits[:, j]
                    ph = IPOW[(lin + 2 * quad) % 4]
                    v = np.zeros(N, dtype=complex)
                    v[positions] = ph * norm
                    # canonical global phase: first nonzero amplitude real positive
                    nz = np.flatnonzero(np.abs(v) > 1e-12)[0]
                    v = v * (abs(v[nz]) / v[nz])
                    out.append(v)
    A = np.array(out)
    return A


def dedup(A, tol=1e-9):
    keys = {}
    keep = []
    for idx, v in enumerate(A):
        key = tuple(np.round(v.real / tol).astype(np.int64)) + tuple(
            np.round(v.imag / tol).astype(np.int64))
        if key not in keys:
            keys[key] = idx
            keep.append(idx)
    return A[keep]


if __name__ == "__main__":
    for n in range(1, 5):
        A = stabilizer_states(n)
        B = dedup(A)
        expected = (1 << n)
        for j in range(1, n + 1):
            expected *= (1 << j) + 1
        print(f"n={n}: generated {len(A)}, distinct {len(B)}, expected {expected}",
              "OK" if len(B) == expected else "MISMATCH")
        # sanity: all unit norm, all overlaps of modulus 0 or 2^{-nu/2}
        assert np.allclose(np.linalg.norm(B, axis=1), 1.0)
        if n <= 3:
            Gm = np.abs(B.conj() @ B.T)
            vals = np.unique(np.round(Gm ** 2, 9))
            print("   |<s|s'>|^2 values:", vals)
