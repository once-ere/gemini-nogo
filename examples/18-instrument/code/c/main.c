// Definitions and notation for example 18
// Notation and units. k counts rows from zero. An underscore attaches a
// descriptive subscript. In printed math eta, chi, phi, gamma, lambda, omega,
// mu, theta, alpha, epsilon and delta appear as Greek letters. Neighbors
// multiply, / divides, ^ raises to a power and sqrt takes a nonnegative square
// root.
// Angles and rates. pi is the ratio of circumference to diameter. A radian is an
// angle subtending one radius of arc. cos and sin give horizontal and vertical
// coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
// change and an integral adds contributions over an interval. exp uses base e,
// about 2.71828. ln reverses exp.
// Source and pointer. A source is a two-state system to be measured. A pointer
// is a second system whose final sign supplies a reading. Pauli matrix Z assigns
// +1 and -1 to the source alternatives. X swaps them. Mean Z is the plus
// probability minus the minus probability. Mean X probes interference.
// Strength. g_A and g_B set source and pointer coupling to a wave mode. For g_A
// = 1/4 the measurement strength m_read = sin(2 pi g_B) is the difference in
// plus-reading probabilities for definite source signs. The likelihoods are (1 +
// m_read)/2 and (1 - m_read)/2.
// Conditioning. With initial mean Z equal to 0.6, the chance of a plus reading
// is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with that
// reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that a
// reading has occurred. It does not explain why one particular result occurred.
// Disturbance and reversal. Average X includes both results. Divide by its
// initial value 0.8 to obtain retained contrast. A sharp reading distinguishes
// the signs perfectly. In the reversal test p_plus is the initial plus weight
// for a sharp reading and r_keep is the probability of no random projection of
// the memory. A projection keeps only the recorded alternative.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E18. Reading and disturbing a source. */
// What does a sharper reading cost the source?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("18,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Weight the two likelihoods by the initial probabilities. Normalize the selected state by
// the chance of that reading. Ignoring the result instead averages both branches.
int main(void) {
    // Set source coupling to 1/4 and pointer coupling to k/128. The initial source
    // probabilities are 0.8 and 0.2.
    for(int k=0;k<33;k++) {
        double g=k/128., theta=acos(-1.)*g;
        double m=sin(2*theta), p=(1+.6*m)/2;
        if (m<0 || m>1 || p<.5) return 1;
        // The initial mean Z is 0.8-0.2 = 0.6. For strength m_read the plus chance is
        // (1+0.6 m_read)/2 and the selected Z is (0.6+m_read)/(1+0.6 m_read).
        row(k,g,m,p,(.6+m)/(2*p),.8*cos(2*theta));
    }
    return 0;
}
