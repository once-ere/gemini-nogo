"""E16. Residual visibility at late times. Emit 33 CSV rows."""
# How much interference survives unlimited expansion?
from math import exp, fsum, pi, sqrt


# Step through inverse scale z=1-k/32 with clock parameter 0.6. Repeat the integral for
# radiation strengths 0.16, 0.64 and 2.56.
def sample(k):
    # Integrate from z to one so the infinite future becomes a regular endpoint at zero.
    # Exponentiating minus twice the clock interval gives the remaining contrast.
    z = 1-k/32
    alpha = .01*11/(480*pi**2)

    def clock(r):
        # Factoring out the fourth power of inverse scale prevents a spurious zero divided by zero
        # in the late-time integrand.
        def integrand(x):
            d = x**4*(r+.36*x*x)
            return .6*sqrt((1+sqrt(1-4*alpha*d))/(2*(r+.36*x*x)))
        # Composite Simpson weights are 1,4,2,...,4,1. Keep n even when testing finer
        # resolution.
        n = 1024
        step = (1-z)/n
        return step/3*fsum((1 if j in (0,n) else 2+2*(j%2))
                           *integrand(z+j*step) for j in range(n+1))

    time = clock(.64)
    return z, time, exp(-2*clock(.16)), exp(-2*time), exp(-2*clock(2.56))


# CSV order after example and k: Inverse scale, Clock interval, Low radiation, Central
# case, High radiation.
if __name__ == "__main__":
    for k in range(33):
        print(16, k, *(format(v, ".16g") for v in sample(k)), sep=",")
