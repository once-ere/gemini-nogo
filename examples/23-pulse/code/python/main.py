"""E23. An increasingly accurate continuum detector. Emit 31 CSV rows."""
# Can slower pulses reduce both errors and radiation?
from math import expm1, pi, sqrt


# Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit
# spectral strength and zero residual direct phase.
def sample(k):
    # Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining
    # field displacement sets both the readout error and radiated energy.
    t = .5+k/4
    # Writing p = T^2/(1+T^2) keeps the phase polynomial bounded. Fix the phase before
    # evaluating the error, otherwise weaker readings can look cheaper.
    p = t*t/(1+t*t)
    phase = pi*t*p*(2*p*p-5*p+15/4)/2
    amplitude = sqrt(pi/(8*phase))
    d = pi*(amplitude*t)**2/(1+t*t)**3
    energy = 15*sqrt(pi)*d/(4*sqrt(1+t*t))
    # Use expm1 for exp(-4d)-1 to retain precision as d approaches zero.
    return t, amplitude, d, -.5*expm1(-4*d), energy


# CSV order after example and k: Width T, Amplitude, Noise d, Error chance, Energy.
if __name__ == "__main__":
    for k in range(31):
        print(23, k, *(format(v, ".16g") for v in sample(k)), sep=",")
