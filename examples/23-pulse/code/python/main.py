"""E23. An increasingly accurate continuum detector. Emit 31 CSV rows."""
from math import expm1, pi, sqrt


def sample(k):
    t = .5+k/4
    p = t*t/(1+t*t)
    phase = pi*t*p*(2*p*p-5*p+15/4)/2
    amplitude = sqrt(pi/(8*phase))
    d = pi*(amplitude*t)**2/(1+t*t)**3
    energy = 15*sqrt(pi)*d/(4*sqrt(1+t*t))
    return t, amplitude, d, -.5*expm1(-4*d), energy


if __name__ == "__main__":
    for k in range(31):
        print(23, k, *(format(v, ".16g") for v in sample(k)), sep=",")
