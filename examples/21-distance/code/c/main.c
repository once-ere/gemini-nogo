/* E21. How separation spoils a shared phase. */
// Does separation reverse which pair is protected?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Separation, Correlation, Matching, Opposite, Small
// eigenvalue.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("21,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Average the direction-dependent cosine with the projected polarization weight. Normalize
// the result to one at zero distance before computing the two visibilities.
int main(void) {
    // Use parallel quadrupoles separated along the third axis. Sample separation in phase
    // units x=k pi/8 for one narrow band.
    for(int k=0;k<33;k++) {
        long double x=k*acosl(-1.L)/8, b=1;
        // Integrate by parts to form the second and fourth cosine moments from sin(x)/x.
        // At x=0 use the exact limit instead.
        if(k) {
            long double a=sinl(x)/x, c=cosl(x), d=x*x;
            long double m2=a+(2*c-2*a)/d;
            long double m4=a+(4*c-12*m2)/d;
            b=5*(a+6*m2+m4)/16;
        }
        if (fabsl(b)>1+1e-13L) return 1;
        // The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal
        // normalizes the cosine average to one at zero separation.
        row(k,(double)x,(double)b,exp2(-2*(1+b)),exp2(-2*(1-b)),1-fabsl(b));
    }
    return 0;
}
