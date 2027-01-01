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
    report = ["Projective echo | five examples | 60 decimal digits in the reference",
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
