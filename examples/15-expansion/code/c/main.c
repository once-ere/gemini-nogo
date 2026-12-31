/* E15. Einstein evolution with the trace anomaly. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("15,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<33;k++) {
        double a=1+k/8., alpha=11./(48000*pow(acos(-1.),2));
        double st=.36/pow(a,6), rad=.64/pow(a,4), d=st+rad;
        // Iterate the constraint starting on the Einstein branch.
        double x=d;
        for(int j=0;j<8;j++) x=d+alpha*x*x;
        if (fabs(x-d-alpha*x*x)>1e-14) return 1;
        double slope=-(3*st+2*rad)/(1-2*alpha*x);
        row(k,a,sqrt(x),slope,sqrt(d),1e6*alpha*x*x/(sqrt(d)*(sqrt(x)+sqrt(d))));
    }
    return 0;
}
