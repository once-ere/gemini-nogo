"""E1. Expansion and recollapse. Emits 65 CSV rows."""
from math import atan2, cos, sin, pi

A, B = 3., 4.
phi = atan2(A, B)
end = pi + 2*phi


def scale(t):
    return 2*A*sin(t/2)**2 + B*sin(t)


def proper(t):
    return A*(t-sin(t)) + B*(1-cos(t))


def history():
    for k in range(65):
        t = end*k/64
        a = scale(t)
        p = A*sin(t)+B*cos(t)
        yield 1, k, t, a, p, proper(t), p*p+a*a-2*A*a-B*B


if __name__ == "__main__":
    for e, k, *values in history():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
