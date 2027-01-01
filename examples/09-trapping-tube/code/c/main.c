/* E9. The moving boundary of the trapped spheres. Length unit L, s=2. */
// Which points lie on the physical trapping boundary?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Angle x, Time, Slope, Radial scale, Difference.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("9,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Differentiate the crossing time with respect to shell angle. Compare its squared slope
// with the squared radial scale to determine the causal character.
int main(void) {
    // Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 <
    // time < pi before interpreting the metric.
    for(int k=0;k<33;k++) {
        double x=k*acos(-1.)/64, a=sin(x),b=cos(x);
        double u=a*a,s=1+2*u,f=acos(-1.)-2*x+2*a*b;
        double dt=4*a*b*f-4*u*s, X=dt+2*u*(3+10*u);
        // Keep the formal crossings in the CSV so the domain cut is visible. Only k=27
        // through 31 have 0 < time < pi away from the limiting endpoints.
        row(k,x,s*f,dt,X,(X-dt)*(X+dt));
    }
    return 0;
}
