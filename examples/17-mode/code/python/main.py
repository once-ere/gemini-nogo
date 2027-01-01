"""E17. A tidal oscillator writes a signal. Emit 33 CSV rows."""
# What information remains after the wave returns?
from math import cos, exp, pi, sin


# Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample
# oscillator time t=k pi/16.
def sample(k):
    # Only one of the two equal pointer branches drives the mode. Its occupation
    # contributes with weight one half. A phase difference survives the closed orbit.
    t = k*pi/16
    # Source is Z=+1, pointer starts on the positive X axis.
    displacement = .5*complex(cos(t)-1, -sin(t))
    n = abs(displacement)**2/2
    # The phase (t-sin(t))/4 reaches pi/2 after one cycle. Then the signal is one even though
    # the field energy is zero.
    phase = (t-sin(t))/4
    v = exp(-n)
    return t, n, .5*displacement.real, v, v*sin(phase)


# CSV order after example and k: Time, Occupation, Interaction, Overlap, Signal.
if __name__ == "__main__":
    for k in range(33):
        print(17, k, *(format(v, ".16g") for v in sample(k)), sep=",")
