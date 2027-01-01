"""E2. The returning light pulse. Emits 31 CSV rows."""
# Can a returning light pulse change color?
from math import atan2, cos, sin, pi

A, B = 3., 4.
phi = atan2(A, B)


# Use A=3, B=4 and phi=atan(3/4). Launch at (k+1) phi/16 and receive pi conformal time
# units later.
def scale(t):
    return 2*A*sin(t/2)**2 + B*sin(t)


def proper(t):
    return A*(t-sin(t)) + B*(1-cos(t))


def echo():
    # A ray returns to the same spatial point at a later event. The size ratio sets its
    # redshift while the difference of integrated ages gives the delay.
    for k in range(31):
        x = (k+1)*phi/16
        y = x+pi
        # The phase shift pi reverses the sine about the mean radius 3. The two sizes must
        # add to 6.
        yield 2, k, x-phi, scale(x), scale(y), scale(y)/scale(x)-1, proper(y)-proper(x)


# CSV order after example and k: Offset, Launch size, Return size, Redshift, Delay.
if __name__ == "__main__":
    for e, k, *values in echo():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
