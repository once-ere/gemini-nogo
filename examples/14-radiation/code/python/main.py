"""E14. A quantum source for the expansion. Emit 49 CSV rows."""
# Which part of the distribution sources expansion?
from math import exp, pi


# Sample dimensionless momentum x=k/4. Compare two fermion populations whose temperatures
# differ by a factor of two.
def sample(k):
    # The energy density uses the sum of occupations weighted by momentum cubed. Coherence
    # uses their difference, so the two observables need separate columns.
    x = k/4
    # The cooler distribution has half the temperature. Its integrated radiation scales as
    # (1/2)^4, explaining the 1/16 normalization.
    scale4 = .64*60/(.01*7*pi**2*(1+1/16))
    plus, minus = 1/(1+exp(x)), 1/(1+exp(2*x))
    source = .02*scale4/pi**2*x**3*(plus+minus)
    return x, plus, minus, source, (plus-minus)/4


# CSV order after example and k: Momentum, Warmer, Cooler, Radiation, Coherence.
if __name__ == "__main__":
    for k in range(49):
        print(14, k, *(format(v, ".16g") for v in sample(k)), sep=",")
