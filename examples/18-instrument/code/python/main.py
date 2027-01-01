"""E18. Reading and disturbing a source. Emit 33 CSV rows."""
# What does a sharper reading cost the source?
from math import cos, pi, sin, sqrt


# Set source coupling to 1/4 and pointer coupling to k/128. The initial source
# probabilities are 0.8 and 0.2.
def sample(k):
    # Weight the two likelihoods by the initial probabilities. Normalize the selected
    # state by the chance of that reading. Ignoring the result instead averages both
    # branches.
    g = k/128
    # The initial mean Z is 0.8-0.2 = 0.6. For strength m the plus chance is (1+0.6m)/2 and
    # the selected Z is (0.6+m)/(1+0.6m).
    theta = pi*g
    kp, km = (cos(theta)+sin(theta))/sqrt(2), (cos(theta)-sin(theta))/sqrt(2)
    # Square the pointer amplitudes before weighting by the prior chances for each source
    # shape.
    p = .8*kp**2+.2*km**2
    return g, kp**2-km**2, p, (.8*kp**2-.2*km**2)/p, 1.6*kp*km


# CSV order after example and k: Coupling, Strength, Plus chance, Selected Z, Average X.
if __name__ == "__main__":
    for k in range(33):
        print(18, k, *(format(v, ".16g") for v in sample(k)), sep=",")
