"""
learning-10: numerical verification of the STRUCTURE LEMMA (Claim 4 of audition.md).

LEMMA.  Let U = sum_{x in S} a_x W_x be unitary, S = supp(U) (all a_x != 0).
Call an unordered pair {x,y} of distinct elements of S ISOLATED if it is the unique pair
of distinct elements of S with that sum x+y.  Then for every isolated pair:
    [x,y] = 0 (W_x, W_y commute)      ==>  Re(a_x conj(a_y)) = 0
    [x,y] = 1 (W_x, W_y anticommute)  ==>  Im(a_x conj(a_y)) = 0
Consequently, putting l(x,y) = 1 + [x,y] on isolated pairs, every cycle of the
"isolated-pair graph" has sum of l equal to 0 mod 2 (the signed graph is balanced).

This script builds many genuinely unitary, genuinely Pauli-sparse operators (products of
Pauli rotations exp(i t P), Cliffords, Majorana sums, tensor products) and checks the
lemma's two conclusions on every isolated pair, plus balance on every cycle of the graph.

Seeded; reproducible.
"""

import itertools
import numpy as np
import networkx as nx

SEED = 20260731
RNG = np.random.default_rng(SEED)

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def kron_list(ms):
    out = np.array([[1.0 + 0j]])
    for m in ms:
        out = np.kron(out, m)
    return out


def weyl(x, n):
    a, b = x[:n], x[n:]
    ph = (1j) ** (int(np.dot(a, b)) % 4)
    return ph * kron_list([np.linalg.matrix_power(X, int(a[j])) @
                           np.linalg.matrix_power(Z, int(b[j])) for j in range(n)])


def all_weyl(n):
    return {bt: weyl(np.array(bt, dtype=np.int8), n)
            for bt in itertools.product([0, 1], repeat=2 * n)}


def sympl(x, y, n):
    return int(sum(x[i] * y[n + i] + x[n + i] * y[i] for i in range(n)) % 2)


def pauli_expand(A, n, weyls, tol=1e-9):
    co = {}
    for x, W in weyls.items():
        c = np.trace(W @ A) / 2 ** n
        if abs(c) > tol:
            co[x] = c
    return co


def check_lemma(A, n, weyls, name, tol=1e-8):
    assert np.linalg.norm(A @ A.conj().T - np.eye(2 ** n)) < 1e-9, f"{name}: not unitary"
    co = pauli_expand(A, n, weyls)
    S = sorted(co)
    # multiplicity of each pairwise sum
    from collections import defaultdict
    mult = defaultdict(list)
    for x, y in itertools.combinations(S, 2):
        z = tuple(np.array(x) ^ np.array(y))
        mult[z].append((x, y))
    isolated = [p[0] for p in mult.values() if len(p) == 1]
    viol = []
    G = nx.Graph()
    G.add_nodes_from(S)
    for (x, y) in isolated:
        c = co[x] * np.conj(co[y])
        comm = (sympl(x, y, n) == 0)
        bad = abs(c.real) > tol if comm else abs(c.imag) > tol
        if bad:
            viol.append((x, y, comm, c))
        G.add_edge(x, y, l=(1 + sympl(x, y, n)) % 2)
    # balance check: a signed graph is balanced iff there is sigma: V -> F_2 with
    # l(x,y) = sigma(x) + sigma(y) on every edge.  Build it by BFS per component.
    balanced = True
    sigma = {}
    for comp in nx.connected_components(G):
        root = next(iter(comp))
        sigma[root] = 0
        for u, v in nx.bfs_edges(G, root):
            sigma[v] = (sigma[u] + G[u][v]['l']) % 2
        for u, v in G.subgraph(comp).edges():
            if (sigma[u] + sigma[v]) % 2 != G[u][v]['l']:
                balanced = False
    print(f"  {name:<34} s={len(S):>4}  isolated pairs={len(isolated):>5}  "
          f"violations={len(viol):>3}  balanced={balanced}")
    return len(viol) == 0 and balanced


def pauli_rotation(x, n, t, weyls):
    W = weyls[x]
    return np.cos(t) * np.eye(2 ** n) + 1j * np.sin(t) * W


def majoranas(n):
    cs = []
    for j in range(1, n + 1):
        pre, post = [Z] * (j - 1), [I2] * (n - j)
        cs.append(kron_list(pre + [X] + post))
        cs.append(kron_list(pre + [Y] + post))
    return cs


if __name__ == "__main__":
    ok = True
    for n in [1, 2, 3]:
        weyls = all_weyl(n)
        keys = [k for k in weyls if any(k)]
        print(f"--- n = {n} ---")
        # (1) products of random Pauli rotations
        for nrot in [1, 2, 3, 4]:
            for trial in range(6):
                A = np.eye(2 ** n, dtype=complex)
                for _ in range(nrot):
                    x = keys[RNG.integers(len(keys))]
                    A = A @ pauli_rotation(x, n, RNG.uniform(0.2, 1.3), weyls)
                ok &= check_lemma(A, n, weyls, f"{nrot} random Pauli rotations #{trial}")
        # (2) Majorana sums
        cs = majoranas(n)
        for s in range(1, 2 * n + 1):
            U = sum(cs[:s]) / np.sqrt(s)
            ok &= check_lemma(U, n, weyls, f"Majorana sum s={s}")
        # (3) tensor products of random SU(2)
        Ms = []
        for _ in range(n):
            M = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
            Q, R = np.linalg.qr(M)
            Ms.append(Q @ np.diag(np.diag(R) / abs(np.diag(R))))
        ok &= check_lemma(kron_list(Ms), n, weyls, "tensor of random SU(2)")
        # (4) random diagonal unimodular (isotropic support)
        d = np.exp(1j * RNG.uniform(0, 2 * np.pi, size=2 ** n))
        ok &= check_lemma(np.diag(d), n, weyls, "random diagonal unimodular")
    print()
    print(f"ALL STRUCTURE-LEMMA CHECKS PASSED: {ok}")
