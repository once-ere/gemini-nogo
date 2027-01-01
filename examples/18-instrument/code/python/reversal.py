"""Independent verification of E18 including a reversible copy onto a memory.
Use mpmath. Basis order is source, pointer, memory. See section 19.
"""
from mpmath import mp


def product(a, b):
    """Tensor product with the rightmost subsystem varying fastest."""
    return mp.matrix([[a[i, j]*b[k, l] for j in range(a.cols) for l in range(b.cols)]
                      for i in range(a.rows) for k in range(b.rows)])


def verify(g, p):
    """Undo each recording and compare the overlap to the probability formula."""
    identity = mp.eye(2)
    x = mp.matrix([[0, 1], [1, 0]])
    y = mp.matrix([[0, -mp.j], [mp.j, 0]])
    z = mp.diag([1, -1])
    # Copy the -Y=-1 pointer branch to memory with a controlled -iX.
    copy = product(identity, product((identity-y)/2, identity)
                   - mp.j*product((identity+y)/2, x))
    gate = product(mp.expm(mp.j*mp.pi*g*product(z, z)), identity)
    u = copy*gate
    if mp.norm(u.H*u-mp.eye(8)) > mp.mpf('1e-48'):
        raise ArithmeticError("copy and phase are not unitary")
    psi = product(mp.matrix([2, 1])/mp.sqrt(5),
                  product(mp.matrix([1, 1])/mp.sqrt(2), mp.matrix([1, 0])))
    written = u*psi
    rho = written*written.H
    # Complete dephasing removes only cross terms between memory values.
    pinched = mp.matrix([[rho[i, j] if (i-j)%2 == 0 else 0
                          for j in range(8)] for i in range(8)])
    result = []
    # r is the probability of no event. Only that fraction retains memory coherence.
    for r in (0, mp.mpf(1)/2, 1):
        undone = u.H*(r*rho+(1-r)*pinched)*u
        recovered = (psi.H*undone*psi)[0, 0]
        if abs(recovered-(1-2*(1-r)*p*(1-p))) > mp.mpf('1e-48'):
            raise ArithmeticError("record reversal failed")
        result.append(mp.re(recovered))
    return result


if __name__ == "__main__":
    mp.dps = 60
    for k in range(33):
        g = mp.mpf(k)/128
        p = (1+mp.mpf("0.6")*mp.sin(2*mp.pi*g))/2
        values = verify(g, p)
    print("33 settings, 3 event probabilities. Sharp setting with no-event probabilities 0, 0.5, 1:")
    print(*(mp.nstr(value, 10) for value in values))
