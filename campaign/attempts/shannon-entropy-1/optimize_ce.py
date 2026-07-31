"""
Optimise the counterexample family to (a) maximise the excess over g_{d^2}(delta)
and (b) find the largest delta at which g_{d^2} is violated.

General family F(d, delta; eps, s):
    diagonal 'background':  P(0,0) = eps,  P(i,i) = (1-eps)/(d-1),  i=1..d-1
    Q = P with mass delta removed from cell (0,0) and spread uniformly over the
        d(d-1) off-diagonal cells   (requires eps >= delta)
    -> TV(P,Q) = delta exactly.
Also a 2-parameter refinement where the background is (eps, u, u, ..., u).

Everything checked with an independent brute-force TV / MI evaluation.
Fixed seeds; natural logs.
"""
import numpy as np
from scipy.optimize import minimize_scalar, minimize

def Hf(p):
    p = np.asarray(p, float).ravel(); p = p[p > 0]
    return float(-np.sum(p*np.log(p)))

def MI(P):  return Hf(P.sum(1)) + Hf(P.sum(0)) - Hf(P)
def TV(P,Q): return 0.5*float(np.abs(P-Q).sum())
def h2(t):  return 0.0 if t<=0 or t>=1 else float(-t*np.log(t)-(1-t)*np.log(1-t))
def gK(delta,K):
    if K<=1: return 0.0
    return h2(delta)+delta*np.log(K-1) if delta<=1-1.0/K else float(np.log(K))

def build(d, delta, eps):
    if eps < delta - 1e-15 or eps >= 1: return None
    P = np.zeros((d,d)); Q = np.zeros((d,d))
    P[0,0] = eps
    for i in range(1,d):
        P[i,i] = (1-eps)/(d-1); Q[i,i] = (1-eps)/(d-1)
    Q[0,0] = eps-delta
    m = d*(d-1)
    for i in range(d):
        for j in range(d):
            if i!=j: Q[i,j] = delta/m
    return P,Q

def val(d, delta, eps):
    b = build(d,delta,eps)
    if b is None: return -1e9
    P,Q = b
    assert abs(TV(P,Q)-delta) < 1e-12
    return MI(P)-MI(Q)

def best_eps(d, delta):
    r = minimize_scalar(lambda e: -val(d,delta,e), bounds=(delta, 0.999), method='bounded',
                        options={'xatol':1e-12})
    return -r.fun, r.x

if __name__=='__main__':
    print('=== best over donor mass eps ===')
    print(f'{"d":>3} {"delta":>9} {"best DeltaI":>13} {"eps*":>10} {"g_{d^2}":>12} {"excess":>12}')
    for d in [3,4,5,8,16]:
        for delta in [0.1,0.05,0.03,0.02,0.01,0.005,0.001]:
            v,e = best_eps(d,delta)
            g = gK(delta,d*d)
            print(f'{d:3d} {delta:9.4g} {v:13.8f} {e:10.6f} {g:12.8f} {v-g:12.3e}'
                  + ('   <-- VIOLATION' if v>g+1e-12 else ''))
        print()

    print('=== largest delta with a violation (bisection) ===')
    for d in [3,4,5,8,16,32]:
        lo, hi = 1e-6, 0.5
        if best_eps(d,lo)[0] <= gK(lo,d*d):
            print(f'd={d}: no violation even at delta=1e-6'); continue
        for _ in range(60):
            mid = 0.5*(lo+hi)
            if best_eps(d,mid)[0] > gK(mid,d*d): lo = mid
            else: hi = mid
        v,e = best_eps(d,lo)
        print(f'd={d:3d}: violation for all delta <~ {lo:.5f}   (at that delta DeltaI={v:.8f}, '
              f'g={gK(lo,d*d):.8f}, eps*={e:.5f})')
