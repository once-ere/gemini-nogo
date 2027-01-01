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

Tides are relative accelerations in free fall. Quantization treats wave
modes as quantum oscillators. A kernel here weights each frequency in a
continuous sum. TT means transverse and traceless, with no component along
propagation and zero diagonal sum. A chain keeps a finite list of oscillator
states. The numbers 32 and 40 distinguish two truncations. Quadrature
approximates an integral by weighted samples. A selective map retains a
particular reading. Its output trace is the probability of that reading.
Completeness means the probabilities sum to one. A Gaussian average uses the
normal distribution of the random phase.

E17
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
Mode and vacuum. A mode is one independent wave pattern, modeled as an
oscillator. Its vacuum is the lowest energy state with zero excitations.
Occupation is the mean excitation count. One energy unit equals the energy
of one excitation. t_mode is physical time times the mode's angular
frequency.
Source and pointer. The source is the system being measured. The pointer
stores the response. Each has two states. Pauli matrices X, Y and Z measure
signs along three axes. X swaps the states, Z changes the second sign, and Y
swaps the two amplitudes and multiplies the new first by -i and second by i,
where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.
Displacement. A branch means one source and pointer sign combination. One
branch drives the field while the other stays in vacuum. The complex
displacement is a coordinate of the driven wave in the plane of two
oscillator components. Its squared magnitude gives that branch's occupation.
Reading. The overlap is the magnitude of the inner product of the two
possible field states. It equals one when they coincide. The signal is the
mean negative Y reading of the pointer. A relative phase, or difference of
wave angles, can survive a return to vacuum. Interaction energy is stored in
the coupling between systems.

E18
Source and pointer. A source is a two-state system to be measured. A pointer
is a second system whose final sign supplies a reading. Pauli matrix Z
assigns +1 and -1 to the source alternatives. X swaps them. Mean Z is the
plus probability minus the minus probability. Mean X probes interference.
Strength. g_source and g_pointer set source and pointer coupling to a wave mode. For
g_source = 1/4 the measurement strength m_read = sin(2 pi g_pointer) is the difference
in plus-reading probabilities for definite source signs. The likelihoods are
(1 + m_read)/2 and (1 - m_read)/2.
Conditioning. With initial mean Z equal to 0.6, the chance of a plus reading
is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with
that reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that
a reading has occurred. It does not explain why one particular result
occurred.
Disturbance and reversal. Average X includes both results. Divide by its
initial value 0.8 to obtain the retained contrast v_keep. A sharp reading
distinguishes the signs perfectly. In the reversal test a sharp measurement
has p_plus equal to the initial plus weight and r_keep is the probability of
no random projection of the memory. A projection keeps only the recorded
alternative.

E19
Continuum and spectrum. A continuum has a continuous range of angular
frequencies omega. The spectral density J_spec weights the squared coupling
per frequency interval. In cutoff units it is (ln(2)/6) omega^5 exp(-omega).
The cutoff sets the scale above which the exponential suppresses faster
modes.
Loss exponent. x_time is time times the cutoff frequency. For a difference
of one between the two forces, chi_loss = ln(2) times [1 - Re((1 - i
x_time)^(-4))]. Here i^2 = -1 and Re takes the real part of a complex
number. ln is the natural logarithm.
Visibility. V = exp(-chi_loss) is interference contrast divided by its
initial value. Its rate of change equals minus V times the slope of
chi_loss. A negative slope raises contrast while a nonnegative exponent
keeps contrast at most one.
Memory. Earlier forces affect later motion of the same field modes. Partial
recovery of contrast can occur as their phases realign. The comparison model
forgets a fixed fraction in each equal time step and gives 2^(-x_time).

E20
Matter and field. The excited matter state lies 1.2 energy units above its
ground state. A quantum is one excitation of the wave oscillator. Vacuum
means zero quanta. t_mode measures time in inverse angular frequency units.
A transition exchanges energy between matter, field and coupling.
Interaction. X swaps the two matter levels. b lowers oscillator occupation,
and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links
neighboring occupation numbers with opposite matter states. The interaction
column is its mean energy.
Truncation. Parity here fixes the matter level from whether occupation is
even or odd. The calculation keeps 32 states numbered 0 through 31.
Diagonalizing a matrix means finding independent patterns with definite
energy. Repeating with 40 states checks sensitivity to the cutoff.
Rotating-wave approximation. Keep only transitions that conserve the number
of matter plus field excitations. Starting excited in vacuum leaves two
states. The full model also allows both systems to gain or lose a quantum
together. The ground-state probability times 1.2 must equal field plus
interaction energy for this initial state.

E21
Geometry. A quadrupole describes the directional part of the second moment
of mass after removing its direction-independent part. Parallel devices have
aligned axes. d_sep is separation and omega is angular frequency. With light
speed one, x_sep = omega d_sep is the phase across that separation.
Projection. Retain the part perpendicular to the wave direction and subtract
its average diagonal component in that plane. This is the transverse
traceless projection. For direction cosine mu_dir relative to the separation
axis its averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.
Correlation. B_corr is the weighted average of cos(x_sep mu_dir), divided by
the same integral with cosine replaced by one. The two normalized collective
responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is
1 - abs(B_corr), where abs means absolute value.
Contrast. Matching means the two changes have the same sign. Opposite means
reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and
2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign
of the correlation.

E22
Cutoff. Lambda_cut is the maximum angular frequency included. A point
quadrupole idealizes a directional mass moment with no spatial extent. Its
coupling weight per frequency here is J_spec(omega) = omega^5/pi below the
cutoff. The positive frequency argument of the response on the imaginary
axis is set to one.
Response. Integrate omega^6/(1 + omega^2) from zero to Lambda_cut. The raw
column uses this normalization. Subtract Lambda_cut^5/5 - Lambda_cut^3/3 +
Lambda_cut. These local terms correspond to responses involving only the
current value and derivatives of the applied force. The remaining value is
-atan(Lambda_cut), the negative inverse tangent.
Switching. An abrupt rectangular force has sharp ends. A Gaussian at elapsed
time t has the smooth bell shape exp(-t^2/2) in these units. For abrupt
switching take the long-time limit before increasing the cutoff. The abrupt
loss exponent is Lambda_cut^4/(4 pi).
Visibility. A loss exponent chi_loss leaves a fraction exp(-chi_loss) of the
original interference. The smooth exponent tends to one, while the abrupt
one grows as the fourth power of cutoff. Removing terms from the response
does not remove this physical loss of contrast.

E23
Pulse and spectrum. T_pulse is the Gaussian width in inverse frequency
units. Here t is elapsed time in the same units. The controlled force is
A_pulse exp(-t^2/(2 T_pulse^2)). A_pulse is its peak amplitude.
J_spec(omega) = omega^5 exp(-omega^2) weights coupling per angular
frequency. The exponential models the finite spatial extent of the devices.
Calibration. The source and pointer share a response profile. A two-body
phase is a wave angle multiplying the product of their two signs. Set it to
pi/4 by adjusting the peak, assuming no extra direct interaction.
Calibration means choosing that peak separately for each width. The ratio
p_width = T_pulse^2/(1 + T_pulse^2) runs from zero toward one.
Displacement and error. d_noise = pi A_pulse^2 T_pulse^2/(1 + T_pulse^2)^3
measures how much information remains in the final field. A source
eigenstate has a definite input sign. Its error probability is (1 - exp(-4
d_noise))/2, the chance of reading the other sign.
Energy and scale. The mean radiated energy is 15 sqrt(pi) d_noise divided by
4 sqrt(1 + T_pulse^2). sqrt is the positive square root. The vertical axis
is logarithmic, so equal steps multiply values by the same factor. Infinite
Gaussian tails mean the pulse never stops exactly.

Measured errors
---------------
""",
              "Quantized tides | seven examples | 60 decimal digits in the reference",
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
    report.append("PASS: selective pulse maps at T_pulse=0.5, 2, 8 from Gaussian averages of complex pointer amplitudes.")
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
