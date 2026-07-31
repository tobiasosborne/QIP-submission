"""
S5: classical Curie-Weiss free-energy barrier constants entering Theorem 1.
phi(m) = beta m^2/2 + Hnat((1+m)/2),  Hnat(p) = -p ln p - (1-p) ln(1-p).
Gibbs weight of magnetisation m*n is proportional to exp(n phi(m)) (up to poly(n)).
a(delta) = phi(m*) - phi(delta) > 0  for beta>1, 0<delta<m*.
Also prints the explicit transverse-field threshold of GKZ Prop. 3.19:
 h < min{1/2, 1/beta, exp(-3 beta/(2 delta)), sqrt(a)/(sqrt3 beta e^beta)}.
No randomness.
"""
import numpy as np
from scipy.optimize import brentq
Hn = lambda p: -p*np.log(p)-(1-p)*np.log(1-p)
phi = lambda m,b: b*m*m/2 + Hn((1+m)/2)
print(f"{'beta':>5} {'m*':>8} {'delta':>6} {'a(delta)':>10} {'h_threshold':>12}  {'binding term'}")
for b in [1.5,2.0,3.0,5.0]:
    ms = brentq(lambda m: np.tanh(b*m)-m, 1e-9, 1-1e-12) if b>1 else 0.0
    for d in [0.2,0.5]:
        a = phi(ms,b)-phi(d,b)
        cands = {'1/2':0.5,'1/beta':1/b,'exp(-3b/2d)':np.exp(-3*b/(2*d)),
                 'sqrt(a)/(sqrt3 b e^b)':np.sqrt(max(a,0))/(np.sqrt(3)*b*np.exp(b))}
        k = min(cands,key=cands.get)
        print(f"{b:5.1f} {ms:8.5f} {d:6.2f} {a:10.5f} {cands[k]:12.3e}  {k}")
