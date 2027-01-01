"""Independent algebra checks for docs/technical.md. Requires Python 3 and SymPy.
Run without -O. Assertions test identities, not theorems about infinite sums or PDEs.
"""
import itertools as it
import math

import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Run python without -O.")

ix = range(3)
a, b, c, q, G = sp.symbols("a b c q G", positive=True)
x, y, z, w, H, j, u = sp.symbols("x y z w H j u", real=True)
X = sp.Matrix([x, y, z])
A = sp.Matrix([[2, 1], [1, 1]])
omega = sp.Matrix([[0, 1], [-1, 0]])
assert A.det() == 1 and A.T * omega * A == omega
assert A.charpoly().all_coeffs() == [1, -3, 1]
assert all(v.is_integer for v in A.inv())
# Rows give the coframe coefficients, columns of inverse give the dual fields.
theta = sp.Matrix([[a, 0, 0], [0, b, 0], [c*y/2, -c*x/2, c]])
assert theta.det() == a*b*c
F = sp.diag(A, 1)
pullback = theta.subs(dict(zip(X, F*X)), simultaneous=True)*F
assert sp.simplify(pullback[2, :] - theta[2, :]).is_zero_matrix
E = theta.inv()
B = sp.MutableDenseNDimArray.zeros(3, 3, 3)
for i, k in it.product(ix, repeat=2):
    coeff = theta*(E[:, k].jacobian(X)*E[:, i] - E[:, i].jacobian(X)*E[:, k])
    for d in ix:
        B[i, k, d] = sp.simplify(coeff[d].subs(c, a*b*q))
        assert B[i, k, d] == (q*sp.LeviCivita(i, k, 2) if d == 2 else 0)
print("""Definitions and notation
========================

The leading numbers refer to the numbered sections of the study. A check
compares the expressions indicated below. It can test an identity or a
finite sample. Passing a sample does not establish convergence.

A lattice identifies points under discrete translations. A coframe assigns
components to a displacement. Its determinant gives the volume factor.
Lie brackets compare differentiations in opposite orders. q_twist is the
vertical length scale divided by the product of the two horizontal scales.
In the curvature list, ** raises a quantity to a power and * multiplies.
Sectional curvature measures bending in a plane. Scalar curvature in three
dimensions is twice the sum over the three orthogonal coordinate planes.

Clifford contraction combines spin matrices according to the metric.
A zero mode has eigenvalue zero with the twist shift included.
Vacuum here means zero matter density. Longitudinal data are generated
by a vector derivative. Transverse data have vanishing divergence. A
central difference subtracts opposite neighbors. Its orientation sign
is the product of the four signs of the slopes at a momentum corner.

The squared Hilbert-Schmidt norm sums squared matrix entries in an
orthonormal basis. The partial sums here compare positive-energy
projections for masses 1 and 2 on the plus frequency branch. A shell
groups integer pairs by their largest absolute coordinate. Two dots
denote an inclusive range. Only finitely many shells are tested.

A temporal projector would retain only a time component. The test finds
a vanishing spatial block. The Jacobi identity requires the cyclic sum
of nested brackets to vanish. A counterexample is one case where it
fails. A Hamiltonian generates time evolution. Its axial term chooses
a spin direction. A bounce changes contraction to expansion. The
discriminant tests whether the proposed quadratic has real roots.

The horizon test uses a zero of a static metric coefficient. Its radial
derivative divided by four times pi gives the signed temperature in
natural units. Pi is half a turn in radians. The entropy derivative is
computed with no work term. The inner root is the smaller radius with
the same metric coefficient. Curvature is checked at the center.

The spatial weight is the square root of the absolute determinant of the
spatial block. Its vanishing removes that contribution. The trace sums diagonal
components. H is the derivative of size with respect to proper time
divided by size. The logarithmic volume rate is three times H. A prime
on H differentiates in proper time. An antiperiodic wave reverses sign
on completing one loop. Monodromy is its full return transformation.
Residues are integer remainders here. Radii are lengths in frequency space.

Radiation has pressure equal to one third of its density. D_b is eight
times pi times Newton's constant times the critical density divided by
three. Time zero marks minimum size. A constraint restricts allowed
values and conservation balances density change against expansion.
The constant, linear and quartic coefficients multiply powers zero,
one and four of a small dimensionless change, respectively.

Test results
------------
""")
print("02, 06  Lattice action, coframe volume and Lie brackets passed")

# Koszul matrices: column k is the derivative of spatial frame vector k along spatial frame vector i.
D = [sp.Matrix(3, 3, lambda d, k: (B[i,k,d]-B[k,d,i]+B[d,i,k])/2) for i in ix]
assert all((M + M.T).is_zero_matrix for M in D)
# The three sectional curvatures determine the scalar curvature in this orthonormal spatial frame.
planes = []
for i, k in it.combinations(ix, 2):
    R = D[i]*D[k] - D[k]*D[i] - sum((B[i,k,d]*D[d] for d in ix), sp.zeros(3))
    planes.append(R[i, k])
assert planes == [-3*q**2/4, q**2/4, q**2/4]
scalar = 2*sum(planes)
assert scalar == -q**2/2
print("06      Sectional curvatures", str(planes).replace("q", "q_twist"), "and scalar", str(scalar).replace("q", "q_twist"))

I = sp.I
sig = [sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-I],[I,0]]), sp.diag(1,-1)]
C = [I*s for s in sig]
assert C[0]*C[1]*C[2] == sp.eye(2)
# u is prescribed spatial torsion, adding u/2 times the oriented cross product.
spin = sp.zeros(2)
for i, k, d in it.product(ix, repeat=3):
    spin += (D[i][d,k] + u*sp.LeviCivita(i,k,d)/2)*C[i]*C[k]*C[d]/4
assert sp.simplify(spin - (q + 3*u)*sp.eye(2)/4).is_zero_matrix
r, s = sp.symbols("r s", integer=True)
chi, L = sp.symbols("chi L", positive=True)
symbol = spin.subs(u,0) - 2*sp.pi*(r*sig[0]/a + s*sig[1]/b)
rad = 2*sp.pi*sp.sqrt((r/a)**2 + (s/b)**2)
for sign in (-1,1):
    assert sp.simplify((symbol - (q/4+sign*rad)*sp.eye(2)).det()) == 0
delta = (chi/4+2*sp.pi)**2 - (chi/4-2*sp.pi)**2
assert sp.expand(delta) == 2*sp.pi*chi
assert (q/4-rad).subs({a:L,b:L,q:8*sp.pi/L,r:1,s:0}) == 0
print("05, 06, 14  Clifford contraction, zero mode and frequency split passed")

# Take the covariant divergence in the moving frame. Connection terms act on both tensor indices.
def div(tensor):
    # For constant frame components, nabla_k S = -Gamma_k^T S - S Gamma_k.
    return sum(((-M.T*tensor - tensor*M)[:,k] for k, M in enumerate(D)), sp.zeros(3,1))

grad = sp.Matrix.hstack(*(M*sp.Matrix([w,0,0]) for M in D))
LW = grad+grad.T-2*sp.trace(grad)*sp.eye(3)/3
assert LW == sp.Matrix([[0,0,0],[0,0,-q*w],[0,-q*w,0]])
assert div(LW) == sp.Matrix([-q*q*w,0,0])
K = H*sp.eye(3) + LW.subs(w, -8*sp.pi*G*j/q**2)
assert sp.simplify(div(K-K.trace()*sp.eye(3))) == sp.Matrix([8*sp.pi*G*j,0,0])
constraint = scalar+K.trace()**2-sp.trace(K.T*K)
assert sp.simplify(constraint - (6*H**2-q**2/2-2*(8*sp.pi*G*j/q)**2)) == 0
assert constraint.subs({H:q/sp.sqrt(12),j:0}) == 0
assert constraint.subs({H:q/2,j:0}) == q**2
d = sp.Symbol("d", real=True)
tilted = H*sp.eye(3) + sp.diag(d,-d,0)
assert div(tilted-tilted.trace()*sp.eye(3)).is_zero_matrix
same_density = sp.expand(scalar+tilted.trace()**2-sp.trace(tilted.T*tilted))
assert sp.simplify(same_density.subs(H**2,q**2/4+d**2/3)-q**2) == 0
assert sp.trace((tilted-H*sp.eye(3))**2) == 2*d**2
print("07, 08  Vacuum, positive density, longitudinal and transverse data passed")

# At each lattice corner the slope of each sine is a sign. Their product determines the orientation.
signs = [math.prod((-1)**i for i in corner) for corner in it.product([0,1], repeat=4)]
assert signs.count(1) == signs.count(-1) == 8
print("11      Central-difference lattice signs: 8 positive, 8 negative")

lam = sp.symbols("lambda", real=True)
m, n = sp.symbols("m n", positive=True)
# Select the positive energy eigenspace for the chosen mass. Comparing these projectors tests mode mixing.
def projector(mass):
    return (sp.eye(2)+(lam*sig[0]+mass*sig[2])/sp.sqrt(lam**2+mass**2))/2

P, Q = projector(m), projector(n)
assert sp.simplify(P*P-P).is_zero_matrix
formula = 1-(lam**2+m*n)/(sp.sqrt(lam**2+m**2)*sp.sqrt(lam**2+n**2))
assert sp.simplify(sp.trace((P-Q)**2)-formula) == 0
assert sp.simplify(sp.limit(lam**2*formula,lam,sp.oo)-(m-n)**2/2) == 0
# A finite illustration using a=b=c=1 and masses 1,2. Rationalize the small difference.
partial = 0.0
for N in range(1,129):
    shell = [(i,t) for i in range(-N,N+1) for t in [-N,N]]
    shell += [(t,i) for i in range(1-N,N) for t in [-N,N]]
    assert len(set(shell)) == len(shell) == 8*N
    for i,k in shell:
        l2 = (0.25+2*math.pi*math.hypot(i,k))**2
        prod = math.sqrt((l2+1)*(l2+4))
        partial += l2/(prod*(prod+l2+2))
    if N in [8,16,32,64,128]:
        print(f"13      Partial squared Hilbert-Schmidt norm, plus branch, shells 1..{N:3}: {partial:.7f}")
# Tests of the distinct teleparallel construction in the saved Google response.
tx, ty, rho, coeff = sp.symbols("tx ty rho coeff", real=True)
xi = sp.symbols("x1:4")
yi = sp.symbols("y1:4")
sigma = rho**2*(tx-ty)**2
Pxy = sp.Matrix(4,4,lambda i,k: (
    -sp.diff(sigma,(tx,*xi)[i],(ty,*yi)[k])
    +coeff*sp.diff(sigma,(tx,*xi)[i])*sp.diff(sigma,(ty,*yi)[k])))
assert Pxy[1:,:].is_zero_matrix and Pxy[:,1:].is_zero_matrix
assert Pxy[1:,1:].det() == 0
coords = (x,y,z)
theta = sp.Matrix([[0,1,-x],[-1,0,-y],[x,y,0]])
jacobi = sum(theta[i,k]*sp.diff(theta[(i+1)%3,(i+2)%3],coords[k])
             for i,k in it.product(ix, repeat=2))
assert jacobi == -2
assert (X.T*theta*X)[0].expand() == 0
print("15, 16  Temporal projector and spatial Jacobi counterexample passed")

# Squaring the Hamiltonian in the Dirac basis checks its two energy branches.
px,py,pz,mu = sp.symbols("px py pz mu", real=True)
dot = px*sig[0]+py*sig[1]+pz*sig[2]
ham = sp.BlockMatrix([[m*sp.eye(2)+mu*sig[2],dot],
                      [dot,-m*sp.eye(2)+mu*sig[2]]]).as_explicit()
cross = ham**2-(px**2+py**2+pz**2+m**2+mu**2)*sp.eye(4)
assert sp.simplify(cross.trace()) == 0
assert sp.simplify(cross**2-4*mu**2*(pz**2+m**2)*sp.eye(4)).is_zero_matrix
assert sp.simplify(1-(1/(2**(-sp.Rational(2,11))))**11) == -3
print("17, 19  Axial Hamiltonian square and bounce discriminant passed")

R, M, b2, R0 = sp.symbols("R M b2 R0", positive=True)
lapse = 1-2*G*M*R**2/(R**3+2*G*M*b2)
Mhor = sp.solve(lapse,M)[0]
assert sp.simplify(Mhor-R**3/(2*G*(R**2-b2))) == 0
temp = sp.diff(lapse,R).subs(M,Mhor)/(4*sp.pi)
assert sp.simplify(temp-(R**2-3*b2)/(4*sp.pi*R**3)) == 0
assert sp.simplify(sp.diff(Mhor,R)/temp-2*sp.pi*R**5/(G*(R**2-b2)**2)) == 0
kretschmann = sp.diff(lapse,R,2)**2+4*(sp.diff(lapse,R)/R)**2+4*((1-lapse)/R**2)**2
assert sp.limit(kretschmann,R,0) == 24/b2**2
small = (2*G*M*b2 + sp.sqrt((2*G*M*b2)**2+8*G*M*b2*R0**3))/(2*R0**2)
assert sp.simplify(lapse.subs(R,small)-lapse.subs(R,R0)) == 0
assert sp.limit(small/sp.sqrt(2*G*M*b2/R0),R0,sp.oo) == 1
print("20      Horizon, temperature, entropy derivative, curvature and inner root passed")
# Trace in the zero-connection gauge, with the derivative index first.
t = sp.Symbol("t", real=True)
scale = sp.Function("a", positive=True)(t)
frame = sp.diag(1, scale, scale, scale)
inverse = frame.inv()
event = (t, x, y, z)
trace = []
vol_div = []
for nu in range(4):
    trace.append(sum(inverse[lam, i] * (
        sp.diff(frame[i, nu], event[lam])-sp.diff(frame[i, lam], event[nu]))
        for lam, i in it.product(range(4), repeat=2)))
    vol_div.append(sum(sp.diff(frame.det()*inverse[lam, nu], event[lam])
                       for lam in range(4))/frame.det())
assert sp.simplify(sp.Matrix(trace) + sp.Matrix(vol_div)).is_zero_matrix
assert trace == [-3*scale.diff(t)/scale, 0, 0, 0]
assert sp.sqrt(sp.Abs(Pxy[1:,1:].det())) == 0
assert sp.Rational(1,2)*sp.Rational(1,3)/16 == sp.Rational(1,96)
print("15, 16, 19, 27  Zero weight, trace -3H, volume derivative +3H and coefficient passed")

# A sign change on the x generator shifts the horizontal frequency.
shift = r + sp.Rational(1,2)
assert sp.simplify(sp.exp(2*sp.pi*I*shift)) == -1
assert (A*sp.Matrix([1,0]))[0] % 2 == 0
assert {((2*i+1)**2 + 4*k**2) % 4 for i,k in it.product(range(4),repeat=2)} == {1}
radii2 = {sp.Rational((2*i+1)**2,4)+k**2 for i,k in it.product(range(-3,4), repeat=2)}
assert min(abs(sp.sqrt(v)-1) for v in radii2) == sp.sqrt(5)/2-1
print("25      Antiperiodic phase, monodromy, residues and nearby radii passed")

# Positive control for the bounce diagnostic, evaluated without dividing by H.
Db, ab, rb = sp.symbols("D_b a_b rho_b", positive=True)
time = 2*sp.sqrt(Db)*t  # choose the origin at the bounce
size = ab*(1+time**2)**sp.Rational(1,4)
density = rb*(ab/size)**4
rate = sp.simplify(sp.diff(size,t)/size)
assert sp.simplify(rate-sp.sqrt(Db)*time/(1+time**2)) == 0
assert sp.simplify(rate**2-Db*density/rb*(1-density/rb)) == 0
assert sp.simplify(sp.diff(density,t)+4*rate*density) == 0
assert rate.subs(t,0) == 0 and sp.diff(rate,t).subs(t,0) == 2*Db
for sign in (-1,1):
    when = sign/(2*sp.sqrt(Db))
    assert density.subs(t,when) == rb/2 and rate.subs(t,when) == sign*sp.sqrt(Db)/2
print("26      Radiation constraint, conservation, sample rates and H'(0) = 2 D_b passed")

# Compare the printout's Taylor expansions to its own unexpanded expressions.
eps = sp.Symbol("eps", real=True)
force = 1-(1+eps)**(-11)
assert force.subs(eps,0) == 0 and force.diff(eps).subs(eps,0) == 11
profile = (1+2*eps**2)**sp.Rational(1,4)
assert profile.series(eps,0,6).removeO() == 1+eps**2/2-3*eps**4/8
assert -sp.Rational(3,8) != -sp.Rational(11,24)
print("19, 26  Acceleration constant 0, linear coefficient 11, profile quartic -3/8 passed")
print("All algebra checks passed.")
