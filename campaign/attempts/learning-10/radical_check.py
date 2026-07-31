"""
learning-10: check of the parenthetical computation in Claim 9.

For the Majorana counterexample family U_{n,s} (support S = {x_1,...,x_s}), compute
  dim V   = dim <S>,
  2a      = rank over F_2 of the symplectic Gram matrix ( [x_i,x_j] )_{i,j},
  b       = dim V - 2a  = dimension of the radical V n V^perp.
Claim 9 asserts b = 0 for even s and b = 1 for odd s.
"""

import majorana_counterexample as M


def f2rank(rows):
    rows = [list(map(int, r)) for r in rows]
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


def sym(x, y, n):
    return int(sum(x[i] * y[n + i] + x[n + i] * y[i] for i in range(n)) % 2)


if __name__ == "__main__":
    print(" s | dim V | 2a = rank(Gram) | b = radical | predicted b")
    ok = True
    for n in [6, 10]:
        v = M.majorana_f2(n)
        for s in range(1, 2 * n + 1):
            S = v[:s]
            G = [[sym(S[i], S[j], n) for j in range(s)] for i in range(s)]
            ra, k = f2rank(G), f2rank(S)
            pred = s % 2
            ok &= (k - ra == pred)
            if n == 6:
                print(f"{s:2d} | {k:5d} | {ra:15d} | {k-ra:11d} | {pred:11d}")
    print(f"\nall b == s mod 2 (n = 6 and n = 10): {ok}")
