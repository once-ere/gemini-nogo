"""E15. Einstein evolution with the trace anomaly. Emit 33 CSV rows."""
# How large is the trace anomaly correction?
from math import pi, sqrt


# Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4.
# Set alpha=11/(48000 pi^2).
def sample(k):
    # Choose the solution that approaches the classical rate when alpha tends to zero. The
    # small relative correction is easier to read in parts per million.
    a = 1+k/8
    alpha = .01*11/(480*pi**2)
    stiff, radiation = .36/a**6, .64/a**4
    d = stiff+radiation
    # For x = H squared, solve x = d + alpha*x*x on the branch near d. Differentiate before
    # converting the small relative shift to ppm.
    w = sqrt(1-4*alpha*d)
    # Rationalize the smaller quadratic root to avoid subtracting two nearly equal
    # numbers.
    h = sqrt(2*d/(1+w))
    slope = -(3*stiff+2*radiation)/w
    ppm = 4e6*alpha*d/((1+w)**2*(1+h/sqrt(d)))
    return a, h, slope, sqrt(d), ppm


# CSV order after example and k: Scale a, Rate H, Derivative, Classical rate, Increase.
if __name__ == "__main__":
    for k in range(33):
        print(15, k, *(format(v, ".16g") for v in sample(k)), sep=",")
