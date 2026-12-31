"""E19. Coherence can return. Emit 41 CSV rows."""
from math import exp, log


def sample(k):
    t = k/10
    moment = 1/(1-1j*t)
    chi = log(2)*(1-(moment**4).real)
    rate = 4*log(2)*(moment**5).imag
    return t, chi, exp(-chi), rate, 2**(-t)


if __name__ == "__main__":
    for k in range(41):
        print(19, k, *(format(v, ".16g") for v in sample(k)), sep=",")
