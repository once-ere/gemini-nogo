# Definitions and notation for example 12
# Notation and units. k counts rows from zero. An underscore attaches a
# subscript. The entire name identifies the quantity. Neighboring factors
# multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square
# root. An equal sign states equality. A minus sign reverses a sign or
# subtracts. A unit is the reference used to measure a quantity.
# Angles and rates. pi is the ratio of circumference to diameter. A radian is an
# angle subtending one radius of arc. cos and sin give horizontal and vertical
# coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
# change and an integral adds contributions over an interval. exp uses base e,
# about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan
# and inverse sine asin give the principal angles. A subscript plus or minus
# selects the named alternative.
# Two packets. A fermion is a particle for which exchanging two identical
# particles reverses the wave amplitude's sign. Each of two localized packets
# holds one fermion. Its two possible internal labels A and B carry numerical
# charges +1/2 and -1/2 that control how phases rotate.
# Paired alternatives. Write the left label first. Matching compares AA with BB,
# whose charges sum to +1 and -1. Opposite compares AB with BA, each of total
# charge zero. The plus sign between alternatives means coherent addition of
# amplitudes, each weighted by 1/sqrt(2) for a normalized equal pair.
# Contrast. u_clock is elapsed scalar clock reading. gamma_loss sets the
# dephasing rate. One shared random phase multiplies interference by
# exp(-gamma_loss u_clock times the squared total charge difference).
# Independent phases instead add the two squared local differences. Visibility V
# is the remaining fraction of initial contrast.
# Negativity. Each occupied packet acts as a qubit, a two-state system.
# Transpose the density matrix in just the right label. The sum of absolute
# values of its negative eigenvalues measures entanglement. For the matching
# state this equals half its visibility. Sixteen occupations count all empty or
# filled choices for four single-particle states.
# Reading the program. The time t or tau is u_clock. An array q lists total
# charges of AA, AB, BA and BB in that order. The argument of the exponential
# depends on the square of a difference of entries. Read the last output as
# half the matching contrast.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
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
