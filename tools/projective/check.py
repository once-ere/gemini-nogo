"""Compare five examples in six languages with an independent 60-digit calculation.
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
    p = mp.pi
    # Solve for the end using a root, and integrate the scale to get proper time.
    radius = lambda u: 3+4*mp.sin(u)-3*mp.cos(u)
    end = mp.findroot(radius, 4.4)
    mid = (end-p)/2
    for k in range(65):
        t = end*k/64
        yield (1,k), (t, radius(t), mp.diff(radius,t), mp.quad(radius,[0,t]), 0)
    z = lambda u: radius(u+p)/radius(u)-1
    for k in range(31):
        e = (k+1)*mid/16
        yield (2,k), (e-mid, radius(e), radius(e+p), z(e), mp.quad(radius,[e,e+p]))
    # Recover both parameters from a single echo family around zero redshift.
    crossing = mp.findroot(z, .6)
    delay = mp.quad(radius,[crossing,crossing+p])
    slope = -mp.diff(z,crossing)/radius(crossing)
    A = mp.findroot(lambda x: slope*x*x+p*x-delay, 2)
    B = mp.sqrt((slope*A*A/2)**2-A**2)
    require(max(abs(A-3),abs(B-4)) < mp.mpf("1e-50"), "echo inversion")
    # Count the two angular-momentum branches of functions on SU(2).
    levels = {}
    for l in range(9):
        eps = (-1)**l
        j = mp.mpf(l)/2
        for twice_f in (l+1,l-1):
            if twice_f < 0:
                continue
            f = mp.mpf(twice_f)/2
            lam = mp.mpf("1.5")+2*(f*(f+1)-j*(j+1)-mp.mpf(".75"))
            levels[int(abs(lam)-mp.mpf("1.5")),eps] = lam,(l+1)*(twice_f+1)
    for k in range(16):
        n,s = k//2,(-1)**k
        l,d = levels[n,s]
        yield (3,k), (n,s,l,d,mp.sqrt(l*l+4))
    for k in range(32):
        mu = 2*(k//16)
        l = levels[k%8,(-1)**(k//8)][0]
        h = mp.matrix([[mu,l],[l,-mu]])
        u = mp.expm(-mp.j*p*h)
        require(mp.norm(u.H*u-mp.eye(2)) < mp.mpf("1e-50"), "unitarity")
        if mu == 0:
            require(abs(u[1,0]-mp.j*(-1)**(k//8)) < mp.mpf("1e-50"), "massless return")
        yield (4,k), (mp.eigsy(h,eigvals_only=True)[1],u[0,0].real,u[0,0].imag,
                      u[1,0].imag,abs(u[1,0])**2)
    for k in range(16):
        bits = [int(c) for c in f"{k:04b}"]
        jac = mp.diag([mp.cos(b*p) for b in bits])
        w = 4-sum(jac[i,i] for i in range(4))
        yield (5,k), (sum(bits),mp.det(jac),0,w,w*w)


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
            require(len(rowset)==[65,31,16,32,16][number-1] and all(int(row[0])==number for row in rowset),f"unexpected rows in {task}/{lng}")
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

Projective means opposite points represent one place. Inverting an echo
means using a measured delay and color change to infer model parameters.
Unitarity means preserving inner products, hence total probability.

E1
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
Dust and radiation. Dust means freely falling matter with negligible
pressure. Radiation has pressure equal to one third of its energy density.
A_dust and B_rad are positive lengths fixed by the conserved amount of dust
and radiation. B_rad squared is proportional to radiation density times the
fourth power of size.
Clocks and size. a is the scale factor, the length of one unit on the
spatial map. A comoving observer stays at fixed map coordinates. Proper time
t is that observer's clock reading. Conformal time eta obeys dt = a d(eta)
when light speed is one. A prime on a means derivative with respect to eta.
Expansion and recollapse. a = A_dust (1 - cos(eta)) + B_rad sin(eta).
Positive slope means growth. The slope changes from positive to negative at
maximum size. atan is inverse tangent on the interval from minus pi/2 to
pi/2.
Friedmann constraint. The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The
gravity equation sets it to zero. A small computed value measures rounding
error. The two a = 0 rows are limiting values, outside the spacetime.

E2
Spatial identification. On the unit three-sphere, opposite points q and -q
represent the same physical place. They are two lifts, or representatives,
of that place. Light travels half a great circle, angle pi, between them.
Each ray returns at a later time.
Time and size. a is the scale converting map lengths to physical lengths.
Conformal time eta counts light travel on the unit map. Proper time t is
wristwatch time, with dt = a d(eta). A_dust and B_rad are lengths set by
pressureless matter and radiation. The size is A_dust (1 - cos(eta)) + B_rad
sin(eta).
Emission phase. phi_echo = atan(A_dust/B_rad) is the principal inverse
tangent of the ratio. The offset d_echo equals the launch value of eta minus
phi_echo. Add pi to launch time in conformal units to get return time.
Redshift and delay. a_launch is the size at emission and a_return is the
size at reception. z_red = a_return/a_launch - 1 is the fractional change in
wavelength. Positive means stretching. The delay is the integral of a over
the light trip in conformal time. Its value alone need not fix the redshift.

E3
Spinor and identification. A spinor is a wave with components that transform
together under rotations. A full rotation reverses its sign. Represent each
place by two opposite points of a unit three-sphere. The gluing sign
epsilon_spin tells how to identify the spinor values there in the chosen
frame.
Frame and sign convention. Transport a basis by left multiplication on the
sphere viewed as the group of unit quaternions. In this frame the spatial
Dirac operator, the first derivative operator for spinors, acts on constant
spinors as +3/2. Its derivative matrices are i times the three Pauli spin
matrices, with i^2 = -1.
Modes and spectrum. n = floor(k/2) labels a wave pattern. floor rounds down.
Even k uses epsilon_spin = +1, odd k uses -1. An eigenvalue is the factor
multiplying a pattern under the operator. Here lambda_n = epsilon_spin
(-1)^n (n + 3/2). Its multiplicity (n + 1)(n + 2) counts independent
patterns with this value.
Energy. mu_mass is mass times the scale factor. Energy in conformal units is
the positive square root of lambda_n^2 + mu_mass^2. Dividing by the scale
factor gives the corresponding local energy. Squaring discards the sign.

E4
Components and modes. A spinor is a wave with components mixed by spin
rotations. The two entries here are amplitudes in a chosen pair of basis
states. n labels a wave pattern. epsilon_spin is the gluing sign relating
spinors at opposite representatives of one place. The signed spatial
frequency is lambda_n = epsilon_spin (-1)^n (n + 3/2).
Evolution. mu_mass is mass times the scale factor. The Hamiltonian is the
matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass)
and both other entries equal lambda_n. Its positive energy E_n is the square
root of lambda_n^2 + mu_mass^2.
Return. One circuit lasts pi in conformal time, the time light measures on
the unit map. U_n propagates the coefficients of mode n. Its column labels
U11 and U21 give the first and second final coefficients for input (1,0).
With i^2 = -1 they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i
lambda_n sin(pi E_n)/E_n.
Transfer weight. For real components x_real and x_imag of a complex
amplitude x_real + i x_imag, squared magnitude is x_real^2 + x_imag^2. The
two weights sum to one. The second weight depends on the choice of basis. It
does not count newly created particles.

E5
Grid and momenta. A lattice is a regular grid. Here four Euclidean
directions have positive squared lengths. Momentum angles u_grid run around
a circle in each direction. A binary digit of k selects 0 or pi. The count
h_corner is the number of pi choices.
Kinetic term. A centered difference estimates a derivative from its two
neighbors. On a wave it supplies a factor proportional to sin(u_grid). The
table calls the sum of the four squared sines the kinetic norm. It is a
squared length. It vanishes at all 16 corners.
Zeros and doubling. A zero mode is a nonzero wave on which the massless
operator gives zero. Extra low-energy patterns near distinct zeros are
called doublers. The orientation (-1)^h_corner is the sign of the product of
the four slopes of sine. Its sign tells whether the number of reversed
directions is odd or even.
Wilson term. W_Wilson is a momentum-dependent mass, the sum of 1 -
cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid,
D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with
the sum multiplying the identity matrix. Dagger means transpose and complex
conjugation. Only the origin keeps zero mass.

Measured errors
---------------
""",
              "Projective echo | five examples | 60 decimal digits in the reference",
              "Tolerance: absolute error <= 1e-10 for each of 800 values per implementation.",
              "Rows: E1=65, E2=31, E3=16, E4=32, E5=16. Keys and dimensions checked.",
              "Maximum absolute errors by example", "language      E1          E2          E3          E4          E5"]
    for name in NAMES:
        rows = list(csv.reader(io.StringIO(source[name])))
        require(len(rows)==len(expected)==160, f"{name} row count")
        errors = [mp.mpf(0)]*5
        for row,(key,ref) in zip(rows,expected.items()):
            require(len(row)==7 and tuple(map(int,row[:2]))==key, f"{name} key {key}")
            for j,(x,y) in enumerate(zip(row[2:],ref)):
                d = abs(mp.mpf(x)-y)
                require(mp.isfinite(d) and d <= tol, f"{name} {key} column {j+3}: {x} vs {y}")
                errors[key[0]-1] = max(errors[key[0]-1],d)
        report.append(f"{name:10}"+ "".join(f"{float(d):12.3e}" for d in errors))
    report.append("PASS: 960 rows, 4800 values. Inverse echo, massless return and unitarity passed.")
    return "\n".join(report)+"\n"


if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--collect", action="store_true",help="Replace records only after a successful local build and comparison.")
    args=ap.parse_args()
    data=gather(args.collect)
    report=verify({lang:"".join(group[lang] for group in data.values()) for lang in NAMES})
    print(report,end="")
    # Only publish tables after every language and every numerical value has passed verification.
    if args.collect:
        for task,group in data.items():
            folder=DATA/task/"results"
            folder.mkdir(exist_ok=True)
            for name,values in group.items():
                (folder/(name+".csv")).write_bytes(values.encode("ascii"))
        (DATA/"comparison.txt").write_bytes(report.encode("ascii"))
