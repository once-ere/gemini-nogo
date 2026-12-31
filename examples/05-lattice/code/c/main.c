/* E5. Lattice doubling and the Wilson term */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static double pi;
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
static void corners(void) {
    for(int k=0;k<16;k++) {
        double orient=1,kin=0,w=0;
        int h=0;
        for(int j=0;j<4;j++) {
            int bit=(k>>j)&1;
            double u=pi*bit;
            h+=bit; orient*=cos(u); kin+=sin(u)*sin(u); w+=1-cos(u);
        }
        row(5,k,h,orient,kin,w,kin+w*w);
    }
}
int main(void) {
    pi=acos(-1);
    corners();
    return 0;
}
