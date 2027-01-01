// Definitions and notation for example 4
// Notation and units. k counts rows from zero. An underscore attaches a
// subscript. The entire name identifies the quantity. Neighboring factors
// multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
// root. An equal sign states equality. A minus sign reverses a sign or
// subtracts. A unit is the reference used to measure a quantity.
// Angles and rates. pi is the ratio of circumference to diameter. A radian is an
// angle subtending one radius of arc. cos and sin give horizontal and vertical
// coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
// change and an integral adds contributions over an interval. exp uses base e,
// about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
// and inverse sine asin give the principal angles. A subscript plus or minus
// selects the named alternative.
// Components and modes. A spinor is a wave with components mixed by spin
// rotations. The two entries here are amplitudes in a chosen pair of basis
// states. n labels a wave pattern. epsilon_spin is the gluing sign relating
// spinors at opposite representatives of one place. The signed spatial frequency
// is lambda_n = epsilon_spin (-1)^n (n + 3/2).
// Evolution. mu_mass is mass times the scale factor. The Hamiltonian is the
// matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass) and
// both other entries equal lambda_n. Its positive energy E_n is the square root
// of lambda_n^2 + mu_mass^2.
// Return. One circuit lasts pi in conformal time, the time light measures on the
// unit map. U_n propagates the coefficients of mode n. Its column labels U11 and
// U21 give the first and second final coefficients for input (1,0). With i^2 =
// -1 they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i lambda_n sin(pi
// E_n)/E_n.
// Transfer weight. For real components x_real and x_imag of a complex amplitude
// x_real + i x_imag, squared magnitude is x_real^2 + x_imag^2. The two weights
// sum to one. The second weight depends on the choice of basis. It does not
// count newly created particles.
// Reading the program. The local mass m or mu is mu_mass. The off-diagonal
// entry l, ell, lam or lambda is lambda_n. H or h is the two-component
// Hamiltonian and U or u its evolution over one circuit. In C, c and d are the
// real and imaginary parts of U11 and b is the imaginary part of U21.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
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
