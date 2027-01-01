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
