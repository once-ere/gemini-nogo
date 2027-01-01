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
    report = ["Scalar clock | six examples | 60 decimal digits in the reference",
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
