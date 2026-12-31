"""E7. Attraction and radial stretching. L=1 and s=2. Emit 17 CSV rows."""
from math import sqrt


def sample(k):
    u = k/16
    inv = 1/(8*(1+2*u)**2)
    density = (3+10*u)*inv/(1+6*u)
    radial = 2*inv-density
    return u, -inv, radial, density, 48*(inv-density/3)**2


if __name__ == "__main__":
    for k in range(17):
        print(7, k, *(format(x, ".16g") for x in sample(k)), sep=",")
