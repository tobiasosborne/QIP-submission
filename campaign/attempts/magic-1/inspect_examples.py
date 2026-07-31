"""Inspect the extremal configurations found by search: nu-pattern, Bargmann
phases, exact Gram matrix, eigenvalues, determinant."""
import json, sys
import numpy as np
from stab import stabilizer_states, dedup

np.set_printoptions(precision=6, suppress=True, linewidth=200)

n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
A = dedup(stabilizer_states(n))
best = json.load(open(f"best_n{n}.json"))
for k in sorted(best, key=int):
    lam, idx = best[k]
    S = A[idx]
    G = S.conj() @ S.T
    nu = np.where(np.abs(G) > 1e-12, -np.log2(np.maximum(np.abs(G) ** 2, 1e-300)), np.inf)
    ph = np.angle(G) * 4 / np.pi
    print(f"\n===== n={n}, k={k}, lambda_min={lam:.12g}  (log2={np.log2(lam):.4f})")
    print("supports |A_j| :", [int(np.sum(np.abs(v) > 1e-12)) for v in S])
    print("nu matrix:\n", np.round(nu, 6))
    print("phase/(pi/4):\n", np.round(ph, 4))
    w = np.linalg.eigvalsh(G)
    print("eigs:", w)
    print("det G =", np.linalg.det(G).real, "  2^log2 =", np.log2(abs(np.linalg.det(G).real)))
    print("d_j^2 = 1/(G^-1)_jj :", 1.0 / np.diag(np.linalg.inv(G)).real)
    # print the states
    for j, v in enumerate(S):
        sup = np.flatnonzero(np.abs(v) > 1e-12)
        amp = v[sup] * np.sqrt(len(sup))
        print(f"  s_{j}: support {list(sup)}  amps*sqrt|A| {np.round(amp,4)}")
