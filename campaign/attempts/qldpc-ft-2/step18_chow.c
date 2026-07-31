/* STEP 18 -- upper bound on the |CCZ> cost of |U_s> by CUBIC-FORM DECOMPOSITION
 * (Chow rank / CP rank over F_2), not merely by monomial count.
 *
 * If the cubic part of g_B equals  sum_{t=1}^r L_t1 L_t2 L_t3  modulo terms of
 * degree <= 2, with each triple of linear forms independent, then
 *     theta(U) = (diagonal Clifford) * prod_t CCZ(L_t1,L_t2,L_t3)
 * and each factor CCZ(L_t1,L_t2,L_t3) is a CCZ conjugated by a CNOT circuit.
 * So r copies of |CCZ> plus Cliffords prepare |U_s> = theta(U)|+>^{tensor s}
 * EXACTLY -- the state the protocol of arXiv:2408.07764 consumes.
 *
 * Algorithm ("peeling", = the symplectic-Gaussian-elimination step of
 * Khoruzhii-Gelss-Pokutta arXiv:2602.15285 specialised to a fixed flag):
 * in a basis B, peel variables s-1, s-2, ..., 0 in turn; at step d the terms of
 * the cubic form containing variable d are x_d * Q_d(x_0..x_{d-1}) with Q_d an
 * alternating form, and a symplectic basis writes Q_d as a sum of rank(Q_d)/2
 * products of two independent linear forms.  Total cost = sum_d rank(Q_d)/2,
 * which is <= the monomial count N_CCZ(B) for the same basis.
 * We anneal over B in GL_s(F_2) to minimise the total.
 *
 * Build: gcc -O3 -march=native -o step18 step18_chow.c
 * Run:   ./step18 <s> <restarts> <iters> <seed>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

static int S,Q,POLY;
static unsigned char *TR,*F7;
/* certified irreducible (Rabin-tested in step17_growth.py) */
static int polys[17]={0,0,0x7,0xb,0x13,0x25,0x43,0x83,0x11b,0x211,0x409,0x805,
  0x1053,0x201b,0x4021,0x8003,0x1100b};
static int mul(int a,int b){int r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if((a>>S)&1)a^=POLY;}return r;}
static int fpow(int a,long n){int r=1;while(n){if(n&1)r=mul(r,a);a=mul(a,a);n>>=1;}return r;}
#define D3(a,b,c) (F7[(a)^(b)^(c)]^F7[(a)^(b)]^F7[(a)^(c)]^F7[(b)^(c)]^F7[a]^F7[b]^F7[c])

static uint64_t rs;
static uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }

/* rank over F_2 of the symmetric zero-diagonal matrix given by rows[] (d rows) */
static int rank2(int *rows,int d){
    int piv[32],np=0,rk=0;
    for(int i=0;i<d;i++){
        int r=rows[i];
        for(int t=0;t<np;t++) if((r^piv[t])<r) r^=piv[t];
        if(r){piv[np++]=r;rk++;
            for(int t=np-1;t>0;t--) if(piv[t]>piv[t-1]){int x=piv[t];piv[t]=piv[t-1];piv[t-1]=x;}}
    }
    return rk;
}

/* cost(B) = sum over the flag of rank(Q_d)/2 ; also the monomial count */
static int cost(int *B,int *nmono){
    /* link[i] as a bitmask over j, for triples (i,j,k): store adjacency rows */
    static int adj[32][32];
    int n3=0;
    for(int i=0;i<S;i++) for(int j=0;j<S;j++) adj[i][j]=0;
    for(int i=0;i<S;i++)for(int j=i+1;j<S;j++)for(int k=j+1;k<S;k++)
        if(D3(B[i],B[j],B[k])){
            n3++;
            adj[i][j]|=1<<k; adj[i][k]|=1<<j;
            adj[j][i]|=1<<k; adj[j][k]|=1<<i;
            adj[k][i]|=1<<j; adj[k][j]|=1<<i;
        }
    if(nmono)*nmono=n3;
    int tot=0;
    for(int d=S-1;d>=0;d--){
        /* Q_d on variables 0..d-1: rows[j] = adj[d][j] restricted to < d */
        int rows[32],mask=(1<<d)-1;
        for(int j=0;j<d;j++) rows[j]=adj[d][j]&mask;
        int rk=rank2(rows,d);
        tot+=rk/2;
        /* peel: remove every triple containing d (adj rows for d cleared, and
           entries pointing at d cleared) */
        for(int i=0;i<S;i++){ adj[i][d]=0; adj[d][i]=0; }
        for(int i=0;i<S;i++) for(int j=0;j<S;j++) adj[i][j]&= ~(1<<d);
    }
    return tot;
}

static int indep(int *B){
    int piv[32],np=0;
    for(int i=0;i<S;i++){
        int r=B[i];
        for(int t=0;t<np;t++) if((r^piv[t])<r) r^=piv[t];
        if(!r) return 0;
        piv[np++]=r;
        for(int t=np-1;t>0;t--) if(piv[t]>piv[t-1]){int x=piv[t];piv[t]=piv[t-1];piv[t-1]=x;}
    }
    return 1;
}

int main(int argc,char**argv){
    S=atoi(argv[1]); int restarts=atoi(argv[2]); long iters=atol(argv[3]);
    rs=(argc>4)?strtoull(argv[4],0,10):20260801ULL;
    POLY=polys[S]; Q=1<<S;
    TR=malloc(Q); F7=malloc(Q);
    for(int x=0;x<Q;x++){int t=0,y=x;for(int i=0;i<S;i++){t^=y;y=mul(y,y);}
        if(t!=0&&t!=1){fprintf(stderr,"poly not irreducible\n");return 1;} TR[x]=t;}
    for(int x=0;x<Q;x++) F7[x]=TR[fpow(x,7)];

    int B[32],bestB[32],best=1<<30;
    for(int r=0;r<restarts;r++){
        do{ for(int i=0;i<S;i++) B[i]=1+(int)(rnd()%(Q-1)); }while(!indep(B));
        int cur=cost(B,0);
        double T0=2.0;
        for(long it=0; it<iters; it++){
            double T=T0*(1.0-(double)it/iters)+0.01;
            int i=rnd()%S, j=rnd()%S;
            while(j==i) j=rnd()%S;
            int old=B[i];
            /* move set: B[i] ^= B[j]  (generates GL_s(F_2), keeps invertibility)
               plus occasionally a swap of two rows (changes the flag order) */
            int swap = (rnd()%4==0);
            if(swap){ int t=B[i]; B[i]=B[j]; B[j]=t; }
            else B[i]^=B[j];
            int nc=cost(B,0);
            int d=nc-cur;
            if(d<=0 || (double)rnd()/1.8446744e19 < exp(-d/T)) cur=nc;
            else { if(swap){int t=B[i];B[i]=B[j];B[j]=t;} else B[i]=old; }
            if(cur<best){
                best=cur; memcpy(bestB,B,sizeof(int)*S);
                int nm; cost(B,&nm);
                printf("restart %d it %ld: new best chow-cost %d (monomials %d):",r,it,best,nm);
                for(int i2=0;i2<S;i2++) printf(" %d",B[i2]);
                printf("\n"); fflush(stdout);
            }
        }
    }
    int nm; cost(bestB,&nm);
    printf("s=%d  best flag/Chow CCZ count = %d   (monomial count of the same basis: %d)\n",
           S,best,nm);
    printf("basis:"); for(int i=0;i<S;i++) printf(" %d",bestB[i]); printf("\n");
    return 0;
}
