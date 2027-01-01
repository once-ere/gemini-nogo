"""E8. Both light fronts on a sphere. L=1 and s=2. Emit 27 CSV rows."""
# When are both future light fronts shrinking?
from math import asin, sqrt, sin, cos, tan


# On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the
# moment of rest.
def sample(k):
    # The null expansions compare the shell speed with opposite light directions. Classify
    # a future trapped sphere only when both rates are negative.
    eta = (k-13)*asin(0.2)/5
    radius = 2.92*sqrt(0.96)*(1+cos(eta))
    velocity = -sqrt(0.96)*tan(eta/2)
    # The term 0.2 is sqrt(1-u). It enters the two expansions with opposite signs. At k=23 it
    # cancels the inward motion.
    return (eta, 2.92*(eta+sin(eta)), radius,
            2*(velocity+0.2)/radius, 2*(velocity-0.2)/radius)


# CSV order after example and k: Phase, Time, Radius, Outward rate, Inward rate.
if __name__ == "__main__":
    for k in range(27):
        print(8, k, *(format(x, ".16g") for x in sample(k)), sep=",")
