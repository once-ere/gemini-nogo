"""E20. A noncommuting matter interaction. Emit 25 CSV rows."""
from math import fsum, sin, sqrt


def sample(k):
    t = k/4
    # Even n carries the excited matter state. The parity chain has 32 sites.
    N = 32
    links = [.2*sqrt(i+1) for i in range(N-1)]
    diagonal = [i+1.2*(i%2 == 0) for i in range(N)]

    def act(v, free=True):
        w = [d*x for d,x in zip(diagonal,v)] if free else [0j]*N
        for i,a in enumerate(links):
            w[i] += a*v[i+1]
            w[i+1] += a*v[i]
        return w

    psi = [1+0j]+[0j]*(N-1)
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


if __name__ == "__main__":
    for k in range(25):
        print(20, k, *(format(v, ".16g") for v in sample(k)), sep=",")
