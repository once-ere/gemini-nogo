// Definitions and notation for example 2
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
// Spatial identification. On the unit three-sphere, opposite points q and -q
// represent the same physical place. They are two lifts, or representatives, of
// that place. Light travels half a great circle, angle pi, between them. Each
// ray returns at a later time.
// Time and size. a is the scale converting map lengths to physical lengths.
// Conformal time eta counts light travel on the unit map. Proper time t is
// wristwatch time, with dt = a d(eta). A_dust and B_rad are lengths set by
// pressureless matter and radiation. The size is A_dust (1 - cos(eta)) + B_rad
// sin(eta).
// Emission phase. phi_echo = atan(A_dust/B_rad) is the principal inverse tangent
// of the ratio. The offset d_echo equals the launch value of eta minus phi_echo.
// Add pi to launch time in conformal units to get return time.
// Redshift and delay. a_launch is the size at emission and a_return is the size
// at reception. z_red = a_return/a_launch - 1 is the fractional change in
// wavelength. Positive means stretching. The delay is the integral of a over the
// light trip in conformal time. Its value alone need not fix the redshift.
// Reading the program. The constants dustLength and radiationLength (DUST
// and RADIATION in Rust) are A_dust and B_rad. The size function takes
// conformal time. Python uses eta_e and eta_r for the two times. Rust uses
// a_launch and a_return for the sizes. Only the size ratio gives one plus
// the redshift.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E2. The returning light pulse */
// Can a returning light pulse change color?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static const double dustLength=3.0, radiationLength=4.0;
static double pi, phi;

// CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
// A ray returns to the same spatial point at a later event. The size ratio sets its
// redshift while the difference of integrated ages gives the delay.
static double size(double eta) { return dustLength*(1-cos(eta))+radiationLength*sin(eta); }
static double age(double eta) { return dustLength*(eta-sin(eta))+radiationLength*(1-cos(eta)); }
static void echo(void) {
    // Use A_dust=3, B_rad=4 and phi_echo=atan(3/4). Launch at (k+1) phi_echo/16 and receive pi conformal time
    // units later.
    for(int k=0;k<31;k++) {
        double eta_e=phi*(k+1)/16, eta_r=eta_e+pi;
        // The phase shift pi reverses the sine about the mean radius 3. The two sizes must
        // add to 6.
        row(2,k,eta_e-phi,size(eta_e),size(eta_r),size(eta_r)/size(eta_e)-1,age(eta_r)-age(eta_e));
    }
}
int main(void) {
    pi=acos(-1); phi=atan2(dustLength,radiationLength);
    echo();
    return 0;
}
