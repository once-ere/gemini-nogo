// Definitions and notation for example 12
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
// Two packets. A fermion is a particle for which exchanging two identical
// particles reverses the wave amplitude's sign. Each of two localized packets
// holds one fermion. Its two possible internal labels A and B carry numerical
// charges +1/2 and -1/2 that control how phases rotate.
// Paired alternatives. Write the left label first. Matching compares AA with BB,
// whose charges sum to +1 and -1. Opposite compares AB with BA, each of total
// charge zero. The plus sign between alternatives means coherent addition of
// amplitudes, each weighted by 1/sqrt(2) for a normalized equal pair.
// Contrast. u_clock is elapsed scalar clock reading. gamma_loss sets the
// dephasing rate. One shared random phase multiplies interference by
// exp(-gamma_loss u_clock times the squared total charge difference).
// Independent phases instead add the two squared local differences. Visibility V
// is the remaining fraction of initial contrast.
// Negativity. Each occupied packet acts as a qubit, a two-state system.
// Transpose the density matrix in just the right label. The sum of absolute
// values of its negative eigenvalues measures entanglement. For the matching
// state this equals half its visibility. Sixteen occupations count all empty or
// filled choices for four single-particle states.
// Reading the program. The time t or tau is u_clock. An array q lists total
// charges of AA, AB, BA and BB in that order. The argument of the exponential
// depends on the square of a difference of entries. Read the last output as
// half the matching contrast.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E12. Two occupied modes and a protected coherence. */
// Which pair of fermions keeps its interference?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Interval, Matching, Opposite, Independent, Negativity.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("12,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// A shared disturbance responds to the squared difference in total charge. Opposite
// arrangements have equal totals, while matching alternatives differ by two.
int main(void) {
    // Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one
    // fermion in each of two packets.
    for(int k=0;k<33;k++) {
        double t=k/32., charge[2]={.5,-.5}, q[4], channel[4][4];
        // Index the four flavor pairs as ++, +-, -+ and --. Each total charge labels a row
        // and a column.
        for(int i=0;i<4;i++) q[i]=charge[i/2]+charge[i%2];
        for(int i=0;i<4;i++)
            for(int j=0;j<4;j++)
                channel[i][j]=exp(-2*t*pow(q[i]-q[j],2));
        double independent=exp(-4*t);
        if (channel[1][2]!=1 || channel[0][3]>independent) return 1;
        // The charge gaps for matching and opposite pairs are 2 and 0. For separate noise,
        // multiply two unit-gap factors.
        row(k,t,channel[0][3],channel[1][2],independent,channel[0][3]/2);
    }
    return 0;
}
