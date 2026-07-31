"""
Test of the KEY CANDIDATE LEMMA arising from the Laplace-factorisation proof route.

Derivation (see audition.md, Claim 2):  with x_i = e^{E_i/2} > 0, c_i = |v_i|^2,
   <v, S_c[(S^-A)^dag S^-A] v>  <=  ||A||^2 * Phi(c,x),
where
   Phi(c,x) = int_0^inf ( int_r^inf sqrt( sum_i c_i x_i^3 e^{-2 x_i sigma} ) dsigma )^2 dr.
Equivalently Phi = iint min(sigma,tau) g(sigma) g(tau) dsigma dtau with g = sqrt(u).

CONJECTURED: Phi(c,x) <= 1/2 whenever c_i >= 0, sum c_i = 1, x_i > 0.
Known exact values: single mode (or all x_i equal) => Phi = 1/2 exactly.

This script tests the conjecture numerically.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(271828)


def Phi(c, x, N=400001, tailfac=60.0):
    c = np.asarray(c, float)
    x = np.asarray(x, float)
    xmin = x.min()
    T = tailfac / xmin
    # log-spaced-ish grid: use a grid dense near 0 (scale 1/xmax) and long (scale 1/xmin)
    xmax = x.max()
    s = np.concatenate([
        np.linspace(0, 10.0 / xmax, N // 2, endpoint=False),
        np.geomspace(10.0 / xmax, T, N - N // 2)
    ])
    u = (c[:, None] * x[:, None] ** 3 * np.exp(-2 * x[:, None] * s[None, :])).sum(axis=0)
    g = np.sqrt(u)
    # F(r) = int_r^inf g  -> cumulative from the right
    ds = np.diff(s)
    seg = 0.5 * (g[:-1] + g[1:]) * ds
    F = np.concatenate([np.cumsum(seg[::-1])[::-1], [0.0]])
    # int_0^inf F^2 dr  (add analytic tail: beyond T, F ~ sqrt(c_min-ish)*... negligible)
    val = np.trapezoid(F ** 2, s)
    return val


def check(c, x):
    return Phi(c, x)


print("=== sanity: single mode / all equal x  => 1/2 ===")
for x0 in [0.1, 1.0, 7.0]:
    print(f"  x={x0}: Phi = {Phi([1.0], [x0]):.10f}")
print(f"  d=4 all x=2, c uniform: Phi = {Phi([.25]*4, [2.0]*4):.10f}")

print()
print("=== two modes, c=(c,1-c), x=(1,X): scan ===")
print(f"{'c':>6} {'X':>10} {'Phi':>14}")
best = (0, None)
for c1 in [0.1, 0.25, 0.5, 0.75, 0.9]:
    for X in [1.0, 1.5, 2.0, 3.0, 5.0, 10.0, 30.0, 100.0, 1000.0]:
        v = Phi([c1, 1 - c1], [1.0, X])
        if v > best[0]:
            best = (v, (c1, X))
        print(f"{c1:6.2f} {X:10.1f} {v:14.10f}")
print("max:", best)

print()
print("=== random multi-mode search for Phi > 1/2 ===")
worst = 0.0
warg = None
for trial in range(400):
    d = rng.integers(2, 6)
    c = rng.dirichlet(np.ones(d) * rng.uniform(0.2, 3))
    x = np.exp(rng.uniform(-4, 4, d))
    v = Phi(c, x, N=120001)
    if v > worst:
        worst, warg = v, (c.copy(), x.copy())
print(f"max Phi over 400 random configs: {worst:.10f}")
print("argmax c =", warg[0], "\n         x =", warg[1])

print()
print("=== local maximisation of Phi (d=3) ===")
def negPhi(p):
    d = (len(p) + 1) // 2
    c = np.exp(p[:d]); c = c / c.sum()
    x = np.exp(p[d:])
    return -Phi(c, x, N=120001)

bb = 0
for _ in range(15):
    d = 3
    p0 = np.concatenate([rng.normal(0, 1, d), rng.uniform(-3, 3, d)])
    r = minimize(negPhi, p0, method="Nelder-Mead",
                 options={"maxiter": 2000, "xatol": 1e-8, "fatol": 1e-12})
    if -r.fun > bb:
        bb = -r.fun
        bp = r.x
print(f"best Phi found (d=3 local opt): {bb:.10f}")
d = 3
c = np.exp(bp[:d]); c /= c.sum()
print("  c =", c, " x =", np.exp(bp[d:]))
