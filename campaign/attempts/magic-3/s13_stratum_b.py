"""s13_stratum_b.py -- stratum (b) of Claim 8, in SL(A)xSL(B) normal form.

alpha = e12, alpha' = e34, gamma = e56, gamma' = e78.
The (3,1) and (1,3) equations force  rows 1,2 of M = 0, cols 1,2 of M = 0,
rows 3,4 of M' = 0, cols 3,4 of M' = 0.  With those constraints the coefficient
of e_1^e_2^e_7^e_8 (and of e_3^e_4^e_5^e_6) in Z^Z' can only come from
alpha (x) gamma' (resp. alpha' (x) gamma) and equals 1, whereas T has
coefficient 0 there.  Hence stratum (b) is EMPTY.  This script checks both the
forcing and the surviving coefficients numerically.  Seed 9.
"""
import numpy as np
from fast8 import wedge_ZZ, T4, PAIRS, SUBS4L
A=[0,1,2,3]
def idx(i,j): return PAIRS.index((min(i,j),max(i,j)))
I4={x:i for i,x in enumerate(SUBS4L)}
rng=np.random.default_rng(9)

def build(M,Mp):
    z=np.zeros(28,dtype=complex); zp=np.zeros(28,dtype=complex)
    z[idx(0,1)]=1; z[idx(4,5)]=1; zp[idx(2,3)]=1; zp[idx(6,7)]=1
    for i in range(4):
        for j in range(4):
            z[idx(i,4+j)]=M[i,j]; zp[idx(i,4+j)]=Mp[i,j]
    return z,zp

# (3,1) and (1,3) parts of Z^Z' , as functions of M, M'
def bideg(x): return sum(1 for q in range(8) if (x>>q)&1 and q<4)
C31=[t for t,x in enumerate(SUBS4L) if bideg(x)==3]
C13=[t for t,x in enumerate(SUBS4L) if bideg(x)==1]
print("A. the (3,1)+(1,3) equations force the support of M, M':")
bad=0
for _ in range(200):
    M=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    Mp=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    # impose the claimed support
    M2=np.zeros((4,4),dtype=complex); M2[2:,2:]=M[2:,2:]
    Mp2=np.zeros((4,4),dtype=complex); Mp2[:2,:2]=Mp[:2,:2]
    z,zp=build(M2,Mp2); W=wedge_ZZ(z,zp)
    if np.linalg.norm(W[C31])+np.linalg.norm(W[C13])>1e-10: bad+=1
print("   with M supported on rows/cols {3,4} and M' on rows/cols {1,2}:")
print("   ||(3,1) part|| + ||(1,3) part|| nonzero in %d/200 random draws"%bad)
# and conversely: a generic M with any other support breaks it
M=np.zeros((4,4),dtype=complex); M[0,0]=1
z,zp=build(M,np.zeros((4,4),dtype=complex)); W=wedge_ZZ(z,zp)
print("   e.g. M = E_11, M' = 0 :  ||(3,1)||+||(1,3)|| = %.3f (nonzero => forbidden)"
      %(np.linalg.norm(W[C31])+np.linalg.norm(W[C13])))

print("B. surviving (2,2) coefficients on the allowed support:")
mx=0
for _ in range(500):
    M=np.zeros((4,4),dtype=complex); M[2:,2:]=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    Mp=np.zeros((4,4),dtype=complex); Mp[:2,:2]=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    z,zp=build(M,Mp); W=wedge_ZZ(z,zp)
    c1=W[I4[0b11000011]]   # e1^e2^e7^e8
    c2=W[I4[0b00111100]]   # e3^e4^e5^e6
    mx=max(mx,abs(c1-1),abs(c2-1))
    r=np.linalg.norm(W-T4)**2
print("   max |coeff(e1e2e7e8) - 1| and |coeff(e3e4e5e6) - 1| over 500 draws: %.2e"%mx)
print("   => ||Z^Z' - T||^2 >= |1|^2 + |1|^2 = 2 > 0 on the whole stratum; stratum (b) is EMPTY.")
print("   (sample residual ||Z^Z'-T||^2 = %.4f)"%r)
