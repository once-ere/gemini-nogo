"""E18. Reading and disturbing a source. Emit 33 CSV rows."""
from math import cos, pi, sin, sqrt


def sample(k):
    g = k/128
    theta = pi*g
    kp, km = (cos(theta)+sin(theta))/sqrt(2), (cos(theta)-sin(theta))/sqrt(2)
    p = .8*kp**2+.2*km**2
    return g, kp**2-km**2, p, (.8*kp**2-.2*km**2)/p, 1.6*kp*km


if __name__ == "__main__":
    for k in range(33):
        print(18, k, *(format(v, ".16g") for v in sample(k)), sep=",")
