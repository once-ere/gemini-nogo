"""E3. Two spin structures. Emits 16 CSV rows."""
# Which wave patterns survive the spatial identification?
from math import hypot

# Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive
# gluing and the next uses negative gluing.
def spectrum():
    # The gluing choice and the parity of n fix the sign of the spatial eigenvalue.
    # Squaring that value removes the sign in the energy.
    for k in range(16):
        n, sector = divmod(k, 2)
        eps = 1-2*sector
        lam = eps*(-1)**n*(n+1.5)
        # The two signs have the same absolute eigenvalue n+3/2 and multiplicity
        # (n+1)(n+2).
        yield 3, k, n, eps, lam, (n+1)*(n+2), hypot(lam, 2)


# CSV order after example and k: Mode n, Gluing sign, Eigenvalue, Multiplicity, Energy.
if __name__ == "__main__":
    for e, k, *values in spectrum():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
