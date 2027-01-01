/* E2. The returning light pulse */
// Can a returning light pulse change color?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static const double A=3.0, B=4.0;
static double pi, phi;

// CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
// A ray returns to the same spatial point at a later event. The size ratio sets its
// redshift while the difference of integrated ages gives the delay.
static double size(double t) { return A*(1-cos(t))+B*sin(t); }
static double age(double t) { return A*(t-sin(t))+B*(1-cos(t)); }
static void echo(void) {
    // Use A=3, B=4 and phi=atan(3/4). Launch at (k+1) phi/16 and receive pi conformal time
    // units later.
    for(int k=0;k<31;k++) {
        double e=phi*(k+1)/16, f=e+pi;
        // The phase shift pi reverses the sine about the mean radius 3. The two sizes must
        // add to 6.
        row(2,k,e-phi,size(e),size(f),size(f)/size(e)-1,age(f)-age(e));
    }
}
int main(void) {
    pi=acos(-1); phi=atan2(A,B);
    echo();
    return 0;
}
