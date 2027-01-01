# Definitions and notation for example 18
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
# Source and pointer. A source is a two-state system to be measured. A pointer
# is a second system whose final sign supplies a reading. Pauli matrix Z assigns
# +1 and -1 to the source alternatives. X swaps them. Mean Z is the plus
# probability minus the minus probability. Mean X probes interference.
# Strength. g_source and g_pointer set source and pointer coupling to a wave mode. For g_source
# = 1/4 the measurement strength m_read = sin(2 pi g_pointer) is the difference in
# plus-reading probabilities for definite source signs. The likelihoods are (1 +
# m_read)/2 and (1 - m_read)/2.
# Conditioning. With initial mean Z equal to 0.6, the chance of a plus reading
# is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with that
# reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that a
# reading has occurred. It does not explain why one particular result occurred.
# Disturbance and reversal. Average X includes both results. Divide by its
# initial value 0.8 to obtain the retained contrast v_keep. A sharp reading
# distinguishes the signs perfectly. In the reversal test a sharp measurement
# has p_plus equal to the initial plus weight and r_keep is the probability of
# no random projection of the memory. A projection keeps only the recorded
# alternative.
# A memory is a third two-state system that copies the pointer. The three binary
# labels give eight basis states. The tensor product combines their amplitudes.
# The adjoint reverses a unitary operation. mpmath supplies arithmetic at a
# specified decimal precision.
"""Independent verification of E18 including a reversible copy onto a memory.
Use mpmath. Basis order is source, pointer, memory. See section 19.
"""
from mpmath import mp


def product(a, b):
    """Tensor product with the rightmost subsystem varying fastest."""
    return mp.matrix([[a[i, j]*b[k, l] for j in range(a.cols) for l in range(b.cols)]
                      for i in range(a.rows) for k in range(b.rows)])


def verify(g_pointer, p_plus):
    """Undo each recording and compare the overlap to the probability formula."""
    identity = mp.eye(2)
    x = mp.matrix([[0, 1], [1, 0]])
    y = mp.matrix([[0, -mp.j], [mp.j, 0]])
    z = mp.diag([1, -1])
    # Copy the -Y=-1 pointer branch to memory with a controlled -iX.
    copy = product(identity, product((identity-y)/2, identity)
                   - mp.j*product((identity+y)/2, x))
    gate = product(mp.expm(mp.j*mp.pi*g_pointer*product(z, z)), identity)
    u = copy*gate
    if mp.norm(u.H*u-mp.eye(8)) > mp.mpf('1e-48'):
        raise ArithmeticError("copy and phase are not unitary")
    psi = product(mp.matrix([2, 1])/mp.sqrt(5),
                  product(mp.matrix([1, 1])/mp.sqrt(2), mp.matrix([1, 0])))
    written = u*psi
    rho = written*written.H
    # Complete dephasing removes only cross terms between memory values.
    pinched = mp.matrix([[rho[i, j] if (i-j)%2 == 0 else 0
                          for j in range(8)] for i in range(8)])
    result = []
    # r is the probability of no event. Only that fraction retains memory coherence.
    for r in (0, mp.mpf(1)/2, 1):
        undone = u.H*(r*rho+(1-r)*pinched)*u
        recovered = (psi.H*undone*psi)[0, 0]
        if abs(recovered-(1-2*(1-r)*p_plus*(1-p_plus))) > mp.mpf('1e-48'):
            raise ArithmeticError("record reversal failed")
        result.append(mp.re(recovered))
    return result


if __name__ == "__main__":
    mp.dps = 60
    for k in range(33):
        g_pointer = mp.mpf(k)/128
        p_plus = (1+mp.mpf("0.6")*mp.sin(2*mp.pi*g_pointer))/2
        values = verify(g_pointer, p_plus)
    print("33 settings, 3 event probabilities. Sharp setting with no-event probabilities 0, 0.5, 1:")
    print(*(mp.nstr(value, 10) for value in values))
