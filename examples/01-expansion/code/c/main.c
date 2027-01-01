/* E1. Expansion and recollapse */
// When does the universe stop growing?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static const double A=3.0, B=4.0;
static double pi, phi;

// CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
// The scale factor converts conformal intervals to proper time. Its integral gives the age
// and its derivative changes sign at maximum size.
static double size(double t) { return A*(1-cos(t))+B*sin(t); }
static double age(double t) { return A*(t-sin(t))+B*(1-cos(t)); }
static void history(void) {
    // A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4)
    // into 64 steps, including both limiting endpoints.
    for(int k=0;k<=64;k++) {
        double t=(pi+2*phi)*k/64, a=size(t), p=A*sin(t)+B*cos(t);
        double r=p*p+a*a-2*A*a-B*B;
        if(fabs(r)>1e-11 || (k==32 && fabs(a-8)>1e-12)) exit(1);
        // Write a = A + 5 sin(eta-phi). At the midpoint the cosine vanishes, so the
        // derivative must be zero.
        row(1,k,t,a,p,age(t),r);
    }
}
int main(void) {
    pi=acos(-1); phi=atan2(A,B);
    history();
    return 0;
}
