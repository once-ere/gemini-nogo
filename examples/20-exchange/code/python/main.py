"""E20. A noncommuting matter interaction. Emit 25 CSV rows."""
# Where does the energy released by the source go?
from math import fsum, sin, sqrt


# Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time
# to k/4. Keep field occupations 0 through 31.
def sample(k):
    # A transition flips the matter state and changes occupation by one. Odd occupations
    # carry ground-state probability. Adjacent amplitudes determine interaction energy.
    t = k/4
    # Even n carries the excited matter state. The parity chain has 32 sites.
    N = 32
    # The factor 0.2 sqrt(n+1) connects adjacent levels. Include both directions of each link
    # in the expectation of the interaction.
    links = [.2*sqrt(i+1) for i in range(N-1)]
    diagonal = [i+1.2*(i%2 == 0) for i in range(N)]

    def act(v, free=True):
        w = [d*x for d,x in zip(diagonal,v)] if free else [0j]*N
        for i,a in enumerate(links):
            w[i] += a*v[i+1]
            w[i+1] += a*v[i]
        return w

    psi = [1+0j]+[0j]*(N-1)
    # Eight steps of length 1/32 advance one sample. Each new term applies -i H dt and
    # divides by its Taylor order.
    for step in range(8*k):
        term = psi
        for j in range(1, 26):
            term = [(-1j/(32*j))*x for x in act(term)]
            psi = [a+b for a,b in zip(psi,term)]
    prob = [abs(x)**2 for x in psi]
    assert abs(fsum(prob)-1) < 2e-12
    interaction = fsum((x.conjugate()*y).real for x,y in zip(psi,act(psi,False)))
    return (t, fsum(prob[1::2]), .8*sin(sqrt(.05)*t)**2,
            fsum(i*p for i,p in enumerate(prob)), interaction)


# CSV order after example and k: Time, Ground chance, Two-state result, Field energy,
# Interaction.
if __name__ == "__main__":
    for k in range(25):
        print(20, k, *(format(v, ".16g") for v in sample(k)), sep=",")
