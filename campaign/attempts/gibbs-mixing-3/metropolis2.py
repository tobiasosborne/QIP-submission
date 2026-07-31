"""
Careful study of the Metropolis variant, with an INDEPENDENT implementation
(integral / quadrature) cross-checking the multiplier implementation.

Two readings of GCDK's remark (2405.20322 line 2168):
  (a) LITERAL: keep S_c (kernel 1/(2 cosh(nu/4))), replace S^- by
      S^M := S^{[sqrt(gamma_M)]}, multiplier  min(1, e^{-nu/2}).
  (b) SELF-CONSISTENT: the "coherent" map attached to gamma is
      S_c^{[gamma]} := rho^{-1/4} S^{[sqrt gamma]} rho^{1/4}, multiplier
      e^{nu/4} sqrt(gamma(nu)); for Glauber this is 1/(2cosh(nu/4)),
      for Metropolis it is e^{-|nu|/4}.
      Note the normalisations differ at nu=0: 1/2 (Glauber) vs 1 (Metropolis),
      so the natural Metropolis constant is 4x the Glauber one, i.e. 2.

We report the numerical sup of both ratios.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(577215)


def mults(E, variant):
    E = np.asarray(E, float)
    nu = E[:, None] - E[None, :]
    if variant == "G":
        Fin = 1.0 / (1.0 + np.exp(np.clip(nu / 2, -700, 700)))
        Fout = np.exp(-np.abs(nu) / 4) / (1 + np.exp(-np.abs(nu) / 2))
    elif variant == "Ma":       # literal: Metropolis inner, cosh outer
        Fin = np.minimum(1.0, np.exp(np.clip(-nu / 2, -700, 700)))
        Fout = np.exp(-np.abs(nu) / 4) / (1 + np.exp(-np.abs(nu) / 2))
    elif variant == "Mb":       # self-consistent: Metropolis inner and outer
        Fin = np.minimum(1.0, np.exp(np.clip(-nu / 2, -700, 700)))
        Fout = np.exp(-np.abs(nu) / 4)
    return Fin, Fout


def rat(E, A, variant):
    Fin, Fout = mults(E, variant)
    B = Fin * A
    D = B.conj().T @ B
    M = Fout * D
    return np.linalg.norm(M, 2) / np.linalg.norm(A, 2) ** 2


def rat_quad(E, A, variant, T=60.0, n=400001):
    """independent implementation: outer map by quadrature of the time integral.
       Glauber outer kernel: 1/cosh(2 pi t) ; Metropolis outer kernel e^{-|nu|/4}
       has time kernel  (1/pi) * (1/4) / (t^2 + 1/64)?  -> use the Fourier pair
       e^{-a|nu|}  <->  (1/pi) a/(a^2+t^2)  with a = 1/4 (in nu <-> t duality
       int K(t) e^{i nu t} dt = e^{-a|nu|}  =>  K(t) = (1/pi) a/(a^2+t^2)."""
    E = np.asarray(E, float)
    Fin, _ = mults(E, variant)
    B = Fin * A
    D = B.conj().T @ B
    t = np.linspace(-T, T, n)
    if variant in ("G", "Ma"):
        w = 1.0 / np.cosh(2 * np.pi * t)
    else:
        a = 0.25
        w = (1.0 / np.pi) * a / (a ** 2 + t ** 2)
    nu = E[:, None] - E[None, :]
    ker = np.trapezoid(np.exp(1j * nu[..., None] * t[None, None, :]) * w[None, None, :],
                       t, axis=-1)
    M = ker * D
    return np.linalg.norm(M, 2) / np.linalg.norm(A, 2) ** 2


print("=== cross-check multiplier vs quadrature implementations ===")
for variant in ["G", "Ma", "Mb"]:
    for _ in range(3):
        d = 3
        E = rng.normal(0, 2, d)
        A = rng.normal(0, 1, (d, d)) + 1j * rng.normal(0, 1, (d, d))
        print(f"  {variant}: {rat(E,A,variant):.10f} vs {rat_quad(E,A,variant):.10f}")

print()
print("=== the reported d=2 Metropolis counterexample (variant Ma) ===")
E = np.array([0.0, 2.74578])
A = np.array([[0.84795, 0.53008], [0.53008, 0.84795]])
print("  ratio_Ma =", rat(E, A, "Ma"), " (quad:", rat_quad(E, A, "Ma"), ")")
print("  ratio_G  =", rat(E, A, "G"))

print()
print("=== exact d=2 optimisation for each variant ===")
GMAX = 8.0


def unpack(p, d):
    E = np.concatenate([[0.0], np.cumsum(np.exp(np.clip(p[:d - 1], -20, GMAX)))])
    a = p[d - 1:]
    return E, (a[:d * d] + 1j * a[d * d:]).reshape(d, d)


for variant in ["G", "Ma", "Mb"]:
    for d in [2, 3, 4]:
        best, bp = -1, None
        for _ in range(60):
            p0 = np.concatenate([rng.uniform(-3, GMAX, d - 1), rng.normal(0, 1, 2 * d * d)])
            r = minimize(lambda p: -rat(*unpack(p, d), variant)
                         if np.linalg.norm(unpack(p, d)[1], 2) > 1e-10 else 0.0,
                         p0, method="L-BFGS-B",
                         options={"maxiter": 4000, "maxfun": 80000, "ftol": 1e-16})
            if -r.fun > best:
                best, bp = -r.fun, r.x
        E, A = unpack(bp, d)
        print(f"  variant {variant}, d={d}: sup = {best:.10f}   E={np.round(E,4)}")
        if variant == "Ma" and d == 2:
            np.set_printoptions(precision=6, suppress=True)
            An = A / np.linalg.norm(A, 2)
            print("     optimal E =", E, "\n     optimal A (normalised) =\n", An,
                  "\n     verify:", rat(E, An, "Ma"), rat_quad(E, An, "Ma"))
            np.savez("metropolis_counterexample.npz", E=E, A=An)
