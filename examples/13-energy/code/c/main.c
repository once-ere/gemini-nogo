/* E13. A control that violates energy conservation. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("13,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<25;k++) {
        double t=k/16., off=exp(-2*t)/2;
        double rho[2][2]={{.5,off},{off,.5}};
        double diagonal=2*(rho[0][0]+rho[1][1]);
        double energy=diagonal+.25*(rho[0][1]+rho[1][0]);
        if (energy<diagonal) return 1;
        row(k,t,diagonal,energy,-off,2.25-energy);
    }
    return 0;
}
