"""E13. A control that violates energy conservation. Emit 25 CSV rows."""
from math import exp


def sample(k):
    tau = k/16
    # Initial +X eigenstate. The Hamiltonian commutator stays zero.
    polarization = exp(-2*tau)
    def mean(mixing):
        return 2+mixing*polarization
    return tau, mean(0), mean(.25), -.5*polarization, .25*(1-polarization)


if __name__ == "__main__":
    for k in range(25):
        print(13, k, *(format(v, ".16g") for v in sample(k)), sep=",")
