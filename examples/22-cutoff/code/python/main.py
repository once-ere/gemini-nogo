"""E22. Short-distance sensitivity. Emit 33 CSV rows."""
# What changes when we include faster waves?
from math import atan, exp, pi


# Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency one.
# Take the long-duration limit for sudden switching.
def sample(k):
    # The raw response includes powers five, three and one of the cutoff. Removing those
    # terms isolates a finite remainder. Loss of visibility is a separate calculation.
    y = k/4
    sub = -atan(y)
    raw = y**5/5-y**3/3+y+sub
    a = y*y
    # The Gaussian exponent is the normalized lower incomplete gamma function at shape 3 and
    # argument cutoff squared. It saturates at one.
    smooth = 1-(1+a+a*a/2)*exp(-a)
    return y, raw, sub, y**4/(4*pi), smooth


# CSV order after example and k: Cutoff, Raw response, Remainder, Sudden loss, Smooth
# loss.
if __name__ == "__main__":
    for k in range(33):
        print(22, k, *(format(v, ".16g") for v in sample(k)), sep=",")
