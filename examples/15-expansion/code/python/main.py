"""E15. Einstein evolution with the trace anomaly. Emit 33 CSV rows."""
from math import pi, sqrt


def sample(k):
    a = 1+k/8
    alpha = .01*11/(480*pi**2)
    stiff, radiation = .36/a**6, .64/a**4
    d = stiff+radiation
    w = sqrt(1-4*alpha*d)
    h = sqrt(2*d/(1+w))
    slope = -(3*stiff+2*radiation)/w
    ppm = 4e6*alpha*d/((1+w)**2*(1+h/sqrt(d)))
    return a, h, slope, sqrt(d), ppm


if __name__ == "__main__":
    for k in range(33):
        print(15, k, *(format(v, ".16g") for v in sample(k)), sep=",")
