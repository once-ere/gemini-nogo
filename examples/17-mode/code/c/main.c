// Definitions and notation for example 17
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
// Mode and vacuum. A mode is one independent wave pattern, modeled as an
// oscillator. Its vacuum is the lowest energy state with zero excitations.
// Occupation is the mean excitation count. One energy unit equals the energy of
// one excitation. t_mode is physical time times the mode's angular frequency.
// Source and pointer. The source is the system being measured. The pointer
// stores the response. Each has two states. Pauli matrices X, Y and Z measure
// signs along three axes. X swaps the states, Z changes the second sign, and Y
// swaps the two amplitudes and multiplies the new first by -i and second by i,
// where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.
// Displacement. A branch means one source and pointer sign combination. One
// branch drives the field while the other stays in vacuum. The complex
// displacement is a coordinate of the driven wave in the plane of two oscillator
// components. Its squared magnitude gives that branch's occupation.
// Reading. The overlap is the absolute inner product of the two possible field
// states. It equals one when they coincide. The signal is the mean negative Y
// reading of the pointer. A relative phase, or difference of wave angles, can
// survive a return to vacuum. Interaction energy is stored in the coupling
// between systems.
// CSV means comma-separated values. Read each row as example number, index k and
// five measured or calculated values. The names in the equations above identify
// physical quantities. The source below uses local variable names for
// intermediate calculations.
/* E17. A tidal oscillator writes a signal. */
// What information remains after the wave returns?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Time, Occupation, Interaction, Overlap, Signal.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("17,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Only one of the two equal pointer branches drives the mode. Its occupation contributes
// with weight one half. A phase difference survives the closed orbit.
int main(void) {
    // Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4.
    // Sample oscillator time t_mode=k pi/16.
    for(int k=0;k<33;k++) {
        double t=k*acos(-1.)/16, n=pow(sin(t/2),2)/2;
        double phase=.25*(t-sin(t)), v=exp(-n);
        if (v>1 || v<0) return 1;
        // The phase (t_mode-sin(t_mode))/4 reaches pi/2 after one cycle. Then the signal is one even
        // though the field energy is zero.
        row(k,t,n,(cos(t)-1)/4,v,v*sin(phase));
    }
    return 0;
}
