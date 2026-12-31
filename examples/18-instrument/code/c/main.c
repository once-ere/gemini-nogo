/* E18. Reading and disturbing a source. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("18,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<33;k++) {
        double g=k/128., theta=acos(-1.)*g;
        double m=sin(2*theta), p=(1+.6*m)/2;
        if (m<0 || m>1 || p<.5) return 1;
        row(k,g,m,p,(.6+m)/(2*p),.8*cos(2*theta));
    }
    return 0;
}
