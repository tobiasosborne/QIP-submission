"""
Search for k-tuples of n-qubit stabilizer states whose Gram matrix has small
non-zero minimum eigenvalue  lambda_min(G).

lambda*_k = inf over all n and all k-tuples of *linearly independent* stabilizer
states of lambda_min(G).  Mehraban-Tahmasbi conjecture (as used by Kalra-Sinha)
would follow from lambda*_k >= 2^{-k}/C.

Two modes:
  * exhaustive  (small n, small k; s_1 fixed to |0^n> by Clifford transitivity)
  * local search (random restarts + best-improvement single-state swaps)

Seeds fixed -> reproducible.
"""
import sys, itertools, time
import numpy as np
from stab import stabilizer_states, dedup

SEED = 20260731


def lam_min(A, idx):
    S = A[list(idx)]
    G = S.conj() @ S.T
    w = np.linalg.eigvalsh(G)
    return w[0]


def exhaustive(A, k, fix_first=True, tol=1e-10):
    M = len(A)
    best = (np.inf, None)
    if fix_first:
        rest = range(1, M)
        combos = ((0,) + c for c in itertools.combinations(rest, k - 1))
        total = None
    else:
        combos = itertools.combinations(range(M), k)
    for idx in combos:
        S = A[list(idx)]
        G = S.conj() @ S.T
        w = np.linalg.eigvalsh(G)
        if w[0] > tol and w[0] < best[0]:
            best = (w[0], idx)
    return best


def local_search(A, k, restarts=200, iters=60, rng=None, tol=1e-10):
    M = len(A)
    rng = rng or np.random.default_rng(SEED)
    best = (np.inf, None)
    for r in range(restarts):
        idx = list(rng.choice(M, size=k, replace=False))
        cur = lam_min(A, idx)
        if cur <= tol:
            continue
        for it in range(iters):
            improved = False
            order = rng.permutation(k)
            for pos in order:
                cand_best = (cur, idx[pos])
                # try replacing idx[pos] by a random pool of candidates
                pool = rng.choice(M, size=min(M, 400), replace=False)
                for c in pool:
                    if c in idx:
                        continue
                    trial = list(idx)
                    trial[pos] = int(c)
                    v = lam_min(A, trial)
                    if v > tol and v < cand_best[0]:
                        cand_best = (v, int(c))
                if cand_best[1] != idx[pos]:
                    idx[pos] = cand_best[1]
                    cur = cand_best[0]
                    improved = True
            if not improved:
                break
        if cur < best[0]:
            best = (cur, tuple(idx))
    return best


if __name__ == "__main__":
    t0 = time.time()
    print(f"{'n':>2} {'k':>2} {'mode':>10} {'min lambda_min':>16} "
          f"{'log2':>9} {'KS bound e^-1(2k)^-2k':>22} {'2^-k':>10}")
    results = {}
    for n in [1, 2, 3]:
        A = dedup(stabilizer_states(n))
        N = 1 << n
        for k in range(2, min(N, 9) + 1):
            if k > N:
                continue
            if n <= 2 and k <= 4:
                val, idx = exhaustive(A, k)
                mode = "exhaustive"
            elif n == 3 and k <= 3:
                val, idx = exhaustive(A, k)
                mode = "exhaustive"
            else:
                rs = 60 if n == 3 else 200
                val, idx = local_search(A, k, restarts=rs, iters=40)
                mode = "local"
            ks = np.exp(-1) * (2.0 * k) ** (-2.0 * k)
            print(f"{n:>2} {k:>2} {mode:>10} {val:16.10f} {np.log2(val):9.3f} "
                  f"{ks:22.3e} {2.0**-k:10.3e}")
            results[(n, k)] = (val, idx)
            sys.stdout.flush()
    print("elapsed", time.time() - t0)
    np.save("search_results.npy", np.array(
        [(n, k, v) for (n, k), (v, _) in results.items()]))
    for key, (v, idx) in sorted(results.items()):
        print(key, v, idx)
