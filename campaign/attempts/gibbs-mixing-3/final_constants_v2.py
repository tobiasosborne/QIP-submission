#!/usr/bin/env python3
"""
final_constants_v2.py  --  repairs round (final_v2)

Re-derivation of the *reconstructed* constant C_pub in GCDK's
`lem:ADiscBound` (arXiv:2405.20322v2, apx:DiscNormBound, main.tex l. 2058-2185),
now including referee 2's fifth reading R0 built on GCDK's OWN
`prop:TruncatedIntegral` (l. 1971), which the authors themselves use at l. 1407.

The appendix chain (verified line by line against main.tex l. 2100-2170):

  (i)  ||S_c[D]|| <= sum_{l in Z} e^{-|l|/4} e^{1/4} B(|l|) * max_{k,j}||D_{[k,j]}||
       where B bounds ||S^pm||_{inf->inf} for the modified Hamiltonian
       H'_lambda = H_{[k,k]} + H_{[j,j]} - lambda I,  ||H'_lambda|| <= |l| + 1.
  (ii) max_{k,j}||D_{[k,j]}|| <= (||A|| + ||S^-[A] - Atilde||)^2
       <= (1 + e^{1/4}/(1-e^{-1/4}))^2 ||A^dag A||        [l. 2166 + l. 2155]

  C_pub = INNER * OUTER,  INNER = (1 + e^{1/4}/(1-e^{-1/4}))^2,
  OUTER = sum_{l in Z} e^{-|l|/4} e^{1/4} B(|l|).

Readings of B(L), L := |l|,  with ||H'_lambda|| <= L+1:

  R0  prop:TruncatedIntegral (l. 1971), GCDK's own DIRECT bound on ||S^pm||:
          ||S^pm||_{inf->inf} <= 1 + (1/pi) ln(1 + ||H||/2)
      =>  B(L) = 1 + (1/pi) ln(1 + (L+1)/2)
  R1  cor:concreteBounds applied directly to S^pm (audition's reading; NOT faithful
      -- cor:concreteBounds bounds ||S^{[fhat]}||, not ||S^pm||):
          B(L) = 1 + ln(L+2)/pi
  R2  faithful use of cor:concreteBounds via S^pm = I/2 +- S^{[fhat_G]}:
          B(L) = 3/2 + ln(L+2)/pi
  R3  as R2 but with the sharper 0.59 that cor:concreteBounds' own PROOF gives:
          B(L) = 1.09 + ln(L+2)/pi
  R4  the appendix's literal shorthand (ln(L+2)+c), c=1 (drops the 1/pi; a typo):
          B(L) = 1 + ln(L+2)

Everything below is float64 with a 60-digit mpmath cross-check of the two sums.
"""
import math
from mpmath import mp, mpf, exp as mexp, log as mlog, pi as mpi

mp.dps = 60

# ---------------------------------------------------------------- INNER
tail = math.exp(0.25) / (1.0 - math.exp(-0.25))
INNER = (1.0 + tail) ** 2

tail_hp = mexp(mpf(1) / 4) / (1 - mexp(-mpf(1) / 4))
INNER_hp = (1 + tail_hp) ** 2

print("=" * 78)
print("I.  INNER factor   (max_{k,j} ||D_{[k,j]}|| <= INNER * ||A^dag A||)")
print("=" * 78)
print(f"  e^(1/4)/(1-e^(-1/4))          = {tail:.6f}    (GCDK write '<= 5.81', l. 2166)")
print(f"  INNER = (1 + that)^2          = {INNER:.4f}")
print(f"  INNER  (60-digit)             = {mp.nstr(INNER_hp, 20)}")

# ---------------------------------------------------------------- OUTER
READINGS = {
    "R0": ("prop:TruncatedIntegral (l.1971), used by GCDK at l.1407 -- their own bound on ||S^pm||",
           lambda L: 1.0 + math.log(1.0 + (L + 1.0) / 2.0) / math.pi,
           lambda L: 1 + mlog(1 + (mpf(L) + 1) / 2) / mpi),
    "R1": ("cor:concreteBounds applied directly to S^pm (audition; not faithful)",
           lambda L: 1.0 + math.log(L + 2.0) / math.pi,
           lambda L: 1 + mlog(mpf(L) + 2) / mpi),
    "R2": ("cor:concreteBounds via S^pm = I/2 +- S^[fhat_G]  (faithful to that corollary)",
           lambda L: 1.5 + math.log(L + 2.0) / math.pi,
           lambda L: mpf(3) / 2 + mlog(mpf(L) + 2) / mpi),
    "R3": ("as R2 but with the 0.59 from cor:concreteBounds' own proof",
           lambda L: 1.09 + math.log(L + 2.0) / math.pi,
           lambda L: mpf("1.09") + mlog(mpf(L) + 2) / mpi),
    "R4": ("the appendix's literal shorthand (ln(L+2)+c), c=1 -- drops the 1/pi (typo)",
           lambda L: 1.0 + math.log(L + 2.0),
           lambda L: 1 + mlog(mpf(L) + 2)),
}

NTERM = 4000  # e^{-1000} kills the tail utterly


def outer(Bf):
    s = Bf(0)
    for L in range(1, NTERM):
        s += 2.0 * math.exp(-L / 4.0) * Bf(L)
    return math.exp(0.25) * s


def outer_hp(Bf):
    s = Bf(0)
    for L in range(1, 600):
        s += 2 * mexp(-mpf(L) / 4) * Bf(L)
    return mexp(mpf(1) / 4) * s


print()
print("=" * 78)
print("II. OUTER factor and the reconstructed C_pub = INNER x OUTER")
print("=" * 78)
print(f"{'read':<5}{'B(L)':<34}{'OUTER':>10}{'C_pub':>10}   2C_pub")
print("-" * 78)
res = {}
for key in ("R0", "R1", "R3", "R2", "R4"):
    desc, Bf, Bh = READINGS[key]
    O = outer(Bf)
    C = INNER * O
    Oh = outer_hp(Bh)
    Ch = INNER_hp * Oh
    assert abs(float(Ch) - C) < 1e-9, (key, C, float(Ch))
    res[key] = C
    label = {"R0": "1+(1/pi)ln(1+(L+1)/2)", "R1": "1+ln(L+2)/pi",
             "R2": "3/2+ln(L+2)/pi", "R3": "1.09+ln(L+2)/pi",
             "R4": "1+ln(L+2)"}[key]
    print(f"{key:<5}{label:<34}{O:>10.4f}{C:>10.2f}{2*C:>10.1f}")
print("-" * 78)
lo, hi = min(res.values()), max(res.values())
print(f"  bracket over the five readings: [{lo:.1f}, {hi:.1f}]"
      f"   ->  quoted as ~650-1250, i.e. of order 10^3")
print(f"  coefficient of ||T^dag[I]|| in ||D|| is 2*C_pub (two S_c[D] terms):"
      f"  [{2*lo:.0f}, {2*hi:.0f}]")
print(f"  ratio hi/lo = {hi/lo:.3f}  (the reading dependence is a factor ~1.9)")

# --------------------------------------------------- the ladder / crossover
print()
print("=" * 78)
print("III. The three-certificate ladder for the coefficient of ||T^dag[I]||")
print("=" * 78)


def Lnaive(bH):
    return 1.0 + math.log(1.0 + bH) / math.pi


print(f"{'b||H||':>8}{'L':>9}{'(N) 3/8+L/2':>14}{'x over 1/2':>12}")
for e in (0, 3, 6, 9, 12):
    bH = 10.0 ** e
    L = Lnaive(bH)
    N = 3.0 / 8 + L / 2
    print(f"{'1e%d'%e:>8}{L:>9.3f}{N:>14.3f}{N/0.5:>11.2f}x")

print()
print("  implementable L_impl = ln(1+2 b||H||/(pi eps))/pi  (GCDK thm:SImp);")
print("  the CERTIFICATE it yields is 3/8 + L_impl/2 -- the two are different numbers:")
for bH, eps in ((1e3, 1e-6), (1e6, 1e-6), (1e12, 1e-9)):
    Li = math.log(1.0 + 2.0 * bH / (math.pi * eps)) / math.pi
    N = 3.0 / 8 + Li / 2
    print(f"    b||H||={bH:.0e}, eps={eps:.0e}:  L_impl = {Li:6.3f}"
          f"   ->  3/8+L_impl/2 = {N:6.3f}  ({N/0.5:5.2f}x over 1/2)")

print()
for key in ("R0", "R2"):
    C = res[key]
    # 3/8 + L/2 > C  <=>  L > 2C - 3/4  <=>  1+ln(1+bH)/pi > 2C-3/4
    lnbH = math.pi * (2 * C - 0.75 - 1.0)
    print(f"  crossover, naive (N) exceeds published ({key}, C_pub={C:.1f}):"
          f"  ln(1+b||H||) > {lnbH:.1f}")
print("  => under EVERY reading the reconstructed published constant is never")
print("     quantitatively better than the elementary bound in any physical regime.")

# --------------------------------------------------- lattice model
print()
print("=" * 78)
print("IV. GCDK's own Pauli-lattice model:  ||T|| = ||T^dag[I]|| = 3n")
print("     (site term  T_a = sx (x) sx - sy (x) sy + sz (x) sz = 4|Om><Om| - I,")
print("      spectrum {3,-1,-1,-1}, ||T_a|| = 3; site terms act on disjoint")
print("      tensor factors of the two copies and commute, so ||T|| = 3n.)")
print("=" * 78)
gapT = 0.5  # GCDK thr:spectral_gap_continuous_intro: Delta >= 1/2 for beta < beta*
rows = []
# NB the coefficient of ||T^dag[I]|| in ||D|| is TWICE the coefficient in
# ||S_c[D]||, because D contains the two terms S_c[D](x)I and I(x)conj(S_c[D]).
T_cert = 0.25 * 3 + 2 * 0.5 * 3      # this work: 1/4||T|| + 2*(1/2)*||T^dag[I]||
L6 = Lnaive(1e6)
N_cert = 0.25 * 3 + 2 * (3.0 / 8 + L6 / 2) * 3
rows.append(("this work (T), coefficient 1/2 inside", T_cert))
rows.append(("naive (N) at b||H||=1e6", N_cert))
for key in ("R0", "R2"):
    rows.append((f"published (G), reading {key}", 0.25 * 3 + 2 * res[key] * 3))
print(f"{'certificate for ||D||':<44}{'value':>12}{'rel gap D/||D||':>20}")
for name, v in rows:
    print(f"{name:<44}{v:>10.4g} n   1/({v/gapT:9.4g} n)")
print()
for key in ("R0", "R2"):
    G = 0.25 * 3 + 2 * res[key] * 3
    print(f"  improvement over published, reading {key}: {G/T_cert:8.1f}x")
print(f"  improvement over naive (N) at b||H||=1e6:      {N_cert/T_cert:8.2f}x")
print()
print("  HONEST HEADLINE: the improvement over the reconstructed published")
print(f"  constant is of order 10^3, reading-dependent, in the bracket"
      f" [{0.25*3+2*lo*3:.0f}n/{T_cert:.2f}n = {(0.25*3+2*lo*3)/T_cert:.0f}x,"
      f" {(0.25*3+2*hi*3)/T_cert:.0f}x].")
print("  It must NEVER be quoted as a bare 1.5e3.")
