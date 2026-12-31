/* E1. Expansion and recollapse */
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
static void history(void) {
    for(int k=0;k<=64;k++) {
        double t=(pi+2*phi)*k/64, a=size(t), p=A*sin(t)+B*cos(t);
        double r=p*p+a*a-2*A*a-B*B;
        if(fabs(r)>1e-11 || (k==32 && fabs(a-8)>1e-12)) exit(1);
        row(1,k,t,a,p,age(t),r);
    }
}
int main(void) {
    pi=acos(-1); phi=atan2(A,B);
    history();
    return 0;
}
