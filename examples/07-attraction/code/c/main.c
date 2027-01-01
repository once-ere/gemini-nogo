// Definitions and notation for example 7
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
// Shell and scales. A spherical layer of pressureless matter is labeled by blue
// fraction u_dust = sin(chi)^2, where chi is its angle from the center. S =
// L_dust (1 + s_dust u_dust) is a length. L_dust sets the central length. s_dust
// controls how the profile changes with composition.
// Tidal acceleration. A tide is relative acceleration per unit separation of
// neighboring freely falling particles. Positive stretches, negative squeezes.
// At maximum size b_tide = 1/(8 S^2). Each of two tangential rates K_perp equals
// -b_tide. The radial rate K_r equals b_tide (s_dust u_dust - 1)/(1 + 3 s_dust
// u_dust).
// Focusing. G is Newton's constant and rho is rest mass per proper volume. K_r +
// 2 K_perp = -4 pi G rho. At rest this is the volume acceleration divided by
// volume. The graph divides rates by b_tide, while the table gives the rates
// themselves.
// Weyl curvature. This part of spacetime curvature describes unequal distortions
// beyond the local density contribution. In C_abcd C^abcd, C is the Weyl tensor.
// Raise all four indices with the inverse metric and sum each repeated index
// over four coordinates. This gives (16/3)(K_r - K_perp)^2, in inverse fourth
// powers of length.
// Reading the program. The input u is u_dust. Python inv and MATLAB b are
// b_tide. In C the variable t is the negative of that scale, r is K_r and b is
// 4 pi G rho. In Rust the sample uses t for K_perp. The density column already
// includes 4 pi G.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E7. Attraction and radial stretching. Length unit L_dust, s_dust=2. */
// Can matter stretch radially while its volume shrinks?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Fraction u_dust, Angular tide, Radial tide, Scaled density,
// Weyl square.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("7,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// The two angular directions have equal negative tides. Their sum with the radial tide
// must equal minus the scaled density.
int main(void) {
    // Use the maximum-size slice with L_dust=1, s_dust=2 and blue fraction u_dust=k/16. Measure the
    // response per unit separation.
    for(int k=0;k<17;k++) {
        double u=k/16., a=1+2*u;
        double t=-1/(8*a*a), r=-t*(2*u-1)/(1+6*u);
        double b=(3+10*u)/(8*a*a*(1+6*u));
        if (fabs(2*t+r+b)>1e-13) return 1;
        // The radial numerator is proportional to 2 u_dust - 1, so the sign changes halfway along
        // this grid.
        row(k,u,t,r,b,48*pow(t+b/3,2));
    }
    return 0;
}
