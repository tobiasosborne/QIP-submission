"""Make explicit the constant implied by the published proof of GCDK Lemma
lem:ADiscBound (2405.20322, apx:DiscNormBound), for an honest comparison.

Their chain:
  ||S_c[D]|| <= Sigma * max_{k,j} ||D_{[k,j]}||,
      Sigma = sum_{l=-inf}^{inf} e^{-|l|/4} e^{1/4} (bound on ||S^pm|| for a
              Hamiltonian of norm <= |l|+1)
  and ||S^pm||_{inf->inf} <= 1 + (1/pi) ln(1 + ||H'||) <= 1 + (1/pi) ln(|l|+2)
      (Cor. concreteBounds)
  max_{k,j} ||D_{[k,j]}|| <= (||A|| + ||S^-[A] - Atilde||)^2 <= (1 + 5.81)^2 ||A||^2,
      5.81 = e^{1/4}/(1-e^{-1/4}).
"""
import numpy as np

e14 = np.exp(0.25)
c581 = e14 / (1 - np.exp(-0.25))
print(f"e^(1/4)/(1-e^(-1/4)) = {c581:.6f}   -> inner factor (1+.)^2 = {(1+c581)**2:.4f}")

L = np.arange(-400, 401)
Sigma = np.sum(np.exp(-np.abs(L) / 4) * e14 * (1 + np.log(np.abs(L) + 2) / np.pi))
print(f"Sigma (affine-block sum, with ||S^pm|| <= 1 + ln(|l|+2)/pi) = {Sigma:.4f}")
print(f"TOTAL explicit constant from the published proof = {Sigma*(1+c581)**2:.1f}")

Sigma_lit = np.sum(np.exp(-np.abs(L) / 4) * e14 * (np.log(np.abs(L) + 2) + 1))
print(f"(taking the appendix's literal '(ln(|l|+2)+c)' with c=1: "
      f"{Sigma_lit*(1+c581)**2:.1f})")
print()
print(f"This work: 1/2.  Improvement factor >= {Sigma*(1+c581)**2/0.5:.0f}x "
      f"(>= {(1+c581)**2/0.5:.0f}x even counting only the inner factor).")
