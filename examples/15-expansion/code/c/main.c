/* E15. Einstein evolution with the trace anomaly. */
// How large is the trace anomaly correction?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Scale a, Rate H, Derivative, Classical rate, Increase.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("15,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Choose the solution that approaches the classical rate when alpha tends to zero. The
// small relative correction is easier to read in parts per million.
int main(void) {
    // Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes
    // 0.64/a^4. Set alpha=11/(48000 pi^2).
    for(int k=0;k<33;k++) {
        double a=1+k/8., alpha=11./(48000*pow(acos(-1.),2));
        double st=.36/pow(a,6), rad=.64/pow(a,4), d=st+rad;
        // Iterate the constraint starting on the Einstein branch.
        double x=d;
        for(int j=0;j<8;j++) x=d+alpha*x*x;
        if (fabs(x-d-alpha*x*x)>1e-14) return 1;
        double slope=-(3*st+2*rad)/(1-2*alpha*x);
        // For x = H squared, solve x = d + alpha*x*x on the branch near d. Differentiate
        // before converting the small relative shift to ppm.
        row(k,a,sqrt(x),slope,sqrt(d),1e6*alpha*x*x/(sqrt(d)*(sqrt(x)+sqrt(d))));
    }
    return 0;
}
