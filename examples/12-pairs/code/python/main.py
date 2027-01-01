"""E12. Two occupied modes and a protected coherence. Emit 33 CSV rows."""
# Which pair of fermions keeps its interference?
from math import exp


# Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one
# fermion in each of two packets.
def sample(k):
    # A shared disturbance responds to the squared difference in total charge. Opposite
    # arrangements have equal totals, while matching alternatives differ by two.
    tau = k/32
    def contrast(left, right):
        # Each tuple holds the two occupied flavor charges.
        return exp(-2*tau*(sum(left)-sum(right))**2)
    aa, bb = (.5,.5), (-.5,-.5)
    ab, ba = (.5,-.5), (-.5,.5)
    # The charge gaps for matching and opposite pairs are 2 and 0. For separate noise,
    # multiply two unit-gap factors.
    same, opposite = contrast(aa,bb), contrast(ab,ba)
    independent = exp(-2*tau)**2
    return tau, same, opposite, independent, same/2


# CSV order after example and k: Interval, Matching, Opposite, Independent, Negativity.
if __name__ == "__main__":
    for k in range(33):
        print(12, k, *(format(v, ".16g") for v in sample(k)), sep=",")
