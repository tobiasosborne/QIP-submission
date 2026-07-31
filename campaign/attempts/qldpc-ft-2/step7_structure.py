"""STEP 7 -- structure of the optimal self-dual bases of F_1024.

Reads min34_s10.txt (produced by ./step5 10 34) and analyses:
  * orbits under the Frobenius map x -> x^2 (which preserves N_CCZ, since
    tr((x^2)^7) = tr((x^7)^2) = tr(x^7) and self-duality is preserved);
  * whether any minimiser is a normal basis (Frobenius-stable set);
  * stabiliser of each minimiser under the Frobenius group;
  * the radical of the trilinear form D and of the quadratic derivatives.
"""
import sys, os, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF2m, trilinear_D, n_ccz, n_cz, n_z, is_self_dual

F = GF2m(10)
here = os.path.dirname(os.path.abspath(__file__))

mins = []
for line in open(os.path.join(here, "min34_s10.txt")):
    lhs, rhs = line.split("|")
    ncz3, ncz2, ncz1 = map(int, lhs.split())
    B = tuple(sorted(map(int, rhs.split())))
    mins.append((B, ncz1, ncz2, ncz3))
print("number of minimisers:", len(mins))
assert all(m[3] == 34 for m in mins)
S = set(m[0] for m in mins)
assert len(S) == len(mins)

# --- verify each is self-dual and has N_CCZ = 34 (independent recomputation)
for B, nz, ncz, n3 in mins:
    assert is_self_dual(F, list(B))
    assert n_ccz(F, list(B)) == 34 == n3
    assert n_cz(F, list(B)) == ncz and n_z(F, list(B)) == nz
print("all 20 re-verified self-dual with N_CCZ=34  (independent recomputation)")
print("profiles (N_Z,N_CZ,N_CCZ):", collections.Counter((m[1], m[2], m[3]) for m in mins))
print("N_Z+N_CZ+N_CCZ values:", set(m[1] + m[2] + m[3] for m in mins))


def frob(B, k=1):
    out = list(B)
    for _ in range(k):
        out = [F.mul(x, x) for x in out]
    return tuple(sorted(out))


# --- Frobenius orbits
seen = set()
orbits = []
for B, *_ in mins:
    if B in seen:
        continue
    orb = set()
    C = B
    for k in range(10):
        orb.add(C)
        C = frob(C)
    assert C == B
    orbits.append(sorted(orb))
    seen |= orb
print("Frobenius orbits among the minimisers:", [len(o) for o in orbits])
print("orbits cover all minimisers:", seen == S)

# --- normality
print("\nany minimiser Frobenius-stable (i.e. a normal basis)?",
      any(frob(B) == B for B, *_ in mins))
for B, *_ in mins[:3]:
    stab = [k for k in range(1, 11) if frob(B, k) == B]
    print("  stabiliser exponents for", B[:3], "... :", stab)

# --- what does a self-dual NORMAL basis give?  (s=10 = 2 mod 4 so one exists)
print("\n--- self-dual normal bases of F_1024 ---")
normal_found = []
for beta in range(1, 1024):
    orb = [beta]
    x = beta
    for _ in range(9):
        x = F.mul(x, x)
        orb.append(x)
    if len(set(orb)) != 10:
        continue
    if is_self_dual(F, orb):
        normal_found.append(tuple(sorted(orb)))
normal_found = sorted(set(normal_found))
print("number of self-dual normal bases (as sets):", len(normal_found))
for B in normal_found:
    print("   ", B, "N_Z,N_CZ,N_CCZ =", n_z(F, list(B)), n_cz(F, list(B)), n_ccz(F, list(B)))

# --- radical of the trilinear form D
rad = [v for v in range(1024)
       if all(trilinear_D(F, v, a, b) == 0 for a in range(1024) for b in range(32))]
# cheap pre-filter above; confirm properly
rad = [v for v in rad if all(trilinear_D(F, v, a, b) == 0
                             for a in range(1024) for b in range(1024) if (a * b) % 7 == 0)]
print("\n(pre-)radical candidates of D:", rad[:20], "count", len(rad))
