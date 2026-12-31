/* E10. Wilson term on an actual radial edge. Length unit L, s=2. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("10,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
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
        row(k,x,r,d,sqrt(m2),sqrt(c2));
    }
    return 0;
}
