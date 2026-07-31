"""
s04_rank3_search.py  --  direct numerical search for an exact rank-3 Gaussian
decomposition of Phi = |M>^{otimes 2}.

Formulation A (chart search):  minimise over N_1,N_2,N_3 in Lambda^2 C^8
     f = dist( Phi , span{ exp_wedge(N_1), exp_wedge(N_2), exp_wedge(N_3) } )^2
     / ||Phi||^2 ,
the coefficients being eliminated by an exact linear least-squares solve.
The chart {a_empty != 0} is dense in the spinor variety, so a zero of f over
the whole variety with linearly independent s_i is approached from this chart.

Formulation B (reduced/pencil system, see Claim 2 of audition.md): minimise
     || exp(aX+bY) - a exp(X) - b exp(Y) - (1-a-b) Phi ||^2
over X,Y in Lambda^2 C^8 and a,b in C.

Both are run with scipy least_squares (Levenberg-Marquardt / trf) from many
random starts.  Seed 20260731.
"""
import numpy as np, time, sys
from scipy.optimize import least_squares
from fast8 import exp_wedge_vec, PHI_E

rng = np.random.default_rng(20260731)
PH = PHI_E / np.linalg.norm(PHI_E)

# ------------------------------------------------------------ formulation A
def residA(p):
    z = (p[:84] + 1j * p[84:]).reshape(3, 28)
    S = np.empty((128, 3), dtype=complex)
    for k in range(3):
        v = exp_wedge_vec(z[k])
        nv = np.linalg.norm(v)
        S[:, k] = v / nv
    c, *_ = np.linalg.lstsq(S, PH, rcond=None)
    r = S @ c - PH
    return np.concatenate([r.real, r.imag])

# ------------------------------------------------------------ formulation B
def residB(p):
    X = p[0:28] + 1j * p[58:86]
    Y = p[28:56] + 1j * p[86:114]
    a = p[56] + 1j * p[114]
    b = p[57] + 1j * p[115]
    r = (exp_wedge_vec(a * X + b * Y) - a * exp_wedge_vec(X) - b * exp_wedge_vec(Y)
         - (1 - a - b) * PHI_E)
    return np.concatenate([r.real, r.imag])

def run(which, budget=60.0, scale=1.0):
    f = residA if which == 'A' else residB
    npar = 168 if which == 'A' else 116
    best = np.inf; bp = None; k = 0
    t0 = time.time()
    while time.time() - t0 < budget:
        p0 = rng.normal(scale=scale, size=npar)
        r = least_squares(f, p0, method='lm', xtol=1e-15, ftol=1e-15,
                          gtol=1e-15, max_nfev=5000)
        c = np.sum(r.fun ** 2); k += 1
        if c < best:
            best = c; bp = r.x
    return best, bp, k

if __name__ == "__main__":
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    for which in ('A', 'B'):
        for sc in (0.3, 1.0, 3.0):
            b, bp, k = run(which, budget, sc)
            print("formulation %s  scale %.1f : %4d starts, best residual^2 = %.6e"
                  % (which, sc, k, b))
            sys.stdout.flush()
