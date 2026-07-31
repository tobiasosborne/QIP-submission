/* STEP 3 -- exhaustive search over ALL unordered self-dual bases of F_{2^s}/F_2,
 * computing the full distribution of
 *     N_CCZ(B) = #{ {i<j<k} : D(b_i,b_j,b_k) = 1 },
 * where D is the third-order Moebius (ANF) coefficient of f(x) = tr(x^7).
 *
 * Also records N_CZ and N_Z at each minimiser.
 *
 * Build:  gcc -O2 -o step3 step3_exhaustive.c
 * Run:    ./step3 <s>
 *
 * Field polynomials are the same as gf.py (s=10: x^10 + x^3 + 1, matching the
 * paper's alpha^10 = 1 + alpha^3).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int S, Q, POLY;
static unsigned char *TR;      /* trace table            */
static unsigned char *F7;      /* f(x)=tr(x^7)           */
static uint64_t *ORTH;         /* ORTH[x] : bitset of y with tr(xy)=0, W words */
static int W;                  /* words per bitset       */

static int polys[13] = {0,0,0b111,0b1011,0b10011,0b100101,0b1000011,0b10000011,
                        0b100011011,0b1000010001,0b10000001001,0b100000000101,
                        0b1000001010011};

static int mul(int a,int b){
    int r=0;
    while(b){ if(b&1) r^=a; b>>=1; a<<=1; if((a>>S)&1) a^=POLY; }
    return r;
}
static int fpow(int a,long n){ int r=1; while(n){ if(n&1) r=mul(r,a); a=mul(a,a); n>>=1;} return r; }

#define D3(a,b,c) (F7[(a)^(b)^(c)] ^ F7[(a)^(b)] ^ F7[(a)^(c)] ^ F7[(b)^(c)] ^ F7[a] ^ F7[b] ^ F7[c])

static int basis[16];
static long long hist[400];
static long long nleaf=0;
static int bestv=1<<30, bestcnt=0, bestbasis[16];
static int worstv=-1, worstbasis[16];

static uint64_t cand[16][32];   /* candidate bitsets per depth */

static void rec(int depth, int partial)
{
    if(depth==S){
        nleaf++;
        hist[partial]++;
        if(partial<bestv){ bestv=partial; bestcnt=1; memcpy(bestbasis,basis,sizeof(basis)); }
        else if(partial==bestv) bestcnt++;
        if(partial>worstv){ worstv=partial; memcpy(worstbasis,basis,sizeof(basis)); }
        return;
    }
    uint64_t *cur = cand[depth];
    for(int w=0; w<W; w++){
        uint64_t m = cur[w];
        while(m){
            int b = __builtin_ctzll(m);
            m &= m-1;
            int x = w*64 + b;
            /* incremental CCZ count: triples (basis[i],basis[j],x), i<j<depth */
            int add=0;
            for(int i=0;i<depth;i++)
                for(int j=i+1;j<depth;j++)
                    add += D3(basis[i],basis[j],x);
            basis[depth]=x;
            /* build next candidate set: cur restricted to > x and orthogonal to x */
            uint64_t *nx = cand[depth+1];
            const uint64_t *ox = ORTH + (size_t)x*W;
            for(int t=0;t<W;t++) nx[t] = cur[t] & ox[t];
            /* clear bits <= x */
            for(int t=0;t<w;t++) nx[t]=0;
            nx[w] &= ~((b==63)?~0ULL:((1ULL<<(b+1))-1));
            /* prune: need at least S-depth-1 more */
            int avail=0; for(int t=0;t<W;t++) avail += __builtin_popcountll(nx[t]);
            if(avail >= S-depth-1) rec(depth+1, partial+add);
        }
    }
}

int main(int argc,char**argv)
{
    S = (argc>1)? atoi(argv[1]) : 10;
    POLY = (argc>2)? (int)strtol(argv[2],NULL,0) : polys[S];
    Q = 1<<S;
    W = (Q+63)/64;
    TR = malloc(Q); F7 = malloc(Q);
    for(int x=0;x<Q;x++){
        int t=0,y=x;
        for(int k=0;k<S;k++){ t^=y; y=mul(y,y); }
        if(t!=0 && t!=1){ fprintf(stderr,"bad trace %d %d (poly not irreducible?)\n",x,t); return 1; }
        TR[x]=t;
    }
    for(int x=0;x<Q;x++) F7[x]=TR[fpow(x,7)];

    ORTH = calloc((size_t)Q*W, 8);
    for(int x=0;x<Q;x++)
        for(int y=0;y<Q;y++)
            if(TR[mul(x,y)]==0) ORTH[(size_t)x*W + (y>>6)] |= 1ULL<<(y&63);

    /* initial candidates: x != 0 with tr(x*x)=tr(x)=1 */
    memset(cand[0],0,sizeof(cand[0]));
    for(int x=1;x<Q;x++) if(TR[mul(x,x)]==1) cand[0][x>>6] |= 1ULL<<(x&63);

    rec(0,0);

    printf("s=%d  poly=0x%x  leaves(unordered self-dual bases)=%lld\n",S,POLY,nleaf);
    printf("N_CCZ histogram:\n");
    for(int v=0;v<400;v++) if(hist[v]) printf("  %3d : %lld\n", v, hist[v]);
    printf("min N_CCZ = %d  (#minimisers = %d)\n", bestv, bestcnt);
    printf("  one minimiser (field elements as bitmasks, low bit = a^0):");
    for(int i=0;i<S;i++) printf(" %d", bestbasis[i]);
    printf("\n");
    printf("max N_CCZ = %d\n", worstv);
    printf("  one maximiser:");
    for(int i=0;i<S;i++) printf(" %d", worstbasis[i]);
    printf("\n");
    /* report N_Z, N_CZ of the recorded minimiser */
    int nz=0,ncz=0;
    for(int i=0;i<S;i++) nz+=F7[bestbasis[i]];
    for(int i=0;i<S;i++) for(int j=i+1;j<S;j++)
        ncz += F7[bestbasis[i]^bestbasis[j]]^F7[bestbasis[i]]^F7[bestbasis[j]];
    printf("  minimiser: N_Z=%d N_CZ=%d N_CCZ=%d\n", nz,ncz,bestv);
    return 0;
}
