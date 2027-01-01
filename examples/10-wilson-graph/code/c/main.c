/* E10. Wilson term on an actual radial edge. Length unit L, s=2. */
// Does a Wilson link preserve ordinary chirality?
#include <math.h>
#include <stdio.h>

// CSV order after example and k: Angle x, Coefficient r, Distance d, Link norm, Chiral
// defect.
static void row(int k, double a, double b, double c, double d, double e) {
    printf("10,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

// Integrate the radial scale along the edge. The kinetic part anticommutes with the
// chirality matrix while the Wilson part contributes a defect of 2r/d.
int main(void) {
    // Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off
    // and odd k turns it on.
    for(int k=0;k<32;k++) {
        double x=(1+k/2)*acos(-1.)/64, r=k%2;
        double d=8*x-3*sin(2*x);
        double m2=0,c2=0;
        for(int a=0;a<4;a++) {
            for(int b=0;b<4;b++) {
                double v=((double)((a^1)==b)-r*(a==b))/(2*d);
                double ant=((a%2?-1:1)+(b%2?-1:1))*v;
                m2+=v*v;
                c2+=ant*ant;
            }
        }
        // A matrix entry contributes its squared magnitude to the Frobenius norm. Pair the
        // same distance at r=0 and r=1 to isolate the Wilson effect.
        row(k,x,r,d,sqrt(m2),sqrt(c2));
    }
    return 0;
}
