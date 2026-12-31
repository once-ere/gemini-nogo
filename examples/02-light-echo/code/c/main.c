/* E2. The returning light pulse */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static const double A=3.0, B=4.0;
static double pi, phi;

static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
static double size(double t) { return A*(1-cos(t))+B*sin(t); }
static double age(double t) { return A*(t-sin(t))+B*(1-cos(t)); }
static void echo(void) {
    for(int k=0;k<31;k++) {
        double e=phi*(k+1)/16, f=e+pi;
        row(2,k,e-phi,size(e),size(f),size(f)/size(e)-1,age(f)-age(e));
    }
}
int main(void) {
    pi=acos(-1); phi=atan2(A,B);
    echo();
    return 0;
}
