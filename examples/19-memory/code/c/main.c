/* E19. Coherence can return. */
// Can an interference pattern partly return?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Time, Exponent, Visibility, Slope, Constant rate.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("19,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The field spectrum fixes a time-dependent loss exponent. A negative slope of this
// exponent lets the contrast rise even when the spectrum is positive.
int main(void) {
    // Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and
    // normalize the late contrast to one half.
    for(int k=0;k<41;k++) {
        double t=k/10., u=t*t, h=log(2.);
        double a=h*(1-(1-6*u+u*u)/pow(1+u,4));
        double r=4*h*t*(5-10*u+u*u)/pow(1+u,5);
        if (a<0) return 1;
        // The fourth power comes from integrating frequency cubed with an exponential
        // cutoff. Differentiation brings in the fifth power.
        row(k,t,a,exp(-a),r,pow(2.,-t));
    }
    return 0;
}
