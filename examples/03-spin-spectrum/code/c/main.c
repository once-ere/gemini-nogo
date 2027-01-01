/* E3. Two spin structures */
// Which wave patterns survive the spatial identification?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

// CSV order after example and k: Mode n, Gluing sign, Eigenvalue, Multiplicity, Energy.
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
// The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring
// that value removes the sign in the energy.
static double mode(int n,int odd) {
    return ((n+odd)%2 ? -1 : 1)*(n+1.5);
}
static void spectrum(void) {
    // Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses
    // positive gluing and the next uses negative gluing.
    for(int k=0;k<16;k++) {
        int n=k/2;
        double l=mode(n,k%2);
        // The two signs have the same absolute eigenvalue n+3/2 and multiplicity
        // (n+1)(n+2).
        row(3,k,n,1-2*(k%2),l,(n+1)*(n+2),sqrt(l*l+4));
    }
}
int main(void) {
    spectrum();
    return 0;
}
