"""
Numerical verification of every step of the proof of
   || S_c[(S^-[A])^dag S^-[A]] || <= (1/2) ||A^dag A||     (GCDK conjecture)

Notation (x_i = e^{E_i/2}):
  B_{ij} = x_j/(x_i+x_j) a_{ij}                       (S^-)
  Sc[M]_{ij} = sqrt(x_i x_j)/(x_i+x_j) M_{ij}         (S_c)
  u_i(s) = sqrt(2 x_i) e^{-x_i s} in L^2(0,inf), ||u_i|| = 1,
  <u_i,u_j> = 2 sqrt(x_i x_j)/(x_i+x_j) =: Gamma_ij
  eta_k = sum_i a_{ki} v_i u_i,  Psi_k = sum_i (x_i/(x_k+x_i)) a_{ki} v_i u_i
  (T_lam g)(s) = lam int_0^inf e^{-lam tau} g(s+tau) dtau,  T_lam u_i = lam/(lam+x_i) u_i

Steps verified:
  S1  Q(v) := <v, S_c[B^dag B] v> = (1/2) sum_k ||Psi_k||^2
  S2  Psi_k = (I - T_{x_k}) eta_k
  S3  ||I - T_lam|| <= 1 on L^2(0,inf)             [discretised operator]
  S3' Pick matrix [(1 - m_i m_j) Gamma_ij] >= 0 with m_i = x_i/(x_i+lam)
      and its closed form  diag * (J + lam*Cauchy) * diag   >= 0
  S4  sum_k ||eta_k||^2 <= ||A||^2 ||v||^2
  S5  end-to-end: ratio <= 1/2
"""
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import ratio

rng = np.random.default_rng(31415926)


def gram(x):
    x = np.asarray(x, float)
    return 2 * np.sqrt(np.outer(x, x)) / (x[:, None] + x[None, :])


def Bmat(x, A):
    x = np.asarray(x, float)
    return (x[None, :] / (x[:, None] + x[None, :])) * A


def Sc(x, M):
    x = np.asarray(x, float)
    return (np.sqrt(np.outer(x, x)) / (x[:, None] + x[None, :])) * M


maxerr = 0.0
print("=== S1 & S2: Q(v) = 1/2 sum_k ||Psi_k||^2 and Psi_k = (I-T_{x_k}) eta_k ===")
for trial in range(6):
    d = int(rng.integers(2, 7))
    E = rng.normal(0, 4, d)
    x = np.exp(E / 2)
    A = rng.normal(0, 1, (d, d)) + 1j * rng.normal(0, 1, (d, d))
    v = rng.normal(0, 1, d) + 1j * rng.normal(0, 1, d)
    v /= np.linalg.norm(v)
    G = gram(x)
    B = Bmat(x, A)
    D = B.conj().T @ B
    Q = np.real(v.conj() @ Sc(x, D) @ v)
    # Psi_k coefficients c_{ki} = x_i/(x_k+x_i) a_{ki} v_i
    C = (x[None, :] / (x[:, None] + x[None, :])) * A * v[None, :]
    Qs = 0.5 * np.real(np.einsum('ki,kj,ij->', C.conj(), C, G))
    # eta_k coefficients e_{ki} = a_{ki} v_i ; check Psi_k = (I-T)eta_k in coefficients
    Ecoef = A * v[None, :]
    Ccheck = Ecoef * (1 - x[:, None] / (x[:, None] + x[None, :]))   # (I - lam/(lam+x_i))
    e1 = abs(Q - Qs)
    e2 = np.max(np.abs(C - Ccheck))
    maxerr = max(maxerr, e1, e2)
    print(f"  d={d}: |Q - 1/2 sum||Psi||^2| = {e1:.3e},  |Psi coeff mismatch| = {e2:.3e}")

print()
print("=== S3: ||I - T_lam|| <= 1 on L^2(0,inf)  (discretised, and eigen-relation) ===")
# discretise L^2(0,inf) on [0,L] with N points; T_lam g(s)= lam int_0^inf e^{-lam tau} g(s+tau) dtau
for lam in [0.2, 1.0, 5.0]:
    L, N = 200.0 / lam, 3000
    s = np.linspace(0, L, N)
    h = s[1] - s[0]
    # kernel K(s,s') = lam e^{-lam (s'-s)} for s' >= s
    Sd, Sp = np.meshgrid(s, s, indexing='ij')
    K = np.where(Sp >= Sd, lam * np.exp(-lam * (Sp - Sd)), 0.0) * h
    # trapezoid-ish weights (endpoints halved) - operator on L^2 with counting measure*h
    W = np.ones(N) * h
    W[0] = W[-1] = h / 2
    # represent operator in orthonormal-ish basis: M = diag(sqrt(W)) K diag(1/sqrt(W)) * ...
    # simpler: build matrix acting on samples, measure L2 norm with weights W
    Ksc = np.where(Sp >= Sd, lam * np.exp(-lam * (Sp - Sd)), 0.0) * W[None, :]
    Op = np.eye(N) - Ksc
    # ||Op||_{L2(W)} = || diag(sqrt W) Op diag(1/sqrt W) ||_2
    sw = np.sqrt(W)
    Opn = (sw[:, None] * Op) / sw[None, :]
    nrm = np.linalg.norm(Opn, 2)
    print(f"  lam={lam}: ||I - T_lam||_2 (discretised) = {nrm:.6f}   (must be <= 1)")
    # eigen-relation check
    xi = 2.3
    u = np.sqrt(2 * xi) * np.exp(-xi * s)
    print(f"      (I-T)u_xi vs (xi/(xi+lam)) u_xi : max err = "
          f"{np.max(np.abs(Op @ u - xi/(xi+lam)*u)):.3e}")

print()
print("=== S3': Pick matrix [(1-m_i m_j) Gamma_ij] >= 0, m_i = x_i/(x_i+lam) ===")
worst = 0.0
for trial in range(2000):
    d = int(rng.integers(2, 9))
    x = np.exp(rng.uniform(-12, 12, d))
    lam = float(np.exp(rng.uniform(-12, 12)))
    m = x / (x + lam)
    P = (1 - np.outer(m, m)) * gram(x)
    w = np.linalg.eigvalsh(P)
    worst = min(worst, w.min() / max(1e-300, np.abs(w).max()))
    # closed form: P = diag(dd) (J + lam*Cauchy) diag(dd), dd_i = sqrt(2 lam x_i)/(x_i+lam)
    dd = np.sqrt(2 * lam * x) / (x + lam)
    Cau = 1.0 / (x[:, None] + x[None, :])
    P2 = np.outer(dd, dd) * (np.ones((d, d)) + lam * Cau)
    assert np.max(np.abs(P - P2)) < 1e-8 * max(1, np.abs(P).max()), (P, P2)
print(f"  2000 random (x,lam): min normalised eigenvalue of Pick matrix = {worst:.3e}")
print("  closed form P = diag(dd)(J + lam*Cauchy)diag(dd) verified on all 2000 samples")

print()
print("=== S4: sum_k ||eta_k||^2 <= ||A||^2 ||v||^2 ===")
for trial in range(6):
    d = int(rng.integers(2, 8))
    x = np.exp(rng.uniform(-6, 6, d))
    A = rng.normal(0, 1, (d, d)) + 1j * rng.normal(0, 1, (d, d))
    v = rng.normal(0, 1, d) + 1j * rng.normal(0, 1, d); v /= np.linalg.norm(v)
    G = gram(x)
    Ec = A * v[None, :]
    lhs = np.real(np.einsum('ki,kj,ij->', Ec.conj(), Ec, G))
    rhs = np.linalg.norm(A, 2) ** 2
    print(f"  d={d}: sum||eta||^2 = {lhs:.8f} <= ||A||^2 = {rhs:.8f}  -> {lhs <= rhs + 1e-9}")

print()
print("=== S5: end-to-end random check that ratio <= 1/2 (10^5 random instances) ===")
mx = 0.0
arg = None
for trial in range(100000):
    d = int(rng.integers(2, 7))
    E = rng.uniform(-1, 1, d) * np.exp(rng.uniform(0, 5))
    A = rng.normal(0, 1, (d, d)) + 1j * rng.normal(0, 1, (d, d))
    r = ratio(E, A)
    if r > mx:
        mx, arg = r, (E.copy(), A.copy())
print(f"  max ratio over 10^5 random instances: {mx:.12f}")
print(f"  (max over structured/optimised search is handled by kill_test2.py)")
print()
print(f"MAX ERROR in identity checks: {maxerr:.3e}")
