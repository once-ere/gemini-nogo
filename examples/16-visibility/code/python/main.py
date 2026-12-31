"""E16. Residual visibility at late times. Emit 33 CSV rows."""
from math import exp, fsum, pi, sqrt


def sample(k):
    z = 1-k/32
    alpha = .01*11/(480*pi**2)

    def clock(r):
        def integrand(x):
            d = x**4*(r+.36*x*x)
            return .6*sqrt((1+sqrt(1-4*alpha*d))/(2*(r+.36*x*x)))
        n = 1024
        step = (1-z)/n
        return step/3*fsum((1 if j in (0,n) else 2+2*(j%2))
                           *integrand(z+j*step) for j in range(n+1))

    time = clock(.64)
    return z, time, exp(-2*clock(.16)), exp(-2*time), exp(-2*clock(2.56))


if __name__ == "__main__":
    for k in range(33):
        print(16, k, *(format(v, ".16g") for v in sample(k)), sep=",")
