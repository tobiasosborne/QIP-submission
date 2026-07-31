"""
Cross-checks of the numerical assertions made in audition.md.

(1) Claim 4 vs Kalra-Sinha: ratio of the two determinant lower bounds.
(2) Claim 6 (det G >= 2^{-T/2}, T = max-weight perfect matching of the nu-matrix
    through non-zero entries) on (a) the Barnes-Wall tensor family, where it must
    be an equality, and (b) all extremal k-tuples found by search.
(3) det G <= e * lambda_min on the same matrices.
All fixed data, no randomness.
"""
import itertools
import numpy as np
from math import factorial, pi, e
from scipy.optimize import linear_sum_assignment
from stab import stabilizer_states, dedup

print("(1) Claim 4  det G >= (pi^2/16)^k/(k!)^2   vs  KS  det G >= (2k)^{-2k}")
print(f"{'k':>3} {'Claim 4 bound':>14} {'KS bound':>14} {'ratio':>12} {'18.2^k/(2 pi k)':>16}")
for k in [2, 3, 5, 10, 20]:
    b4 = (pi ** 2 / 16) ** k / factorial(k) ** 2
    bks = (2.0 * k) ** (-2.0 * k)
    print(f"{k:>3} {b4:14.4e} {bks:14.4e} {b4/bks:12.4e} "
          f"{(pi**2*e**2/4)**k/(2*pi*k):16.4e}")

print("\n(2)+(3) Claim 6 tightness and the AM-GM step")


def T_of(nu):
    k = len(nu)
    C = np.where(np.isfinite(nu), nu, -1e9)      # maximise weight
    r, c = linear_sum_assignment(-C)
    val = C[r, c].sum()
    return val if val > -1e8 else None


print("\n  (a) Barnes-Wall tensor family  |x~>, x in {0,1}^m  (Claim 2)")
print(f"{'m':>2} {'k':>4} {'T':>5} {'det G':>14} {'2^{-T/2}':>14} {'lam_min':>12} {'det/lam':>10}")
v0 = np.array([1, 0], dtype=complex)
v1 = np.array([1, 1], dtype=complex) / (1 + 1j)
for m in range(1, 6):
    cols = []
    for x in itertools.product([0, 1], repeat=m):
        v = np.array([1.0 + 0j])
        for b in x:
            v = np.kron(v, v1 if b else v0)
        cols.append(v)
    S = np.array(cols)
    G = S.conj() @ S.T
    nu = np.where(np.abs(G) > 1e-12, -np.log2(np.maximum(np.abs(G) ** 2, 1e-300)), np.inf)
    T = T_of(nu)
    d = np.linalg.det(G).real
    lam = np.linalg.eigvalsh(G)[0]
    print(f"{m:>2} {2**m:>4} {T:>5.0f} {d:14.6e} {2.0**(-T/2):14.6e} {lam:12.6e} {d/lam:10.4f}")
    assert d >= 2.0 ** (-T / 2) * (1 - 1e-9), "Claim 6 violated"
    assert abs(d - 2.0 ** (-T / 2)) < 1e-9 * max(d, 1e-30), "not tight"

print("\n  (b) extremal k-tuples found by search (n=3)")
A = dedup(stabilizer_states(3))
cfgs = {2: (345, 347), 3: (361, 267, 380), 4: (631, 322, 733, 839),
        5: (361, 376, 982, 134, 1008), 6: (977, 1000, 277, 717, 150, 713),
        7: (111, 738, 608, 63, 530, 170, 4),
        8: (237, 56, 291, 18, 614, 611, 158, 487)}
print(f"{'k':>2} {'T':>4} {'det G':>13} {'2^{-T/2}':>13} {'lam_min':>13} "
      f"{'lam/det':>9} {'KS lam bound':>13}")
for k in sorted(cfgs):
    S = A[list(cfgs[k])]
    G = S.conj() @ S.T
    nu = np.where(np.abs(G) > 1e-12, -np.log2(np.maximum(np.abs(G) ** 2, 1e-300)), np.inf)
    T = T_of(nu)
    d = np.linalg.det(G).real
    lam = np.linalg.eigvalsh(G)[0]
    assert d >= 2.0 ** (-T / 2) * (1 - 1e-9), f"Claim 6 violated at k={k}"
    assert d <= e * lam * (1 + 1e-9), f"AM-GM violated at k={k}"
    assert lam >= (2.0 * k) ** (-2.0 * k) / e, f"KS violated at k={k}"
    assert lam >= (pi ** 2 / 16) ** k / (e * factorial(k) ** 2), f"Claim 4 violated at k={k}"
    print(f"{k:>2} {T:>4.0f} {d:13.6e} {2.0**(-T/2):13.6e} {lam:13.6e} "
          f"{lam/d:9.4f} {(2.0*k)**(-2.0*k)/e:13.4e}")
print("\nall assertions passed")
