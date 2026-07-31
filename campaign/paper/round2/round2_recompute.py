#!/usr/bin/env python3
"""Round-2 recomputation: items 1, 7, 8, 11 of the PC decision.

Everything is recomputed from the definitions in final_v2.md sec 4.3-4.7,
with (a) INNER rebuilt from GCDK's own geometric chain and (b) L replaced by
the tighter bound inside the proof of GCDK's Proposition 5.
"""
import numpy as np
from mpmath import mp, mpf, exp, log, pi as MPPI

mp.dps = 40

e14 = exp(mpf(1) / 4)
inv = exp(-mpf(1) / 4)

INNER_old = (1 + e14 / (1 - inv)) ** 2          # GCDK's rounded 5.81 chain
geo_exact = (1 + e14) / (2 * (1 - inv))         # faithful evaluation of their own display
INNER_new = (1 + geo_exact) ** 2
print("e^{1/4}/(1-e^{-1/4})      =", e14 / (1 - inv))
print("(1+e^{1/4})/(2(1-e^-1/4)) =", geo_exact)
print("INNER old =", INNER_old, "  INNER new =", INNER_new)
print("ratio new/old =", INNER_new / INNER_old)


def outer(B):
    s = mpf(0)
    for l in range(0, 4000):
        w = exp(-mpf(l) / 4) * e14 * B(mpf(l))
        s += w if l == 0 else 2 * w
    return s


readings = {
    "R0": lambda L: 1 + log(1 + (L + 1) / 2) / MPPI,
    "R1": lambda L: 1 + log(L + 2) / MPPI,
    "R3": lambda L: mpf("1.09") + log(L + 2) / MPPI,
    "R2": lambda L: mpf(3) / 2 + log(L + 2) / MPPI,
    "R4": lambda L: 1 + log(L + 2),
}

print("\n reading   OUTER      C_pub(old)   C_pub(new)   2C_pub(new)")
C = {}
for k, B in readings.items():
    O = outer(B)
    C[k] = INNER_new * O
    print(f"  {k}   {float(O):9.3f}   {float(INNER_old*O):10.2f}   {float(C[k]):10.2f}   {float(2*C[k]):10.1f}")

# ---------------------------------------------------------------- item 8: L
def L_tight(bH):   # inside the proof of GCDK Prop. 5
    return mpf(1) / 2 + log(1 + mpf(bH) / 2) / MPPI

def L_loose(bH):   # GCDK Cor. 3 (what the paper used)
    return 1 + log(1 + mpf(bH)) / MPPI

print("\n b||H||    L_tight   3/8+L/2   (old 3/8+L/2)")
for e in (0, 3, 6, 9, 12):
    bH = mpf(10) ** e
    print(f"  1e{e:<3}   {float(L_tight(bH)):7.4f}   {float(mpf(3)/8+L_tight(bH)/2):7.4f}   "
          f"{float(mpf(3)/8+L_loose(bH)/2):7.4f}")

# implementable L (unchanged: GCDK Thm 5)
def L_impl(bH, eps):
    return log(1 + 2 * mpf(bH) / (MPPI * mpf(eps))) / MPPI

print("\n L_impl:", [float(L_impl(mpf(10)**a, mpf(10)**b)) for a, b in ((3,-6),(6,-6),(12,-9))])
print(" 3/8+L_impl/2:", [float(mpf(3)/8+L_impl(mpf(10)**a, mpf(10)**b)/2) for a, b in ((3,-6),(6,-6),(12,-9))])

# ------------------------------------------------- item 7a: eps' bookkeeping
eps = mpf(10) ** -6
bH = mpf(10) ** 6
Le = L_impl(bH, eps)
epsp = eps / (8 * (1 + Le))
Lep = L_impl(bH, epsp)
print(f"\n L_eps = {float(Le):.4f}   eps' = {float(epsp):.4e}   L_eps' = {float(Lep):.4f}")
print(f" alpha_N = 3n/4 + (3/4+L_eps')*3n = {float(mpf(3)/4 + (mpf(3)/4+Lep)*3):.3f} n"
      f"   ratio to 3.75n = {float((mpf(3)/4 + (mpf(3)/4+Lep)*3)/mpf('3.75')):.2f}")
aN_info = mpf(3)/4 + (mpf(3)/4 + L_tight(bH)) * 3
print(f" route (N) with tight L: {float(aN_info):.3f} n   ratio to 3.75n = {float(aN_info/mpf('3.75')):.3f}")
aN_old = mpf(3)/4 + (mpf(3)/4 + L_loose(bH)) * 3
print(f" route (N) with loose L (old): {float(aN_old):.3f} n  ratio {float(aN_old/mpf('3.75')):.3f}")

# ------------------------------------------------- items 1 + 11: the ladder
print("\n reading  alpha=0.75n+6C_pub n   rel gap 1/(x n)   gain over 3.75n")
for k in ("R0", "R1", "R3", "R2", "R4"):
    a = mpf("0.75") + 6 * C[k]
    print(f"  {k}   {float(a):12.2f} n   1/({float(2*a):10.2f} n)   {float(a/mpf('3.75')):8.1f}")

# crossovers, from the FINAL L and the FINAL C_pub:  5/8 + ln(1+bH/2)/(2 pi) > C
print("\n reading   ln(1+b||H||/2) crossover   b||H|| ~ e^x")
for k in ("R0", "R2", "R4"):
    x = 2 * MPPI * (C[k] - mpf(5) / 8)
    bh = 2 * (exp(x) - 1)
    print(f"  {k}    {float(x):12.1f}          e^{float(log(bh)):.1f}")

# robustness (item 11c): INNER = 1
print("\n robustness: INNER = 1")
for k in ("R0", "R4"):
    O = outer(readings[k])
    x = 2 * MPPI * (O - mpf(5) / 8)
    bh = 2 * (exp(x) - 1)
    print(f"  {k}: C_pub = {float(O):.2f}   crossover ln(1+bH/2) = {float(x):.1f}  ->  b||H|| ~ e^{float(log(bh)):.1f}")

# it-chair's further tightening (item 11b), reported as a remark only
print("\n it-chair tightening (i)+(ii): min(1/2, e^{-|l|/4}e^{1/4}B(|l|))")
for k in ("R0", "R4"):
    B = readings[k]
    s = mpf(0)
    for l in range(0, 4000):
        w = min(mpf(1) / 2, exp(-mpf(l) / 4) * e14 * B(mpf(l)))
        s += w if l == 0 else 2 * w
    print(f"  {k}: OUTER = {float(s):.3f}  C_pub = {float(INNER_new*s):.1f}")
