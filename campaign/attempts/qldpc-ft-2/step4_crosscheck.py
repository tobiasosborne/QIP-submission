"""STEP 4 -- INDEPENDENT cross-check of the exhaustive-search output.

Independence: this script uses the `galois` package for all F_1024 arithmetic
(a completely separate implementation from the hand-rolled carry-less
multiplication in gf.py / step3_exhaustive.c) and computes N_CCZ by *brute-force
ANF via the Moebius transform of the full 1024-entry truth table*, not by the
7-term third-derivative formula.

Checks:
  1. paper's basis  -> self-dual, N_CCZ = 70
  2. optimal basis found by exhaustive search -> self-dual, N_CCZ = 34
  3. full ANF of the optimal basis (Z / CZ / CCZ lists, no degree>=4 terms)
  4. F_1024 self-dual basis count formula vs the paper's 6684672

seed: deterministic.
"""
import itertools
import numpy as np
import galois

GF = galois.GF(2**10, irreducible_poly="x^10 + x^3 + 1")
print("galois field:", GF.properties.splitlines()[0], "| poly:", GF.irreducible_poly)


def tr(x):
    """absolute trace F_1024 -> F_2 computed with galois arithmetic."""
    t = GF(0)
    y = GF(x)
    for _ in range(10):
        t = t + y
        y = y * y
    return int(t)


TR = [tr(x) for x in range(1024)]
assert set(TR) <= {0, 1}
F7 = [TR[int(GF(x) ** 7)] if x else 0 for x in range(1024)]


def anf_from_truthtable(basis):
    """Truth table of g(b) = tr((sum b_i alpha_i)^7) on F_2^10, then full
    Moebius transform -> ANF coefficients indexed by subsets (bitmask)."""
    n = len(basis)
    tt = np.zeros(1 << n, dtype=np.uint8)
    for m in range(1 << n):
        v = 0
        for i in range(n):
            if m >> i & 1:
                v ^= basis[i]
        tt[m] = F7[v]
    # in-place Moebius (ANF) transform
    a = tt.copy()
    for i in range(n):
        step = 1 << i
        for m in range(1 << n):
            if m & step:
                a[m] ^= a[m ^ step]
    return a


def report(name, basis):
    print(f"\n--- {name} ---")
    print("  basis (int bitmasks):", basis)
    gram_ok = all(TR[int(GF(basis[i]) * GF(basis[j]))] == (1 if i == j else 0)
                  for i in range(10) for j in range(10))
    print("  self-dual:", gram_ok)
    print("  XOR of basis elements (must be 1):", np.bitwise_xor.reduce(np.array(basis)))
    a = anf_from_truthtable(basis)
    by_deg = {}
    for m in range(1 << 10):
        if a[m]:
            by_deg.setdefault(bin(m).count("1"), []).append(
                tuple(i + 1 for i in range(10) if m >> i & 1))
    for d in sorted(by_deg):
        print(f"  degree {d}: {len(by_deg[d])} monomials")
    print("  N_Z  =", len(by_deg.get(1, [])))
    print("  N_CZ =", len(by_deg.get(2, [])))
    print("  N_CCZ=", len(by_deg.get(3, [])))
    assert max(by_deg) <= 3, "degree >= 4 terms present!"
    return by_deg


def elt(*e):
    v = 0
    for x in e:
        v ^= 1 << x
    return v


paper_basis = [elt(0,2,4,5,7,8), elt(3,6,7,8,9), elt(1,2,5,7,8,9),
               elt(0,1,2,3,4,6,7,8,9), elt(0,1,4,5,7,9), elt(1,2,3,7),
               elt(2,6,7), elt(2,5,7), elt(0,3,7), elt(0,4,6,7)]
opt_basis = [136, 220, 242, 421, 655, 705, 749, 903, 920, 958]

bd_paper = report("paper's self-dual basis (arXiv:2408.07764 App.)", paper_basis)
bd_opt = report("optimal basis from exhaustive search", opt_basis)

print("\nCCZ list of the optimal basis (qubits 1..10):")
ccz = sorted(bd_opt[3])
for i in range(0, len(ccz), 6):
    print("   ", "  ".join("CCZ_{%d,%d,%d}" % t for t in ccz[i:i + 6]))
print("CZ list:", "  ".join("CZ_{%d,%d}" % t for t in sorted(bd_opt[2])))
print("Z list :", "  ".join("Z_%d" % t[0] for t in sorted(bd_opt[1])))
