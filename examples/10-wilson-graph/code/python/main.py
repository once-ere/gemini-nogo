"""E10. Wilson term on an actual radial edge. L=1 and s=2. Emit 32 CSV rows."""
from math import pi, sin, sqrt


def sample(k):
    chi = (k//2+1)*pi/64
    r = k%2
    d = 8*chi-3*sin(2*chi)
    # In a parallel frame choose gamma_n as two Pauli-X blocks.
    # Gamma_5 is diagonal with signs +,-,+,-.
    m2 = c2 = 0.
    for i in range(4):
        for j in range(4):
            value = ((i ^ 1 == j) - r*(i == j))/(2*d)
            m2 += value**2
            c2 += (((-1)**i + (-1)**j)*value)**2
    return chi, r, d, sqrt(m2), sqrt(c2)


if __name__ == "__main__":
    for k in range(32):
        print(10, k, *(format(x, ".16g") for x in sample(k)), sep=",")
