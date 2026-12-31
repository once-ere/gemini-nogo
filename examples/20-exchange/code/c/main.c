/* E20. A noncommuting matter interaction. */
#include <math.h>
#include <stdio.h>
#include <complex.h>
enum { N=32 };

/* Repeated short Taylor steps for exp(-i H/64) on the parity chain. */
static void advance(double complex v[N]) {
    double complex term[N], next[N];
    for(int i=0;i<N;i++) term[i]=v[i];
    for(int j=1;j<=20;j++) {
        for(int i=0;i<N;i++) {
            double complex h=(i+(i%2 ? 0 : 1.2))*term[i];
            if(i>0) h+=.2*sqrt(i)*term[i-1];
            if(i+1<N) h+=.2*sqrt(i+1.)*term[i+1];
            next[i]=-I*h/(64*j);
        }
        for(int i=0;i<N;i++) {
            term[i]=next[i];
            v[i]+=term[i];
        }
    }
}

static void row(int k, double a, double b, double c, double d, double e) {
    printf("20,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    double complex psi[N]={1};
    for(int k=0;k<25;k++) {
        double t=k/4., norm=0, number=0, ground=0, interaction=0;
        for(int i=0;i<N;i++) {
            double p=creal(conj(psi[i])*psi[i]);
            norm+=p;
            number+=i*p;
            if(i%2) ground+=p;
            if(i+1<N) interaction+=.4*sqrt(i+1.)*creal(conj(psi[i])*psi[i+1]);
        }
        if(fabs(norm-1)>1e-12 || fabs(number+interaction-1.2*ground)>1e-12) return 1;
        row(k,t,ground,.8*pow(sin(sqrt(.05)*t),2),number,interaction);
        for(int i=0;i<16;i++) advance(psi);
    }
    return 0;
}
