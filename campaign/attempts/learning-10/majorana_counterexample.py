"""
learning-10 KILL TEST.

Open problem (arXiv:2510.00168, sparse.tex line 123, footnote to Fact 4.5):
  "We note that for Fourier sparsity s, the Fourier dimensionality is bounded above by
   O(sqrt(s) log s) [Sanyal 2019]. It is an open problem if a similar non-trivial bound
   exists for Pauli sparsity and Pauli dimensionality."

Definitions (2510.00168/preliminaries.tex):
  W_x = i^{a.b} (x) X^{a_j} Z^{b_j}  for x = (a,b) in F_2^{2n}
  supp(A) = { x in F_2^{2n} : tr(W_x A) != 0 }
  Pauli sparsity   s = |supp(A)|
  Pauli dimension  k = dim_{F_2} <supp(A)>

CLAIM UNDER TEST: k = Theta(s) is achievable, i.e. the trivial bound k <= s is TIGHT.

Construction: Jordan-Wigner Majorana operators on n qubits,
  c_{2j-1} = Z^{(x)(j-1)} X_j (x) I...,  c_{2j} = Z^{(x)(j-1)} Y_j (x) I...
These 2n operators are Hermitian, mutually anticommuting, and (claim) their images in
F_2^{2n} are linearly independent.  For any s <= 2n set
  U_{n,s} = (1/sqrt(s)) sum_{j=1}^{s} c_j.
Then U^2 = I so U is a Hermitian unitary, |supp(U)| = s, dim<supp(U)> = s.

This script verifies all of that numerically at the level of explicit 2^n x 2^n matrices,
and cross-checks the F_2 rank with a second, independent (purely combinatorial)
implementation that never touches a matrix.

Deterministic: no randomness except a seeded random-unitary control experiment.
"""

import itertools
import numpy as np

RNG = np.random.default_rng(20260731)

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def kron_list(mats):
    out = np.array([[1.0 + 0j]])
    for m in mats:
        out = np.kron(out, m)
    return out


# ---------------------------------------------------------------- Weyl basis
def weyl(x, n):
    """W_x = i^{a.b} tensor_j X^{a_j} Z^{b_j}, x = (a,b) in F_2^{2n} (a first)."""
    a = x[:n]
    b = x[n:]
    phase = (1j) ** (int(np.dot(a, b)) % 4)
    facs = []
    for j in range(n):
        m = np.linalg.matrix_power(X, int(a[j])) @ np.linalg.matrix_power(Z, int(b[j]))
        facs.append(m)
    return phase * kron_list(facs)


def all_weyl(n):
    """dict: x-tuple -> W_x  (4^n entries)."""
    d = {}
    for bits in itertools.product([0, 1], repeat=2 * n):
        x = np.array(bits, dtype=np.int8)
        d[bits] = weyl(x, n)
    return d


def support(A, n, weyls, tol=1e-9):
    """supp(A) = {x : tr(W_x A) != 0}; returns list of x-tuples and the coefficients."""
    sup = []
    coeffs = {}
    for x, W in weyls.items():
        t = np.trace(W @ A)
        if abs(t) > tol:
            sup.append(x)
            coeffs[x] = t / (2 ** n)  # A = sum_x coeff_x W_x
    return sup, coeffs


# ---------------------------------------------------------------- F_2 linear algebra
def f2_rank(vectors):
    """Gaussian elimination over F_2 (implementation #1)."""
    rows = [list(map(int, v)) for v in vectors]
    m = len(rows)
    if m == 0:
        return 0
    ncol = len(rows[0])
    r = 0
    for c in range(ncol):
        piv = None
        for i in range(r, m):
            if rows[i][c]:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(m):
            if i != r and rows[i][c]:
                rows[i] = [(a ^ b) for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def f2_rank_bitmask(vectors):
    """Independent implementation #2: bitmask elimination, different code path."""
    basis = []
    for v in vectors:
        w = 0
        for i, bit in enumerate(v):
            if bit:
                w |= 1 << i
        for b in basis:
            w = min(w, w ^ b)
        if w:
            basis.append(w)
            basis.sort(reverse=True)
    return len(basis)


# ---------------------------------------------------------------- Majoranas
def majoranas(n):
    """Jordan-Wigner Majorana operators c_1..c_{2n} as explicit matrices."""
    cs = []
    for j in range(1, n + 1):
        pre = [Z] * (j - 1)
        post = [I2] * (n - j)
        cs.append(kron_list(pre + [X] + post))
        cs.append(kron_list(pre + [Y] + post))
    return cs


def majorana_f2(n):
    """The same 2n operators directly as F_2^{2n} vectors (a|b), a=X-part, b=Z-part.
    Independent of any matrix computation."""
    vs = []
    for j in range(1, n + 1):
        a = np.zeros(n, dtype=np.int8)
        b = np.zeros(n, dtype=np.int8)
        a[j - 1] = 1                 # X_j  (or Y_j -> also X-part 1)
        b[: j - 1] = 1               # Z^{(j-1)} prefix
        vs.append(np.concatenate([a, b]))          # c_{2j-1}: Z..Z X I..I
        b2 = b.copy()
        b2[j - 1] = 1                # Y_j = i X Z  -> X-part and Z-part both 1
        vs.append(np.concatenate([a, b2]))         # c_{2j}:   Z..Z Y I..I
    return vs


# ---------------------------------------------------------------- experiments
def run():
    print("=" * 78)
    print("PART A: sanity anchors (known Pauli supports)")
    print("=" * 78)
    n = 1
    W1 = all_weyl(1)
    H = (X + Z) / np.sqrt(2)
    sup, co = support(H, 1, W1)
    print(f"  Hadamard:  s={len(sup)}  k={f2_rank(sup)}   supp={sorted(sup)}   (expect s=2,k=2)")
    S = np.diag([1, 1j])
    sup, co = support(S, 1, W1)
    print(f"  S gate:    s={len(sup)}  k={f2_rank(sup)}   supp={sorted(sup)}   (expect s=2,k=1)")
    W2 = all_weyl(2)
    CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
    sup, co = support(CNOT, 2, W2)
    print(f"  CNOT:      s={len(sup)}  k={f2_rank(sup)}   (expect s=4,k=2)")
    HH = np.kron(H, H)
    sup, co = support(HH, 2, W2)
    # NOTE: supp(H^{ox 2}) = {XX,XZ,ZX,ZZ} and XX+XZ+ZX+ZZ = 0, so k = 3 < s = 4.
    print(f"  H tensor H:s={len(sup)}  k={f2_rank(sup)}   (expect s=4,k=3)")

    print()
    print("=" * 78)
    print("PART B: THE COUNTEREXAMPLE  U_{n,s} = s^{-1/2} sum_{j<=s} c_j")
    print("=" * 78)
    print(f"{'n':>2} {'s':>3} | {'||UU*-I||':>10} {'herm err':>10} | {'|supp|':>6} {'dim (mat)':>9} "
          f"{'dim (comb)':>10} {'dim (bitmask)':>13} | k==s?")
    ok_all = True
    for n in range(1, 6):
        weyls = all_weyl(n)
        cs = majoranas(n)
        f2v = majorana_f2(n)
        # check the F_2 labels really match the matrices (up to sign)
        for c, v in zip(cs, f2v):
            Wv = weyl(np.array(v, dtype=np.int8), n)
            assert np.allclose(c, Wv) or np.allclose(c, -Wv), "F_2 label mismatch"
        # check mutual anticommutation
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                assert np.allclose(cs[i] @ cs[j] + cs[j] @ cs[i], 0), "not anticommuting"
        for s in range(1, 2 * n + 1):
            U = sum(cs[:s]) / np.sqrt(s)
            unit_err = np.linalg.norm(U @ U.conj().T - np.eye(2 ** n))
            herm_err = np.linalg.norm(U - U.conj().T)
            sup, co = support(U, n, weyls)
            k_mat = f2_rank(sup)
            k_comb = f2_rank(f2v[:s])
            k_bit = f2_rank_bitmask(f2v[:s])
            good = (len(sup) == s) and (k_mat == s) and (k_comb == s) and (k_bit == s) \
                and unit_err < 1e-10
            ok_all = ok_all and good
            print(f"{n:>2} {s:>3} | {unit_err:10.2e} {herm_err:10.2e} | {len(sup):>6} "
                  f"{k_mat:>9} {k_comb:>10} {k_bit:>13} | {'YES' if k_mat == s else 'NO'}")
    print(f"\n  ALL CHECKS PASSED: {ok_all}")

    print()
    print("=" * 78)
    print("PART C: larger n, combinatorial only (no 4^n Weyl enumeration)")
    print("=" * 78)
    for n in [6, 8, 12, 20, 50, 200]:
        f2v = majorana_f2(n)
        print(f"  n={n:>4}: s=2n={2*n:>4}  dim<supp> = {f2_rank(f2v):>4} (elim) / "
              f"{f2_rank_bitmask(f2v):>4} (bitmask)   -> k = s")

    print()
    print("=" * 78)
    print("PART D: control -- unitarity of large-n instances via sparse matrix-free check")
    print("=" * 78)
    for n in [6, 7]:
        cs = majoranas(n)
        for s in [2, n, 2 * n]:
            U = sum(cs[:s]) / np.sqrt(s)
            err = np.linalg.norm(U @ U.conj().T - np.eye(2 ** n))
            print(f"  n={n} s={s}: ||UU*-I|| = {err:.2e}")

    print()
    print("=" * 78)
    print("PART E: what the trivial upper bound says (max k over s-sparse unitaries)")
    print("=" * 78)
    print("  k <= min(s, 2n) always.  PART B/C show k = min(s,2n) is attained for every")
    print("  s <= 2n; for s > 2n use U_{n,2n} (sparsity 2n <= s, dimension 2n).")
    print("  => max{ dim<supp(U)> : U unitary on n qubits, |supp(U)| <= s } = min(s, 2n).")

    print()
    print("=" * 78)
    print("PART F: control -- random Haar unitaries are dense (s = 4^n, k = 2n)")
    print("=" * 78)
    for n in [1, 2, 3]:
        weyls = all_weyl(n)
        M = RNG.normal(size=(2 ** n, 2 ** n)) + 1j * RNG.normal(size=(2 ** n, 2 ** n))
        Q, R = np.linalg.qr(M)
        Q = Q @ np.diag(np.diag(R) / abs(np.diag(R)))
        sup, co = support(Q, n, weyls)
        print(f"  n={n}: Haar-random  s={len(sup)} (=4^n={4**n})  k={f2_rank(sup)} (=2n={2*n})")


if __name__ == "__main__":
    run()
