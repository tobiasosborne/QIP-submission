/* STEP 16 -- maximum totally D-isotropic subspace of F_{2^s}, i.e. the largest
 * subspace W on which the cubic part of f(x)=tr(x^7) vanishes identically.
 *
 *   kappa(s) := s - max dim W
 *
 * Substitution method (see final.md): any decomposition of the cubic part of f
 * into r products of three linear forms -- which is exactly what an r-CCZ
 * Clifford circuit for theta(U) provides -- satisfies r >= kappa(s).  This is a
 * lower bound on the CCZ count of ANY Clifford+CCZ circuit for theta(U), not
 * merely of the basis-change (monomial) family bounded by step13.
 *
 * Build: gcc -O3 -march=native -o step16 step16_isotropic.c
 * Run:   ./step16 <s>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int S,Q,POLY;
static unsigned char *TR,*F7;
static int *DUAL;                 /* dual basis of the standard basis wrt tr(xy) */
static int polys[14]={0,0,0b111,0b1011,0b10011,0b100101,0b1000011,0b10000011,
  0b100011011,0b1000010001,0b10000001001,0b100000000101,0b1000001010011,0b10000000011011};
static int mul(int a,int b){int r=0;while(b){if(b&1)r^=a;b>>=1;a<<=1;if((a>>S)&1)a^=POLY;}return r;}
static int fpow(int a,long n){int r=1;while(n){if(n&1)r=mul(r,a);a=mul(a,a);n>>=1;}return r;}
#define D3(a,b,c) (F7[(a)^(b)^(c)]^F7[(a)^(b)]^F7[(a)^(c)]^F7[(b)^(c)]^F7[a]^F7[b]^F7[c])

static int zval(int a,int b){
    int z=0;
    for(int i=0;i<S;i++) if(D3(a,b,(1<<i))) z^=DUAL[i];
    return z;
}
/* row vector of the functional x -> tr(v x) in the standard basis */
static int trrow(int v){
    int r=0;
    for(int i=0;i<S;i++) if(TR[mul(v,1<<i)]) r|=1<<i;
    return r;
}

static int best, bestB[16], curB[16];
static long long nodes=0;

/* add row to echelon list (descending leading bit); return new size */
static int addrow(int *ech,int n,int r){
    for(int t=0;t<n;t++) if((r^ech[t])<r) r^=ech[t];
    if(!r) return n;
    ech[n++]=r;
    for(int t=n-1;t>0;t--) if(ech[t]>ech[t-1]){int x=ech[t];ech[t]=ech[t-1];ech[t-1]=x;}
    return n;
}
static int inspan(const int *ech,int n,int x){
    for(int t=0;t<n;t++) if((x^ech[t])<x) x^=ech[t];
    return x==0;
}

static void dfs(int d,int start,const int *zech,int nz,const int *bech){
    nodes++;
    if(d>best){best=d;memcpy(bestB,curB,sizeof(int)*d);
        printf("  dim %d :",d);for(int i=0;i<d;i++)printf(" %d",bestB[i]);printf("\n");fflush(stdout);}
    if(S-nz<=best) return;                 /* dim of the perp bounds what is reachable */
    int zech2[32],bech2[32];
    for(int v=start;v<Q;v++){
        /* v must lie in the perp of the current z-span: tr(z v)=0 for all z rows.
           the z rows are stored as functionals; membership in the perp means
           parity(row & coordvec(v)) == 0 for every row.  coordvec(v) is v itself
           in the standard basis. */
        int ok=1;
        for(int t=0;t<nz;t++){ if(__builtin_parity(zech[t]&v)){ok=0;break;} }
        if(!ok) continue;
        if(inspan(bech,d,v)) continue;     /* independence, via a real echelon form */
        /* canonical (lex-least) basis: v must be the minimum of the coset v+W,
           so every subspace is visited exactly once */
        {   int canon=1;
            for(int m=1;m<(1<<d);m++){
                int w=0;
                for(int i=0;i<d;i++) if((m>>i)&1) w^=curB[i];
                if((v^w)<v){canon=0;break;}
            }
            if(!canon) continue;
        }
        /* enlarge */
        memcpy(zech2,zech,sizeof(int)*nz);
        int nz2=nz;
        for(int i=0;i<d;i++){
            int z=zval(curB[i],v);
            if(z) nz2=addrow(zech2,nz2,trrow(z));
        }
        memcpy(bech2,bech,sizeof(int)*d);
        int nb2=addrow(bech2,d,v);
        curB[d]=v;
        dfs(d+1,v+1,zech2,nz2,bech2);
        (void)nb2;
    }
}

int main(int argc,char**argv){
    S=atoi(argv[1]); POLY=polys[S]; Q=1<<S;
    TR=malloc(Q); F7=malloc(Q); DUAL=malloc(sizeof(int)*S);
    for(int x=0;x<Q;x++){int t=0,y=x;for(int i=0;i<S;i++){t^=y;y=mul(y,y);}
        if(t!=0&&t!=1){fprintf(stderr,"poly not irreducible\n");return 1;} TR[x]=t;}
    for(int x=0;x<Q;x++) F7[x]=TR[fpow(x,7)];
    /* dual basis: solve tr(d_i e_j) = delta_ij */
    {
        int A[32],T[32],n=0;
        for(int j=0;j<Q;j++){}
        /* build the s x s matrix M_{ij} = tr(e_i e_j) and invert it */
        int M[32],Tag[32];
        for(int i=0;i<S;i++){M[i]=trrow(1<<i);Tag[i]=1<<i;}
        /* gauss-jordan */
        for(int c=0;c<S;c++){
            int p=-1;
            for(int r=c;r<S;r++) if((M[r]>>c)&1){p=r;break;}
            if(p<0){fprintf(stderr,"tr form degenerate?\n");return 1;}
            int t=M[c];M[c]=M[p];M[p]=t; t=Tag[c];Tag[c]=Tag[p];Tag[p]=t;
            for(int r=0;r<S;r++) if(r!=c && ((M[r]>>c)&1)){M[r]^=M[c];Tag[r]^=Tag[c];}
        }
        for(int i=0;i<S;i++) DUAL[i]=Tag[i];
        (void)A;(void)T;(void)n;
    }
    /* sanity: tr(DUAL[i] * e_j) == delta_ij */
    for(int i=0;i<S;i++) for(int j=0;j<S;j++){
        int want=(i==j); if(TR[mul(DUAL[i],1<<j)]!=want){fprintf(stderr,"dual basis wrong\n");return 1;}
    }
    /* sanity: D(a,b,x) == tr(z(a,b) x) on random triples */
    for(int t=0;t<2000;t++){
        int a=rand()%Q,b=rand()%Q,x=rand()%Q;
        if(D3(a,b,x)!=TR[mul(zval(a,b),x)]){fprintf(stderr,"z map wrong\n");return 1;}
    }
    best=0;
    int zech[32];
    printf("s=%d : searching for the maximum totally D-isotropic subspace\n",S);
    int bech[32];
    dfs(0,1,zech,0,bech);
    printf("s=%d  max isotropic dim = %d  kappa = %d  (analytic bound dim <= %d)\n",
           S,best,S-best,(S+4)/2);
    printf("witness:");for(int i=0;i<best;i++)printf(" %d",bestB[i]);printf("\n");
    printf("nodes: %lld\n",nodes);
    return 0;
}
