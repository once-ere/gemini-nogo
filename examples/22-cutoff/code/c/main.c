/* E22. Short-distance sensitivity. */
// What changes when we include faster waves?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Cutoff, Raw response, Remainder, Sudden loss, Smooth
// loss.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("22,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The raw response includes powers five, three and one of the cutoff. Removing those terms
// isolates a finite remainder. Loss of visibility is a separate calculation.
int main(void) {
    // Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency
    // one. Take the long-duration limit for sudden switching.
    for(int k=0;k<33;k++) {
        double y=k/4., a=y*y;
        double raw=y*(a*a/5-a/3+1)-atan(y);
        // expm1 preserves small differences when the exponential is close to one.
        double smooth=-expm1(-a)-(a+.5*a*a)*exp(-a);
        if (smooth<0 || smooth>1) return 1;
        // The Gaussian exponent is the normalized lower incomplete gamma function at shape
        // 3 and argument cutoff squared. It saturates at one.
        row(k,y,raw,-atan(y),a*a/(4*acos(-1.)),smooth);
    }
    return 0;
}
