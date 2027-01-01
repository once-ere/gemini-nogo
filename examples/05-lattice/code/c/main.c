// Definitions and notation for example 5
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
// Grid and momenta. A lattice is a regular grid. Here four Euclidean directions
// have positive squared lengths. Momentum angles u_grid run around a circle in
// each direction. A binary digit of k selects 0 or pi. The count h_corner is the
// number of pi choices.
// Kinetic term. A centered difference estimates a derivative from its two
// neighbors. On a wave it supplies a factor proportional to sin(u_grid). The
// table calls the sum of the four squared sines the kinetic norm. It is a
// squared length. It vanishes at all 16 corners.
// Zeros and doubling. A zero mode is a nonzero wave on which the massless
// operator gives zero. Extra low-energy patterns near distinct zeros are called
// doublers. The orientation (-1)^h_corner is the sign of the product of the four
// slopes of sine. Its sign tells whether the number of reversed directions is
// odd or even.
// Wilson term. W_Wilson is a momentum-dependent mass, the sum of 1 -
// cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid,
// D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with the
// sum multiplying the identity matrix. Dagger means transpose and complex
// conjugation. Only the origin keeps zero mass.
// Reading the program. Each bit of k selects zero or pi for one u_grid. A
// local h counts the pi entries and w is W_Wilson. A variable called kin or
// kinetic is a sum of squared sines. The orientation uses the product of
// cosines, including their signs.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E5. Lattice doubling and the Wilson term */
// Why does a lattice give extra zero modes?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static double pi;
// CSV order after example and k: Count h_corner, Orientation, Kinetic norm, Wilson mass, Squared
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
