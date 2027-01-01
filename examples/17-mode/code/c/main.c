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
    // Sample oscillator time t=k pi/16.
    for(int k=0;k<33;k++) {
        double t=k*acos(-1.)/16, n=pow(sin(t/2),2)/2;
        double phase=.25*(t-sin(t)), v=exp(-n);
        if (v>1 || v<0) return 1;
        // The phase (t-sin(t))/4 reaches pi/2 after one cycle. Then the signal is one even
        // though the field energy is zero.
        row(k,t,n,(cos(t)-1)/4,v,v*sin(phase));
    }
    return 0;
}
