"""E2. The returning light pulse. Emits 31 CSV rows."""
from math import atan2, cos, sin, pi

A, B = 3., 4.
phi = atan2(A, B)


def scale(t):
    return 2*A*sin(t/2)**2 + B*sin(t)


def proper(t):
    return A*(t-sin(t)) + B*(1-cos(t))


def echo():
    for k in range(31):
        x = (k+1)*phi/16
        y = x+pi
        yield 2, k, x-phi, scale(x), scale(y), scale(y)/scale(x)-1, proper(y)-proper(x)


if __name__ == "__main__":
    for e, k, *values in echo():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
