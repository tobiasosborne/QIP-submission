"""s11_final_search.py -- normalised global searches for a rank-3 decomposition.

Formulation C (pencil, normalised -- no spurious a+b=1 solutions):
    || ( exp(aX+bY) - a exp(X) - b exp(Y) )/(1-a-b) - Phi ||^2
Formulation D (atoms):
    || sum_i nu_i exp(xi_i Z + eta_i Z') - Phi ||^2   over Z,Z',xi,eta,nu.
Seed 20260731.  Reports the best residual over as many LM restarts as fit in
the time budget.  Note ||Phi||^2 = 4 and the trivial "3 of the 4 amplitudes"
approximation has residual 1.
"""
import numpy as np, time, sys
from scipy.optimize import least_squares
from fast8 import exp_wedge_vec, PHI_E
rng = np.random.default_rng(20260731)

def residC(p):
    X=p[0:28]+1j*p[58:86]; Y=p[28:56]+1j*p[86:114]
    a=p[56]+1j*p[114]; b=p[57]+1j*p[115]; d=1-a-b
    if abs(d)<1e-10: return np.full(256,1e3)
    r=(exp_wedge_vec(a*X+b*Y)-a*exp_wedge_vec(X)-b*exp_wedge_vec(Y))/d - PHI_E
    return np.concatenate([r.real,r.imag])

def residD(p):
    c=p[:65]+1j*p[65:]
    z=c[:28]; zp=c[28:56]; xi=c[56:59]; eta=c[59:62]; nu=c[62:65]
    psi=sum(nu[i]*exp_wedge_vec(xi[i]*z+eta[i]*zp) for i in range(3))
    d=psi-PHI_E
    return np.concatenate([d.real,d.imag])

def run(res,npar,secs,scale,name):
    best=np.inf;k=0;t0=time.time()
    while time.time()-t0<secs:
        s=least_squares(res,rng.normal(scale=scale,size=npar),method='lm',
                        xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=3000)
        k+=1;c=np.sum(s.fun**2)
        if c<best: best=c;bp=s.x
    print("%s scale %.1f : %4d starts, best residual^2 = %.6e"%(name,scale,k,best))
    sys.stdout.flush()
    return best,bp

secs=float(sys.argv[1]) if len(sys.argv)>1 else 120.
for sc in (0.3,1.0,3.0):
    run(residC,116,secs,sc,"formulation C (pencil)")
for sc in (0.3,1.0,3.0):
    run(residD,130,secs,sc,"formulation D (atoms) ")
