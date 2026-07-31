"""
final_metropolis.py -- the Metropolis side, redone with:
  (i)   an overflow-free implementation (everything is a function of the Bohr
        frequency nu = E_i - E_j; the coordinate x_i = e^{E_i/2} is NEVER formed,
        which is what made metropolis.py crash with "SVD did not converge" at d=4
        and what makes its d=3 value unreliable);
  (ii)  a converged multi-start search with HONEST ERROR BARS (the reported
        uncertainty is the spread of the best value across independent restart
        batches with different seeds);
  (iii) exact rational re-verification of the 2x2 witness;
  (iv)  a quadrature cross-check for the "Mb" variant that uses an INFINITE-RANGE
        adaptive quadrature instead of truncation at T=60, removing the ~2.7e-3
        systematic bias diagnosed by referee 2 (the Poisson kernel
        (1/pi)a/(a^2+t^2), a=1/4, has 1/t^2 tails, so truncation at T loses
        (2/pi)a/T of the mass).

Variants (two readings of GCDK main.tex l.2168):
  G  : Glauber      inner 1/(1+e^{nu/2}),   outer 1/(2 cosh(nu/4))
  Ma : Metropolis, LITERAL reading:   inner min(1,e^{-nu/2}), outer 1/(2cosh(nu/4))
  Mb : Metropolis, SELF-CONSISTENT:   inner min(1,e^{-nu/2}), outer e^{-|nu|/4}
       (= rho^{-1/4} S^{[sqrt gamma_M]} rho^{1/4}; note it equals 1 at nu=0
        whereas the Glauber outer map equals 1/2, so the naturally normalised
        comparison constant for Mb is 4 x 1/2 = 2, not 1/2.)
"""
import numpy as np
from fractions import Fraction as F
from scipy.integrate import quad
import sympy as sp

np.set_printoptions(precision=8, suppress=True, linewidth=140)


# ----------------------------------------------------------------- multipliers
def mults(E, variant):
    E = np.asarray(E, float)
    nu = E[:, None] - E[None, :]
    a = np.abs(nu)
    if variant == "G":
        Fin = np.exp(-np.logaddexp(0.0, nu / 2))            # 1/(1+e^{nu/2}), stable
    else:
        Fin = np.exp(np.minimum(0.0, -nu / 2))              # min(1, e^{-nu/2})
    if variant == "Mb":
        Fout = np.exp(-a / 4)
    else:
        Fout = np.exp(-a / 4) / (1.0 + np.exp(-a / 2))      # 1/(2cosh(nu/4)), stable
    return Fin, Fout


def rat(E, A, variant):
    Fin, Fout = mults(E, variant)
    B = Fin * A
    D = B.conj().T @ B
    M = Fout * D
    den = np.linalg.norm(A, 2) ** 2
    if den < 1e-300:
        return 0.0
    return np.linalg.norm(M, 2) / den


# --------------------------------------------------------- 1. exact 2x2 witness
print("=" * 84)
print("1.  The exact 2x2 Metropolis witness (variant Ma), in exact rational arithmetic")
print("=" * 84)
# H = diag(0, ln 16) -> x = (1,4); A = (1/sqrt2)[[1,-1],[1,1]] (a rotation, ||A^dag A||=1)
# multipliers are rational at these energies:
#   inner  min(1, x_j/x_i):  [[1, 1],[1/4, 1]]
#   outer  sqrt(x_i x_j)/(x_i+x_j): [[1/2, 2/5],[2/5, 1/2]]
inner = [[F(1), F(1)], [F(1, 4), F(1)]]
outer = [[F(1, 2), F(2, 5)], [F(2, 5), F(1, 2)]]
# A = (1/sqrt2) R, so A^dag A = I; work with R and divide by 2 at the end
R = [[F(1), F(-1)], [F(1), F(1)]]
SM = [[inner[i][j] * R[i][j] for j in range(2)] for i in range(2)]      # sqrt2 * S^M[A]
D = [[sum(SM[k][i] * SM[k][j] for k in range(2)) / 2 for j in range(2)] for i in range(2)]
ScD = [[outer[i][j] * D[i][j] for j in range(2)] for i in range(2)]
tr = ScD[0][0] + ScD[1][1]
det = ScD[0][0] * ScD[1][1] - ScD[0][1] * ScD[1][0]
disc4 = tr * tr / 4 - det
print(f"  D      = [[{D[0][0]}, {D[0][1]}], [{D[1][0]}, {D[1][1]}]]")
print(f"  S_c[D] = [[{ScD[0][0]}, {ScD[0][1]}], [{ScD[1][0]}, {ScD[1][1]}]]")
print(f"  trace = {tr},  det = {det},  disc/4 = {disc4}")
print(f"  disc/4 == 9*1649/640^2 ?  {disc4 == F(9*1649, 640**2)}")
lam_max = sp.Rational(tr.numerator, tr.denominator) / 2 + sp.sqrt(
    sp.Rational(disc4.numerator, disc4.denominator))
closed = sp.Rational(49, 128) + 3 * sp.sqrt(1649) / 640
print(f"  lambda_max                = {sp.nsimplify(sp.simplify(lam_max))}")
print(f"  closed form 49/128 + 3 sqrt(1649)/640 : difference simplifies to "
      f"{sp.simplify(lam_max - closed)}")
print(f"  numerical value           = {float(closed):.19f}")
print(f"  exceeds 1/2 by            = {float(closed) - 0.5:.19f}")
# float cross-check through the generic code path
Ew = np.array([0.0, np.log(16.0)])
Aw = np.array([[1.0, -1.0], [1.0, 1.0]]) / np.sqrt(2)
print(f"  generic float code path   = {rat(Ew, Aw, 'Ma'):.16f}")

print()
print("=" * 84)
print("2.  Pick criterion failure for Metropolis weights (exact)")
print("=" * 84)
for xs, lm in [((F(2), F(1, 2)), F(1)), ((F(2), F(1, 2)), F(2))]:
    m = [min(F(1), x / lm) for x in xs]
    # congruent Q_ij = 2(1 - m_i m_j)/(x_i+x_j)  (rational, same inertia as the Pick matrix)
    Q = [[2 * (1 - m[i] * m[j]) / (xs[i] + xs[j]) for j in range(2)] for i in range(2)]
    det = Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]
    print(f"  x = {tuple(str(x) for x in xs)}, lam = {lm}:  m = {tuple(str(v) for v in m)}")
    print(f"     Q = [[{Q[0][0]}, {Q[0][1]}], [{Q[1][0]}, {Q[1][1]}]],  det = {det} < 0"
          f" -> NOT PSD  ({det < 0})")
print("  (lam = 2 lies in {x_i}, i.e. the failure occurs inside the square case too)")

print()
print("=" * 84)
print("3.  Converged suprema with error bars")
print("=" * 84)
print("  MOVED to final_metropolis_sup.py / final_metropolis_sup.out, which runs the")
print("  6-batch x 40-start protocol in parallel and reports the convergence error bars")
print("  and the scale-free ratios.  Kept separate so that the exact (rational) parts of")
print("  this file -- sections 1, 2 and 4 -- are cheap to re-run.")
print()
print("=" * 84)
print("4.  Mb quadrature cross-check WITHOUT truncation bias")
print("=" * 84)
print("  Mb's outer multiplier e^{-|nu|/4} has time kernel p(t) = (1/pi)a/(a^2+t^2),")
print("  a = 1/4 (Poisson kernel).  Truncating at T loses (2/pi)a/T of the mass:")
for T in [60.0, 600.0, 6000.0]:
    print(f"     T = {T:8.0f}:  predicted deficit = {(2/np.pi)*0.25/T:.3e}")
print()
print("  Now the same cross-check with adaptive INFINITE-range quadrature:")


def outer_kernel_quad(nu, a=0.25):
    """int_R (1/pi) a/(a^2+t^2) e^{i nu t} dt  == e^{-a|nu|}, done numerically.

    The integrand is oscillatory on an infinite range, so we use scipy's dedicated
    Fourier-weighted quadrature (weight='cos') on [0, inf) and double, rather than a
    truncation at finite T.  This removes the (2/pi)a/T truncation deficit entirely."""
    g = lambda t: (2.0 / np.pi) * a / (a ** 2 + t ** 2)
    val, err = quad(g, 0.0, np.inf, weight="cos", wvar=float(nu),
                    limit=400, epsabs=1e-14, epsrel=1e-14)
    return val, err


rng2 = np.random.default_rng(97531)
worst_rel = 0.0
worst_err = 0.0
for _ in range(3):
    d = 3
    E = rng2.normal(0, 2, d)
    A = rng2.normal(0, 1, (d, d)) + 1j * rng2.normal(0, 1, (d, d))
    Fin, Fout = mults(E, "Mb")
    B = Fin * A
    D = B.conj().T @ B
    ker = np.zeros((d, d))
    kerr = 0.0
    nu = E[:, None] - E[None, :]
    for i in range(d):
        for j in range(d):
            v, e = outer_kernel_quad(nu[i, j])
            ker[i, j] = v
            kerr = max(kerr, e)
    r_mult = np.linalg.norm(Fout * D, 2) / np.linalg.norm(A, 2) ** 2
    r_quad = np.linalg.norm(ker * D, 2) / np.linalg.norm(A, 2) ** 2
    rel = abs(r_mult - r_quad) / r_mult
    worst_rel = max(worst_rel, rel)
    worst_err = max(worst_err, kerr)
    print(f"     multiplier {r_mult:.12f}   quadrature {r_quad:.12f}   rel.diff {rel:.2e}")
print(f"  worst relative disagreement = {worst_rel:.2e}  (was ~1.6e-3 with T = 60)")
print(f"  worst quad error estimate   = {worst_err:.2e}")
print()
print("  ERROR BAR POLICY for every Mb number below/above: the multiplier")
print("  implementation is EXACT (e^{-|nu|/4} in closed form), so the only")
print("  uncertainty in the reported Mb suprema is optimiser convergence, quoted")
print("  as the batch spread in table 3.  The old ~1e-3 discrepancy was a")
print("  quadrature-truncation artefact of the cross-check only, now removed.")

print()
print()
print("=" * 84)
print("5.  Summary table for the paper")
print("=" * 84)
print("  see final_metropolis_sup.out")
