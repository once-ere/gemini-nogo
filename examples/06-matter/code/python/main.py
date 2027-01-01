"""E6. Reconstruction from tagged dust. L=1 and s=2. Emit 17 CSV rows."""
# Can matter labels determine distances in this model?
from math import sqrt


# Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on the
# slice of maximum size.
def sample(k):
    # The tag count fixes the mass profile. The radial scale measures distance per angular
    # step and stays finite even where the areal radius stops increasing.
    u = k/16
    scale = 1 + 2*u
    w = u*(3 + 10*u)
    # Integrating (3+10u) sqrt(u)/2 from the center yields (1+2u) u^(3/2). Use the regular
    # radial scale at u=1.
    return u, w, scale*u**1.5, 2*scale*sqrt(u), 2*(1+6*u)


# CSV order after example and k: Fraction u, Count w, Mass m, Radius, Radial scale.
if __name__ == "__main__":
    for k in range(17):
        print(6, k, *(format(x, ".16g") for x in sample(k)), sep=",")
