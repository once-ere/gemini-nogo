"""E4. Spinor evolution over one circuit. Emits 32 CSV rows."""
from math import hypot, pi, sin, cos

def transfer():
    for k in range(32):
        group, n = divmod(k, 8)
        mu = 2*(group//2)
        lam = (-1)**(group+n)*(n+1.5)
        energy = hypot(lam, mu)
        s = sin(pi*energy)/energy
        off = -lam*s
        yield 4, k, energy, cos(pi*energy), -mu*s, off, off*off


if __name__ == "__main__":
    for e, k, *values in transfer():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
