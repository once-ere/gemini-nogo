"""E14. A quantum source for the expansion. Emit 49 CSV rows."""
from math import exp, pi


def sample(k):
    x = k/4
    scale4 = .64*60/(.01*7*pi**2*(1+1/16))
    plus, minus = 1/(1+exp(x)), 1/(1+exp(2*x))
    source = .02*scale4/pi**2*x**3*(plus+minus)
    return x, plus, minus, source, (plus-minus)/4


if __name__ == "__main__":
    for k in range(49):
        print(14, k, *(format(v, ".16g") for v in sample(k)), sep=",")
