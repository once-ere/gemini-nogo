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
            require(len(rowset)==[17,17,27,33,32][number-1] and all(int(row[0])==number+5 for row in rowset),f"unexpected rows in {task}/{lng}")
            data[task][lng]=contents
    return data


# Compare by integer keys before checking values. Absolute error also works for quantities whose theoretical value is zero.
def verify(source):
    expected = dict(reference())
    report = ["Tagged dust | five examples | 60 decimal digits in the reference",
              "Tolerance: absolute error <= 1e-10 for each of 630 values per implementation.",
              "Rows: E6=17, E7=17, E8=27, E9=33, E10=32. Keys and dimensions checked.",
              "Maximum absolute errors by example", "language      E6          E7          E8          E9         E10"]
    for name in NAMES:
        rows = list(csv.reader(io.StringIO(source[name])))
        require(len(rows)==len(expected)==126, f"{name} row count")
        errors = [mp.mpf(0)]*5
        for row,(key,ref) in zip(rows,expected.items()):
            require(len(row)==7 and tuple(map(int,row[:2]))==key, f"{name} key {key}")
            for j,(x,y) in enumerate(zip(row[2:],ref)):
                d = abs(mp.mpf(x)-y)
                require(mp.isfinite(d) and d <= tol, f"{name} {key} column {j+3}: {x} vs {y}")
                errors[key[0]-6] = max(errors[key[0]-6],d)
        report.append(f"{name:10}"+ "".join(f"{float(d):12.3e}" for d in errors))
    report.append("PASS: 756 rows, 3780 values. Compactness, slab bounds and tube signature passed.")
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
