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
        // The initial mean Z is 0.8-0.2 = 0.6. For strength m the plus chance is
        // (1+0.6m)/2 and the selected Z is (0.6+m)/(1+0.6m).
        row(k,g,m,p,(.6+m)/(2*p),.8*cos(2*theta));
    }
    return 0;
}
