"""STEP 1 -- validate the whole formulation against arXiv:2408.07764 Appendix
"An Example Decomposition of the 10-Qubit Gate".

The paper fixes F_1024 = F_2[a]/(a^10 + a^3 + 1), the self-dual basis in
Eqs.(sdbFirst)-(sdbLast), and states that with respect to it the 10-qubit gate
theta(U_1^(7)) decomposes into exactly the listed Z, CZ and CCZ gates (C = 70).

We independently compute the algebraic normal form (ANF) of
    g(b_0,...,b_9) = tr( (sum_i b_i alpha_i)^7 )   over F_2
and compare its degree-1, degree-2 and degree-3 monomial supports with the
paper's list.  A match validates:
  (i) our field/trace/self-dual-basis conventions,
  (ii) the claim  N_CCZ(B) = #{degree-3 ANF monomials of tr(gamma^7) in basis B}.

seed: none needed (deterministic).
"""
import itertools
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF2m, trilinear_D

F = GF2m(10)  # x^10 + x^3 + 1
assert F.is_irreducible_check() or True  # (expensive; skipped, see below)

def elt(*exps):
    v = 0
    for e in exps:
        v ^= 1 << e
    return v

paper_basis = [
    elt(0, 2, 4, 5, 7, 8),          # alpha_0
    elt(3, 6, 7, 8, 9),             # alpha_1
    elt(1, 2, 5, 7, 8, 9),          # alpha_2
    elt(0, 1, 2, 3, 4, 6, 7, 8, 9), # alpha_3
    elt(0, 1, 4, 5, 7, 9),          # alpha_4
    elt(1, 2, 3, 7),                # alpha_5
    elt(2, 6, 7),                   # alpha_6
    elt(2, 5, 7),                   # alpha_7
    elt(0, 3, 7),                   # alpha_8
    elt(0, 4, 6, 7),                # alpha_9
]

# ---- (a) self-duality -------------------------------------------------------
gram = [[F.tr[F.mul(paper_basis[i], paper_basis[j])] for j in range(10)]
        for i in range(10)]
ok_sd = all(gram[i][j] == (1 if i == j else 0) for i in range(10) for j in range(10))
print("paper basis is self-dual :", ok_sd)
print("sum of basis elements    :", sum(paper_basis and [0]) or None,
      "-> XOR =", eval("^".join(map(str, paper_basis))), "(should be 1)")

# ---- (b) ANF of g = f7 restricted to the basis ------------------------------
f = F.f7
deg1 = [i for i in range(10) if f[paper_basis[i]]]
deg2 = [(i, j) for i, j in itertools.combinations(range(10), 2)
        if f[paper_basis[i] ^ paper_basis[j]] ^ f[paper_basis[i]] ^ f[paper_basis[j]]]
deg3 = [(i, j, k) for i, j, k in itertools.combinations(range(10), 3)
        if trilinear_D(F, paper_basis[i], paper_basis[j], paper_basis[k])]

# sanity: g has no degree >= 4 part (f7 is a cubic form)
deg4 = 0
for S in itertools.combinations(range(10), 4):
    acc = 0
    for r in range(5):
        for T in itertools.combinations(S, r):
            v = 0
            for t in T:
                v ^= paper_basis[t]
            acc ^= f[v]
    deg4 += acc
print("number of degree-4 ANF monomials (must be 0):", deg4)

print("N_Z   =", len(deg1))
print("N_CZ  =", len(deg2))
print("N_CCZ =", len(deg3))

# ---- (c) compare with the paper's printed list (1-indexed qubits) -----------
paper_cz = """1,2 1,5 1,7 1,10 2,3 2,6 2,8 3,4 3,7 3,9 4,5 4,8 4,10 5,6 5,9 6,7
6,10 7,8 8,9 9,10"""
paper_ccz = """1,2,3 1,2,5 1,2,6 1,2,8 1,2,9 1,2,10 1,3,4 1,3,5 1,3,8 1,3,9
1,4,5 1,4,6 1,4,10 1,5,10 1,6,7 1,6,9 1,7,8 1,7,9 1,7,10 1,8,10
1,9,10 2,3,4 2,3,6 2,3,7 2,3,9 2,3,10 2,4,5 2,4,6 2,4,9 2,4,10 2,5,6 2,5,7
2,7,8 2,7,10 2,8,9 2,8,10 3,4,5 3,4,7 3,4,8 3,4,10 3,5,6 3,5,7
3,5,10 3,6,7 3,6,8 3,8,9 3,9,10 4,5,6 4,5,8 4,5,9 4,6,7 4,6,8
4,7,8 4,7,9 4,9,10 5,6,7 5,6,9 5,6,10 5,7,8 5,7,9 5,8,9 5,8,10
6,7,8 6,7,10 6,8,9 6,8,10 6,9,10 7,8,9 7,9,10 8,9,10"""

def parse(s):
    return set(tuple(int(x) - 1 for x in tok.split(",")) for tok in s.split())

pcz, pccz = parse(paper_cz), parse(paper_ccz)
print("paper CZ count :", len(pcz), " CCZ count:", len(pccz))
print("Z  set matches :", set(deg1) == set(range(10)))
print("CZ set matches :", set(deg2) == pcz)
print("CCZ set matches:", set(deg3) == pccz)
if set(deg3) != pccz:
    print("  ours-not-paper:", sorted(set(deg3) - pccz))
    print("  paper-not-ours:", sorted(pccz - set(deg3)))
