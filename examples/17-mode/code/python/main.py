"""E17. A tidal oscillator writes a signal. Emit 33 CSV rows."""
from math import cos, exp, pi, sin


def sample(k):
    t = k*pi/16
    # Source is Z=+1, pointer starts on the positive X axis.
    displacement = .5*complex(cos(t)-1, -sin(t))
    n = abs(displacement)**2/2
    phase = (t-sin(t))/4
    v = exp(-n)
    return t, n, .5*displacement.real, v, v*sin(phase)


if __name__ == "__main__":
    for k in range(33):
        print(17, k, *(format(v, ".16g") for v in sample(k)), sep=",")
