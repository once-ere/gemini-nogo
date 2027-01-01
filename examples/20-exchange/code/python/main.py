# Definitions and notation for example 20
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
# Matter and field. The excited matter state lies 1.2 energy units above its
# ground state. A quantum is one excitation of the wave oscillator. Vacuum means
# zero quanta. t_mode measures time in inverse angular frequency units. A
# transition exchanges energy between matter, field and coupling.
# Interaction. X swaps the two matter levels. b lowers oscillator occupation,
# and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links
# neighboring occupation numbers with opposite matter states. The interaction
# column is its mean energy.
# Truncation. Parity here fixes the matter level from whether occupation is even
# or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a
# matrix means finding independent patterns with definite energy. Repeating with
# 40 states checks sensitivity to the cutoff.
# Rotating-wave approximation. Keep only transitions that conserve the number of
# matter plus field excitations. Starting excited in vacuum leaves two states.
# The full model also allows both systems to gain or lose a quantum together.
# The ground-state probability times 1.2 must equal field plus interaction
# energy for this initial state.
# Reading the program. The input t is t_mode. The position in the state vector
# counts oscillator quanta from zero. Odd occupation selects the matter ground
# state, so its probability pg or ground sums those weights. In MATLAB mix is
# the interaction matrix and H includes both free energies.
# CSV means comma-separated values. Read each row as example number, index k and
# five measured or calculated values. The names in the equations above identify
# physical quantities. The source below uses local variable names for
# intermediate calculations.
"""E20. A noncommuting matter interaction. Emit 25 CSV rows."""
# Where does the energy released by the source go?
from math import fsum, sin, sqrt


# Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time
# to k/4. Keep field occupations 0 through 31.
def sample(k):
    # A transition flips the matter state and changes occupation by one. Odd occupations
    # carry ground-state probability. Adjacent amplitudes determine interaction energy.
    t = k/4
    # Even n carries the excited matter state. The parity chain has 32 sites.
    N = 32
    # The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of each link
    # in the expectation of the interaction.
    links = [.2*sqrt(i+1) for i in range(N-1)]
    diagonal = [i+1.2*(i%2 == 0) for i in range(N)]

    def act(v, free=True):
        w = [d*x for d,x in zip(diagonal,v)] if free else [0j]*N
        for i,a in enumerate(links):
            w[i] += a*v[i+1]
            w[i+1] += a*v[i]
        return w

    psi = [1+0j]+[0j]*(N-1)
    # Eight steps of length 1/32 advance one sample. Each new term applies -i H dt and
    # divides by its Taylor order.
    for step in range(8*k):
        term = psi
        for j in range(1, 26):
            term = [(-1j/(32*j))*x for x in act(term)]
            psi = [a+b for a,b in zip(psi,term)]
    prob = [abs(x)**2 for x in psi]
    assert abs(fsum(prob)-1) < 2e-12
    interaction = fsum((x.conjugate()*y).real for x,y in zip(psi,act(psi,False)))
    return (t, fsum(prob[1::2]), .8*sin(sqrt(.05)*t)**2,
            fsum(i*p for i,p in enumerate(prob)), interaction)


# CSV order after example and k: Time, Ground chance, Two-state result, Field energy,
# Interaction.
if __name__ == "__main__":
    for k in range(25):
        print(20, k, *(format(v, ".16g") for v in sample(k)), sep=",")
