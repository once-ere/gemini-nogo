// Definitions and notation for example 16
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
// Scale and time. a is size relative to the start. z_inv = 1/a is the inverse
// scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a
// physical field whose value labels time. Its reading changes more slowly per
// unit proper time as the universe expands.
// Expansion law. s_clock controls the clock energy, r_rad gives radiation
// strength and alpha_trace weights the quantum correction to the stress tensor
// trace. The dimensionless expansion rate h_rate is the smaller positive
// solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.
// Elapsed clock reading. u_clock is the integral of s_clock/(a^4 h_rate) from
// size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from
// the final inverse scale to one. For positive radiation the latter integrand
// tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can
// stay finite.
// Visibility. V = exp(-gamma_loss u_clock) is the remaining fraction of
// interference contrast. gamma_loss is the rate of phase loss. The three columns
// use different radiation strengths. Infinite proper time is represented only by
// a limiting row.
// Reading the program. The input z is z_inv and r is r_rad. The integration
// variable is inverse scale. In C, x and w store the numerical integration
// nodes and weights. A result called t or time is u_clock for r_rad = 0.64. It
// is a scalar reading, distinct from proper time.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E16. Residual visibility at late times. */
// How much interference survives unlimited expansion?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Inverse scale, Clock interval, Low radiation, Central
// case, High radiation.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("16,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

/* Eight-point Gauss-Legendre quadrature on eight panels, paired nodes. */
// Integrate from z_inv to one so the infinite future becomes a regular endpoint at zero.
// Exponentiating minus twice the clock interval gives the remaining contrast.
static double elapsed(double z, double r) {
    const double x[]={.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363};
    const double w[]={.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763};
    double a=11/(48000*pow(acos(-1.),2)), h=(1-z)/16, sum=0;
    for(int i=0;i<8;i++)
        for(int j=0;j<4;j++)
            for(int sign=-1;sign<=1;sign+=2) {
                // The panel center is z_inv+h*(2*i+1). Evaluate each symmetric pair of nodes
                // once per panel.
                double u=z+h*(2*i+1+sign*x[j]);
                double b=r+.36*u*u;
                sum+=w[j]*.6*sqrt((1+sqrt(1-4*a*b*pow(u,4)))/(2*b));
            }
    return h*sum;
}

int main(void) {
    // Step through inverse scale z_inv=1-k/32 with clock parameter 0.6. Repeat the integral
    // for radiation strengths 0.16, 0.64 and 2.56.
    for(int k=0;k<33;k++) {
        double z=1-k/32., t=elapsed(z,.64);
        double lo=exp(-2*elapsed(z,.16)), hi=exp(-2*elapsed(z,2.56));
        if (lo>exp(-2*t) || hi<exp(-2*t)) return 1;
        // Factoring out the fourth power of inverse scale prevents a spurious zero divided
        // by zero in the late-time integrand.
        row(k,z,t,lo,exp(-2*t),hi);
    }
    return 0;
}
