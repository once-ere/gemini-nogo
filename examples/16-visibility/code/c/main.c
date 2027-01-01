/* E16. Residual visibility at late times. */
// How much interference survives unlimited expansion?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Inverse scale, Clock interval, Low radiation, Central
// case, High radiation.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("16,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

/* Eight-point Gauss-Legendre quadrature on eight panels, paired nodes. */
// Integrate from z to one so the infinite future becomes a regular endpoint at zero.
// Exponentiating minus twice the clock interval gives the remaining contrast.
static double elapsed(double z, double r) {
    const double x[]={.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363};
    const double w[]={.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763};
    double a=11/(48000*pow(acos(-1.),2)), h=(1-z)/16, sum=0;
    for(int i=0;i<8;i++)
        for(int j=0;j<4;j++)
            for(int sign=-1;sign<=1;sign+=2) {
                // The panel center is z+h*(2*i+1). Evaluate each symmetric pair of nodes
                // once per panel.
                double u=z+h*(2*i+1+sign*x[j]);
                double b=r+.36*u*u;
                sum+=w[j]*.6*sqrt((1+sqrt(1-4*a*b*pow(u,4)))/(2*b));
            }
    return h*sum;
}

int main(void) {
    // Step through inverse scale z=1-k/32 with clock parameter 0.6. Repeat the integral
    // for radiation strengths 0.16, 0.64 and 2.56.
    for(int k=0;k<33;k++) {
        double z=1-k/32., t=elapsed(z,.64);
        double lo=exp(-2*elapsed(z,.16)), hi=exp(-2*elapsed(z,2.56));
        if (lo>exp(-2*t) || hi<exp(-2*t)) return 1;
        // Factoring out the fourth power of inverse scale prevents a spurious zero divided
        // by zero in the late-time integrand.
        row(k,z,t,lo,exp(-2*t),hi);
    }
    return 0;
}
