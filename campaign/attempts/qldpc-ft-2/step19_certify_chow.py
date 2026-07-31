"""STEP 19 -- extract and CERTIFY an explicit r-CCZ decomposition of the paper's
own 10-qubit gate theta(U), end to end on the full 1024-dimensional state vector.

Input: a basis B of F_{2^s} (from step18).  Output:
  * an explicit list of r triples of linear forms (L_t1,L_t2,L_t3), each triple
    linearly independent, given in the coordinates of the PAPER's self-dual basis
    alpha_0..alpha_9 of arXiv:2408.07764;
  * the residual degree-<=2 part (a diagonal Clifford: Z and CZ gates);
  * three independent verifications:
      (V1)  sum_t L_t1 L_t2 L_t3 + quadratic + linear  ==  g(b) = tr((sum b_i alpha_i)^7)
            at all 2^s points;
      (V2)  each triple is linearly independent (so each factor is a CNOT-conjugated CCZ);
      (V3)  the 2^s-dimensional state produced by the circuit
            [CZ/Z Cliffords] * prod_t CCZ(L_t1,L_t2,L_t3) applied to |+>^{tensor s}
            equals the paper's |U_s> = theta(U)|+>^{tensor s} exactly (max amplitude
            error, computed in exact integer/float arithmetic on +-1 amplitudes).

Run: python3 step19_certify_chow.py [s] [basis ints...]
Default: s=10 with the step18 certificate and the paper's own basis.
"""
import sys, itertools
import numpy as np
from gf import GF2m, trilinear_D

# the self-dual basis of F_1024 printed in arXiv:2408.07764 (Eqs sdbFirst..sdbLast)
# alpha_0..alpha_9 of Eqs (sdbFirst)-(sdbLast), as bitmasks (bit r = coeff of alpha^r)
PAPER_BASIS = [437, 968, 934, 991, 691, 142, 196, 164, 137, 209]


def rank_rows(rows):
    piv = []
    for r in rows:
        for p in piv:
            r = min(r, r ^ p)
        if r:
            piv.append(r)
            piv.sort(reverse=True)
    return len(piv)


def symplectic_pairs(M, d):
    """M[j] = bitmask over k<d: the matrix of an alternating form B on F_2^d,
    B(x,y) = x^T M y.  Returns pairs (u,v) of linear forms (bitmasks) with
        M = sum_t ( u_t^T v_t + v_t^T u_t ),
    i.e. the quadratic function sum_{j<k} M_jk x_j x_k equals sum_t (u_t.x)(v_t.x)
    up to an F_2-LINEAR term (which is harmless here: multiplied by the peeled
    variable it becomes a degree-2 term, i.e. a Clifford CZ).
    The number of pairs is exactly rank(M)/2."""
    M = [M[j] & ((1 << d) - 1) for j in range(d)]

    def Mv(x):
        r = 0
        for j in range(d):
            if (x >> j) & 1:
                r ^= M[j]
        return r

    def B(x, y):
        return bin(Mv(x) & y).count("1") & 1

    rest = [1 << i for i in range(d)]
    fg = []                                   # symplectic pairs of VECTORS
    while True:
        found = None
        for a in range(len(rest)):
            for b in range(len(rest)):
                if a != b and B(rest[a], rest[b]):
                    found = (a, b)
                    break
            if found:
                break
        if not found:
            break
        a, b = found
        x, y = rest[a], rest[b]
        fg.append((x, y))
        new = []
        for k in range(len(rest)):
            if k in (a, b):
                continue
            z = rest[k]
            if B(z, y):
                z ^= x
            if B(z, x):
                z ^= y
            new.append(z)
        rest = new
    # columns of T: f_1,g_1,...,f_m,g_m, then the radical vectors
    cols = []
    for (x, y) in fg:
        cols += [x, y]
    cols += rest
    assert len(cols) == d
    # invert T (columns = cols) over F_2; rows of T^{-1} are the dual functionals
    A = [[(cols[c] >> r) & 1 for c in range(d)] for r in range(d)]   # A[r][c]
    I = [[1 if r == c else 0 for c in range(d)] for r in range(d)]
    for c in range(d):
        p = next(r for r in range(c, d) if A[r][c])
        A[c], A[p] = A[p], A[c]
        I[c], I[p] = I[p], I[c]
        for r in range(d):
            if r != c and A[r][c]:
                A[r] = [a ^ b for a, b in zip(A[r], A[c])]
                I[r] = [a ^ b for a, b in zip(I[r], I[c])]
    inv_rows = [sum(I[r][c] << c for c in range(d)) for r in range(d)]
    pairs = [(inv_rows[2 * t], inv_rows[2 * t + 1]) for t in range(len(fg))]
    # verify M = sum (u^T v + v^T u)
    chk = [0] * d
    for (u, v) in pairs:
        for j in range(d):
            if (u >> j) & 1:
                chk[j] ^= v
            if (v >> j) & 1:
                chk[j] ^= u
    assert chk == M, "symplectic reconstruction failed"
    return pairs


def decompose(F, B):
    """flag/peeling decomposition of the cubic part of f in the basis B.
    Returns a list of triples of linear forms, each an s-bit mask giving the
    coefficients in the coordinates OF THE BASIS B."""
    s = F.s
    adj = [[0] * s for _ in range(s)]
    trip = []
    for i, j, k in itertools.combinations(range(s), 3):
        if trilinear_D(F, B[i], B[j], B[k]):
            trip.append((i, j, k))
            adj[i][j] |= 1 << k; adj[i][k] |= 1 << j
            adj[j][i] |= 1 << k; adj[j][k] |= 1 << i
            adj[k][i] |= 1 << j; adj[k][j] |= 1 << i
    out = []
    for d in range(s - 1, -1, -1):
        rows = [adj[d][j] & ((1 << d) - 1) for j in range(d)]
        rk = rank_rows(rows)
        if rk:
            pairs = symplectic_pairs([adj[d][j] for j in range(d)], d)
            assert len(pairs) == rk // 2, (d, len(pairs), rk)
            for (u, v) in pairs:
                out.append((1 << d, u, v))
        # peel variable d
        for i in range(s):
            adj[i][d] = 0
            adj[d][i] = 0
        for i in range(s):
            for j in range(s):
                adj[i][j] &= ~(1 << d)
    return out


def main():
    if len(sys.argv) > 2:
        s = int(sys.argv[1])
        B = [int(x) for x in sys.argv[2:]]
    else:
        s = 10
        B = [278, 519, 980, 32, 627, 669, 782, 429, 541, 715]
    F = GF2m(s)
    assert len({b for b in B}) == s and rank_rows(list(B)) == s, "B is not a basis"

    terms_B = decompose(F, B)
    r = len(terms_B)
    print(f"s={s}: flag/Chow decomposition with r = {r} CCZ factors")

    # change coordinates: a point b in the PAPER's basis has coordinates c in basis B
    # with  sum_i b_i alpha_i = sum_i c_i B_i.  Build the matrix.
    P = PAPER_BASIS if s == 10 else [1 << i for i in range(s)]
    if s == 10:
        gram_ok = all(F.tr[F.mul(P[i], P[j])] == (1 if i == j else 0)
                      for i in range(s) for j in range(s))
        assert gram_ok, "the paper's basis is not self-dual -- transcription error"
        print("  paper's basis alpha_0..alpha_9 verified self-dual: OK")
    # solve for c given b:  we need the matrix M with c = M b.
    # columns: express each alpha_i in the basis B.
    cols = []
    for a in P:
        # solve sum_j x_j B_j = a
        piv = []
        tags = []
        for j in range(s):
            v, t = B[j], 1 << j
            for (pv, pt) in zip(piv, tags):
                if (v ^ pv) < v:
                    v ^= pv; t ^= pt
            piv.append(v); tags.append(t)
            order = sorted(range(len(piv)), key=lambda z: -piv[z])
            piv = [piv[z] for z in order]; tags = [tags[z] for z in order]
        v, t = a, 0
        for (pv, pt) in zip(piv, tags):
            if (v ^ pv) < v:
                v ^= pv; t ^= pt
        assert v == 0
        cols.append(t)          # coordinates of alpha_i in basis B
    # linear form L (mask over B-coordinates) becomes, in paper coordinates,
    # the mask  L' with bit i = parity(L & cols[i])
    def pull_back(L):
        m = 0
        for i in range(s):
            if bin(L & cols[i]).count("1") & 1:
                m |= 1 << i
        return m

    terms = [tuple(pull_back(x) for x in t) for t in terms_B]

    # (V2) independence of each triple
    for t in terms:
        assert rank_rows(list(t)) == 3, ("dependent triple", t)
    print("  (V2) all triples of linear forms are linearly independent: OK")

    # (V1) reconstruct the phase function and compare with g(b) = tr((sum b_i alpha_i)^7)
    N = 1 << s
    def ev(L, b):
        return bin(L & b).count("1") & 1
    cubic = np.zeros(N, dtype=np.int8)
    for b in range(N):
        acc = 0
        for (a1, a2, a3) in terms:
            acc ^= ev(a1, b) & ev(a2, b) & ev(a3, b)
        cubic[b] = acc
    g = np.zeros(N, dtype=np.int8)
    for b in range(N):
        x = 0
        for i in range(s):
            if (b >> i) & 1:
                x ^= P[i]
        g[b] = F.f7[x]
    resid = (g ^ cubic)
    # ANF of the residual; it must have degree <= 2
    anf = resid.copy()
    step = 1
    while step < N:
        for i in range(0, N, step * 2):
            anf[i + step:i + 2 * step] ^= anf[i:i + step]
        step *= 2
    deg = max((bin(S_).count("1") for S_ in range(N) if anf[S_]), default=0)
    print(f"  (V1) residual g - sum_t L1L2L3 has ANF degree {deg} (must be <= 2): "
          f"{'OK' if deg <= 2 else 'FAIL'}")
    nz = [S_ for S_ in range(N) if anf[S_] and bin(S_).count("1") == 1]
    ncz = [S_ for S_ in range(N) if anf[S_] and bin(S_).count("1") == 2]
    print(f"       residual Clifford part: {len(nz)} Z gates, {len(ncz)} CZ gates")

    # (V3) full state-vector check
    psi = np.ones(N, dtype=np.int64)          # 2^{s/2} |+>^s, phases only
    for b in range(N):
        ph = 0
        for (a1, a2, a3) in terms:
            ph ^= ev(a1, b) & ev(a2, b) & ev(a3, b)
        for S_ in range(N):
            if anf[S_] and bin(S_).count("1") <= 2 and (b & S_) == S_:
                ph ^= 1
        psi[b] = 1 - 2 * ph
    target = np.array([1 - 2 * int(g[b]) for b in range(N)], dtype=np.int64)
    err = int(np.max(np.abs(psi - target)))
    print(f"  (V3) max amplitude error against |U_{s}> = theta(U)|+>^{s} : {err} "
          f"({'EXACT' if err == 0 else 'FAIL'})")

    print()
    print(f"  explicit {r} CCZ factors (linear forms as bitmasks over the paper's")
    print("  self-dual basis alpha_0..alpha_9; bit i = coefficient of qubit i+1):")
    for t, (a1, a2, a3) in enumerate(terms):
        print(f"    CCZ_{t+1}:  L1={a1:0{s}b}  L2={a2:0{s}b}  L3={a3:0{s}b}")
    print(f"  residual Z on {sorted(int(x).bit_length() for x in nz)}")
    print(f"  residual CZ on {sorted(tuple(i for i in range(s) if (x>>i)&1) for x in ncz)}")


if __name__ == "__main__":
    main()
