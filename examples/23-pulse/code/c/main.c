/* E23. An increasingly accurate continuum detector. */
// Can slower pulses reduce both errors and radiation?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Width T, Amplitude, Noise d, Error chance, Energy.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("23,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining
// field displacement sets both the readout error and radiated energy.
int main(void) {
    // Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit
    // spectral strength and zero residual direct phase.
    for(int k=0;k<31;k++) {
        double t=.5+k*.25, p=t*t/(1+t*t), pi=acos(-1.);
        double amp=1/sqrt(t*p*(8*p*p-20*p+15));
        double chi=pi*amp*amp*p/pow(1+t*t,2);
        if (!(chi>0)) return 1;
        // Writing p = T^2/(1+T^2) keeps the phase polynomial bounded. Fix the phase before
        // evaluating the error, otherwise weaker readings can look cheaper.
        row(k,t,amp,chi,-expm1(-4*chi)/2,3.75*sqrt(pi/(1+t*t))*chi);
    }
    return 0;
}
