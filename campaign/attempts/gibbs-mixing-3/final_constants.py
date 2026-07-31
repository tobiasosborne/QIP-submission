"""
final_constants.py  --  the constant bookkeeping of arXiv:2405.20322 (GCDK),
made fully explicit, with every reading of the source stated separately.

Three quantities are computed.

(I) C_pub : the explicit constant hidden in the O(.) of GCDK Lemma
    lem:ADiscBound,  || S_c[(S^-[A])^dag S^-[A]] || <= C_pub ||A^dag A||,
    obtained by making every step of their appendix proof explicit.

      C_pub = INNER * OUTER
      INNER = (1 + e^{1/4}/(1-e^{-1/4}))^2          [max_{k,j}||D_{[k,j]}||]
      OUTER = sum_{l=-inf}^{inf} e^{-|l|/4} e^{1/4} B(|l|)

    where B(|l|) bounds ||S^{pm}[.]||_{inf->inf} for a Hamiltonian of norm
    <= |l|+1 (the modified H'_lambda of their proof).  Four readings of B:

      R1  B = 1     + ln(|l|+2)/pi     (cor:concreteBounds as stated, applied
                                        directly to S^{pm} -- what the
                                        audition's published_constant.py used;
                                        UNDERSTATES, because cor:concreteBounds
                                        bounds ||S^{[fhat]}||, not ||S^{pm}||)
      R2  B = 3/2   + ln(|l|+2)/pi     (FAITHFUL: S^{pm} = I/2 +- S^{[fhat]},
                                        cor:concreteBounds AS STATED)
      R3  B = 1.09  + ln(|l|+2)/pi     (faithful, but using the 0.59 that
                                        cor:concreteBounds' own proof gives,
                                        instead of the 1 in its statement)
      R4  B = 1     + ln(|l|+2)        (the appendix's literal shorthand
                                        "(ln(|l|+2)+c)", c=1, dropping the 1/pi
                                        -- clearly a typo, quoted for completeness)

    WE ADOPT R2 as "the published constant".

(II) The resulting coefficient of ||T^dag[I]|| in the GCDK Corollary
     ||D|| = O(||T|| + ||T^dag[I]||).  There are TWO S_c[D] terms in D
     (S_c[D] (x) I and I (x) conj(S_c[D])), so the coefficient is 2*C_pub.
     This work replaces it by 2*(1/2) = 1.

(III) C_naive(bH) : the constant one gets WITHOUT lem:ADiscBound at all, by
     bounding GCDK's own simplified expression eq:ScD term by term,
        S_c[D] = 1/2 S_c[A^dag A + S[A^dag]A - A^dag S[A]] - 1/2 S_c[A^dag]S_c[A],
     using ||S_c|| <= 1/2 and ||S||_{inf->inf} <= L:
        ||S_c[D]|| <= (3/8 + L/2) ||A^dag A||,   L = 1 + ln(1+b||H||)/pi.
     This is the bound GCDK themselves refer to at main.tex l.1091 ("the
     operator norm might be as large as log(||H||)||A||").  It is
     b||H||-dependent but SMALL; the crossover where the published constant
     C_pub finally beats it is computed too.
"""
import numpy as np
from mpmath import mp, mpf, exp, log, pi, findroot

mp.dps = 40

# ---------------------------------------------------------------- INNER
r = exp(mpf(1) / 4) / (1 - exp(-mpf(1) / 4))          # sum_{l>=0} e^{(1-l)/4}
INNER = (1 + r) ** 2
print("=" * 78)
print("(I)  The explicit constant of GCDK Lemma lem:ADiscBound")
print("=" * 78)
print(f"  e^(1/4)/(1-e^(-1/4))                 = {float(r):.10f}   (paper: '<= 5.81')")
print(f"  INNER = (1 + .)^2                    = {float(INNER):.6f}")

# ---------------------------------------------------------------- OUTER
def outer(a, use_pi=True):
    """sum_{l=-inf}^{inf} e^{-|l|/4} e^{1/4} (a + ln(|l|+2)/pi or + ln(|l|+2))."""
    tot = mpf(0)
    for l in range(0, 4000):
        w = exp(-mpf(l) / 4) * exp(mpf(1) / 4)
        term = a + (log(l + 2) / pi if use_pi else log(l + 2))
        tot += (1 if l == 0 else 2) * w * term
    return tot

READINGS = {
    "R1  1    + ln(l+2)/pi   [as coded in the audition]": (mpf(1), True),
    "R2  3/2  + ln(l+2)/pi   [FAITHFUL - ADOPTED]      ": (mpf(3) / 2, True),
    "R3  1.09 + ln(l+2)/pi   [faithful, cor's own 0.59]": (mpf("1.09"), True),
    "R4  1    + ln(l+2)      [literal shorthand, typo] ": (mpf(1), False),
}
print()
print("  reading                                          OUTER      C_pub = INNER*OUTER")
Cpub = {}
for name, (a, up) in READINGS.items():
    O = outer(a, up)
    C = INNER * O
    Cpub[name.split()[0]] = C
    print(f"  {name}   {float(O):8.4f}   {float(C):10.2f}")

C_ADOPT = Cpub["R2"]
print()
print(f"  ADOPTED published constant  C_pub = {float(C_ADOPT):.1f}")
print(f"  (range across readings: {float(min(Cpub.values())):.0f} .. {float(max(Cpub.values())):.0f})")

# ---------------------------------------------------------------- (II)
print()
print("=" * 78)
print("(II) Coefficient of ||T^dag[I]|| in the discriminant bound ||D||")
print("=" * 78)
print("  ||D|| <= (1/4)||T|| + 2*c*||T^dag[I]||  where  ||S_c[D]|| <= c ||T^dag[I]||")
print(f"  published (R2):  2*C_pub = {float(2*C_ADOPT):10.1f}")
print(f"  this work     :  2*(1/2) = {1.0:10.1f}")
print(f"  improvement factor on that coefficient          = {float(2*C_ADOPT):.0f} x")
print(f"  (range across readings {float(2*min(Cpub.values())):.0f}x .. {float(2*max(Cpub.values())):.0f}x)")

# ---------------------------------------------------------------- (III)
print()
print("=" * 78)
print("(III) The 'naive' constant: bounding GCDK's own eq:ScD term by term")
print("=" * 78)
print("   ||S_c[D]|| <= (3/8 + L/2)||A^dag A||,  L = 1 + ln(1+b||H||)/pi")
print("   [information-theoretic L, cor:concreteBounds]")
print()
print("     b||H||        L        c_naive = 3/8+L/2     ratio to our 1/2")
for bH in [1e0, 1e1, 1e2, 1e3, 1e6, 1e9, 1e12]:
    L = 1 + log(1 + mpf(bH)) / pi
    c = mpf(3) / 8 + L / 2
    print(f"   {bH:9.0e}   {float(L):7.4f}      {float(c):10.4f}          {float(c/mpf('0.5')):8.2f} x")

print()
print("   With the ACTUALLY IMPLEMENTABLE L of GCDK thm:SImp,")
print("   L_impl = ln(1 + 2 b||H||/(pi eps))/pi   (block-encoding of S at error eps):")
print()
print("     b||H||     eps        L_impl    c_naive        ratio to our 1/2")
for bH, eps in [(1e3, 1e-3), (1e3, 1e-6), (1e6, 1e-6), (1e6, 1e-9), (1e12, 1e-9)]:
    L = log(1 + 2 * mpf(bH) / (pi * mpf(eps))) / pi
    c = mpf(3) / 8 + L / 2
    print(f"   {bH:8.0e}  {eps:8.0e}   {float(L):8.4f}  {float(c):9.4f}      {float(c/mpf('0.5')):8.2f} x")

# crossover: where does C_pub finally beat c_naive?
f = lambda x: float(mpf(3) / 8 + (1 + log(1 + exp(mpf(x))) / pi) / 2 - C_ADOPT)
xstar = findroot(f, mpf(1000))
print()
print("   CROSSOVER: c_naive(b||H||) exceeds the published C_pub only when")
print(f"     ln(b||H||) > {float(xstar):.1f} ,  i.e.  b||H|| > e^{float(xstar):.0f}.")
print("   => the published constant-free bound is quantitatively USELESS in any")
print("      physically conceivable regime; its value is purely asymptotic.")
print("      Our constant 1/2 beats BOTH, for every H, and is optimal.")

# ---------------------------------------------------------------- (IV) lattice model
print()
print("=" * 78)
print("(IV) GCDK's own spectral-gap model (main.tex sec:spectral_gap):")
print("     T[.] = sum_{a in Lambda} sum_{alpha in [3]} sigma^a_alpha [.] sigma^a_alpha")
print("=" * 78)
print("     ||T^dag[I]|| = 3n ,  ||T|| = ||sum_{a,alpha} s^a_al (x) conj(s^a_al)|| = 3n")
print("     (per site: sum_alpha sigma_alpha (x) sigma_alpha^T = 2 SWAP - I, eigenvalues 1,1,1,-3)")
print()
print("     bound on ||D||          coefficient of n      relative gap cert. (gap>=1/2)")
naive_L = 1 + log(1 + mpf(1e6)) / pi
print(f"       naive eq:ScD, b||H||=1e6 : {float(0.75 + 3*(0.75+naive_L)):10.2f} n      "
      f"1/({float(2*(0.75+3*(0.75+naive_L))):.1f} n)")
print(f"       GCDK lemma (R2)          : {float(0.75 + 3*2*C_ADOPT):10.1f} n      "
      f"1/({float(2*(0.75+3*2*C_ADOPT)):.0f} n)")
print(f"       THIS WORK                : {3.75:10.2f} n      1/({7.5:.1f} n)")
print()
print(f"     improvement in the certified relative gap over the published bound:"
      f"  {float((0.75+3*2*C_ADOPT)/3.75):.0f} x")
print(f"     improvement over the naive bound at b||H||=1e6                   :"
      f"  {float((0.75+3*(0.75+naive_L))/3.75):.2f} x")
