/* STEP 12 -- simulated annealing over GL_s(F_2) minimising the number of
 * degree-3 ANF monomials of f7 in a general (not necessarily self-dual) basis.
 * By Claim 8(a) this is the number of |CCZ> states needed to prepare |U_s>.
 *
 * Build: gcc -O3 -march=native -o step12 step12_gl_anneal.c -lm
 * Run:   ./step12 <s> <restarts> <iters> <seed>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

static int S,Q,POLY,W;
static unsigned char *TR,*F7;
static int polys[17]={0,0,0b111,0b1011,0b10011,0b100101,0b1000011,0b10000011,
  0b100011011,0b1000010001,0b10000001001,0b100000000101,0b1000001010011,
  0b10000000011011,0b100000000100001 /* x^14+x^5+1, Rabin-verified irreducible (step17) */,0b1000000000000011,0b10001000000001011};
static int mul(int a,int b){int r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if((a>>S)&1)a^=POLY;}return r;}
static int fpow(int a,long n){int r=1;while(n){if(n&1)r=mul(r,a);a=mul(a,a);n>>=1;}return r;}

/* --- real irreducibility test (Rabin), added in the deep-solve round after
       refuter 2 found that the old surrogate guard "t>1" does not detect a
       reducible modulus (polys[14] = x^14+x^5+x^3+1 was reducible).        --- */
static int poly_deg(int a){ return a? 31-__builtin_clz((unsigned)a) : -1; }
static int poly_mod_raw(int a,int b){
    while(poly_deg(a)>=poly_deg(b) && a) a^=b<<(poly_deg(a)-poly_deg(b));
    return a;
}
static int poly_gcd(int a,int b){ while(b){int r=poly_mod_raw(a,b);a=b;b=r;} return a; }
static int rabin_irreducible(void){
    /* x^(2^S) == x mod POLY, and gcd(x^(2^(S/r)) - x, POLY) == 1 for prime r|S */
    int x=2, cur=x;
    for(int i=0;i<S;i++) cur=mul(cur,cur);
    if(cur!=x) return 0;
    int n=S;
    for(int r=2;r<=S;r++){
        if(n%r) continue;
        while(n%r==0) n/=r;
        int c=x;
        for(int i=0;i<S/r;i++) c=mul(c,c);
        if(poly_gcd(c^x,POLY)!=1) return 0;
    }
    return 1;
}

#define D3(a,b,c) (F7[(a)^(b)^(c)]^F7[(a)^(b)]^F7[(a)^(c)]^F7[(b)^(c)]^F7[a]^F7[b]^F7[c])

static uint64_t rs;
static uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }

static int cnt3(int *B){
    int n=0;
    for(int i=0;i<S;i++)for(int j=i+1;j<S;j++)for(int k=j+1;k<S;k++) n+=D3(B[i],B[j],B[k]);
    return n;
}
static int indep(int *B){
    int piv[32],np=0;
    for(int i=0;i<S;i++){
        int r=B[i];
        for(int t=0;t<np;t++) if((r^piv[t])<r) r^=piv[t];
        if(!r) return 0;
        piv[np++]=r;
        for(int t=np-1;t>0;t--) if(piv[t]>piv[t-1]){int tmp=piv[t];piv[t]=piv[t-1];piv[t-1]=tmp;}
    }
    return 1;
}
int main(int argc,char**argv){
    S=atoi(argv[1]); int restarts=atoi(argv[2]); long iters=atol(argv[3]);
    rs = (argc>4)?strtoull(argv[4],NULL,10):20260731ULL;
    POLY=polys[S]; Q=1<<S; W=(Q+63)/64;
    if(!rabin_irreducible()){fprintf(stderr,"FATAL: polys[%d] is REDUCIBLE\n",S);return 1;}
    TR=malloc(Q); F7=malloc(Q);
    for(int x=0;x<Q;x++){int t=0,y=x;for(int k=0;k<S;k++){t^=y;y=mul(y,y);} TR[x]=t;}
    for(int x=0;x<Q;x++) F7[x]=TR[fpow(x,7)];
    int best=1<<30, bestB[32], B[32], Bb[32];
    for(int r=0;r<restarts;r++){
        do{ for(int i=0;i<S;i++) B[i]=1+(int)(rnd()%(Q-1)); }while(!indep(B));
        int cur=cnt3(B), loc=cur; memcpy(Bb,B,sizeof(B));
        double T=2.5;
        for(long it=0; it<iters; it++){
            int i=(int)(rnd()%S), j=(int)(rnd()%S);
            if(i==j) continue;
            int mode = rnd()&1;
            int old=B[i];
            if(mode) B[i]^=B[j]; else B[i]=1+(int)(rnd()%(Q-1));
            if(!indep(B)){ B[i]=old; continue; }
            int nw=cnt3(B);
            int d=nw-cur;
            if(d<=0 || (double)(rnd()%1000000)/1e6 < exp(-d/T)) { cur=nw; if(cur<loc){loc=cur;memcpy(Bb,B,sizeof(B));} }
            else B[i]=old;
            T *= 0.99995; if(T<0.02) T=0.02;
        }
        if(loc<best){ best=loc; memcpy(bestB,Bb,sizeof(Bb));
            printf("restart %d: new best %d :",r,best);
            for(int i=0;i<S;i++) printf(" %d",bestB[i]); printf("\n"); fflush(stdout); }
    }
    printf("s=%d  best GL CCZ-monomial count = %d\n",S,best);
    printf("basis:"); for(int i=0;i<S;i++) printf(" %d",bestB[i]); printf("\n");
    return 0;
}
