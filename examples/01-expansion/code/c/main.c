// Definitions and notation for example 1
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
// Dust and radiation. Dust means freely falling matter with negligible pressure.
// Radiation has pressure equal to one third of its energy density. A_dust and
// B_rad are positive lengths fixed by the conserved amount of dust and
// radiation. B_rad squared is proportional to radiation density times the fourth
// power of size.
// Clocks and size. a is the scale factor, the length of one unit on the spatial
// map. A comoving observer stays at fixed map coordinates. Proper time t is that
// observer's clock reading. Conformal time eta obeys dt = a d(eta) when light
// speed is one. A prime on a means derivative with respect to eta.
// Expansion and recollapse. a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive
// slope means growth. The slope changes from positive to negative at maximum
// size. atan is inverse tangent on the interval from minus pi/2 to pi/2.
// Friedmann constraint. The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The
// gravity equation sets it to zero. A small computed value measures rounding
// error. The two a = 0 rows are limiting values, outside the spacetime.
// Reading the program. The constants dustLength and radiationLength (DUST
// and RADIATION in Rust) are A_dust and B_rad. The angle phi equals
// atan(A_dust/B_rad). A size or age function takes conformal time eta. The
// age is proper time t. The slope is the derivative of a with respect to
// eta.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E1. Expansion and recollapse */
// When does the universe stop growing?
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

static const double dustLength=3.0, radiationLength=4.0;
static double pi, phi;

// CSV order after example and k: Conformal time, Size, Slope, Age, Residual.
static void row(int e,int k,double x,double y,double z,double w,double v) {
    printf("%d,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",e,k,x,y,z,w,v);
}
// The scale factor converts conformal intervals to proper time. Its integral gives the age
// and its derivative changes sign at maximum size.
static double size(double eta) { return dustLength*(1-cos(eta))+radiationLength*sin(eta); }
static double age(double eta) { return dustLength*(eta-sin(eta))+radiationLength*(1-cos(eta)); }
static void history(void) {
    // A_dust=3 and B_rad=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4)
    // into 64 steps, including both limiting endpoints.
    for(int k=0;k<=64;k++) {
        double eta=(pi+2*phi)*k/64, a=size(eta), slope=dustLength*sin(eta)+radiationLength*cos(eta);
        double r=slope*slope+a*a-2*dustLength*a-radiationLength*radiationLength;
        if(fabs(r)>1e-11 || (k==32 && fabs(a-8)>1e-12)) exit(1);
        // Write a = A_dust + 5 sin(eta-atan(3/4)). At the midpoint the cosine vanishes, so the
        // derivative must be zero.
        row(1,k,eta,a,slope,age(eta),r);
    }
}
int main(void) {
    pi=acos(-1); phi=atan2(dustLength,radiationLength);
    history();
    return 0;
}
