# Definitions and notation for example 5
# Notation and units. k counts rows from zero. An underscore attaches a
# descriptive subscript. In printed math eta, chi, phi, gamma, lambda, omega,
# mu, theta, alpha, epsilon and delta appear as Greek letters. Neighbors
# multiply, / divides, ^ raises to a power and sqrt takes a nonnegative square
# root.
# Angles and rates. pi is the ratio of circumference to diameter. A radian is an
# angle subtending one radius of arc. cos and sin give horizontal and vertical
# coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of
# change and an integral adds contributions over an interval. exp uses base e,
# about 2.71828. ln reverses exp.
# Grid and momenta. A lattice is a regular grid. Here four Euclidean directions
# have positive squared lengths. Momentum angles u_grid run around a circle in
# each direction. A binary digit of k selects 0 or pi. The count h_corner is the
# number of pi choices.
# Kinetic term. A centered difference estimates a derivative from its two
# neighbors. On a wave it supplies a factor proportional to sin(u_grid). The
# table calls the sum of the four squared sines the kinetic norm. It is a
# squared length. It vanishes at all 16 corners.
# Zeros and doubling. A zero mode is a nonzero wave on which the massless
# operator gives zero. Extra low-energy patterns near distinct zeros are called
# doublers. The orientation (-1)^h_corner is the sign of the product of the four
# slopes of sine. It counts reversed directions.
# Wilson term. W is a momentum-dependent mass, the sum of 1 - cos(u_grid). At a
# corner W = 2 h_corner. For Dirac matrix D_grid, D_grid dagger times D_grid
# equals the kinetic column plus W^2, with the sum multiplying the identity
# matrix. Dagger means transpose and complex conjugation. Only the origin keeps
# zero mass.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
"""E5. Lattice doubling and the Wilson term. Emits 16 CSV rows."""
# Why does a lattice give extra zero modes?
from math import pi, sin, cos

# Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a
# flat Euclidean momentum direction.
def corners():
    # The sine vanishes at both ends of each direction. The Wilson term adds two units of
    # mass for each pi component, lifting every corner except the origin.
    for k in range(16):
        angles = [pi*((k >> j) & 1) for j in range(4)]
        kinetic = sum(sin(u)**2 for u in angles)
        w = sum(1-cos(u) for u in angles)
        # The number of set bits gives the Wilson mass divided by two. Flipping a bit
        # reverses the orientation.
        yield 5, k, k.bit_count(), (-1)**k.bit_count(), kinetic, w, kinetic+w*w


# CSV order after example and k: Count h_corner, Orientation, Kinetic norm, Wilson mass, Squared
# norm.
if __name__ == "__main__":
    for e, k, *values in corners():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
