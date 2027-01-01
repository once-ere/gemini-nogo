/* E7. Attraction and radial stretching. Length unit L, s=2. */
// Can matter stretch radially while its volume shrinks?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Fraction u, Angular tide, Radial tide, Scaled density,
// Weyl square.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("7,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The two angular directions have equal negative tides. Their sum with the radial tide
// must equal minus the scaled density.
int main(void) {
    // Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the
    // response per unit separation.
    for(int k=0;k<17;k++) {
        double u=k/16., a=1+2*u;
        double t=-1/(8*a*a), r=-t*(2*u-1)/(1+6*u);
        double b=(3+10*u)/(8*a*a*(1+6*u));
        if (fabs(2*t+r+b)>1e-13) return 1;
        // The radial numerator is proportional to 2u-1, so the sign changes halfway along
        // this grid.
        row(k,u,t,r,b,48*pow(t+b/3,2));
    }
    return 0;
}
