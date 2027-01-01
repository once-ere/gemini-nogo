"""E7. Attraction and radial stretching. L=1 and s=2. Emit 17 CSV rows."""
# Can matter stretch radially while its volume shrinks?
from math import sqrt


# Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response
# per unit separation.
def sample(k):
    # The two angular directions have equal negative tides. Their sum with the radial tide
    # must equal minus the scaled density.
    u = k/16
    inv = 1/(8*(1+2*u)**2)
    density = (3+10*u)*inv/(1+6*u)
    # The radial numerator is proportional to 2u-1, so the sign changes halfway along this
    # grid.
    radial = 2*inv-density
    return u, -inv, radial, density, 48*(inv-density/3)**2


# CSV order after example and k: Fraction u, Angular tide, Radial tide, Scaled density,
# Weyl square.
if __name__ == "__main__":
    for k in range(17):
        print(7, k, *(format(x, ".16g") for x in sample(k)), sep=",")
