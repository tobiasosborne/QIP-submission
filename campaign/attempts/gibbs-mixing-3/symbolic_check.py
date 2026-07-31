"""Exact symbolic verification (sympy) of the two algebraic identities the proof rests on.

I1  (Pick closed form).  For m_i = x_i/(x_i+lam), Gamma_ij = 2 sqrt(x_i x_j)/(x_i+x_j),
        (1 - m_i m_j) Gamma_ij  =  d_i d_j (1 + lam/(x_i+x_j)),
    with d_i = sqrt(2 lam x_i)/(x_i+lam).   [=> Pick matrix = D(J + lam*Cauchy)D >= 0]

I2  (eigen-relation).  With u_x(s) = sqrt(2x) e^{-x s} and
        (T_lam g)(s) = lam int_0^inf e^{-lam tau} g(s+tau) dtau,
    T_lam u_x = lam/(lam+x) u_x, hence (I - T_lam) u_x = x/(lam+x) u_x.

I3  (Fourier symbol).  h(tau) = lam e^{lam tau} 1_{tau<0} has hhat(xi) = lam/(lam - i xi)
    and |1 - hhat(xi)| = |xi|/sqrt(lam^2+xi^2) <= 1.

I4  (normalisations).  ||u_x||^2 = 1,  <u_x,u_y> = 2 sqrt(xy)/(x+y),
    int_R dt/cosh(2 pi t) = 1/2,  int_R e^{i nu t}/cosh(2 pi t) dt = 1/(2 cosh(nu/4)).
"""
import sympy as sp

xi_, xj_, lam, s, tau, x, y, nu, t, X = sp.symbols(
    'x_i x_j lam s tau x y nu t X', positive=True)

print("I1 (Pick closed form):")
m_i = xi_ / (xi_ + lam)
m_j = xj_ / (xj_ + lam)
G = 2 * sp.sqrt(xi_ * xj_) / (xi_ + xj_)
lhs = (1 - m_i * m_j) * G
d_i = sp.sqrt(2 * lam * xi_) / (xi_ + lam)
d_j = sp.sqrt(2 * lam * xj_) / (xj_ + lam)
rhs = d_i * d_j * (1 + lam / (xi_ + xj_))
print("   simplify(lhs - rhs) =", sp.simplify(sp.expand(lhs - rhs)))

print()
print("I2 (eigen-relation):")
u = sp.sqrt(2 * x) * sp.exp(-x * s)
Tu = lam * sp.integrate(sp.exp(-lam * tau) * sp.sqrt(2 * x) * sp.exp(-x * (s + tau)),
                        (tau, 0, sp.oo))
print("   T_lam u_x =", sp.simplify(Tu), "   ; ratio to u_x =",
      sp.simplify(Tu / u))
print("   (I-T)u_x / u_x =", sp.simplify((u - Tu) / u))

print()
print("I3 (Fourier symbol of the kernel):")
xr = sp.symbols('xi', real=True)
hhat = sp.integrate(lam * sp.exp(lam * tau) * sp.exp(-sp.I * xr * tau), (tau, -sp.oo, 0))
hhat = sp.simplify(hhat)
print("   hhat(xi) =", hhat)
sym = sp.simplify(1 - hhat)
print("   1 - hhat =", sym, "   |1-hhat|^2 =", sp.simplify(sp.Abs(sym) ** 2))

print()
print("I4 (normalisations):")
print("   ||u_x||^2 =", sp.simplify(sp.integrate(2 * x * sp.exp(-2 * x * s), (s, 0, sp.oo))))
print("   <u_x,u_y> =", sp.simplify(sp.integrate(
    2 * sp.sqrt(x * y) * sp.exp(-(x + y) * s), (s, 0, sp.oo))))
tt = sp.symbols('t', real=True)
print("   int dt/cosh(2 pi t) =", sp.integrate(1 / sp.cosh(2 * sp.pi * tt), (tt, -sp.oo, sp.oo)))
nur = sp.symbols('nu', real=True)
val = sp.integrate(sp.exp(sp.I * nur * tt) / sp.cosh(2 * sp.pi * tt), (tt, -sp.oo, sp.oo))
print("   int e^{i nu t}/cosh(2 pi t) dt =", sp.simplify(val),
      "  [target 1/(2 cosh(nu/4))]")
print("   check at nu=3:", sp.N(val.subs(nur, 3)), "vs", sp.N(1 / (2 * sp.cosh(sp.Rational(3, 4)))))
