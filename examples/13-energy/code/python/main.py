"""E13. A control that violates energy conservation. Emit 25 CSV rows."""
# Where does the energy balance fail?
from math import exp


# Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and
# mixing strengths zero and 0.25.
def sample(k):
    # The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy
    # to it, so its mean energy falls without a compensating source.
    tau = k/16
    # Initial +X eigenstate. The Hamiltonian commutator stays zero.
    polarization = exp(-2*tau)
    def mean(mixing):
        return 2+mixing*polarization
    # With mixing, the initial energy is 2.25. The last column must grow from zero even when
    # the implementation is correct.
    return tau, mean(0), mean(.25), -.5*polarization, .25*(1-polarization)


# CSV order after example and k: Interval, Control, Mixed energy, Rate, Deficit.
if __name__ == "__main__":
    for k in range(25):
        print(13, k, *(format(v, ".16g") for v in sample(k)), sep=",")
