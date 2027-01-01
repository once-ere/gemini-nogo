"""E19. Coherence can return. Emit 41 CSV rows."""
# Can an interference pattern partly return?
from math import exp, log


# Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and
# normalize the late contrast to one half.
def sample(k):
    # The field spectrum fixes a time-dependent loss exponent. A negative slope of this
    # exponent lets the contrast rise even when the spectrum is positive.
    t = k/10
    moment = 1/(1-1j*t)
    # The fourth power comes from integrating frequency cubed with an exponential cutoff.
    # Differentiation brings in the fifth power.
    chi = log(2)*(1-(moment**4).real)
    # The imaginary part appears because differentiating the inverse power supplies a
    # factor of i.
    rate = 4*log(2)*(moment**5).imag
    return t, chi, exp(-chi), rate, 2**(-t)


# CSV order after example and k: Time, Exponent, Visibility, Slope, Constant rate.
if __name__ == "__main__":
    for k in range(41):
        print(19, k, *(format(v, ".16g") for v in sample(k)), sep=",")
