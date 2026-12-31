"""E12. Two occupied modes and a protected coherence. Emit 33 CSV rows."""
from math import exp


def sample(k):
    tau = k/32
    def contrast(left, right):
        # Each tuple holds the two occupied flavor charges.
        return exp(-2*tau*(sum(left)-sum(right))**2)
    aa, bb = (.5,.5), (-.5,-.5)
    ab, ba = (.5,-.5), (-.5,.5)
    same, opposite = contrast(aa,bb), contrast(ab,ba)
    independent = exp(-2*tau)**2
    return tau, same, opposite, independent, same/2


if __name__ == "__main__":
    for k in range(33):
        print(12, k, *(format(v, ".16g") for v in sample(k)), sep=",")
