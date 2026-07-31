"""s10_lemma_tests.py -- stress tests of the CLASSIFICATION LEMMA
   'Z ^ Z' = e_A + e_B  =>  Z, Z' have zero A-B mixed block'.
Test 1: impose ||Z_mixed||^2 = 1 and see whether Z^Z' = T is still solvable.
Test 2: impose Pf(Z_A) = 0 likewise.
Both should be infeasible if the lemma holds.  Seed 4242."""
import numpy as np, time, sys
from scipy.optimize import least_squares
from fast8 import wedge_ZZ, T4, PAIRS, pf_sub
rng = np.random.default_rng(4242)
A = [0,1,2,3]
mix = [t for t,(i,j) in enumerate(PAIRS) if (i in A)!=(j in A)]
def split(p):
    return p[:28]+1j*p[56:84], p[28:56]+1j*p[84:112]
def run(res, secs, name):
    best=np.inf; t0=time.time(); k=0
    while time.time()-t0<secs:
        s=least_squares(res, rng.normal(size=112), method='lm',
                        xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=3000)
        k+=1; c=np.sum(s.fun**2)
        if c<best: best=c; bp=s.x
    print("%s: %d starts, best residual^2 = %.4e" % (name,k,best)); sys.stdout.flush()
    return bp
def res1(p):
    z,zp=split(p); d=wedge_ZZ(z,zp)-T4
    return np.concatenate([d.real,d.imag,[np.linalg.norm(z[mix])**2-1.0]])
def res2(p):
    z,zp=split(p); d=wedge_ZZ(z,zp)-T4; pf=pf_sub(z,15)
    return np.concatenate([d.real,d.imag,[pf.real,pf.imag]])
bp=run(res1,45,"Test 1  ||Z_mix||^2 = 1")
z,zp=split(bp)
print("   ||Z^Z'-T||^2 = %.3e , ||Z_mix||^2 = %.4f" %
      (np.linalg.norm(wedge_ZZ(z,zp)-T4)**2, np.linalg.norm(z[mix])**2))
run(res2,45,"Test 2  Pf(Z_A) = 0    ")
