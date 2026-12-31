/* E3. Two spin structures */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
static double mode(int n,int odd) {
    return ((n+odd)%2 ? -1 : 1)*(n+1.5);
}
static void spectrum(void) {
    for(int k=0;k<16;k++) {
        int n=k/2;
        double l=mode(n,k%2);
        row(3,k,n,1-2*(k%2),l,(n+1)*(n+2),sqrt(l*l+4));
    }
}
int main(void) {
    spectrum();
    return 0;
}
