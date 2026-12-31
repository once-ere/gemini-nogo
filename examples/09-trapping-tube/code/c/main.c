/* E9. The moving boundary of the trapped spheres. Length unit L, s=2. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("9,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<33;k++) {
        double x=k*acos(-1.)/64, a=sin(x),b=cos(x);
        double u=a*a,s=1+2*u,f=acos(-1.)-2*x+2*a*b;
        double dt=4*a*b*f-4*u*s, X=dt+2*u*(3+10*u);
        row(k,x,s*f,dt,X,(X-dt)*(X+dt));
    }
    return 0;
}
