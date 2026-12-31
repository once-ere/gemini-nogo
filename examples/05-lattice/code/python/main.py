"""E5. Lattice doubling and the Wilson term. Emits 16 CSV rows."""
from math import pi, sin, cos

def corners():
    for k in range(16):
        angles = [pi*((k >> j) & 1) for j in range(4)]
        kinetic = sum(sin(u)**2 for u in angles)
        w = sum(1-cos(u) for u in angles)
        yield 5, k, k.bit_count(), (-1)**k.bit_count(), kinetic, w, kinetic+w*w


if __name__ == "__main__":
    for e, k, *values in corners():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
