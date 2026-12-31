/* E12. Two occupied modes and a protected coherence. */
#include <math.h>
#include <stdio.h>

static void row(int k, double a, double b, double c, double d, double e) {
    printf("12,%d,%.16g,%.16g,%.16g,%.16g,%.16g\n",k,a,b,c,d,e);
}

int main(void) {
    for(int k=0;k<33;k++) {
        double t=k/32., charge[2]={.5,-.5}, q[4], channel[4][4];
        for(int i=0;i<4;i++) q[i]=charge[i/2]+charge[i%2];
        for(int i=0;i<4;i++)
            for(int j=0;j<4;j++)
                channel[i][j]=exp(-2*t*pow(q[i]-q[j],2));
        double independent=exp(-4*t);
        if (channel[1][2]!=1 || channel[0][3]>independent) return 1;
        row(k,t,channel[0][3],channel[1][2],independent,channel[0][3]/2);
    }
    return 0;
}
