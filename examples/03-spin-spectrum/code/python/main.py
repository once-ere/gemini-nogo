"""E3. Two spin structures. Emits 16 CSV rows."""
from math import hypot

def spectrum():
    for k in range(16):
        n, sector = divmod(k, 2)
        eps = 1-2*sector
        lam = eps*(-1)**n*(n+1.5)
        yield 3, k, n, eps, lam, (n+1)*(n+2), hypot(lam, 2)


if __name__ == "__main__":
    for e, k, *values in spectrum():
        print(e, k, *(format(v, ".16g") for v in values), sep=",")
