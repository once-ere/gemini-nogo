/* E23. An increasingly accurate continuum detector. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("23,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<31;k++) {
        double t=.5+k*.25, p=t*t/(1+t*t), pi=acos(-1.);
        double amp=1/sqrt(t*p*(8*p*p-20*p+15));
        double chi=pi*amp*amp*p/pow(1+t*t,2);
        if (!(chi>0)) return 1;
        row(k,t,amp,chi,-expm1(-4*chi)/2,3.75*sqrt(pi/(1+t*t))*chi);
    }
    return 0;
}
