/* E21. How separation spoils a shared phase. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("21,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<33;k++) {
        long double x=k*acosl(-1.L)/8, b=1;
        if(k) {
            long double a=sinl(x)/x, c=cosl(x), d=x*x;
            long double m2=a+(2*c-2*a)/d;
            long double m4=a+(4*c-12*m2)/d;
            b=5*(a+6*m2+m4)/16;
        }
        if (fabsl(b)>1+1e-13L) return 1;
        row(k,(double)x,(double)b,exp2(-2*(1+b)),exp2(-2*(1-b)),1-fabsl(b));
    }
    return 0;
}
