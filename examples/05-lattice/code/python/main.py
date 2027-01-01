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


# CSV order after example and k: Count h, Orientation, Kinetic norm, Wilson mass, Squared
# norm.
if __name__ == "__main__":
    for e, k, *values in corners():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
