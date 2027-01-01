// Definitions and notation for example 20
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
// Matter and field. The excited matter state lies 1.2 energy units above its
// ground state. A quantum is one excitation of the wave oscillator. Vacuum means
// zero quanta. t_mode measures time in inverse angular frequency units. A
// transition exchanges energy between matter, field and coupling.
// Interaction. X swaps the two matter levels. b lowers oscillator occupation,
// and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links
// neighboring occupation numbers with opposite matter states. The interaction
// column is its mean energy.
// Truncation. Parity here fixes the matter level from whether occupation is even
// or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a
// matrix means finding independent patterns with definite energy. Repeating with
// 40 states checks sensitivity to the cutoff.
// Rotating-wave approximation. Keep only transitions that conserve the number of
// matter plus field excitations. Starting excited in vacuum leaves two states.
// The full model also allows both systems to gain or lose a quantum together.
// The ground-state probability times 1.2 must equal field plus interaction
// energy for this initial state.
// Reading the program. The input t is t_mode. The position in the state vector
// counts oscillator quanta from zero. Odd occupation selects the matter ground
// state, so its probability pg or ground sums those weights. In MATLAB mix is
// the interaction matrix and H includes both free energies.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E20. A noncommuting matter interaction. */
// Where does the energy released by the source go?
#include <math.h>
#include <stdio.h>
#include <complex.h>
enum { N=32 };

/* Repeated short Taylor steps for exp(-i H/64) on the parity chain. */
// A transition flips the matter state and changes occupation by one. Odd occupations carry
// ground-state probability. Adjacent amplitudes determine interaction energy.
static void advance(double complex v[N]) {
    double complex term[N], next[N];
    for(int i=0;i<N;i++) term[i]=v[i];
    for(int j=1;j<=20;j++) {
        for(int i=0;i<N;i++) {
            double complex h=(i+(i%2 ? 0 : 1.2))*term[i];
            if(i>0) h+=.2*sqrt(i)*term[i-1];
            if(i+1<N) h+=.2*sqrt(i+1.)*term[i+1];
            // The neighbors must still contain the previous Taylor term. Stage the new one
            // in a separate array.
            next[i]=-I*h/(64*j);
        }
        for(int i=0;i<N;i++) {
            term[i]=next[i];
            v[i]+=term[i];
        }
    }
}

// CSV order after example and k: Time, Ground chance, Two-state result, Field energy,
// Interaction.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("20,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    double complex psi[N]={1};
    // Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and
    // time to k/4. Keep field occupations 0 through 31.
    for(int k=0;k<25;k++) {
        double t=k/4., norm=0, number=0, ground=0, interaction=0;
        for(int i=0;i<N;i++) {
            double p=creal(conj(psi[i])*psi[i]);
            norm+=p;
            number+=i*p;
            if(i%2) ground+=p;
            if(i+1<N) interaction+=.4*sqrt(i+1.)*creal(conj(psi[i])*psi[i+1]);
        }
        if(fabs(norm-1)>1e-12 || fabs(number+interaction-1.2*ground)>1e-12) return 1;
        // The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of
        // each link in the expectation of the interaction.
        row(k,t,ground,.8*pow(sin(sqrt(.05)*t),2),number,interaction);
        for(int i=0;i<16;i++) advance(psi);
    }
    return 0;
}
