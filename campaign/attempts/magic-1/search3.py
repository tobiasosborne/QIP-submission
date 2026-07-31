"""
Faster local search (candidate pruning) for small non-zero lambda_min(Gram)
over k-tuples of n-qubit stabilizer states.

Pruning rationale: a candidate state c that is (nearly) orthogonal to every
current member contributes an isolated ~1 eigenvalue and cannot lower
lambda_min, so we only score the T candidates with largest sum_j |<c|s_j>|^2.

Usage: python3 search3.py <n> <kmin> <kmax> <restarts> [pool]
Seeds fixed.
"""
import sys, time, json
import numpy as np
from stab import stabilizer_states, dedup

SEED = 20260731
TOL = 1e-11


def lam(A, idx):
    B = A[list(idx)]
    return float(np.linalg.eigvalsh(B.conj() @ B.T)[0])


def sweep(A, idx, pool_size):
    M = len(A)
    k = len(idx)
    cur = lam(A, idx)
    improved = False
    for pos in range(k):
        keep = [idx[j] for j in range(k) if j != pos]
        B = A[keep]
        Gsub = B.conj() @ B.T
        ov = A.conj() @ B.T                       # (M,k-1)
        score = np.sum(np.abs(ov) ** 2, axis=1)
        if pool_size < M:
            cand = np.argpartition(-score, pool_size)[:pool_size]
        else:
            cand = np.arange(M)
        o = ov[cand]
        G = np.empty((len(cand), k, k), dtype=complex)
        G[:, :k - 1, :k - 1] = Gsub
        G[:, k - 1, :k - 1] = o
        G[:, :k - 1, k - 1] = o.conj()
        G[:, k - 1, k - 1] = 1.0
        w = np.linalg.eigvalsh(G)[:, 0]
        w = np.where(w > TOL, w, np.inf)
        j = int(np.argmin(w))
        if w[j] < cur - 1e-14:
            idx[pos] = int(cand[j])
            cur = w[j]
            improved = True
    return improved, cur


def run(A, k, restarts, rng, pool, seeds=()):
    M = len(A)
    best = (np.inf, None)
    starts = [list(s) for s in seeds]
    starts += [list(rng.choice(M, size=k, replace=False)) for _ in range(restarts)]
    for st in starts:
        idx = [int(x) for x in st]
        if lam(A, idx) <= TOL:
            continue
        cur = None
        for _ in range(40):
            imp, cur = sweep(A, idx, pool)
            if not imp:
                break
        if cur is not None and cur > TOL and cur < best[0]:
            best = (cur, tuple(idx))
    return best


if __name__ == "__main__":
    n = int(sys.argv[1]); kmin = int(sys.argv[2]); kmax = int(sys.argv[3])
    restarts = int(sys.argv[4])
    pool = int(sys.argv[5]) if len(sys.argv) > 5 else 3000
    A = dedup(stabilizer_states(n))
    print(f"n={n}, |Stab|={len(A)}, pool={pool}", flush=True)
    rng = np.random.default_rng(SEED + 7 * n)
    out = {}
    prev = None
    try:
        with open(f"best_n{n-1}.json") as f:
            lower = json.load(f)
    except Exception:
        lower = {}
    for k in range(kmin, kmax + 1):
        t0 = time.time()
        seeds = []
        if prev is not None:
            for _ in range(30):
                c = int(rng.integers(len(A)))
                if c not in prev:
                    seeds.append(list(prev) + [c])
        v, idx = run(A, k, restarts, rng, pool, seeds)
        prev = idx
        out[k] = (v, list(idx))
        print(f"k={k:2d}  lambda_min={v:.12g}  log2={np.log2(v):9.4f} "
              f" ({time.time()-t0:.1f}s)  idx={list(idx)}", flush=True)
        with open(f"best_n{n}.json", "w") as f:
            json.dump({str(kk): vv for kk, vv in out.items()}, f, indent=1)
