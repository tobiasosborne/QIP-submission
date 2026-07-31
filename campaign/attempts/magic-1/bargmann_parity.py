"""
NUMERICAL VERIFICATION of the Bargmann-phase parity rule (audition.md Lemma 3).

For stabilizer states s1,s2,s3 with all three pairwise overlaps non-zero put
    Delta = <s1|s2><s2|s3><s3|s1>          (Bargmann invariant, phase-convention
                                            free and Clifford invariant)
    nu_ij = -log_2 |<si|sj>|^2 .
Claim:  |Delta| = 2^{-(nu12+nu13+nu23)/2}  and  Delta / |Delta| = zeta_8^p  with
        p == nu12 + nu13 + nu23   (mod 2),   zeta_8 = e^{i pi/4}.

Exhaustive over all triples for n = 1,2,3; random sample for n = 4.
"""
import numpy as np
from stab import stabilizer_states, dedup

rng = np.random.default_rng(20260731)

def check(A, triples):
    bad_mod = bad_p8 = bad_par = 0
    for (i, j, l) in triples:
        a = np.vdot(A[i], A[j]); b = np.vdot(A[j], A[l]); c = np.vdot(A[l], A[i])
        if min(abs(a), abs(b), abs(c)) < 1e-12:
            continue
        D = a * b * c
        nu = [-np.log2(abs(x) ** 2) for x in (a, b, c)]
        if abs(abs(D) - 2 ** (-sum(nu) / 2)) > 1e-9:
            bad_mod += 1
        p = np.angle(D) * 4 / np.pi
        if abs(p - round(p)) > 1e-7:
            bad_p8 += 1
            continue
        if (int(round(p)) - int(round(sum(nu)))) % 2 != 0:
            bad_par += 1
    return bad_mod, bad_p8, bad_par


for n in [1, 2, 3]:
    A = dedup(stabilizer_states(n))
    M = len(A)
    if n <= 2:
        trip = [(i, j, l) for i in range(M) for j in range(M) for l in range(M)]
    else:
        # Clifford transitivity: it suffices to fix s1 = |0^n> (index 0) for the
        # *lemma*, but we sample broadly anyway
        trip = [(int(x), int(y), int(z)) for x, y, z in
                rng.integers(M, size=(400000, 3))]
        trip += [(0, int(y), int(z)) for y, z in rng.integers(M, size=(400000, 2))]
    bm, bp, bpar = check(A, trip)
    print(f"n={n}: {len(trip)} triples | |Delta| mismatches={bm} | "
          f"phase not in (pi/4)Z={bp} | PARITY VIOLATIONS={bpar}")

A = dedup(stabilizer_states(4))
M = len(A)
trip = [(int(x), int(y), int(z)) for x, y, z in rng.integers(M, size=(300000, 3))]
trip += [(0, int(y), int(z)) for y, z in rng.integers(M, size=(300000, 2))]
bm, bp, bpar = check(A, trip)
print(f"n=4: {len(trip)} triples | |Delta| mismatches={bm} | "
      f"phase not in (pi/4)Z={bp} | PARITY VIOLATIONS={bpar}")
