"""E10. Wilson term on an actual radial edge. L=1 and s=2. Emit 32 CSV rows."""
# Does a Wilson link preserve ordinary chirality?
from math import pi, sin, sqrt


# Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and
# odd k turns it on.
def sample(k):
    # Integrate the radial scale along the edge. The kinetic part anticommutes with the
    # chirality matrix while the Wilson part contributes a defect of 2r/d.
    chi = (k//2+1)*pi/64
    r = k%2
    d = 8*chi-3*sin(2*chi)
    # In a parallel frame choose gamma_n as two Pauli-X blocks.
    # Gamma_5 is diagonal with signs +,-,+,-.
    # A matrix entry contributes its squared magnitude to the Frobenius norm. Pair the same
    # distance at r=0 and r=1 to isolate the Wilson effect.
    m2 = c2 = 0.
    for i in range(4):
        for j in range(4):
            # XOR with one exchanges the two states of each Pauli block. The Wilson shift
            # acts on the diagonal.
            value = ((i ^ 1 == j) - r*(i == j))/(2*d)
            m2 += value**2
            c2 += (((-1)**i + (-1)**j)*value)**2
    return chi, r, d, sqrt(m2), sqrt(c2)


# CSV order after example and k: Angle x, Coefficient r, Distance d, Link norm, Chiral
# defect.
if __name__ == "__main__":
    for k in range(32):
        print(10, k, *(format(x, ".16g") for x in sample(k)), sep=",")
