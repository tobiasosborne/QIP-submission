"""s12_degenerate_stratum.py

After Claim 8' (audition.md) the only unresolved stratum of V = {Z^Z' = e_A+e_B}
is the one where ALL FOUR pure blocks are degenerate:
      Pf(Z_A) = Pf(Z_B) = Pf(Z'_A) = Pf(Z'_B) = 0,
i.e. alpha, gamma, alpha', gamma' are all DECOMPOSABLE 2-forms on C^4.
This script searches that stratum directly: it parametrises
      alpha = u1 ^ u2 , gamma = u3 ^ u4 , alpha' = u5 ^ u6 , gamma' = u7 ^ u8
(u_i in C^4) and leaves the mixed blocks M, M' free (16 complex each), then
minimises ||Z ^ Z' - T||^2.   64 complex = 128 real parameters, 70 complex
equations.  If the best residual stays bounded away from 0 the stratum is empty
and the classification lemma is complete.
Seed 20260731.
"""
import numpy as np, time, sys
from scipy.optimize import least_squares
from fast8 import wedge_ZZ, T4, PAIRS, pf_sub
rng = np.random.default_rng(20260731)
A = [0,1,2,3]
IA = [t for t,(i,j) in enumerate(PAIRS) if i in A and j in A]
IB = [t for t,(i,j) in enumerate(PAIRS) if i not in A and j not in A]
IM = [t for t,(i,j) in enumerate(PAIRS) if (i in A) != (j in A)]
P4 = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

def wedge_vec(u, v):           # u,v in C^4 -> 6 coords of u^v on Lambda^2 C^4
    return np.array([u[i]*v[j]-u[j]*v[i] for (i,j) in P4])

def assemble(p):
    c = p[:64] + 1j*p[64:]
    U = c[:32].reshape(8,4)
    M = c[32:48]; Mp = c[48:64]
    z = np.zeros(28, dtype=complex); zp = np.zeros(28, dtype=complex)
    z[IA]  = wedge_vec(U[0], U[1]); z[IB]  = wedge_vec(U[2], U[3])
    zp[IA] = wedge_vec(U[4], U[5]); zp[IB] = wedge_vec(U[6], U[7])
    z[IM] = M; zp[IM] = Mp
    return z, zp

def res(p):
    z, zp = assemble(p)
    d = wedge_ZZ(z, zp) - T4
    return np.concatenate([d.real, d.imag])

secs = float(sys.argv[1]) if len(sys.argv) > 1 else 120.
best = np.inf; k = 0; t0 = time.time()
while time.time() - t0 < secs:
    for sc in (0.5, 1.0, 2.0):
        s = least_squares(res, rng.normal(scale=sc, size=128), method='lm',
                          xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=2000)
        k += 1; c = np.sum(s.fun**2)
        if c < best: best = c; bp = s.x
print("degenerate stratum: %d starts, best ||Z^Z'-T||^2 = %.6e" % (k, best))
z, zp = assemble(bp)
print("   Pf(Z_A)=%.2e Pf(Z_B)=%.2e Pf(Z'_A)=%.2e Pf(Z'_B)=%.2e (all forced 0 by construction)"
      % (abs(pf_sub(z,15)), abs(pf_sub(z,240)), abs(pf_sub(zp,15)), abs(pf_sub(zp,240))))
print("   ||T||^2 = %.1f" % np.linalg.norm(T4)**2)
