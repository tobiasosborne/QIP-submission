"""
Core routines for the GCDK discriminant-norm conjecture (arXiv:2405.20322, Lemma
lem:ADiscBound + the conjectured sharp constant 1/2).

Setup (re-derived from main.tex, see audition.md "Statement"):
  H = diag(E_1,...,E_d) Hermitian, rho = e^{-H}/Z.
  Bohr decomposition A = sum_nu A_nu with (A_nu)_{ij} != 0 only if E_i - E_j = nu.
  S^-[A]  : multiplier f(nu) = 1/(1+e^{nu/2})           (entrywise on (i,j): nu=E_i-E_j)
  S^+[A]  : multiplier 1/(1+e^{-nu/2})
  S_c[A]  : multiplier 1/(2 cosh(nu/4)) = int dt A(t)/cosh(2 pi t)
  Identities: S_c = rho^{-1/4} S^- rho^{1/4} = rho^{1/4} S^+ rho^{-1/4}, S^+ + S^- = I.

Target quantity:
  R(H,A) = || S_c[ (S^-[A])^dagger S^-[A] ] || / ||A^dagger A||
Conjecture: sup R = 1/2.
"""
import numpy as np


def multipliers(E):
    """Return (Fminus, Fc) entrywise multiplier matrices for S^- and S_c."""
    E = np.asarray(E, dtype=float)
    nu = E[:, None] - E[None, :]          # nu_{ij} = E_i - E_j
    # numerically stable: 1/(1+e^{x}) = expit(-x); 1/(2cosh(y)) = e^{-|y|}/(1+e^{-2|y|})
    from scipy.special import expit
    Fminus = expit(-nu / 2.0)
    ay = np.abs(nu) / 4.0
    Fc = np.exp(-ay) / (1.0 + np.exp(-2.0 * ay))
    return Fminus, Fc


def ratio(E, A, return_M=False):
    """R(H,A) = ||S_c[(S^-[A])^dag S^-[A]]|| / ||A^dag A||."""
    Fm, Fc = multipliers(E)
    B = Fm * A
    D = B.conj().T @ B
    M = Fc * D
    num = np.linalg.norm(M, 2)
    den = np.linalg.norm(A, 2) ** 2
    if return_M:
        return num / den, M, D, B
    return num / den


# ---------------------------------------------------------------------------
# Independent implementation #2: build everything from the integral/operator
# representations rather than from the entrywise multipliers.
#   S^-[A] = e^{-H/4} S_c[A] e^{H/4},  S_c[X] = int_R X(t)/cosh(2 pi t) dt
# The integral is done by numerical quadrature on e^{iHt} X e^{-iHt}.
# ---------------------------------------------------------------------------
def Sc_integral(E, X, T=40.0, n=200001):
    """S_c[X] via numerical quadrature of int X(t)/cosh(2 pi t) dt."""
    E = np.asarray(E, dtype=float)
    t = np.linspace(-T, T, n)
    w = 1.0 / np.cosh(2 * np.pi * t)
    dt = t[1] - t[0]
    # e^{iHt} X e^{-iHt} entrywise = e^{i (E_i - E_j) t} X_{ij}
    nu = E[:, None] - E[None, :]
    # integrate exp(i nu t)/cosh(2 pi t) elementwise
    ph = np.exp(1j * nu[..., None] * t[None, None, :])
    ker = np.trapezoid(ph * w[None, None, :], dx=dt, axis=-1)
    return ker * X


def ratio_v2(E, A, T=40.0, n=200001):
    """Second implementation: S^- built by conjugation from the quadrature S_c."""
    E = np.asarray(E, dtype=float)
    Sc_A = Sc_integral(E, A, T, n)
    d4 = np.exp(-E / 4.0)
    B = (d4[:, None] * Sc_A) * (1.0 / d4)[None, :]   # e^{-H/4} S_c[A] e^{H/4}
    D = B.conj().T @ B
    M = Sc_integral(E, D, T, n)
    return np.linalg.norm(M, 2) / np.linalg.norm(A, 2) ** 2


# ---------------------------------------------------------------------------
# Third view: quadratic form representation
#   <v, S_c[D] v> = int dt  || S^-[A] e^{-iHt} v ||^2 / cosh(2 pi t)
# ---------------------------------------------------------------------------
def quadform(E, A, v, T=40.0, n=200001):
    E = np.asarray(E, dtype=float)
    Fm, _ = multipliers(E)
    B = Fm * A
    t = np.linspace(-T, T, n)
    w = 1.0 / np.cosh(2 * np.pi * t)
    vals = np.empty(n)
    for k in range(0, n, 1):
        pass
    # vectorised
    ph = np.exp(-1j * E[:, None] * t[None, :])        # d x n
    Vt = ph * v[:, None]
    BV = B @ Vt
    vals = np.sum(np.abs(BV) ** 2, axis=0)
    return np.trapezoid(vals * w, t)
