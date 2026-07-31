"""
learning-10: the two extremal examples quoted in Corollaries 5.1 / Remark after Claim 7.

  U1 = (X(x)I + i I(x)X)/sqrt2          s=2, k=2, one COMMUTING pair
  U2 = (X(x)I + Y(x)I + i(I(x)X + I(x)Y))/2   s=4, k=4, two anticommuting parts
  U3 = (Z(x)I + i I(x)Z)/sqrt2          s=2, k=2, ISOTROPIC support (Claim 7 remark)

Checks unitarity, exact Pauli support, and F_2 dimension.
"""

import itertools
import numpy as np

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def weyl(x, n):
    a, b = x[:n], x[n:]
    ph = (1j) ** (int(np.dot(np.array(a), np.array(b))) % 4)
    out = np.array([[1.0 + 0j]])
    for j in range(n):
        out = np.kron(out, np.linalg.matrix_power(X, int(a[j]))
                      @ np.linalg.matrix_power(Z, int(b[j])))
    return ph * out


def f2_rank(vs):
    rows = [list(map(int, v)) for v in vs]
    if not rows:
        return 0
    m, nc, r = len(rows), len(rows[0]), 0
    for c in range(nc):
        p = next((i for i in range(r, m) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(m):
            if i != r and rows[i][c]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def report(U, n, name):
    err = np.linalg.norm(U @ U.conj().T - np.eye(2 ** n))
    sup = []
    for bt in itertools.product([0, 1], repeat=2 * n):
        if abs(np.trace(weyl(np.array(bt), n) @ U)) > 1e-9:
            sup.append(bt)
    print(f"  {name:<10} ||UU*-I||={err:.2e}  s={len(sup)}  k={f2_rank(sup)}  supp={sorted(sup)}")


if __name__ == "__main__":
    n = 2
    U1 = (np.kron(X, I2) + 1j * np.kron(I2, X)) / np.sqrt(2)
    U2 = (np.kron(X, I2) + np.kron(Y, I2)
          + 1j * (np.kron(I2, X) + np.kron(I2, Y))) / 2
    U3 = (np.kron(Z, I2) + 1j * np.kron(I2, Z)) / np.sqrt(2)
    report(U1, n, "U1")
    report(U2, n, "U2")
    report(U3, n, "U3 (iso)")
