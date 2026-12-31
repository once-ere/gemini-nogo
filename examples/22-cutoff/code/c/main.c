/* E22. Short-distance sensitivity. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("22,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<33;k++) {
        double y=k/4., a=y*y;
        double raw=y*(a*a/5-a/3+1)-atan(y);
        double smooth=-expm1(-a)-(a+.5*a*a)*exp(-a);
        if (smooth<0 || smooth>1) return 1;
        row(k,y,raw,-atan(y),a*a/(4*acos(-1.)),smooth);
    }
    return 0;
}
