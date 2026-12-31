"""E8. Both light fronts on a sphere. L=1 and s=2. Emit 27 CSV rows."""
from math import asin, sqrt, sin, cos, tan


def sample(k):
    eta = (k-13)*asin(0.2)/5
    radius = 2.92*sqrt(0.96)*(1+cos(eta))
    velocity = -sqrt(0.96)*tan(eta/2)
    return (eta, 2.92*(eta+sin(eta)), radius,
            2*(velocity+0.2)/radius, 2*(velocity-0.2)/radius)


if __name__ == "__main__":
    for k in range(27):
        print(8, k, *(format(x, ".16g") for x in sample(k)), sep=",")
