/* STEP 10 -- branch-and-bound for min_B N_CCZ(B) at larger s.
 * Enumerates increasing-order self-dual bases, pruning any prefix whose
 * accumulated triple count already reaches the incumbent best.
 * Since the total is monotone in the prefix count, the pruning is exact:
 * the reported value is the true minimum over all self-dual bases.
 *
 * Build: gcc -O2 -march=native -o step10 step10_bnb.c
 * Run:   ./step10 <s> <initial_incumbent_plus_1> [poly]
 *        (initial incumbent = an upper bound + 1; use 999 for "no bound")
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int S,Q,POLY,W;
static unsigned char *TR,*F7;
static uint64_t *ORTH;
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
static int basis[20], best=1<<30, bestb[20];
static long long nodes=0, leaves=0;
static uint64_t cand[20][128];
static void rec(int depth,int partial){
    if(partial>=best) return;
    if(depth==S){ leaves++; best=partial; memcpy(bestb,basis,sizeof(basis));
        fprintf(stderr,"new best %d :",best);
        for(int i=0;i<S;i++) fprintf(stderr," %d",basis[i]);
        fprintf(stderr,"\n"); return; }
    uint64_t *cur=cand[depth];
    for(int w=0;w<W;w++){uint64_t m=cur[w];
        while(m){int b=__builtin_ctzll(m); m&=m-1; int x=w*64+b;
            nodes++;
            int add=0;
            for(int i=0;i<depth;i++)for(int j=i+1;j<depth;j++) add+=D3(basis[i],basis[j],x);
            if(partial+add>=best) continue;
            basis[depth]=x;
            uint64_t *nx=cand[depth+1]; const uint64_t *ox=ORTH+(size_t)x*W;
            for(int t=0;t<W;t++) nx[t]=cur[t]&ox[t];
            for(int t=0;t<w;t++) nx[t]=0;
            nx[w]&=~((b==63)?~0ULL:((1ULL<<(b+1))-1));
            int avail=0; for(int t=0;t<W;t++) avail+=__builtin_popcountll(nx[t]);
            if(avail>=S-depth-1) rec(depth+1,partial+add);
        }}
}
int main(int argc,char**argv){
    S=atoi(argv[1]); best=atoi(argv[2]);
    POLY=(argc>3)?(int)strtol(argv[3],NULL,0):polys[S];
    Q=1<<S; W=(Q+63)/64;
    if(!rabin_irreducible()){fprintf(stderr,"FATAL: polys[%d] is REDUCIBLE\n",S);return 1;}
    TR=malloc(Q); F7=malloc(Q);
    for(int x=0;x<Q;x++){int t=0,y=x;for(int k=0;k<S;k++){t^=y;y=mul(y,y);}
        if(t>1){fprintf(stderr,"poly not irreducible\n");return 1;} TR[x]=t;}
    for(int x=0;x<Q;x++) F7[x]=TR[fpow(x,7)];
    ORTH=calloc((size_t)Q*W,8);
    for(int x=0;x<Q;x++)for(int y=0;y<Q;y++) if(TR[mul(x,y)]==0) ORTH[(size_t)x*W+(y>>6)]|=1ULL<<(y&63);
    memset(cand[0],0,sizeof(cand[0]));
    for(int x=1;x<Q;x++) if(TR[mul(x,x)]==1) cand[0][x>>6]|=1ULL<<(x&63);
    rec(0,0);
    printf("s=%d poly=0x%x  MIN N_CCZ = %d   nodes=%lld improvements=%lld\n",S,POLY,best,nodes,leaves);
    printf("  optimal basis:"); for(int i=0;i<S;i++) printf(" %d",bestb[i]); printf("\n");
    return 0;
}
