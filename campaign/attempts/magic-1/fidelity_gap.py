"""How lossy is the Gram-matrix route?

delta_k = min over states of stabilizer rank <= k of F(phi)=max_s|<s|phi>|^2,
the max over ALL stabilizer states.  Mehraban-Tahmasbi's argument gives only
delta_k >= lambda*_k / k, because it controls the overlaps of phi with the k
states of its own decomposition and nothing else.

Here: for the extremal k-tuples found by search (n=3), take phi = the
minimum-eigenvector combination (the worst coefficient vector) and compute its
TRUE stabilizer fidelity by brute force over all 1080 3-qubit stabilizer states.
A large ratio F(phi) / (lambda*/k) means the Gram route is badly lossy.
Seeds fixed.
"""
import numpy as np
from stab import stabilizer_states, dedup

A = dedup(stabilizer_states(3))
cfgs = {2: (345, 347), 3: (361, 267, 380), 4: (631, 322, 733, 839),
        5: (361, 376, 982, 134, 1008), 6: (977, 1000, 277, 717, 150, 713),
        7: (111, 738, 608, 63, 530, 170, 4),
        8: (237, 56, 291, 18, 614, 611, 158, 487)}
print(f"{'k':>2} {'lambda*_k(n<=3)':>16} {'lambda/k (MT bound)':>20} "
      f"{'F(phi_min-eig)':>16} {'ratio':>10}")
for k in sorted(cfgs):
    S = A[list(cfgs[k])]
    G = S.conj() @ S.T
    lam, V = np.linalg.eigh(G)
    phi = V[:, 0] @ S
    phi = phi / np.linalg.norm(phi)
    F0 = float(np.max(np.abs(A.conj() @ phi) ** 2))
    print(f"{k:>2} {lam[0]:16.8g} {lam[0]/k:20.8g} {F0:16.8g} {F0/(lam[0]/k):10.1f}")

# --- additional: minimum of F over the WHOLE span (random sampling + a few
# --- steps of projected gradient), to make sure the min-eigenvector state is
# --- not an unlucky choice.
print("\nminimum of F over the span (10^4 random unit vectors + 30 PG steps):")
rng = np.random.default_rng(20260731)
for k in sorted(cfgs):
    S = A[list(cfgs[k])]
    G = S.conj() @ S.T
    Gi = np.linalg.inv(G)
    lam = np.linalg.eigvalsh(G)[0]
    Z = rng.normal(size=(4000, k)) + 1j * rng.normal(size=(4000, k))
    V = Z @ S
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    F = np.max(np.abs(V.conj() @ A.T) ** 2, axis=1)
    order = np.argsort(F)[:20]
    best = float(F[order[0]])
    for i in order:
        v = V[i].copy()
        for _ in range(30):
            f = np.abs(A.conj() @ v) ** 2
            top = np.argsort(-f)[:4]
            g = sum(np.vdot(A[t], v) * A[t] for t in top)
            v = v - 0.25 * g
            v = (Gi @ (S.conj() @ v)) @ S
            nv = np.linalg.norm(v)
            if nv < 1e-12:
                break
            v /= nv
            best = min(best, float(np.max(np.abs(A.conj() @ v) ** 2)))
    print(f"  k={k}: min F found = {best:.6g}   vs MT bound lambda/k = {lam/k:.6g}"
          f"   ratio {best/(lam/k):.1f}")
