/* E4. Spinor evolution over one circuit */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static double pi;
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
static double mode(int n,int odd) {
    return ((n+odd)%2 ? -1 : 1)*(n+1.5);
}
static void transfer(void) {
    for(int k=0;k<32;k++) {
        double m=2*(k/16),l=mode(k%8,(k/8)%2),E=hypot(l,m);
        double c=cos(pi*E),d=-m*sin(pi*E)/E,b=-l*sin(pi*E)/E;
        if(fabs(c*c+d*d+b*b-1)>1e-12) exit(2);
        row(4,k,E,c,d,b,b*b);
    }
}
int main(void) {
    pi=acos(-1);
    transfer();
    return 0;
}
