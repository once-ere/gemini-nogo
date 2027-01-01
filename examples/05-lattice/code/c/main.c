/* E5. Lattice doubling and the Wilson term */
// Why does a lattice give extra zero modes?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static double pi;
// CSV order after example and k: Count h, Orientation, Kinetic norm, Wilson mass, Squared
// norm.
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
// The sine vanishes at both ends of each direction. The Wilson term adds two units of mass
// for each pi component, lifting every corner except the origin.
static void corners(void) {
    // Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a
    // flat Euclidean momentum direction.
    for(int k=0;k<16;k++) {
        double orient=1,kin=0,w=0;
        int h=0;
        for(int j=0;j<4;j++) {
            int bit=(k>>j)&1;
            double u=pi*bit;
            h+=bit; orient*=cos(u); kin+=sin(u)*sin(u); w+=1-cos(u);
        }
        // The number of set bits gives the Wilson mass divided by two. Flipping a bit
        // reverses the orientation.
        row(5,k,h,orient,kin,w,kin+w*w);
    }
}
int main(void) {
    pi=acos(-1);
    corners();
    return 0;
}
