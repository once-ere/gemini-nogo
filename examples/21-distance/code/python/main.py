"""E21. How separation spoils a shared phase. Emit 33 CSV rows."""
# Does separation reverse which pair is protected?
from math import cos, fsum, pi


# Use parallel quadrupoles separated along the third axis. Sample separation in phase
# units x=k pi/8 for one narrow band.
def sample(k):
    # Average the direction-dependent cosine with the projected polarization weight.
    # Normalize the result to one at zero distance before computing the two visibilities.
    x = k*pi/8
    # Integrate the azimuthally averaged TT polarization weight on [0,1].
    # Simpson integration needs an even number of intervals. Endpoints receive weight one.
    n = 4096
    def term(i):
        mu = i/n
        w = (1+6*mu**2+mu**4)/8
        return w*cos(x*mu)*(1 if i in (0,n) else 2+2*(i%2))
    # The even angular polynomial integrates to 16/5 on [0,1]. Its reciprocal normalizes the
    # cosine average to one at zero separation.
    b = 2.5*fsum(term(i) for i in range(n+1))/(3*n)
    return x, b, 2**(-2*(1+b)), 2**(-2*(1-b)), 1-abs(b)


# CSV order after example and k: Separation, Correlation, Matching, Opposite, Small
# eigenvalue.
if __name__ == "__main__":
    for k in range(33):
        print(21, k, *(format(v, ".16g") for v in sample(k)), sep=",")
