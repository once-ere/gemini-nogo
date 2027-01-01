"""Compare six examples in six languages with an independent 60-digit calculation.
Default mode needs only Python and mpmath. --collect reads local build outputs.
"""
import argparse
import csv
import io
from run import TASKS, BUILD, ROOT
from mpmath import mp

DATA = ROOT / 'examples'
NAMES = "python rust c wolfram maple matlab".split()
mp.dps = 60
tol = mp.mpf("1e-10")


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


# Construct the physical reference independently of all six result tables. Each key is (example, zero-based sample).
def reference():
    """Reference route uses matrices, an integral over the entire spectrum and a different clock variable."""
    half = mp.mpf(1)/2
    # For u=1/4 and gamma=2 the rotation angle has unit variance.
    for gap in (half, 1, 2):
        weight=lambda x: mp.cos(gap*x)*mp.exp(-x*x/2)/mp.sqrt(2*mp.pi)
        moment=2*mp.quad(weight,[0,2,6,12,mp.inf])
        require(abs(moment-mp.exp(-gap**2/2)) < mp.mpf('1e-50'),"Gaussian rotation")
    for k in range(41):
        t = mp.mpf(k)/20
        v = mp.exp(-2*t)
        rho = half*mp.matrix([[1,v],[v,1]])
        analyzer = mp.matrix([1,mp.expjpi(2*t)])/mp.sqrt(2)
        px = mp.re((analyzer.H*rho*analyzer)[0])
        eig = mp.eigsy(rho,eigvals_only=True)
        require(eig[0]>=0 and abs(sum(eig)-1)<mp.mpf('1e-54'),"density eigenvalues")
        yield (11,k), (t,2*rho[0,1],px,mp.norm(rho)**2,eig[0])

    # Pauli blocking, fermionic signs and charges on the entire 16-state Fock space.
    def destroy(i):
        a = mp.zeros(16)
        bit = 1 << i
        for n in range(16):
            if n & bit:
                a[n-bit,n] = (-1)**((n & (bit-1)).bit_count())
        return a
    ops = [destroy(i) for i in range(4)]
    for i,a in enumerate(ops):
        for j,b in enumerate(ops):
            require(mp.norm(a*b.H+b.H*a-int(i==j)*mp.eye(16))==0,"CAR")
            require(mp.norm(a*b+b*a)==0,"fermionic sign")
    q = mp.zeros(16)
    for i,a in enumerate(ops):
        q += half*(-1)**i*a.H*a
    # Bits 0,1 label L and bits 2,3 label R, ordered by flavor within each.
    require([q[j,j] for j in (5,9,6,10)]==[1,0,0,-1],"Fock charges")
    for k in range(33):
        t = mp.mpf(k)/32
        def pair(i,j):
            return mp.exp(-2*t*(q[i,i]-q[j,j])**2)
        states=(5,9,6,10)
        K=mp.matrix([[pair(i,j) for j in states] for i in states])
        # Nonzero Choi spectrum of the Schur multiplier comes from K.
        require(min(mp.eigsy(K,eigvals_only=True)) > -mp.mpf('1e-50'),"CP test")
        require(all(K[i,i]==1 for i in range(4)), "trace preservation")
        require(abs(pair(1,2)-mp.exp(-2*t)) < mp.mpf('1e-50'),"one-particle lift")
        c = pair(5,10)
        partial = half*mp.matrix([[1,0,0,0],[0,0,c,0],[0,c,0,0],[0,0,0,1]])
        negativity = sum(max(-ev,0) for ev in mp.eigsy(partial,eigvals_only=True))
        yield (12,k),(t,c,pair(9,6),pair(5,6)*pair(5,9),negativity)

    def mean(t):
        rho = half*mp.matrix([[1,mp.exp(-2*t)],[mp.exp(-2*t),1]])
        H = mp.matrix([[2,half/2],[half/2,2]])
        return sum((H*rho)[i,i] for i in range(2))
    for k in range(25):
        t = mp.mpf(k)/16
        yield (13,k),(t,2,mean(t),mp.diff(mean,t),mean(0)-mean(t))

    s = mp.mpf('0.6')
    r = mp.mpf('0.64')
    f = lambda x: 1/(mp.exp(x)+1)
    spectral = lambda x: x**3*(f(x)+f(2*x))
    norm = mp.quad(spectral,[0,1,6,20,mp.inf])
    require(abs(norm-7*mp.pi**4/120*17/16)<mp.mpf('1e-50'),"FD normalization")
    for k in range(49):
        x = mp.mpf(k)/4
        yield (14,k),(x,f(x),f(2*x),r*spectral(x)/norm,(f(x)-f(2*x))/4)
    alpha = 11/(48000*mp.pi**2)
    def hubble(a):
        d = s*s/a**6 + r/a**4
        return mp.sqrt(mp.findroot(lambda y: y-alpha*y*y-d,d))
    for k in range(33):
        a = 1+mp.mpf(k)/8
        h = hubble(a)
        rate = a*h*mp.diff(hubble,a)
        bare = mp.sqrt(s*s/a**6+r/a**4)
        # Pressure and trace independently test the spatial Einstein equation.
        rho_a = lambda y: alpha*hubble(y)**4
        pressure = -rho_a(a)-a*mp.diff(rho_a,a)/3
        residual = 2*rate+3*h*h+3*(s*s/a**6+r/(3*a**4)+pressure)
        anomaly = -rho_a(a)+3*pressure+4*alpha*h*h*(h*h+rate)
        require(max(abs(residual),abs(anomaly))<mp.mpf('1e-50'),"pressure or trace")
        yield (15,k),(a,h,rate,bare,10**6*(h/bare-1))

    # w = asinh(s z / sqrt(r)) absorbs the entire classical integrand.
    def clock(z,rad):
        lo,hi = mp.asinh(s*z/mp.sqrt(rad)),mp.asinh(s/mp.sqrt(rad))
        def correction(w):
            y = mp.sqrt(rad)*mp.sinh(w)/s
            d = y**4*(rad+s*s*y*y)
            return mp.sqrt((1+mp.sqrt(1-4*alpha*d))/2)
        t = mp.quad(correction,[lo,hi])
        require((hi-lo)*correction(hi)-tol <= t <= hi-lo+tol,"clock bound")
        return t
    for k in range(33):
        z = 1-mp.mpf(k)/32
        ts = [clock(z,rad) for rad in (r/4,r,r*4)]
        require(ts[0]>=ts[1]>=ts[2],"radiation ordering")
        yield (16,k),(z,ts[1],*(mp.exp(-2*t) for t in ts))


# In collection mode compare both Maple interfaces before accepting a new set of files. Otherwise work entirely from the archived tables.
def gather(fresh):
    data={}
    for number,task in enumerate(TASKS,1):
        source=DATA/task/"code"
        require(sorted(x.name for x in source.iterdir()) == sorted(NAMES), f"{task}: expected exactly six language directories")
        for lng in NAMES:
            require((source/lng).is_dir(), f"missing {task}/code/{lng}")
        folder=BUILD/task if fresh else DATA/task/"results"
        data[task]={}
        if fresh:
            require((folder/"maple.csv").read_bytes()==(folder/"maplew.csv").read_bytes(), f"{task}: Maple interfaces disagree")
        for lng in NAMES:
            contents=(folder/(lng+".csv")).read_text(encoding="ascii")
            rowset=list(csv.reader(io.StringIO(contents)))
            require(len(rowset)==[41,33,25,49,33,33][number-1] and all(int(row[0])==number+10 for row in rowset),f"unexpected rows in {task}/{lng}")
            data[task][lng]=contents
    return data


# Compare by integer keys before checking values. Absolute error also works for quantities whose theoretical value is zero.
def verify(source):
    expected = dict(reference())
    # The report travels with the tables, including in the standalone archive.
    report = ["""Definitions and notation
========================

The letter E followed by a number identifies an example. Each row has a key
(example number, row number k starting at zero) and five calculated numbers.
Dimensions means the row and column counts. An implementation is one of six
programs solving the same problem. The reference uses 60 decimal digits of
working precision. This counts digits used in arithmetic, not guaranteed
digits of accuracy. For each example and program the table gives the largest
absolute difference from the reference, ignoring the sign of the difference.
In 1e-10, e-10 means multiply by ten to the power minus ten. The symbol <=
allows equality with the tolerance. PASS means the listed finite tests met
their criteria. It makes no assertion about untested inputs.

A scalar clock uses one field value to label time. CAR means canonical
anticommutation relations. For fermion modes, exchanging two removal
operators changes the sign of their product. A removal and an insertion add
in the two orders to the identity for the same mode and to zero for
different orthogonal modes. A Gaussian moment averages a power with a normal
probability density. A channel maps a quantum state to the state after a
process. A positive matrix has nonnegative expectation on every vector. The
trace sums diagonal entries. Preserving it keeps total probability fixed.
The one-particle restriction uses only states with one particle.

E11
Notation and units. k counts rows from zero. An underscore attaches a
subscript. The entire name identifies the quantity. Neighboring factors
multiply, / divides, ^ raises to a power and sqrt takes the nonnegative
square root. An equal sign states equality. A minus sign reverses a sign or
subtracts. A unit is the reference used to measure a quantity.
Angles and rates. pi is the ratio of circumference to diameter. A radian is
an angle subtending one radius of arc. cos and sin give horizontal and
vertical coordinates on a unit circle. tan = sin/cos. A derivative is a
local rate of change and an integral adds contributions over an interval.
exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The
inverse tangent atan and inverse sine asin give the principal angles. A
subscript plus or minus selects the named alternative.
Two alternatives. A flavor is an internal label of a particle. Call the two
possibilities A and B. A wave packet is a localized combination of waves.
The basis moves with the packet to remove its common free evolution.
Scalar clock. A scalar assigns one real value to each spacetime event. Its
change u_clock acts as elapsed time. gamma_loss is the loss rate per unit
clock reading. Dephasing means loss of a stable relative wave angle, without
changing the two flavor probabilities here.
Analyzer. The analyzer compares two waves at relative angle delta_scan = 2
pi u_clock. A click means a positive reading. V = exp(-gamma_loss u_clock)
is the fringe visibility, the difference between maximum and minimum click
probabilities divided by their sum. A click has probability (1 + V
cos(delta_scan))/2.
State and purity. A density matrix stores probabilities on its diagonal and
interference amplitudes elsewhere. Its eigenvalues are the probabilities in
axes where the matrix is diagonal, here (1 + V)/2 and (1 - V)/2. Purity is
their squared sum (1 + V^2)/2. A pure state has purity one.

E12
Two packets. A fermion is a particle for which exchanging two identical
particles reverses the wave amplitude's sign. Each of two localized packets
holds one fermion. Its two possible internal labels A and B carry numerical
charges +1/2 and -1/2 that control how phases rotate.
Paired alternatives. Write the left label first. Matching compares AA with
BB, whose charges sum to +1 and -1. Opposite compares AB with BA, each of
total charge zero. The plus sign between alternatives means coherent
addition of amplitudes, each weighted by 1/sqrt(2) for a normalized equal
pair.
Contrast. u_clock is elapsed scalar clock reading. gamma_loss sets the
dephasing rate. One shared random phase multiplies interference by
exp(-gamma_loss u_clock times the squared total charge difference).
Independent phases instead add the two squared local differences. Visibility
V is the remaining fraction of initial contrast.
Negativity. Each occupied packet acts as a qubit, a two-state system.
Transpose the density matrix in just the right label. The sum of absolute
values of its negative eigenvalues measures entanglement. For the matching
state this equals half its visibility. Sixteen occupations count all empty
or filled choices for four single-particle states.

E13
Operators. I leaves the two components unchanged. Pauli matrix X swaps them
and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase
charges. Applying a matrix to its eigenstate multiplies that state by a
number. The initial positive X eigenstate is an equal sum of both
components.
Energy. The Hamiltonian H_energy generates time evolution and represents
energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The
mean energy is the average predicted over repeated preparations.
Phase loss. u_clock is elapsed scalar time. gamma_loss is the dephasing
rate. X polarization, the mean sign of an X reading, decays as V =
exp(-gamma_loss u_clock). The density matrix stores the state. It commutes
with the Hamiltonian here, meaning either order of multiplication gives the
same result.
Deficit. The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and
the deficit is (1 - V)/4. Energy conservation would require another system
to gain this amount. The unchanged clock supplies no such term.

E14
Fermions. A fermion mode is a single available wave state, occupied zero or
one times. Its mean occupation is the probability of finding it filled.
Flavor labels A and B distinguish two internal states of equal mass.
Momentum scale. x_mom is momentum divided by the warmer temperature
expressed in energy units. k is the row number. n_plus = 1/(exp(x_mom) + 1)
and n_minus = 1/(exp(2 x_mom) + 1) are thermal occupations of the sum and
difference of the flavors at temperatures in the ratio two to one.
Radiation source. The radiation column is 0.64 times 120 x_mom^3 (n_plus +
n_minus) divided by [7 pi^4 (1 + 1/16)]. Its integral over all nonnegative
momenta is the dimensionless radiation coefficient r_rad = 0.64. The cooler
contribution has weight (1/2)^4 = 1/16. The integral includes the tail
beyond the last row.
Coherence. An off-diagonal entry of a density matrix gives an interference
amplitude between different states. Visibility V measures the remaining
contrast. Here V = 1/2 and coherence is V (n_plus - n_minus)/2. The energy
depends on the sum, so it cannot determine this difference.

E15
Scale and rate. a is the ratio of present to initial size. H is its
fractional change per unit proper time t. L_clock is the reference length,
also a time when light speed is one. h_rate = L_clock H is dimensionless.
The derivative column uses time t/L_clock.
Classical sources. The scalar clock is a field whose changing value measures
time. Its strength s_clock and the radiation weight r_rad give D_source =
s_clock^2/a^6 + r_rad/a^4. The classical expanding solution is h_classical =
sqrt(D_source), the positive square root.
Trace anomaly. The classical massless Dirac field used here has zero stress
tensor trace, a signed sum of energy density and pressures. The quantum
average can have a curvature contribution. In this model its coefficient
alpha_trace gives h_rate^2 = D_source + alpha_trace h_rate^4.
Physical solution. Choose the root continuous at zero correction. Fixed-
point iteration repeatedly substitutes the previous estimate. The spatial
Einstein equation relates acceleration to pressure. The last column is 10^6
(h_rate/h_classical - 1) in parts per million, abbreviated ppm.

E16
Scale and time. a is size relative to the start. z_inv = 1/a is the inverse
scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a
physical field whose value labels time. Its reading changes more slowly per
unit proper time as the universe expands.
Expansion law. s_clock controls the clock energy, r_rad gives radiation
strength and alpha_trace weights the quantum correction to the stress tensor
trace. The dimensionless expansion rate h_rate is the smaller positive
solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.
Elapsed clock reading. u_clock is the integral of s_clock/(a^4 h_rate) from
size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate
from the final inverse scale to one. For positive radiation the latter
integrand tends to s_clock/sqrt(r_rad) at zero. This limit explains why the
reading can stay finite.
Visibility. V = exp(-gamma_loss u_clock) is the remaining fraction of
interference contrast. gamma_loss is the rate of phase loss. The three
columns use different radiation strengths. Infinite proper time is
represented only by a limiting row.

Measured errors
---------------
""",
              "Scalar clock | six examples | 60 decimal digits in the reference",
              "Tolerance: absolute error <= 1e-10 for each of 1070 values per implementation.",
              "Rows: E11=41, E12=33, E13=25, E14=49, E15=33, E16=33. Keys and dimensions checked.",
              "Maximum absolute errors by example", "language     E11         E12         E13         E14         E15         E16"]
    for name in NAMES:
        rows = list(csv.reader(io.StringIO(source[name])))
        require(len(rows)==len(expected)==214, f"{name} row count")
        errors = [mp.mpf(0)]*6
        for row,(key,ref) in zip(rows,expected.items()):
            require(len(row)==7 and tuple(map(int,row[:2]))==key, f"{name} key {key}")
            for j,(x,y) in enumerate(zip(row[2:],ref)):
                d = abs(mp.mpf(x)-y)
                require(mp.isfinite(d) and d <= tol, f"{name} {key} column {j+3}: {x} vs {y}")
                errors[key[0]-11] = max(errors[key[0]-11],d)
        report.append(f"{name:10}"+ "".join(f"{float(d):12.3e}" for d in errors))
    report.append("PASS: 1284 rows, 6420 values. CAR, spectral integral, Einstein pressure, trace and clock bounds passed.")
    report.append("PASS: Gaussian moments, positive channel matrices, trace preservation and one-particle restriction.")
    return "\n".join(report)+"\n"


if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--collect", action="store_true",help="Replace records only after a successful local build and comparison.")
    args=ap.parse_args()
    data=gather(args.collect)
    report=verify({lang:"".join(group[lang] for group in data.values()) for lang in NAMES})
    print(report,end="")
    if not args.collect:
        require(report == (DATA/"clock-comparison.txt").read_text(encoding="ascii"), "stale verification report")
    # Only publish tables after every language and every numerical value has passed verification.
    if args.collect:
        for task,group in data.items():
            folder=DATA/task/"results"
            folder.mkdir(exist_ok=True)
            for name,values in group.items():
                (folder/(name+".csv")).write_bytes(values.encode("ascii"))
        (DATA/"clock-comparison.txt").write_bytes(report.encode("ascii"))
