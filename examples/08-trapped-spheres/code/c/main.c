/* E8. Both light fronts on a sphere. Length unit L, s=2. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("8,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<27;k++) {
        double x=(k-13)*asin(0.2)/5, s=73./25.;
        double R=s*sqrt(0.96)*(1+cos(x));
        double v=-sqrt(0.96)*sin(x)/(1+cos(x));
        double p=2*(v+0.2)/R, q=2*(v-0.2)/R;
        if (fabs(p*q*R*R/4 - (2*s*pow(0.96,1.5)/R-1))>1e-12) return 1;
        row(k,x,s*(x+sin(x)),R,p,q);
    }
    return 0;
}
