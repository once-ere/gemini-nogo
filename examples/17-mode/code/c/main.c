/* E17. A tidal oscillator writes a signal. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("17,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<33;k++) {
        double t=k*acos(-1.)/16, n=pow(sin(t/2),2)/2;
        double phase=.25*(t-sin(t)), v=exp(-n);
        if (v>1 || v<0) return 1;
        row(k,t,n,(cos(t)-1)/4,v,v*sin(phase));
    }
    return 0;
}
