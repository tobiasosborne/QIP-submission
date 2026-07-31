"""
Stronger search for k-tuples of stabilizer states with small non-zero
lambda_min(Gram).  Best-improvement local search that, for each slot, evaluates
*every* stabilizer state as a replacement (vectorised batch eigendecomposition).

Usage:  python3 search2.py <n> <kmax> <restarts>
Seeds fixed.
"""
import sys, time, json
import numpy as np
from stab import stabilizer_states, dedup

SEED = 20260731
TOL = 1e-11


def batch_lambda(Ov, idx, pos):
    """Ov: (M,k) overlaps <s_c | s_{idx_j}> for every candidate c.
    Return array of lambda_min over all candidates placed at slot `pos`."""
    raise NotImplementedError


def sweep(A, idx, tol=TOL):
    """One best-improvement sweep: for each slot, try all M candidates."""
    M, N = A.shape
    k = len(idx)
    improved = False
    for pos in range(k):
        keep = [idx[j] for j in range(k) if j != pos]
        B = A[keep]                       # (k-1, N)
        Gsub = B.conj() @ B.T             # (k-1,k-1)
        ov = A.conj() @ B.T               # (M, k-1)  <c|s_j>
        G = np.empty((M, k, k), dtype=complex)
        G[:, :k - 1, :k - 1] = Gsub
        G[:, k - 1, :k - 1] = ov
        G[:, :k - 1, k - 1] = ov.conj()
        G[:, k - 1, k - 1] = 1.0
        w = np.linalg.eigvalsh(G)[:, 0]
        w = np.where(w > tol, w, np.inf)
        c = int(np.argmin(w))
        if w[c] < np.inf and w[c] < current(A, idx) - 1e-14:
            idx[pos] = c
            improved = True
    return improved


def current(A, idx):
    B = A[list(idx)]
    return float(np.linalg.eigvalsh(B.conj() @ B.T)[0])


def run(A, k, restarts, rng, seeds=()):
    M = len(A)
    best = (np.inf, None)
    starts = [list(s) for s in seeds]
    starts += [list(rng.choice(M, size=k, replace=False)) for _ in range(restarts)]
    for st in starts:
        idx = [int(x) for x in st]
        if current(A, idx) <= TOL:
            continue
        for _ in range(30):
            if not sweep(A, idx):
                break
        v = current(A, idx)
        if v > TOL and v < best[0]:
            best = (v, tuple(idx))
    return best


if __name__ == "__main__":
    n = int(sys.argv[1]); kmax = int(sys.argv[2]); restarts = int(sys.argv[3])
    A = dedup(stabilizer_states(n))
    print(f"n={n}, |Stab|={len(A)}", flush=True)
    rng = np.random.default_rng(SEED + n)
    out = {}
    prev = None
    for k in range(2, kmax + 1):
        t0 = time.time()
        seeds = []
        if prev is not None:
            # extend previous best by each of a few random extra states
            for _ in range(20):
                cand = int(rng.integers(len(A)))
                if cand not in prev:
                    seeds.append(list(prev) + [cand])
        v, idx = run(A, k, restarts, rng, seeds)
        prev = idx
        out[k] = (v, list(idx))
        print(f"k={k:2d}  lambda_min={v:.12g}  log2={np.log2(v):8.4f} "
              f"  ({time.time()-t0:.1f}s)  idx={list(idx)}", flush=True)
    with open(f"best_n{n}.json", "w") as f:
        json.dump({str(k): v for k, v in out.items()}, f, indent=1)
