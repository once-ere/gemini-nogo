/* E8. Both light fronts on a sphere. Length unit L, s=2. */
// When are both future light fronts shrinking?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("8,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The null expansions compare the shell speed with opposite light directions. Classify a
// future trapped sphere only when both rates are negative.
int main(void) {
    // On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on
    // the moment of rest.
    for(int k=0;k<27;k++) {
        double x=(k-13)*asin(0.2)/5, s=73./25.;
        double R=s*sqrt(0.96)*(1+cos(x));
        double v=-sqrt(0.96)*sin(x)/(1+cos(x));
        double p=2*(v+0.2)/R, q=2*(v-0.2)/R;
        if (fabs(p*q*R*R/4 - (2*s*pow(0.96,1.5)/R-1))>1e-12) return 1;
        // The term 0.2 is sqrt(1-u). It enters the two expansions with opposite signs. At
        // k=23 it cancels the inward motion.
        row(k,x,s*(x+sin(x)),R,p,q);
    }
    return 0;
}
