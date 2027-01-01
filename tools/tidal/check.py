"""Compare seven examples in six languages with an independent 60-digit calculation.
Default mode needs only Python and mpmath. --collect reads local build outputs.
"""
import argparse
import csv
import io
import runpy
from run import TASKS, BUILD, ROOT
from mpmath import mp

DATA = ROOT / 'examples'
NAMES = "python rust c wolfram maple matlab".split()
mp.dps = 60
tol = mp.mpf("1e-10")


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def exchange(n):
    """Solve the full parity chain by real symmetric eigendecomposition."""
    H=mp.zeros(n)
    for j in range(n):
        H[j,j]=j+(mp.mpf(6)/5 if j%2==0 else 0)
        if j:
            H[j,j-1]=H[j-1,j]=mp.sqrt(j)/5
    w,V=mp.eigsy(H)
    require(mp.norm(V.T*V-mp.eye(n))<mp.mpf('1e-50'),"orthogonality")
    for k in range(25):
        t=mp.mpf(k)/4
        state=V*mp.matrix([V[0,j]*mp.expj(-t*w[j]) for j in range(n)])
        p=[abs(z)**2 for z in state]
        ground=sum(p[1::2])
        number=sum(j*z for j,z in enumerate(p))
        coupling=2*sum(mp.re(mp.conj(state[j-1])*state[j])*H[j-1,j] for j in range(1,n))
        require(abs(sum(p)-1)<mp.mpf('1e-50'),"Rabi norm")
        require(abs(number+coupling-6*ground/5)<mp.mpf('1e-50'),"total energy")
        # Independently exponentiate the resonant two-state block for the comparator.
        red=mp.expm(-mp.j*t*H[:2,:2])
        yield t,ground,abs(red[1,0])**2,number,coupling


# Construct the physical reference independently of all six result tables. Each key is (example, zero-based sample).
def reference():
    pi=mp.pi
    tiny=mp.mpf("1e-48")
    reversal=runpy.run_path(str(DATA/"18-instrument/code/python/reversal.py"))["verify"]
    for k in range(33):
        t=k*pi/16
        # Displacement from a rotating force and phase from the commutator kernel.
        amp=mp.quad(lambda s: -mp.j*mp.expj(s-t)/2,[0,t])
        phase=mp.quad(lambda s:(t-s)*mp.sin(s)/4,[0,t])
        overlap=mp.exp(-abs(amp)**2/2+mp.j*phase)
        number=abs(amp)**2/2
        energy=mp.re(amp)/2
        require(abs(number+energy)<tiny,"field and interaction energies")
        yield (17,k),(t,number,energy,abs(overlap),mp.im(overlap))

    for k in range(33):
        g=mp.mpf(k)/128
        def element(s,z):
            # Project the evolved X-positive pointer onto -Y=s.
            return (mp.expj(pi*g*z)+mp.j*s*mp.expj(-pi*g*z))/2
        plus,minus=([element(s,z) for z in (1,-1)] for s in (1,-1))
        for a,b in zip(plus,minus):
            require(abs(abs(a)**2+abs(b)**2-1)<tiny,"instrument completeness")
        p,q=abs(plus[0])**2,abs(plus[1])**2
        x=4*mp.re(sum(a*mp.conj(b) for a,b in [plus,minus]))/5
        require(abs((p-q)**2+(5*x/4)**2-1)<tiny,"readout and disturbance")
        reversal(g,(4*p+q)/5)
        yield (18,k),(g,p-q,(4*p+q)/5,(4*p-q)/(4*p+q),x)

    def chi(x):
        return mp.log(2)*(1-mp.cos(4*mp.atan(x))/(1+x*x)**2)
    for k in range(41):
        x=mp.mpf(k)/10
        if k in (1,8,20,40):
            # Suppress oscillatory tail by integrating over consecutive panels.
            direct=mp.quad(lambda u: u**3*mp.exp(-u)*(1-mp.cos(x*u)),
                           list(range(0,161,10)))*mp.log(2)/6
            require(abs(chi(x)-direct)<tiny,"continuum exponent")
        yield (19,k),(x,chi(x),mp.exp(-chi(x)),mp.diff(chi,x),mp.power(2,-x))

    for k,(out,larger) in enumerate(zip(exchange(32),exchange(40))):
        require(max(abs(a-b) for a,b in zip(out,larger))<mp.mpf('1e-23'),"chain truncation")
        yield (20,k),out

    # Independently average the projected trace-free quadrupole over azimuth.
    identity=mp.eye(3)
    D=mp.diag([1,-1,0])/mp.sqrt(2)
    def weight(mu):
        total=0
        for j in range(8):
            az=j*pi/4
            h=mp.sqrt(1-mu*mu)
            n=mp.matrix([h*mp.cos(az),h*mp.sin(az),mu])
            P=identity-n*n.T
            tr=sum((P*D)[i,i] for i in range(3))
            total+=mp.norm(P*D*P-tr*P/2)**2
        return total/8
    w=lambda mu:(1+6*mu**2+mu**4)/8
    for i in range(9):
        u=mp.mpf(i)/8
        require(abs(weight(u)-w(u))<tiny,"TT angular projection")
    norm=mp.quad(w,[0,1])
    for k in range(33):
        x=k*pi/8
        b=mp.quad(lambda u:w(u)*mp.cos(x*u),[0,1])/norm
        require(abs(b)<1+tiny,"spatial covariance")
        yield (21,k),(x,b,mp.power(2,-2*(1+b)),mp.power(2,-2*(1-b)),1-abs(b))

    for k in range(33):
        y=mp.mpf(k)/4
        raw=mp.quad(lambda w:w**6/(1+w*w),[0,y])
        abrupt=mp.quad(lambda w:w**3/pi,[0,y])
        smooth=mp.quad(lambda w:w**5*mp.exp(-w*w),[0,y])
        yield (22,k),(y,raw,raw-y**5/5+y**3/3-y,abrupt,smooth)

    def kernel(s):
        return mp.sqrt(pi)/2 * mp.exp(-s*s/4)*(s**5/32-5*s**3/8+15*s/8)
    for s in (1,3,5):
        direct=mp.quad(lambda w:w**5*mp.exp(-w*w)*mp.sin(s*w),[0,1,4,12])
        require(abs(direct-kernel(mp.mpf(s)))<tiny,"tidal kernel")
    for k in range(31):
        t=mp.mpf(k+2)/4
        phase=mp.sqrt(pi)*t*mp.quad(lambda s:kernel(s)*mp.exp(-(s/(2*t))**2),[0,1,3,8,32])
        amp=mp.sqrt(pi/(8*phase))
        spectrum=lambda w: pi*amp**2*t**2*w**5*mp.exp(-(1+t*t)*w*w)
        d=mp.quad(spectrum,[0,1/t,4,12])
        energy=4*mp.quad(lambda w:w*spectrum(w),[0,1/t,4,12])
        require(abs(phase*amp**2-pi/8)<tiny,"calibrated entangling phase")
        if k in (0,6,30):
            # Project actual source-pointer amplitudes at a random angle.
            # Integrate using a standard normal variable. Each omitted tail
            # has mass < 1e-71 and the matrix elements have modulus <= 1.
            for s in (1,-1):
                def entry(u,z):
                    angle=mp.sqrt(2*d)*u
                    a=mp.expj(pi*z/4-angle)
                    return mp.expj(-z*angle)*(a+mp.j*s*mp.conj(a))/2
                def averaged(z,w):
                    return mp.quad(lambda u: entry(u,z)*mp.conj(entry(u,w))*
                                   mp.exp(-u*u/2)/mp.sqrt(2*pi),[-18,-8,-3,0,3,8,18])
                for z in (1,-1):
                    require(abs(averaged(z,z)-(1+s*z*mp.exp(-4*d))/2)<tiny,"label probability")
                require(abs(averaged(1,-1)-mp.j*s*(1-mp.exp(-16*d))/4)<tiny,"conditional phase")
        yield (23,k),(t,amp,d,-mp.expm1(-4*d)/2,energy)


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
            require(len(rowset)==[33,33,41,25,33,33,31][number-1] and all(int(row[0])==number+16 for row in rowset),f"unexpected rows in {task}/{lng}")
            data[task][lng]=contents
    return data


# Compare by integer keys before checking values. Absolute error also works for quantities whose theoretical value is zero.
def verify(source):
    expected = dict(reference())
    report = ["Quantized tides | seven examples | 60 decimal digits in the reference",
              "Tolerance: absolute error <= 1e-10 for each of 1145 values per implementation.",
              "Rows: E17=33, E18=33, E19=41, E20=25, E21=33, E22=33, E23=31. Keys and dimensions checked.",
              "Maximum absolute errors by example", "language     E17         E18         E19         E20         E21         E22         E23"]
    for name in NAMES:
        rows = list(csv.reader(io.StringIO(source[name])))
        require(len(rows)==len(expected)==229, f"{name} row count")
        errors = [mp.mpf(0)]*7
        for row,(key,ref) in zip(rows,expected.items()):
            require(len(row)==7 and tuple(map(int,row[:2]))==key, f"{name} key {key}")
            for j,(x,y) in enumerate(zip(row[2:],ref)):
                d = abs(mp.mpf(x)-y)
                require(mp.isfinite(d) and d <= tol, f"{name} {key} column {j+3}: {x} vs {y}")
                errors[key[0]-17] = max(errors[key[0]-17],d)
        report.append(f"{name:10}"+ "".join(f"{float(d):12.3e}" for d in errors))
    report.append("PASS: 1374 rows, 6870 values. Energies, pointer completeness and disturbance checked.")
    report.append("PASS: continuum and TT kernels, 32/40 chain comparison, cutoff and pulse quadratures.")
    report.append("PASS: E18 record reversal at 33 couplings and 3 event probabilities by 8-state evolution.")
    report.append("PASS: selective pulse maps at T=0.5, 2, 8 from Gaussian averages of complex pointer amplitudes.")
    return "\n".join(report)+"\n"


if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--collect", action="store_true",help="Replace records only after a successful local build and comparison.")
    args=ap.parse_args()
    data=gather(args.collect)
    report=verify({lang:"".join(group[lang] for group in data.values()) for lang in NAMES})
    print(report,end="")
    if not args.collect:
        require(report == (DATA/"tidal-comparison.txt").read_text(encoding="ascii"), "stale verification report")
    # Only publish tables after every language and every numerical value has passed verification.
    if args.collect:
        for task,group in data.items():
            folder=DATA/task/"results"
            folder.mkdir(exist_ok=True)
            for name,values in group.items():
                (folder/(name+".csv")).write_bytes(values.encode("ascii"))
        (DATA/"tidal-comparison.txt").write_bytes(report.encode("ascii"))
