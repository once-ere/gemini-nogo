/* E14. A quantum source for the expansion. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("14,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<49;k++) {
        double x=k*.25, pi=acos(-1.);
        double warm=exp(-x)/(1+exp(-x)), cold=exp(-2*x)/(1+exp(-2*x));
        double integral=7*pow(pi,4)/120*(1+1/16.);
        if (cold>warm || warm>.5) return 1;
        row(k,x,warm,cold,.64*x*x*x*(warm+cold)/integral,(warm-cold)/4);
    }
    return 0;
}
