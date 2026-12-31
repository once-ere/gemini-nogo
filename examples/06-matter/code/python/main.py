"""E6. Reconstruction from tagged dust. L=1 and s=2. Emit 17 CSV rows."""
from math import sqrt


def sample(k):
    u = k/16
    scale = 1 + 2*u
    w = u*(3 + 10*u)
    return u, w, scale*u**1.5, 2*scale*sqrt(u), 2*(1+6*u)


if __name__ == "__main__":
    for k in range(17):
        print(6, k, *(format(x, ".16g") for x in sample(k)), sep=",")
