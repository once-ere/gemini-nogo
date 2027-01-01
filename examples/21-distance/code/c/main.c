// Definitions and notation for example 21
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
// Geometry. A quadrupole describes the directional part of the second moment of
// mass after removing its direction-independent part. Parallel devices have
// aligned axes. d_sep is separation and omega is angular frequency. With light
// speed one, x_sep = omega d_sep is the phase across that separation.
// Projection. Retain the part perpendicular to the wave direction and subtract
// its average diagonal component in that plane. This is the transverse traceless
// projection. For direction cosine mu_dir relative to the separation axis its
// averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.
// Correlation. B_corr is the weighted average of cos(x_sep mu_dir), divided by
// the same integral with cosine replaced by one. The two normalized collective
// responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is 1
// - abs(B_corr), where abs means absolute value.
// Contrast. Matching means the two changes have the same sign. Opposite means
// reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and
// 2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign
// of the correlation.
// Reading the program. The local x or sep is x_sep. Integration runs over the
// direction cosine mu_dir, usually called u or mu. A local b is B_corr. The
// last result is the smaller response eigenvalue, whereas the two preceding
// results are visibilities.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E21. How separation spoils a shared phase. */
// Does separation reverse which pair is protected?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Separation, Correlation, Matching, Opposite, Small
// eigenvalue.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("21,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Average the direction-dependent cosine with the projected polarization weight. Normalize
// the result to one at zero distance before computing the two visibilities.
int main(void) {
    // Use parallel quadrupoles separated along the third axis. Sample separation in phase
    // units x_sep=k pi/8 for one narrow band.
    for(int k=0;k<33;k++) {
        long double x=k*acosl(-1.L)/8, b=1;
        // Integrate by parts to form the second and fourth cosine moments from sin(x_sep)/x_sep.
        // At x_sep=0 use the exact limit instead.
        if(k) {
            long double a=sinl(x)/x, c=cosl(x), d=x*x;
            long double m2=a+(2*c-2*a)/d;
            long double m4=a+(4*c-12*m2)/d;
            b=5*(a+6*m2+m4)/16;
        }
        if (fabsl(b)>1+1e-13L) return 1;
        // The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal
        // normalizes the cosine average to one at zero separation.
        row(k,(double)x,(double)b,exp2(-2*(1+b)),exp2(-2*(1-b)),1-fabsl(b));
    }
    return 0;
}
