"""E11. One fermion and a phase scan. Emit 41 CSV rows."""
# How does lost contrast affect a detector click?
from math import cos, exp, pi


# Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the
# initial equal flavor weights stay fixed.
def sample(k):
    # The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating
    # analyzer to turn this contrast into a click probability.
    tau = k/20
    v = exp(-2*tau)
    fringe = (1+v*cos(2*pi*tau))/2
    # The density matrix has eigenvalues (1+V)/2 and (1-V)/2. Sum their squares to obtain
    # purity.
    return tau, v, fringe, (1+v*v)/2, (1-v)/2


# CSV order after example and k: Interval, Visibility, Click chance, Purity, Small
# eigenvalue.
if __name__ == "__main__":
    for k in range(41):
        print(11, k, *(format(v, ".16g") for v in sample(k)), sep=",")
