"""E21. How separation spoils a shared phase. Emit 33 CSV rows."""
from math import cos, fsum, pi


def sample(k):
    x = k*pi/8
    # Integrate the azimuthally averaged TT polarization weight on [0,1].
    n = 4096
    def term(i):
        mu = i/n
        w = (1+6*mu**2+mu**4)/8
        return w*cos(x*mu)*(1 if i in (0,n) else 2+2*(i%2))
    b = 2.5*fsum(term(i) for i in range(n+1))/(3*n)
    return x, b, 2**(-2*(1+b)), 2**(-2*(1-b)), 1-abs(b)


if __name__ == "__main__":
    for k in range(33):
        print(21, k, *(format(v, ".16g") for v in sample(k)), sep=",")
