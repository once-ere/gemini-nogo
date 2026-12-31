"""E11. One fermion and a phase scan. Emit 41 CSV rows."""
from math import cos, exp, pi


def sample(k):
    tau = k/20
    v = exp(-2*tau)
    fringe = (1+v*cos(2*pi*tau))/2
    return tau, v, fringe, (1+v*v)/2, (1-v)/2


if __name__ == "__main__":
    for k in range(41):
        print(11, k, *(format(v, ".16g") for v in sample(k)), sep=",")
