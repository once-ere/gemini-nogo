"""E22. Short-distance sensitivity. Emit 33 CSV rows."""
from math import atan, exp, pi


def sample(k):
    y = k/4
    sub = -atan(y)
    raw = y**5/5-y**3/3+y+sub
    a = y*y
    smooth = 1-(1+a+a*a/2)*exp(-a)
    return y, raw, sub, y**4/(4*pi), smooth


if __name__ == "__main__":
    for k in range(33):
        print(22, k, *(format(v, ".16g") for v in sample(k)), sep=",")
