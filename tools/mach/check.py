"""Compare seven examples in six languages with an independent 60-digit calculation.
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
    """Use quadrature, derivatives, identities and explicit matrices for the reference."""
    P = mp.pi
    def mass(x):
        # Proper shell mass is w dx, gravitational mass is weighted by cos(x).
        return mp.quad(lambda z: mp.cos(z)*mp.sin(z)**2*(3+10*mp.sin(z)**2), [0,x])
    def S(x):
        return 1+2*mp.sin(x)**2
    def radius0(x):
        return 2*S(x)*mp.sin(x)
    def accel0(x):
        return -mp.sin(x)/(4*S(x))
    for k in range(17):
        u=mp.mpf(k)/16
        x=mp.asin(mp.sqrt(u))
        dr=mp.diff(radius0,x)/mp.cos(x) if k<16 else -mp.diff(radius0,x,2)
        yield (6,k),(u,u*(3+10*u),mass(x),radius0(x),dr)
    for k in range(17):
        u=mp.mpf(k)/16
        x=mp.asin(mp.sqrt(u))
        order=2 if k==16 else 1
        rad=mp.diff(accel0,x,order)/mp.diff(radius0,x,order)
        tang=accel0(x)/radius0(x) if k else rad
        density=-(rad+2*tang)
        yield (7,k),(u,tang,rad,density,mp.mpf(16)/3*(rad-tang)**2)
    x=mp.acos(mp.mpf(1)/5)
    phase=mp.pi-2*x
    shell=lambda a:S(x)*mp.sin(x)*(1+mp.cos(a))
    time=lambda a:S(x)*(a+mp.sin(a))
    for k in range(27):
        a=(k-13)*phase/10
        v=mp.diff(shell,a)/mp.diff(time,a)
        plus=2*(v+mp.cos(x))/shell(a)
        minus=2*(v-mp.cos(x))/shell(a)
        require(abs(plus*minus*shell(a)**2/4-(2*mass(x)/shell(a)-1))<mp.mpf("1e-50"),"compactness")
        require(abs(time(a))<P,"outside common slab")
        yield (8,k),(a,time(a),shell(a),plus,minus)
    def marginal(x):
        a=P-2*x
        return S(x)*(a+mp.sin(a))
    for k in range(33):
        x=k*P/64
        slope=mp.diff(marginal,x)
        # Chain rule along R(t_A(x),x)=2m(x) with Rdot=-cos(x).
        X=slope+2*mp.sin(x)**2*(3+10*mp.sin(x)**2)
        if 0<marginal(x)<P and k not in (0,32):
            require(X>abs(slope),"tube signature")
        yield (9,k),(x,marginal(x),slope,X,X*X-slope*slope)
    for k in range(32):
        x=(k//2+1)*P/64
        d=mp.quad(lambda z:mp.diff(radius0,z)/mp.cos(z),[0,x])
        r=k%2
        gamma=mp.matrix(4)
        for j in range(4):
            gamma[j,(j+2)%4]=1
        ch=mp.diag([1,1,-1,-1])
        link=(gamma-r*mp.eye(4))/(2*d)
        yield (10,k),(x,r,d,mp.norm(link),mp.norm(ch*link+link*ch))


    # E24. Reconstruct the phase away from the test layer and differentiate
    # at fixed time. This independently tests the extra radial term.
    middle = P/4
    for k in range(17):
        angle = mp.mpf(k-8)/64
        offset = -2*(angle+mp.sin(angle))
        def position(time, x):
            elapsed = time - offset*mp.sin(x)**2
            phase = mp.findroot(lambda z: z+mp.sin(z)-elapsed, elapsed/2)
            return mp.sin(x)*(1+mp.cos(phase))
        speed = mp.diff(lambda t: position(t,middle), 0)
        radial = mp.diff(lambda x: position(0,x), middle)/mp.cos(middle)
        require(radial>0, "singular radial metric")
        yield (24,k),(angle,offset,position(0,middle),speed,radial)

    # E25. Find the zero of the outgoing expansion numerically, integrate
    # the proper time element, and recover the radial tide from the density.
    fraction = mp.mpf(24)/25
    phase = mp.findroot(lambda x: mp.sqrt(fraction)*mp.tan(x/2)-mp.mpf(1)/5, mp.mpf("0.4"))
    for k in range(17):
        profile = mp.mpf(k)/4
        scale = 1+profile*fraction
        trial = scale*mp.quad(lambda z: 1+mp.cos(z), [0,phase])
        radius = scale*mp.sqrt(fraction)*(1+mp.cos(phase))
        density = (3+5*profile*fraction)/(8*scale**2*(1+3*profile*fraction))
        radial_ratio = 2-8*scale**2*density
        require((trial<P)==(k<=12), "incorrect time boundary")
        yield (25,k),(profile,trial,P-trial,radius,radial_ratio)


def gravity_residuals():
    """Check E6–E9 between samples, including away from synchronous rest.

    Reconstruct R and X at fixed proper time, then differentiate them numerically.
    Use the full spherical Einstein tensor, independently of the first integral.
    """
    def metric(t, x):
        u = mp.sin(x)**2
        scale = 1 + 2*u
        phase = mp.findroot(lambda a: a+mp.sin(a)-t/scale, t/(2*scale))
        f = 1 + mp.cos(phase)
        return (scale*mp.sin(x)*f,
                scale*f + 4*u*(f + t/scale*mp.tan(phase/2)))

    worst = mp.mpf(0)
    for fraction in ('0.12', '0.59', '0.96'):
        u = mp.mpf(fraction)
        x = mp.asin(mp.sqrt(u))
        for instant in ('-2.7', '0', '1.6', '2.7'):
            t = mp.mpf(instant)
            R, X = metric(t, x)
            def deriv(i, dt, dx):
                return mp.diff(lambda a,b: metric(a,b)[i], (t,x), (dt,dx))
            v, a, h, q = deriv(0,1,0), deriv(0,2,0), deriv(1,1,0), deriv(1,2,0)
            rx, xx = deriv(0,0,1), deriv(1,0,1)
            p = rx/X
            px = (deriv(0,0,2) - p*xx)/X
            curvature = (1 + v*v - p*p)/R**2
            mixed_rate = (h*v - px)/(X*R)
            rho8 = 2*u*(3+10*u)/(R*R*X)
            errors = (curvature + 2*mixed_rate - rho8,       # G_tt - 8 pi G rho
                      -2*(deriv(0,1,1) - p*h)/R,           # G_tchi
                      -2*a/R - curvature,                   # G_chichi / X^2
                      -q/X - a/R - mixed_rate,              # G_thetatheta / R^2
                      p-mp.cos(x))
            require(R>0 and X>0 and rho8>0, "dust regularity")
            worst = max(worst, *map(abs,errors))
    require(worst < mp.mpf('1e-48'), "Einstein equations off grid")
    return "PASS: spherical Einstein equations and radial scale at 12 points, residuals < 1e-48."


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
            require(len(rowset)==[17,17,27,33,32,17,17][number-1] and all(int(row[0])==int(task[:2]) for row in rowset),f"unexpected rows in {task}/{lng}")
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

Tagged dust means pressureless matter with a specified label on each moving
spherical shell. A slab is a time interval of the solution. Compactness is
twice the enclosed gravitational length divided by the area radius. A tube
joins the spheres on which one light expansion vanishes. Its signature
distinguishes timelike, null and spacelike tangents in the time and radius
plane. A residual measures disagreement between two sides of an equation.

E6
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
Material labels. Dust means freely falling matter with negligible pressure.
A shell collects particles with the same composition. The blue fraction
u_dust is the share carrying one of two conserved tags. The angle chi runs
from the center to the equator, with u_dust = sin(chi)^2.
Mass and distance. Use light speed one. G is Newton's gravitational
constant. L_dust is the central length and s_dust controls the density
profile. S = L_dust (1 + s_dust u_dust). w_dust is G times the rest mass per
unit chi. It equals L_dust u_dust (3 + 5 s_dust u_dust).
Enclosed mass. m_enc is gravitational mass expressed as a length. Integrate
w_dust cos(chi) over chi from the center to obtain S sin(chi)^3. The cosine
distinguishes this mass from the sum of rest masses.
Geometry at rest. A sphere of areal radius R has area 4 pi R^2. At maximum
size R_0 = 2 S sin(chi). X_rad times a small change in chi gives proper
radial distance. X_rad = 2 L_dust (1 + 3 s_dust u_dust) there, including its
continuous limit at the equator.

E7
Shell and scales. A spherical layer of pressureless matter is labeled by
blue fraction u_dust = sin(chi)^2, where chi is its angle from the center. S
= L_dust (1 + s_dust u_dust) is a length. L_dust sets the central length.
s_dust controls how the profile changes with composition.
Tidal acceleration. A tide is relative acceleration per unit separation of
neighboring freely falling particles. Positive stretches, negative squeezes.
At maximum size b_tide = 1/(8 S^2). Each of two tangential rates K_perp
equals -b_tide. The radial rate K_r equals b_tide (s_dust u_dust - 1)/(1 + 3
s_dust u_dust).
Focusing. G is Newton's constant and rho is rest mass per proper volume. K_r
+ 2 K_perp = -4 pi G rho. At rest this is the volume acceleration divided by
volume. The graph divides rates by b_tide, while the table gives the rates
themselves.
Weyl curvature. This part of spacetime curvature describes unequal
distortions beyond the local density contribution. In C_abcd C^abcd, C is
the Weyl tensor. Raise all four indices with the inverse metric and sum each
repeated index over four coordinates. This gives (16/3)(K_r - K_perp)^2, in
inverse fourth powers of length.

E8
Shell clock. Dust is freely falling pressureless matter. Its composition
fraction u_dust = sin(chi)^2 labels a shell at angle chi. L_dust sets the
length unit and s_dust sets the profile. S = L_dust (1 + s_dust u_dust).
asin gives the principal inverse sine.
Areal radius. eta_shell is the phase relative to maximum size. Dust clock
time is t = S (eta_shell + sin(eta_shell)). A sphere of area 4 pi R^2 has R
= S sin(chi) (1 + cos(eta_shell)). The shell speed is dR/dt = -sin(chi)
tan(eta_shell/2).
Null expansions. Null means moving at light speed. Each expansion is
fractional area change per unit advance of a light front, normalized to unit
dust time at emission. theta_plus and theta_minus equal 2 (dR/dt plus or
minus cos(chi))/R. Plus goes away from the center, minus toward it.
Trapped or marginal. A future trapped sphere has both expansions negative.
If the outward one is zero and the inward one negative, the sphere is
marginal. Tiny computed values near zero require a mathematical sign check.
This local test alone does not locate a global event horizon.

E9
Labels and clock. chi measures material angle from the center. A shell has
composition u_dust = sin(chi)^2. L_dust fixes the central length and s_dust
sets the mass profile. Dust time t is zero when all shells are at rest. The
model keeps only -pi L_dust < t < pi L_dust.
Crossing. A marginal sphere has zero outward fractional area growth along
future light rays and negative inward growth. The family of such spheres
forms a tube. For the chosen parameters the formal crossing time is t_A = (1
+ 2 u_dust)(pi - 2 chi + sin(2 chi)).
Causal character. X_rad is radial distance per unit angle at fixed time. X_A
is its value at crossing. The slope t_A' is change in crossing time per unit
angle. In units with light speed one, positive X_A^2 - (t_A')^2 means the
tube is spacelike. Nearby points along it cannot signal each other locally.
Physical interval. Keep the contracting part with 0 < t_A < pi in the chosen
units. The dashed continuation lies outside the model. Bisection locates a
boundary by repeatedly halving an interval that brackets the crossing.

E10
Geodesic edge. An edge joins two points along a locally straight spatial
path. chi is its endpoint angle. With central length L_dust = 1 and density
parameter s_dust = 2, integrating radial distance per angle gives d_edge = 8
chi - 3 sin(2 chi). j_edge = floor(k/2) + 1 counts distances. floor rounds
down.
Dirac matrix. A spinor is a column of amplitudes transformed by rotations.
In axes carried parallel along the edge, gamma_n is the four-component
derivative matrix in its direction. I is the identity. The link between
distinct sites D_edge = (gamma_n - r_W I)/(2 d_edge) couples the two
endpoints. The Wilson coefficient r_W adds a scalar term.
Chirality. gamma_5 distinguishes the two handed parts of a spinor. Ordinary
chiral symmetry requires gamma_5 D_edge + D_edge gamma_5 = 0. The left side
is the anticommutator. It measures failure of this condition when nonzero.
Matrix sizes. The Frobenius norm is the square root of the sum of squared
absolute entries. It gives sqrt(1 + r_W^2)/d_edge for the link and 2
abs(r_W)/d_edge for the anticommutator. sqrt means positive square root and
abs means absolute value.


E24
Dust and labels. Dust means freely falling particles with negligible
pressure. The composition fraction u_dust labels a layer. Its value is 1/2
at the test layer. Counted rest mass per angular step in gravitational units
is w_dust = 3 u_dust. Set light speed and central length to one. Time and
length then share a unit.
Turn time. A layer turns when it stops expanding. B_turn is the signed time
of the outermost turn relative to the center. Each layer turns at t = B_turn
u_dust, where t is proper time from the central turn. The angle eta_shell
measures progress around the expansion and collapse cycle. Zero is the turn.
Measured geometry. R is the radius inferred from surface area 4 pi R^2. Its
time derivative is positive on expansion. X_rad converts a small change in
the material angle into a proper radial distance at a fixed time. A positive
X_rad keeps neighboring layers ordered.
I1 and the comparison. I1 asks whether matter alone fixes free fall under
fixed laws. Synchronous rest means all layers turn together. Only the middle
row obeys that law. Other rows deliberately drop it while keeping the same
particle counts and binding law.

E25
Dust and gravity. Dust means freely falling particles with negligible
pressure. A shell is a spherical layer. Set light speed and central length
to one. The fraction u_dust labels the shell and is fixed at 24/25. The
nonnegative number s_dust changes the length profile S = 1 + s_dust u_dust.
Attraction. The areal radius R gives surface area 4 pi R^2. K_r is radial
separation acceleration per unit separation. The positive scale b_tide is
the magnitude of the angular acceleration per unit separation. A positive
ratio K_r / b_tide means radial stretching at simultaneous rest.
Trapping. A future trapped sphere has both future light fronts losing area.
At the trial time t_A the outward front first stops growing during collapse.
R then equals twice the enclosed gravitational mass in length units. Time t
is proper time measured from simultaneous rest.
I1 and the time limit. I1 asks for trapping inside the recovered spacetime.
Its central worldline ends at t = pi, excluded. Delta_window is pi minus
t_A. Only a positive value admits this crossing and a later trapped interval
for the chosen layer.

Measured errors
---------------
""",
              "Tagged dust | seven examples | 60 decimal digits in the reference",
              "Tolerance: absolute error <= 1e-10 for each of 800 values per implementation.",
              "Rows: E6=17, E7=17, E8=27, E9=33, E10=32, E24=17, E25=17. Keys and dimensions checked.",
              "Maximum absolute errors by example", "language      E6          E7          E8          E9         E10         E24         E25"]
    for name in NAMES:
        rows = list(csv.reader(io.StringIO(source[name])))
        require(len(rows)==len(expected)==160, f"{name} row count")
        errors = [mp.mpf(0)]*len(TASKS)
        columns = {int(task[:2]):i for i,task in enumerate(TASKS)}
        for row,(key,ref) in zip(rows,expected.items()):
            require(len(row)==7 and tuple(map(int,row[:2]))==key, f"{name} key {key}")
            for j,(x,y) in enumerate(zip(row[2:],ref)):
                d = abs(mp.mpf(x)-y)
                require(mp.isfinite(d) and d <= tol, f"{name} {key} column {j+3}: {x} vs {y}")
                errors[columns[key[0]]] = max(errors[columns[key[0]]],d)
        report.append(f"{name:10}"+ "".join(f"{float(d):12.3e}" for d in errors))
    report.append("PASS: 960 rows, 4800 values. Compactness, slab bounds and tube signature passed.")
    report.append(gravity_residuals())
    return "\n".join(report)+"\n"


if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--collect", action="store_true",help="Replace records only after a successful local build and comparison.")
    args=ap.parse_args()
    data=gather(args.collect)
    report=verify({lang:"".join(group[lang] for group in data.values()) for lang in NAMES})
    print(report,end="")
    if not args.collect:
        require(report == (DATA/"mach-comparison.txt").read_text(encoding="ascii"), "stale verification report")
    # Only publish tables after every language and every numerical value has passed verification.
    if args.collect:
        for task,group in data.items():
            folder=DATA/task/"results"
            folder.mkdir(exist_ok=True)
            for name,values in group.items():
                (folder/(name+".csv")).write_bytes(values.encode("ascii"))
        (DATA/"mach-comparison.txt").write_bytes(report.encode("ascii"))
