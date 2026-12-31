/* E6. Reconstruction from tagged dust. Length unit L, s=2. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("6,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<17;k++) {
        double u=k/16., a=1+2*u;
        double w=3*u+10*u*u;
        double m=pow(u,1.5)*a;
        row(k,u,w,m,2*a*sqrt(u),2+12*u);
    }
    return 0;
}
