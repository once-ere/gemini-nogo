/* E4. Spinor evolution over one circuit */
// How much of the spinor moves into its second component?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static double pi;
// CSV order after example and k: Energy, Real U11, Imaginary U11, Imaginary U21, Transfer.
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
// Evolve the first basis vector for pi conformal units. Squaring the magnitude of the
// lower amplitude gives the transfer weight.
static double mode(int n,int odd) {
    return ((n+odd)%2 ? -1 : 1)*(n+1.5);
}
static void transfer(void) {
    // Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to
    // (0,+1), (0,-1), (2,+1) and (2,-1).
    for(int k=0;k<32;k++) {
        double m=2*(k/16),l=mode(k%8,(k/8)%2),E=hypot(l,m);
        double c=cos(pi*E),d=-m*sin(pi*E)/E,b=-l*sin(pi*E)/E;
        if(fabs(c*c+d*d+b*b-1)>1e-12) exit(2);
        // The Hamiltonian squares to energy squared times identity. This gives a sine term
        // divided by energy in the off-diagonal amplitude.
        row(4,k,E,c,d,b,b*b);
    }
}
int main(void) {
    pi=acos(-1);
    transfer();
    return 0;
}
