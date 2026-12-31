/* E19. Coherence can return. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("19,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<41;k++) {
        double t=k/10., u=t*t, h=log(2.);
        double a=h*(1-(1-6*u+u*u)/pow(1+u,4));
        double r=4*h*t*(5-10*u+u*u)/pow(1+u,5);
        if (a<0) return 1;
        row(k,t,a,exp(-a),r,pow(2.,-t));
    }
    return 0;
}
