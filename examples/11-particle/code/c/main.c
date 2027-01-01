/* E11. One fermion and a phase scan. */
// How does lost contrast affect a detector click?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Interval, Visibility, Click chance, Purity, Small
// eigenvalue.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("11,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating analyzer
// to turn this contrast into a click probability.
int main(void) {
    // Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the
    // initial equal flavor weights stay fixed.
    for(int k=0;k<41;k++) {
        double t=k/20., v=exp(-2*t);
        double px=.5*(1+v*cos(2*acos(-1.)*t));
        double minus=(1-v)/2;
        if (px<0 || px>1 || minus<0) return 1;
        // The density matrix has eigenvalues (1+V)/2 and (1-V)/2. Sum their squares to
        // obtain purity.
        row(k,t,v,px,minus*minus+(1-minus)*(1-minus),minus);
    }
    return 0;
}
