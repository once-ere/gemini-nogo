/* E13. A control that violates energy conservation. */
// Where does the energy balance fail?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("13,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to
// it, so its mean energy falls without a compensating source.
int main(void) {
    // Start in the positive X state at time zero. Use clock interval k/16, base energy 2
    // and mixing strengths zero and 0.25.
    for(int k=0;k<25;k++) {
        double t=k/16., off=exp(-2*t)/2;
        double rho[2][2]={{.5,off},{off,.5}};
        double diagonal=2*(rho[0][0]+rho[1][1]);
        double energy=diagonal+.25*(rho[0][1]+rho[1][0]);
        if (energy<diagonal) return 1;
        // With mixing, the initial energy is 2.25. The last column must grow from zero
        // even when the implementation is correct.
        row(k,t,diagonal,energy,-off,2.25-energy);
    }
    return 0;
}
