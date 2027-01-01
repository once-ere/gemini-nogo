# Definitions and notation for example 4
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
# Components and modes. A spinor is a wave with components mixed by spin
# rotations. The two entries here are amplitudes in a chosen pair of basis
# states. n labels a wave pattern. epsilon_spin is the gluing sign relating
# spinors at opposite representatives of one place. The signed spatial frequency
# is lambda_n = epsilon_spin (-1)^n (n + 3/2).
# Evolution. mu_mass is mass times the scale factor. The Hamiltonian is the
# matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass) and
# both other entries equal lambda_n. Its positive energy E_n is the square root
# of lambda_n^2 + mu_mass^2.
# Return. One circuit lasts pi in conformal time, the time light measures on the
# unit map. U_n propagates the coefficients of mode n. Its column labels U11 and
# U21 give the first and second final coefficients for input (1,0). With i^2 =
# -1 they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i lambda_n sin(pi
# E_n)/E_n.
# Transfer weight. For real components x_real and x_imag of a complex amplitude
# x_real + i x_imag, squared magnitude is x_real^2 + x_imag^2. The two weights
# sum to one. The second weight depends on the choice of basis. It does not
# count newly created particles.
# Reading the program. The local mass m or mu is mu_mass. The off-diagonal
# entry l, ell, lam or lambda is lambda_n. H or h is the two-component
# Hamiltonian and U or u its evolution over one circuit. In C, c and d are the
# real and imaginary parts of U11 and b is the imaginary part of U21.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
"""E4. Spinor evolution over one circuit. Emits 32 CSV rows."""
# How much of the spinor moves into its second component?
from math import hypot, pi, sin, cos

# Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to
# (0,+1), (0,-1), (2,+1) and (2,-1).
def transfer():
    # Evolve the first basis vector for pi conformal units. Squaring the magnitude of the
    # lower amplitude gives the transfer weight.
    for k in range(32):
        group, n = divmod(k, 8)
        mu = 2*(group//2)
        lam = (-1)**(group+n)*(n+1.5)
        energy = hypot(lam, mu)
        s = sin(pi*energy)/energy
        # The common cosine contributes only on the diagonal. Store the imaginary
        # coefficient as a real number.
        off = -lam*s
        # The Hamiltonian squares to energy squared times identity. This gives a sine term
        # divided by energy in the off-diagonal amplitude.
        yield 4, k, energy, cos(pi*energy), -mu*s, off, off*off


# CSV order after example and k: Energy, Real U11, Imaginary U11, Imaginary U21, Transfer.
if __name__ == "__main__":
    for e, k, *values in transfer():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
