"""
NUMERICAL VERIFICATION of the nu-metric lemma.

Define, for stabilizer states s,s',   nu(s,s') = -log_2 |<s|s'>|^2  in Z_{>=0},
with nu = +infinity when <s|s'> = 0.

Lemma (proved in audition.md, Lemma 2):  WHENEVER <s|s''> != 0,
      nu(s,s'') <= nu(s,s') + nu(s',s'')
Equivalently: <s|s''> = 0  OR  |<s|s''>| >= |<s|s'>| * |<s'|s''>|.
(The hypothesis <s|s''> != 0 cannot be dropped: |0>,|+>,|1> has nu=1,1,infinity.)

Here we check it exhaustively for n = 1,2,3 (all ordered triples) and on a large
random sample for n = 4.  Also checked: nu is a non-negative integer, nu = 0 iff
the states are equal up to phase.
"""
import numpy as np
from stab import stabilizer_states, dedup

rng = np.random.default_rng(20260731)
INF = 10 ** 9

for n in [1, 2, 3]:
    A = dedup(stabilizer_states(n))
    M = len(A)
    Ov = np.abs(A.conj() @ A.T) ** 2
    nu = np.where(Ov > 1e-12, -np.log2(np.maximum(Ov, 1e-300)), INF)
    fin = nu < INF
    # integrality
    assert np.all(np.abs(nu[fin] - np.round(nu[fin])) < 1e-9), "nu not integral"
    nu_i = np.where(fin, np.round(nu), INF)
    assert np.all(np.diag(nu_i) == 0)
    off = ~np.eye(M, dtype=bool)
    assert np.all(nu_i[off] >= 1), "nu = 0 off-diagonal"
    # triangle inequality  nu[i,k] <= nu[i,j] + nu[j,k]
    bad = 0
    finmat = nu_i < INF
    for j in range(M):
        ssum = np.add.outer(nu_i[:, j], nu_i[j, :])
        viol = finmat & (nu_i > ssum + 1e-9)
        bad += int(np.sum(viol))
    print(f"n={n}: |Stab|={M}, distinct nu values={sorted(set(nu_i[fin].astype(int).ravel()))},"
          f" triangle violations={bad}")

# n = 4: random sample of triples
A = dedup(stabilizer_states(4))
M = len(A)
print(f"n=4: |Stab|={M}; sampling 4,000,000 random triples")
bad = 0
B = 200000
for rep in range(20):
    i = rng.integers(M, size=B); j = rng.integers(M, size=B); l = rng.integers(M, size=B)
    def nuv(p, q):
        o = np.abs(np.sum(A[p].conj() * A[q], axis=1)) ** 2
        return np.where(o > 1e-12, -np.log2(np.maximum(o, 1e-300)), np.inf)
    a = nuv(i, j); b = nuv(j, l); c = nuv(i, l)
    fin = np.isfinite(c)
    bad += int(np.sum(fin & (c > a + b + 1e-9)))
print("n=4 triangle violations in sample:", bad)
