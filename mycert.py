"""Fully independent peel+symplectic decomposition and state-vector certification."""
import sys, itertools
sys.path.insert(0,'/tmp/claude-1000/-home-tobias-Projects-QIP-submission/1aedb8b7-c1b6-45c6-9ce2-931b30a28115/scratchpad/f2')
from ref import GF, rank_f2, gvals, anf

def peel_decompose(F,B):
    s=F.s
    adj=[[0]*s for _ in range(s)]
    for i,j,k in itertools.combinations(range(s),3):
        if F.D(B[i],B[j],B[k]):
            adj[i][j]|=1<<k; adj[i][k]|=1<<j; adj[j][i]|=1<<k
            adj[j][k]|=1<<i; adj[k][i]|=1<<j; adj[k][j]|=1<<i
    terms=[]
    for d in range(s-1,-1,-1):
        mask=(1<<d)-1
        # alternating bilinear form Bl(x,y)= sum_{j,k<d} adj[d][j]_k x_j y_k on F_2^d
        Mrow=[adj[d][j]&mask for j in range(d)]
        def Bl(x,y):
            r=0
            for j in range(d):
                if (x>>j)&1: r^=Mrow[j]
            return bin(r&y).count('1')&1
        rest=[1<<i for i in range(d)]
        fg=[]
        while True:
            found=None
            for a in range(len(rest)):
                for b in range(len(rest)):
                    if a!=b and Bl(rest[a],rest[b]): found=(a,b);break
                if found:break
            if not found: break
            a,b=found; x,y=rest[a],rest[b]; fg.append((x,y))
            new=[]
            for k in range(len(rest)):
                if k in (a,b): continue
                z=rest[k]
                if Bl(z,y): z^=x
                if Bl(z,x): z^=y
                new.append(z)
            rest=new
        cols=[]
        for (x,y) in fg: cols+=[x,y]
        cols+=rest
        assert len(cols)==d
        # invert
        A=[[(cols[c]>>r)&1 for c in range(d)] for r in range(d)]
        I=[[1 if r==c else 0 for c in range(d)] for r in range(d)]
        for c in range(d):
            p=next(r for r in range(c,d) if A[r][c])
            A[c],A[p]=A[p],A[c]; I[c],I[p]=I[p],I[c]
            for r in range(d):
                if r!=c and A[r][c]:
                    A[r]=[u^v for u,v in zip(A[r],A[c])]; I[r]=[u^v for u,v in zip(I[r],I[c])]
        inv=[sum(I[r][c]<<c for c in range(d)) for r in range(d)]
        for t in range(len(fg)):
            terms.append((1<<d, inv[2*t], inv[2*t+1]))
        for i in range(s): adj[i][d]=0; adj[d][i]=0
        for i in range(s):
            for j in range(s): adj[i][j]&=~(1<<d)
    return terms

s=10
F=GF(10)
def m(*e):
    v=0
    for x in e: v^=1<<x
    return v
PAPER=[m(0,2,4,5,7,8), m(3,6,7,8,9), m(1,2,5,7,8,9), m(0,1,2,3,4,6,7,8,9),
       m(0,1,4,5,7,9), m(1,2,3,7), m(2,6,7), m(2,5,7), m(0,3,7), m(0,4,6,7)]
B=[822, 507, 184, 224, 275, 560, 678, 715, 450, 869]   # MY annealer's basis
assert rank_f2(list(B),s)==s
terms_B=peel_decompose(F,B)
print("r =",len(terms_B))
# pull back to paper coordinates: coords of PAPER[i] in basis B
def coords(a):
    piv=[];tags=[]
    for j in range(s):
        v,t=B[j],1<<j
        for pv,pt in zip(piv,tags):
            if (v^pv)<v: v^=pv;t^=pt
        piv.append(v);tags.append(t)
        o=sorted(range(len(piv)),key=lambda z:-piv[z])
        piv=[piv[z] for z in o];tags=[tags[z] for z in o]
    v,t=a,0
    for pv,pt in zip(piv,tags):
        if (v^pv)<v: v^=pv;t^=pt
    assert v==0
    return t
cols=[coords(a) for a in PAPER]
def pb(L):
    r=0
    for i in range(s):
        if bin(L&cols[i]).count('1')&1: r|=1<<i
    return r
terms=[tuple(pb(x) for x in t) for t in terms_B]
assert all(rank_f2(list(t),s)==3 for t in terms), "dependent triple"
g=gvals(F,PAPER)
cub=[0]*(1<<s)
for b in range(1<<s):
    a=0
    for (l1,l2,l3) in terms:
        a ^= (bin(l1&b).count('1')&1)&(bin(l2&b).count('1')&1)&(bin(l3&b).count('1')&1)
    cub[b]=a
res=[g[b]^cub[b] for b in range(1<<s)]
A=anf(res,s)
deg=max((bin(S_).count('1') for S_ in range(1<<s) if A[S_]),default=0)
print("residual ANF degree:",deg)
# state vector
bad=0
for b in range(1<<s):
    ph=cub[b]
    for S_ in range(1<<s):
        if A[S_] and (b&S_)==S_: ph^=1
    if (1-2*ph) != (1-2*g[b]): bad+=1
print("state-vector mismatches:",bad,"/",1<<s)
print("triples (paper-basis masks, bit0=qubit1):")
for t in terms: print("   ",[format(x,'010b')[::-1] for x in t])
