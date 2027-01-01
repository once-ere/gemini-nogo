/* E6. Reconstruction from tagged dust. Length unit L, s=2. */
// Can matter labels determine distances in this model?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Fraction u, Count w, Mass m, Radius, Radial scale.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("6,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The tag count fixes the mass profile. The radial scale measures distance per angular
// step and stays finite even where the areal radius stops increasing.
int main(void) {
    // Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on
    // the slice of maximum size.
    for(int k=0;k<17;k++) {
        double u=k/16., a=1+2*u;
        double w=3*u+10*u*u;
        double m=pow(u,1.5)*a;
        // Integrating (3+10u) sqrt(u)/2 from the center yields (1+2u) u^(3/2). Use the
        // regular radial scale at u=1.
        row(k,u,w,m,2*a*sqrt(u),2+12*u);
    }
    return 0;
}
