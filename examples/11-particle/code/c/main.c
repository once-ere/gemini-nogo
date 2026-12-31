/* E11. One fermion and a phase scan. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("11,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<41;k++) {
        double t=k/20., v=exp(-2*t);
        double px=.5*(1+v*cos(2*acos(-1.)*t));
        double minus=(1-v)/2;
        if (px<0 || px>1 || minus<0) return 1;
        row(k,t,v,px,minus*minus+(1-minus)*(1-minus),minus);
    }
    return 0;
}
