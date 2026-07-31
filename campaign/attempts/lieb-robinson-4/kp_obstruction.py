"""
lieb-robinson-4 / Conjecture DC  --  NUMERICS 2

Purpose
-------
Exhibit and verify the witness interaction Psi^(eps) of PROPOSITION 2 in
audition.md:  for nu >= 2 the class

        K(b, Cint) = { Psi on Z^nu :  ||Psi||_b <= Cint },
        ||Psi||_b := sup_x sum_{Z ni x} |Z| ||Psi(Z)|| e^{b diam Z}

contains, for EVERY eps>0, interactions with

        sup_x sum_{Z ni x} ||Psi(Z)|| e^{a |Z|}  =  +infinity   for every a > 0.

Since every convergence criterion of Kotecky-Preiss type for (quantum or
classical) cluster expansions requires a polymer weight  a(Z) >= S |Z|  and hence
the finiteness (indeed smallness) of  sum_{Z ni x} beta ||Psi(Z)|| e^{S|Z|},
NO such criterion can be verified on K(b,Cint) for nu>=2, at ANY beta>0.

Construction (nu=2, hot spot at the origin; b>0, eps>0 given):
  for R = 1,2,3,...
    B_R      = l1-ball of radius R about 0,        m_R = |B_R| = 2R^2+2R+1
    S_R      = { Z : 0 in Z subset B_R, |Z| = ceil(m_R/2) },  N_R = C(m_R-1, ceil(m_R/2)-1)
    Psi(Z)   = t_R * prod_{x in Z} sigma^z_x      for Z in S_R,   t_R > 0
    t_R      := eps * 2^{-R} / ( N_R * |Z| * e^{2 b R} )
  (diam Z <= 2R for Z subset B_R, so e^{b diam Z} <= e^{2bR}.)

Then  sum_{Z ni 0} |Z| t_R e^{b diam Z} <= eps * sum_R 2^{-R} = eps,
and the same bound holds at every other site (the sets containing a given
y != 0 are a subset of those containing 0).  But

  sum_{Z ni 0} t_R e^{a|Z|} = sum_R eps 2^{-R} e^{a ceil(m_R/2)} / (ceil(m_R/2) e^{2bR})

and m_R ~ 2R^2 so the summand ~ exp(a R^2 - R log2 - 2bR) -> infinity.

This script evaluates both sums numerically (in log space, using exact
log-binomials) to confirm the claim, and also verifies the nu=1 contrast:
in one dimension diam Z >= |Z| - 1, so the exponential-size-weighted sum is
automatically finite for a <= b.

Fixed seed: none needed (deterministic).
"""

import numpy as np
from scipy.special import gammaln


def log_binom(n, k):
    return gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)


def ball_size_l1(R, nu=2):
    """|{x in Z^nu : |x|_1 <= R}| ; closed form for nu=2 is 2R^2+2R+1."""
    if nu == 2:
        return 2 * R * R + 2 * R + 1
    # general: sum_{j} 2^j C(nu,j) C(R,j)  (Delannoy-type)
    from math import comb
    return sum(2 ** j * comb(nu, j) * comb(R, j) for j in range(nu + 1))


def witness_sums(b, eps, a, Rmax=40, nu=2):
    """Return (norm_b_partial, kp_partial) as arrays over R=1..Rmax."""
    norm_terms, kp_terms = [], []
    for R in range(1, Rmax + 1):
        m = ball_size_l1(R, nu)
        k = -(-m // 2)                      # ceil(m/2) = |Z|
        logN = log_binom(m - 1, k - 1)      # number of admissible Z
        # t_R chosen so that N_R * k * t_R * e^{2bR} = eps 2^{-R}
        log_t = np.log(eps) - R * np.log(2.0) - logN - np.log(k) - 2 * b * R
        # contribution to ||Psi||_b at the origin: N_R * k * t_R * e^{b diam}
        # (diam <= 2R, use the worst case 2R -> exactly eps 2^{-R})
        norm_terms.append(np.exp(logN + np.log(k) + log_t + 2 * b * R))
        # contribution to the KP weight: N_R * t_R * e^{a k}
        kp_terms.append(np.exp(logN + log_t + a * k))
    return np.array(norm_terms), np.array(kp_terms)


def nu1_contrast(b, a, Cint=1.0, Mmax=200):
    """In nu=1, diam Z >= |Z|-1 for any finite Z subset Z, hence
         sum_{Z ni x} ||Psi(Z)|| e^{a|Z|} <= e^{a} sum_{Z ni x} ||Psi(Z)|| e^{(a-b) diam Z} e^{b diam Z}
       and for a <= b every term is <= its ||Psi||_b weight divided by |Z| >= 1.
       Concretely  sum_{Z} ||Psi(Z)|| e^{a|Z|} <= e^{a} ||Psi||_b  whenever a <= b.
       We check the elementary inequality |Z| - 1 <= diam Z on random subsets of Z."""
    rng = np.random.default_rng(7)
    ok = True
    for _ in range(20000):
        n = rng.integers(2, 12)
        pts = rng.choice(np.arange(-30, 31), size=n, replace=False)
        ok &= (len(pts) - 1) <= (pts.max() - pts.min())
    return ok


if __name__ == "__main__":
    print("=== Witness for nu = 2 ===")
    for b in [0.5, 1.0, 2.0]:
        for eps in [1.0, 1e-3]:
            nt, _ = witness_sums(b, eps, a=0.0, Rmax=40)
            print(f" b={b} eps={eps}:  ||Psi||_b (partial sum R<=40) = {nt.sum():.6f} "
                  f"(must be <= eps = {eps})")
            for a in [1.0, 0.1, 0.01, 1e-4]:
                _, kp = witness_sums(b, eps, a=a, Rmax=40)
                cum = np.cumsum(kp)
                print(f"    a={a:<8g} KP sum partials: R=5 {cum[4]:.3e} | R=10 {cum[9]:.3e}"
                      f" | R=20 {cum[19]:.3e} | R=40 {cum[39]:.3e}")
    print()
    print("=== nu = 1 contrast: |Z| - 1 <= diam Z on 20000 random subsets of Z ===")
    print("  holds:", nu1_contrast(1.0, 1.0))
    print()
    print("Interpretation: for nu=2 the KP-weighted degree diverges for EVERY a>0 while")
    print("||Psi||_b stays <= eps; for nu=1 the KP weight is automatically controlled")
    print("by ||Psi||_b whenever a <= b.")
