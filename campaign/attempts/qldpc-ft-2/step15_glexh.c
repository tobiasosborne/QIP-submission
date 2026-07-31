/* STEP 15 -- EXHAUSTIVE determination of
 *      C_min(s) = min over ALL bases B of F_{2^s}/F_2 of N_CCZ(B),
 * i.e. the minimum number of degree-3 ANF monomials of f(x)=tr(x^7) over all
 * changes of basis (Claim 8(b) of the audition).  Unlike step12 this is not a
 * heuristic: it is a complete depth-first search over all unordered bases
 * (increasing tuples of linearly independent field elements) with branch and
 * bound on the partial triple count.  Complete for s <= 7.
 *
 * Build: gcc -O3 -march=native -o step15 step15_glexh.c
 * Run:   ./step15 <s> [initial_bound]
 * With [initial_bound] = v+1 the run PROVES C_min >= v+1 is false / finds the
 * true minimum; with [initial_bound] = v it proves C_min >= v (no basis with
 * fewer than v monomials exists) if it terminates with no improvement.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int S, Q, POLY;
static unsigned char *TR, *F7;
static int polys[14] = {0, 0, 0b111, 0b1011, 0b10011, 0b100101, 0b1000011,
                        0b10000011, 0b100011011, 0b1000010001, 0b10000001001,
                        0b100000000101, 0b1000001010011, 0b10000000011011};

static int mul(int a, int b){int r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if((a>>S)&1)a^=POLY;}return r;}
static int fpow(int a,long n){int r=1;while(n){if(n&1)r=mul(r,a);a=mul(a,a);n>>=1;}return r;}
#define D3(a,b,c) (F7[(a)^(b)^(c)]^F7[(a)^(b)]^F7[(a)^(c)]^F7[(b)^(c)]^F7[a]^F7[b]^F7[c])

static int best, bestB[16], curB[16];
static long long nodes = 0;

/* reduce x against the descending-sorted pivot list; returns 0 iff dependent */
static int reduce(const int *piv, int np, int x){
    for(int t=0;t<np;t++) if((x ^ piv[t]) < x) x ^= piv[t];
    return x;
}

static void dfs(int depth, int start, int cnt, const int *piv, int np){
    nodes++;
    if(depth == S){
        if(cnt < best){
            best = cnt;
            memcpy(bestB, curB, sizeof(int)*S);
            printf("  new best %d :", best);
            for(int i=0;i<S;i++) printf(" %d", bestB[i]);
            printf("\n"); fflush(stdout);
        }
        return;
    }
    int npiv[16];
    for(int x = start; x < Q; x++){
        if(Q - x < S - depth) break;            /* not enough elements left */
        int red = reduce(piv, np, x);
        if(!red) continue;
        int add = 0;
        for(int i=0;i<depth;i++)
            for(int j=i+1;j<depth;j++)
                add += D3(curB[i], curB[j], x);
        if(cnt + add >= best) continue;
        curB[depth] = x;
        memcpy(npiv, piv, sizeof(int)*np);
        npiv[np] = red;
        for(int t=np;t>0;t--)
            if(npiv[t] > npiv[t-1]){int tmp=npiv[t];npiv[t]=npiv[t-1];npiv[t-1]=tmp;}
        dfs(depth+1, x+1, cnt+add, npiv, np+1);
    }
}

int main(int argc, char **argv){
    S = atoi(argv[1]);
    POLY = polys[S];
    Q = 1 << S;
    best = (argc > 2) ? atoi(argv[2]) : (S*(S-1)*(S-2)/6 + 1);
    TR = malloc(Q); F7 = malloc(Q);
    for(int x=0;x<Q;x++){
        int t=0,y=x;
        for(int i=0;i<S;i++){t^=y;y=mul(y,y);}
        if(t!=0 && t!=1){fprintf(stderr,"poly not irreducible for s=%d\n",S);return 1;}
        TR[x]=t;
    }
    for(int x=0;x<Q;x++) F7[x]=TR[fpow(x,7)];
    int piv[16];
    printf("s=%d exhaustive over all bases (initial bound %d)\n", S, best);
    dfs(0, 1, 0, piv, 0);
    printf("s=%d  C_min = %d\n", S, best);
    printf("basis:");
    for(int i=0;i<S;i++) printf(" %d", bestB[i]);
    printf("\nnodes visited: %lld\n", nodes);
    return 0;
}
