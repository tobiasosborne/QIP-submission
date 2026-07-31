/* STEP 5 -- dump every self-dual basis with N_CCZ <= threshold, together with
 * N_Z and N_CZ.  Same enumeration as step3_exhaustive.c.
 * Build: gcc -O2 -o step5 step5_dumpmin.c
 * Run:   ./step5 <s> <threshold> [poly]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int S,Q,POLY,THRESH,W;
static unsigned char *TR,*F7;
static uint64_t *ORTH;
static int polys[13] = {0,0,0b111,0b1011,0b10011,0b100101,0b1000011,0b10000011,
                        0b100011011,0b1000010001,0b10000001001,0b100000000101,
                        0b1000001010011};
static int mul(int a,int b){int r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if((a>>S)&1)a^=POLY;}return r;}
static int fpow(int a,long n){int r=1;while(n){if(n&1)r=mul(r,a);a=mul(a,a);n>>=1;}return r;}
#define D3(a,b,c) (F7[(a)^(b)^(c)]^F7[(a)^(b)]^F7[(a)^(c)]^F7[(b)^(c)]^F7[a]^F7[b]^F7[c])
static int basis[16];
static uint64_t cand[16][32];
static void rec(int depth,int partial){
    if(depth==S){
        if(partial<=THRESH){
            int nz=0,ncz=0;
            for(int i=0;i<S;i++) nz+=F7[basis[i]];
            for(int i=0;i<S;i++)for(int j=i+1;j<S;j++)
                ncz+=F7[basis[i]^basis[j]]^F7[basis[i]]^F7[basis[j]];
            printf("%d %d %d |",partial,ncz,nz);
            for(int i=0;i<S;i++) printf(" %d",basis[i]);
            printf("\n");
        }
        return;
    }
    uint64_t *cur=cand[depth];
    for(int w=0;w<W;w++){uint64_t m=cur[w];
        while(m){int b=__builtin_ctzll(m); m&=m-1; int x=w*64+b;
            int add=0;
            for(int i=0;i<depth;i++)for(int j=i+1;j<depth;j++) add+=D3(basis[i],basis[j],x);
            basis[depth]=x;
            uint64_t *nx=cand[depth+1]; const uint64_t *ox=ORTH+(size_t)x*W;
            for(int t=0;t<W;t++) nx[t]=cur[t]&ox[t];
            for(int t=0;t<w;t++) nx[t]=0;
            nx[w]&=~((b==63)?~0ULL:((1ULL<<(b+1))-1));
            int avail=0; for(int t=0;t<W;t++) avail+=__builtin_popcountll(nx[t]);
            /* bound: even if all remaining triples were 0 we still carry `partial` */
            if(avail>=S-depth-1 && partial<=THRESH) rec(depth+1,partial+add);
        }}
}
int main(int argc,char**argv){
    S=atoi(argv[1]); THRESH=atoi(argv[2]);
    POLY=(argc>3)?(int)strtol(argv[3],NULL,0):polys[S];
    Q=1<<S; W=(Q+63)/64;
    TR=malloc(Q); F7=malloc(Q);
    for(int x=0;x<Q;x++){int t=0,y=x;for(int k=0;k<S;k++){t^=y;y=mul(y,y);} TR[x]=t;}
    for(int x=0;x<Q;x++) F7[x]=TR[fpow(x,7)];
    ORTH=calloc((size_t)Q*W,8);
    for(int x=0;x<Q;x++)for(int y=0;y<Q;y++) if(TR[mul(x,y)]==0) ORTH[(size_t)x*W+(y>>6)]|=1ULL<<(y&63);
    memset(cand[0],0,sizeof(cand[0]));
    for(int x=1;x<Q;x++) if(TR[mul(x,x)]==1) cand[0][x>>6]|=1ULL<<(x&63);
    rec(0,0);
    return 0;
}
