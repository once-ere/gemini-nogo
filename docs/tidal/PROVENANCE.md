# Research record and reproduction procedure

## Definitions and notation

### Reading the notation

**Coordinates and units.** An event has a place and a time. In $3+1$ dimensions three coordinates locate the place and one gives the time. Spacetime combines these events with rules for measuring elapsed time and distance. A unit sets a comparison scale. A dimensionless number is a ratio in which units cancel.

**Names and indices.** A subscript is part of the name. A letter with a descriptive subscript identifies one quantity. In plain text a separating underscore introduces that description. A numbered subscript on a vector selects a component. In data tables $k$ counts rows from zero. E followed by digits labels an example. In square brackets a letter and number identify a source. A sum or integral binds its counting or integration variable only within that expression.

**Arithmetic.** Let $x_{\rm scalar}$ stand for a real number. Adjacent factors multiply, as do $\cdot$ and $\times$ between numbers. $x_{\rm scalar}^2$ squares a number, $\sqrt{x_{\rm scalar}}$ takes its nonnegative square root and $x_{\rm scalar}^{-1}$ gives its reciprocal for nonzero $x_{\rm scalar}$. $|x_{\rm scalar}|$ denotes magnitude. $\pm$ gives both signs. $\approx$ means approximately equal and $\ne$ unequal. $<$ and $>$ mean smaller and larger. Adding a bar as in $\leq$ permits equality, as does $\geq$ in the other direction. A fraction represents division. $\infty$ indicates an unbounded limit and $\ldots$ continues a pattern.

**Angles and changes.** A full turn has $2\pi$ radians. $\pi$ is circumference divided by diameter. Cosine $\cos$ and sine $\sin$ give horizontal and vertical positions on the unit circle. Tangent $\tan$ is sine divided by cosine. Inverse sine and inverse tangent return principal angles. A derivative gives instantaneous change per unit input. An integral adds contributions over an interval. A limit is the value approached at a specified point.

**Accuracy.** $\exp(x_{\rm scalar})=e^{x_{\rm scalar}}$ with $e$ about 2.71828. The natural logarithm $\ln$, also written $\log$, reverses this operation. For a positive integer $n_{\rm digits}$, $10^{-n_{\rm digits}}$ divides one by ten that many times. A residual is the difference between quantities predicted to agree. A tolerance is a chosen upper limit on its magnitude. Rounded values can leave a small residual even when an equation is exact.

### Gravity, geometry and clocks

**Geometry.** A manifold is a space that looks like an ordinary coordinate region near each point. Topology specifies how these regions connect. A metric $g$ assigns squared intervals $ds^2$ to small displacements. Its signature lists the signs along time and three spatial axes. Reversing all signs is a convention. Light has zero interval. Timelike directions are available to slower travelers. Spacelike directions lie outside the local light cone.

**Time.** Proper time $t$ is what an ideal clock measures along its path. A worldline is the sequence of events along that path. A slice describes space at one time. A Cauchy slice meets each inextendible causal path exactly once. Such a path follows light or slower motion and cannot be continued past either end. Global hyperbolicity means such a slice exists. A closed timelike curve lets a clock revisit a starting event.

**Free fall.** An inertial frame consists of freely falling, nonrotating measuring axes. A geodesic follows the locally straight rule of the geometry. A connection tells how to carry axes along a path. Curvature measures how they change around a small loop. Relative acceleration of neighboring freely falling bodies is a tidal effect. Stretching along one axis can accompany compression along two others.

**Matter.** $G$ is Newton's gravitational constant. Density is amount per volume. Pressure is force per area. The stress-energy tensor records energy density, momentum flow and stresses. Einstein's equation relates them to curvature. A cosmological constant $\Lambda$ contributes a uniform term. Back reaction means including a field's effect on the geometry it travels through. A probe neglects this effect.

**Units.** $c$ is light speed. $\hbar$ is Planck's constant divided by $2\pi$. Setting them to one expresses time as length and energy as inverse length. A singular limit is an endpoint where the assumed smooth description fails.

### Waves, particles and measurements

**State and amplitude.** A state gives probabilities for possible observations. A pure state can be represented by a vector of complex amplitudes. The imaginary unit satisfies $\mathrm{i}^2=-1$. A complex amplitude has magnitude and phase, like length and direction of an arrow. In a basis of distinct perpendicular unit alternatives the squared magnitudes give probabilities. Normalization makes them sum to one.

**Interference.** A superposition adds amplitudes before squaring. A mixture averages probabilities. The difference can produce interference, a pattern that changes with relative phase. Coherence is the ability of alternatives to interfere in a stated basis. Visibility $V$ is the difference of the largest and smallest intensities divided by their sum. For initial unit contrast it is the retained fraction.

**Evolution.** An operator acts on vectors. An eigenstate is multiplied by a number called an eigenvalue. An observable represents a measurable quantity. The Hamiltonian $H_{\rm energy}$ represents energy and generates time evolution. Unitary evolution preserves overlaps and can be reversed. An expectation value is the predicted mean over many equal preparations.

**Fields and particles.** A field assigns physical quantities throughout spacetime. A mode is one independent wave pattern. First quantization describes a wave state for a given particle or fixed system. Second quantization uses operators that add or remove excitations of field modes. The vacuum contains no particles relative to a chosen particle definition. Fermions permit zero or one particle per complete single-particle state. A bosonic mode permits many.

**Spin.** Spin is intrinsic angular momentum. A spinor is a set of amplitudes mixed by rotations that reverse sign after a full turn for spin one half. A Dirac field is a relativistic spinor field governed by a first-order wave equation. Mass sets an energy scale even at zero spatial momentum.

### Calculus, matrices and tensors

**Sets and maps.** $\mathbb R,\mathbb C,\mathbb Z$ denote real numbers, complex numbers and integers. $\in$ denotes membership. An open interval excludes its ends. $\times$ forms pairs, $\oplus$ joins independent spaces, $\otimes$ combines systems, and $\mapsto$ specifies an image. $\simeq$ means that the indicated spaces have the same mathematical structure. $\Rightarrow$ means implies. $\neg$ negates a statement.

**Calculus.** $d$ takes a differential, $\partial$ a derivative holding the other coordinates fixed and $\nabla$ includes transport of the basis. A dot takes one time derivative. Two dots take two derivatives. For the cosmic scale factor $a$, $\ddot a$ is its second derivative in proper time. A prime $^\prime$ denotes differentiation with respect to the stated variable. $\Delta$ is a finite difference. $\delta$ in a variation means first-order change. $\sum$ adds indexed terms. $\int$ takes a continuous sum. For a fixed power $n_{\rm order}$, $O(x_{\rm scalar}^{n_{\rm order}})$ limits magnitude by a constant times $|x_{\rm scalar}|^{n_{\rm order}}$ near the specified limit. $\sim$ between estimates means ratio tending to one.

**Matrices.** $I$ leaves inputs unchanged. The superscript $\mathsf T$ transposes. A dagger $^\dagger$ takes the complex conjugate transpose or operator adjoint. $\operatorname{tr}$ sums diagonal entries. $\det$ is signed volume scaling. $\operatorname{diag}$ lists diagonal entries. For square matrices of equal size the commutator subtracts the reversed product and the anticommutator adds it. The Pauli matrices $X,Y$ exchange two amplitudes. $Y$ also multiplies the new first and second entries by $-\mathrm{i}$ and $\mathrm{i}$. Their commutator and anticommutator are $[X,Y]=XY-YX$ and $\{X,Y\}=XY+YX$. $\delta_{ij}$ is one for equal indices and zero otherwise. $\varepsilon_{ijk}$ is the permutation sign for distinct indices and zero otherwise.

**Tensors.** A tensor represents the same geometric object in different coordinates. Lower and upper indices label components in a basis and its dual. Repeated contracted indices are summed. Spacetime indices cover four directions and spatial ones three. $g^{ab}$ is the inverse metric. $dV$ is physical volume. Component letters $a,b,c,d$ and $\mu,\nu$ run over spacetime. The indices $i,j,k$ run over spatial axes or the finite set of basis states indicated at the sum. An index in a contraction is local to that expression. The upright imaginary unit $\mathrm{i}$ satisfies $\mathrm{i}^2=-1$.

**Curvature.** The Riemann tensor $R_{abcd}$ records how covariant derivatives fail to commute. Contracting it gives Ricci curvature $R_{ab}$. Tracing again gives scalar curvature $R_{\rm scalar}$. $G_{ab}$ is Ricci minus half that scalar times the metric. $T_{ab}$ is stress and energy. An isometry preserves metric distances.

### Quantum operators and domains

**State space.** A Hilbert space is complete in the norm given by its inner product. $|\psi\rangle$ is a vector and $\langle\psi|$ its adjoint. For test states $f$ and $f_{\rm ref}$, $\langle f|f_{\rm ref}\rangle$ is their complex overlap. $\|f\|$ is vector length. An overbar on a number means conjugation. $\operatorname{Re}$ takes the real part. A density operator $\rho_{\rm state}$ is positive with trace one. A mean is the trace of its product with the observable.

**Spectrum.** The spectrum contains those values for which subtracting that multiple of the identity prevents a bounded everywhere-defined inverse. Multiplicity counts independent eigenvectors at a discrete level. A projector is self-adjoint and squares to itself. A spectral projector selects a range of values. $\mathbf{1}_{(0,\infty)}$ selects positive ones. A bounded operator has a uniform bound on output norm divided by input norm. A domain specifies allowed inputs. A self-adjoint operator equals its adjoint including the domain.

**Function spaces.** $L^1$ requires finite integral of absolute value. $L^2$ requires finite integral of squared magnitude. $H^1$ requires square integrability of the field and its first weak derivatives, defined by integration by parts against smooth test functions. In these space names the superscript indicates the integrability exponent on $L$ or the derivative order on $H$. A dense set approximates any vector. An integral kernel is the function specifying the weights in an integral operator. The null space of a map comprises inputs sent to zero.

**Spin algebra.** For a two-component spinor with entries $\psi_1,\psi_2$, the Pauli matrices $X,Y,Z$ or $\sigma_1,\sigma_2,\sigma_3$ send $(\psi_1,\psi_2)$ respectively to $(\psi_2,\psi_1)$, $(-\mathrm{i}\psi_2,\mathrm{i}\psi_1)$ and $(\psi_1,-\psi_2)$. Gamma matrices $\gamma^a$ implement the metric through the Clifford anticommutator. An operator star denotes adjoint. CAR means canonical anticommutation relations for fermions. Fock space collects all particle-number sectors, antisymmetric for fermions and symmetric for bosons.

**Fields.** Smearing means averaging against a smooth test function. A representation realizes algebraic relations by operators. A quasifree state fixes higher correlations by pairings. The Hadamard condition fixes the local singularity structure of a two-point function so geometric subtraction can define finite local averages.

### From geometry to a Dirac field

**Metric and volume.** $M$ is spacetime, $\Sigma$ a spatial slice and $h$ its positive spatial metric. $d\Omega_{\rm sphere}^2$ is the unit two-sphere metric. A tetrad gives four orthonormal axes $e_a$ at each point. The dual coframe consists of one-forms $e^a$ returning the components along these axes. ${n_{\rm normal}}_a$ is a unit normal covector. $dV_h$ is volume computed with $h$.

**Derivative.** The Levi-Civita connection preserves the metric and has zero torsion. $\omega_{\mu ab}$ records rotation of local axes along coordinate direction $\mu$. The spin connection is its action on spinors. The Dirac operator contracts the covariant derivative with gamma matrices. Its first-order equation propagates initial spinor data. The Dirac adjoint $\bar\psi$ multiplies the conjugate transpose of $\psi$ by the time gamma matrix.

**Field algebra.** A $C^*$ algebra is a complete normed complex algebra with an adjoint satisfying $\|B_{\rm obs}^*B_{\rm obs}\|=\|B_{\rm obs}\|^2$ for every observable or algebra element $B_{\rm obs}$. A conserved current has vanishing covariant divergence. Integrating the Dirac current through a Cauchy slice gives a conserved norm. $c_{\rm fermion}(f)$ removes a fermion in a test state $f$ in a particle realization. Its adjoint adds one. Their anticommutator with matching labels is the identity for normalized modes. For orthogonal modes it vanishes. Chirality is the eigenvalue of the handedness matrix $\gamma_5$ in four dimensions.

**Symmetry and locality.** A unitary intertwiner carries one representation to another while respecting each operator. A vacuum is invariant under the specified symmetries and has the required energy property where this exists. Local observables commute at spacelike separation. Anticommutation applies to odd fermionic fields. A change of frame must transform all tensor indices consistently for a law to be covariant.

**Input and evidence.** A postulate is an assumption. A deduction is a consequence established under the stated assumptions. A numerical check tests a finite list of evaluations. It cannot establish an assertion over every possible state or spacetime.

### Predictions, readings and records

**Source, pointer and memory.** A source is the system being measured. A pointer is a second system whose readable value becomes correlated with it. A record is a physical memory state that can later be distinguished from other such states. A branch is a component of the joint state associated with a specified alternative.

**Born rule.** A label $s$ names a possible reading. A positive operator $E_s$ describes its test and the sum of all tests equals the identity. With state $\rho_{\rm state}$ the probability is $p_s=\operatorname{tr}(\rho_{\rm state}E_s)$. For a pure state in a measurement basis this is the squared magnitude of the corresponding amplitude. A trace adds the diagonal entries of a matrix.

**Instrument and conditioning.** A measurement instrument gives an unnormalized output state for each reading. Its trace is the probability. Divide by that probability when positive to predict what happens next among trials with that reading. Summing the unnormalized outputs predicts a trial when the result is ignored. A projective measurement uses mutually perpendicular projections.

**Outcome selection.** This phrase asks what accounts for a single recorded alternative in an individual trial when several have positive probability. Assigning probabilities and conditioning on a known result leave this question open. An 80 percent probability predicts a long-run fraction under independent repetition. It does not identify the next reading.

**Decoherence and collapse.** Losing access to phase information can suppress observable interference. This is decoherence. A collapse postulate goes further and randomly retains one component. Undoing the dynamics of every system that stored a copy could distinguish ideal reversible storage from an actual loss of components under the proposed rule.

**Scope of the theory.** Nonlinear means adding two solutions need not yield a solution. A universal nonlinear theory here would include gravity's own effects on geometry and its interactions with matter beyond weak waves and special symmetries. A fundamental derivation would obtain a law of records from underlying dynamics without assuming that same law.

### A wave as a measuring device

**Gravitational tide.** A wave changes the separation of nearby falling objects. A quadrupole records how mass is spread differently along different axes after the direction-independent part is removed. A polarization is one independent pattern of wave distortion. Transverse means perpendicular to motion. Traceless means its diagonal changes sum to zero. TT combines both requirements.

**Oscillator.** A single mode of angular frequency $\omega_0$ behaves as an oscillator. $t_{\rm mode}$ is elapsed time times that frequency. One quantum has energy $\hbar\omega_0$. Occupation counts these excitations. Displacement shifts the center of an oscillator state in its position and momentum plane. A closed path can restore the wave and still leave a phase on the devices.

**Signs.** The source and the pointer each have two possible signs. The matrices $X,Y,Z$ are three spin measurements with outcomes $+1,-1$. $Z$ distinguishes the two reference states. $X$ compares equal sums and differences. $Y$ tests a relative quarter-turn. A negative sign in front of $Y$ exchanges those two outcome labels.

**Coupling.** $g_{\rm source}$ couples the source to the wave and $g_{\rm pointer}$ couples the pointer to it. A full circuit generates a two-body phase with angle $\theta=4\pi g_{\rm source}\,g_{\rm pointer}$. $m_{\rm read}=\sin(2\theta)$ measures the difference between plus-reading probabilities for two definite inputs. $v_{\rm keep}$ measures how much of the input interference remains after ignoring the reading. For the ideal one-mode apparatus their squared values sum to one.

**Reversal.** $r_{\rm keep}$ is the probability that no random projection of the memory occurs. If the two ideal reading weights are 0.8 and 0.2, a certain projection followed by perfect reversal gives return probability $0.8^2+0.2^2=0.68$. This calculation distinguishes loss of phase from merely leaving a copy somewhere.

### Energy, distance and frequency

**Exchange.** The gap is the energy difference between two matter levels. The full coupling allows both matter and wave excitation numbers to change together. The rotating-wave approximation keeps only processes conserving their sum. Truncation keeps finitely many oscillator states. Comparing larger truncations tests convergence. The interaction energy is the part of the total stored in the coupling.

**Spectrum.** The spectral density $J_{\rm spec}(\omega)$ weights squared coupling per interval of angular frequency $\omega$. A cutoff $\Lambda_{\rm cut}$ limits the frequencies included. A form factor suppresses response to wavelengths shorter than the size of the object. A continuum has a continuous range of frequencies. The loss exponent $\chi_{\rm loss}$ leaves visibility $\exp(-\chi_{\rm loss})$. A falling exponent allows interference to recover.

**Distance.** $d_{\rm sep}$ is separation. $x_{\rm sep}=\omega d_{\rm sep}$ measures separation as a phase in units with light speed one. $\mu_{\rm dir}$ is the cosine of the angle between wave direction and separation. $B_{\rm corr}$ is the normalized angular average describing how similarly the devices respond. A negative value can protect matching changes better than opposite ones.

**Pulse.** A Gaussian is a smooth bell shape. $T_{\rm pulse}$ is its width and $A_{\rm pulse}$ its peak. With a fixed target phase, calibration adjusts the peak for each width. The displacement parameter $d_{\rm noise}$ measures residual information in the wave. Here the wrong-label probability is $(1-\exp(-4d_{\rm noise}))/2$. Infinite tails mean the mathematical pulse is never exactly zero at finite time.

**Scaling.** The large-width error decreases as the inverse fifth power of width in the specified calibration. The radiated energy decreases as the inverse sixth power. These are limiting laws. A logarithmic axis gives equal distances to equal ratios. Work measures energy exchanged with the external controller.

### Gravity and operator conventions

**Curvature.** $X_{\rm lab}^i$ is component $i$ of displacement $\mathbf X_{\rm lab}$ in freely falling laboratory coordinates. ${h_{\rm wave}}^{\rm TT}_{ij}$ is the small radiative change of the metric. $E_{ij}=R_{0i0j}$ converts displacement to relative acceleration with a minus sign. $\mathcal Q^{ij}$ is the trace-free mass quadrupole of mass density $\rho_m$. $m_{\rm body}$ is a test mass. ${\xi_{\rm gauge}}_a$ generates a small coordinate change. A gauge-invariant linear tide is unchanged by this change of description. Raising the first spatial index of the tidal tensor with the Euclidean metric gives $E^i{}_j$.

**Modes.** $\mathbf k$ labels wave vector and $\omega=|\mathbf k|$ frequency. ${\lambda_{\rm pol}}$ on a mode labels polarization. $f_j$ weights modes for coupling $j$. $\varphi(f)$ is the sum of removal and addition operators. $d\Gamma(\omega)$ sums one-particle energies in each particle sector. $H_{\rm matter}$ acts on matter alone and $H_{\rm field}$ is free field energy. $F_j$ are matter coupling operators. The Dirac delta distribution $\delta_{\rm Dirac}$ selects the frequency in a spectral integral.

**Domain and stability.** $\operatorname{Dom}(H_{\rm energy})$ consists of allowed inputs of the Hamiltonian. A relative bound controls a perturbation by a multiple of the free energy operator norm plus a multiple of vector norm. An arbitrarily small coefficient is denoted by $\epsilon$ and the remaining bound by $C_\epsilon$. The Kato-Rellich criterion gives self-adjointness for a symmetric perturbation with relative bound below one. $\overline{W_{\rm poly}}$ is the closure obtained by including limits in the graph of the operator. $\to$ denotes convergence.

**Particle description.** ${M_{\rm obs}}_{ij}$ are entries of a one-particle observable. $\widehat M_{\rm obs}$ denotes the sum over particles written with fermionic creation and annihilation operators $c_{{\rm fermion},i}^\dagger,c_{{\rm fermion},i}$. $b,b^\dagger$ lower and raise bosonic occupation. $F$ combines the two device forces, with value ${q_{\rm force}}$ in a particular sign combination. $D_{\rm disp}({\alpha_{\rm disp}})$ displaces the field by complex amplitude ${\alpha_{\rm disp}}$. Its squared magnitude gives the occupation in that coherent state.

### Readout, pulse and reversal

**Instrument.** $U_{\rm gate}$ is the joint gate. $K_s$ maps the source amplitude to the component for reading $s$. The effect $E_s=K_s^\dagger K_s$ gives its probabilities. $z_{\rm mean}$ in the single-mode calculation denotes mean source sign and $z_{\rm mean,+}$ the mean conditioned on plus. $p_+$ and $p_-=1-p_+$ are the probabilities of positive and negative readings. $R_{\rm memory}$ names the memory subsystem. $|r_s\rangle$ is its stored state. $\Omega_{\rm copy}$ is the frequency of the copy operation.

**Continuum pulse.** $f_{\rm control}(t)$ is applied force and $\widetilde f_{\rm control}$ is its Fourier transform using positive exponential phase. $q_{\rm force}$ labels eigenvalues of the collective force. ${\Phi_{\rm pulse}}$ is its accumulated phase coefficient. ${\xi_{\rm noise}}$ is a random phase of variance $2d_{\rm noise}$ in the equivalent averaged description. $z_{\rm sign}$ is a definite input sign. $a_{\rm plus},a_{\rm minus}$ are the two complex input weights. $q_{\rm ref}$ labels a second eigenvalue of the same force operator. $C_{\rm spec}$ is spectral strength. $p_{\rm width}=T_{\rm pulse}^2/(1+T_{\rm pulse}^2)$ and $P_{\rm width}$ is the cubic calibration polynomial.

**Error.** $\mathcal I_s$ is the output operation for record $s$. $\epsilon_{\rm error}$ is the wrong-sign chance and $c_{\rm phase}$ controls surviving off-diagonal amplitudes for each sign. $\delta_{\rm angle}$ measures deviation from the target phase. $m_{\rm window}$ counts pulse widths to a truncation boundary. The trace norm sums singular values. Trace distance is half the trace norm of a state difference.

**Projection model.** $P_s$ projects onto memory label $s$, $\lambda_{\rm jump}$ is the event rate, $\tau_{\rm hold}$ the storage duration and $\mathcal D_{\rm record}$ the operation summing over retained diagonal blocks. The no-event probability is $\exp(-\lambda_{\rm jump}\tau_{\rm hold})$. ${U_{\rm record}}$ describes interaction and copying. $P_{\rm return}$ gives the probability of recovering the prepared input after undoing ${U_{\rm record}}$.

### Limits and interaction terms

**Memory.** $x_{\rm time}$ is time multiplied by the cutoff frequency. $J_{\rm spec}$ here includes exponential suppression. A memoryless constant-rate comparison loses the same fraction in each equal interval. A negative derivative of the loss exponent in the field calculation permits renewed contrast. It does not imply negative probability.

**Transitions.** $|\mathrm{excited}\rangle,|\mathrm{ground}\rangle$ are upper and lower matter states. $P_g$ is the ground-state probability. $P_g^{\rm RW}$ is its rotating-wave approximation, which omits simultaneous excitation or de-excitation of both systems. $g_{\rm link}$ is the transition coupling. $N_{\rm cut}$ counts retained levels. $\psi_{\rm cut}$ is the truncated wave. ${n_{\rm level}}!$ is the product of positive integers through ${n_{\rm level}}$, with $0!=1$. The bound controls leakage at the upper edge.

**Angular average.** $\mathbf n$ is propagation direction. The spatial projector $P_{\rm plane}$ removes its longitudinal part. $D_{\rm shape}$ here specifies the shape of the quadrupole. $W_{\rm dir}$ is the resulting directional weight. $w$ averages it over azimuth $\phi_{\rm azimuth}$. The normalized collective eigenvalues $1\pm B_{\rm corr}$ determine which pair retains more contrast. $n_z$ is the component along the separation axis. $V_\pm$ gives the contrast for equal or opposite charge differences.

**Response.** $z_{\rm freq}$ is a positive imaginary-axis frequency parameter. $K_{\rm response}$ is the truncated response. ${\sigma_{\rm switch}}$ is the Gaussian switching width and $y_{\rm cut}=\Lambda_{\rm cut}{\sigma_{\rm switch}}$. Local subtraction removes powers of the cutoff multiplying terms depending only on fields and derivatives at the same point. It leaves finite coefficients to be fixed by physical conditions.

**Gravity action.** $S_{\rm mat}$ is the matter action and $\kappa_{\rm gravity}^2=32\pi G$ in this normalization. $c_j$ weight higher curvature terms. $L_{\rm loop},I_{\rm lines},V_{\rm vertices}$ count independent momentum loops, internal propagators and interaction vertices of a connected graph.

**Stability.** $H_{\rm base}$ is the reference Hamiltonian, which can already include linear couplings. $q_0$ is its energy form with lower bound $b_{\rm bound}$. $L_{\rm closed}$ is the closure of the polynomial interaction $W_{\rm poly}$. $\eta_{\rm stable}$ weights its positive squared norm in the modified form. Completing the square bounds the resulting energy below. This adds a physical interaction.

### What is being checked

**Provenance.** This records where ideas, inputs and calculations came from. A primary source records the original statement. A reconstruction supplies assumptions needed to make a claim precise. AI means artificial intelligence. Independent numerical evaluation uses a separate calculation of the same equations. Peer review means scrutiny by other researchers. Experimental confirmation requires comparison with physical observations.

**Versions and files.** Git keeps project history. A clone is a new working copy. A commit records one revision. A branch such as main names a line of revisions. A repository includes files and their history. A checkout contains the files of one revision. The root is its top folder. A directory is a folder. A ZIP combines files in a compressed archive. A manifest lists its contents and properties. JSON is a text format storing names and values.

**Comparing bytes.** A byte stores eight binary digits. SHA-256 computes a 256-bit digest, a fingerprint for checking file contents. Hexadecimal prints four bits per character. LF means a line feed. CRLF means a carriage return followed by a line feed. The normalized hash here uses LF for either ending. A changed last decimal digit can change the digest and still pass a numerical tolerance. A digest does not establish mathematical truth or authorship.

**Editions and graphics.** Markdown is plain text with headings and links. TeX is a typesetting system. LaTeX supplies higher-level commands, and pdfLaTeX makes a fixed-layout PDF. TikZ draws figures from geometric instructions. PNG stores pixels. A vector drawing stores paths and labels. Poppler reads or renders PDF pages. A citation key identifies a source. Page references in the scientific text use the printed section numbers after the definitions.

**Reproduction.** A driver launches calculations. An implementation is one program expressing a method. A reference table supplies saved comparison values. A numerical grid lists the inputs. A separate high-precision reference uses more digits than the programs. Absolute error is the magnitude of a difference. Precision is the number of digits retained, while accuracy concerns agreement with the target. A symbolic check manipulates equations. A numerical check evaluates particular cases.

**Tools.** A dependency is a required library or program. pip installs Python packages. A version following a double equals sign fixes a release. mpmath evaluates numbers with adjustable precision. SymPy manipulates formulas. ReportLab produces PDFs, pypdf reads them, and a build cache stores reusable local products. A command-line flag selects an option. A zero exit status normally indicates success. A test can succeed while the scientific assumptions still need scrutiny.

### Data files and shell commands

**Files and commands.** A repository is the project and its history. The root is its top folder. A path gives a file's location. A slash separates folders, a dot means here and two dots mean the parent. A source file contains the instructions for a program. A build prepares a runnable program. A runtime executes it.

**Tables and tests.** CSV means comma-separated values. A headerless file starts with data. Column 1 identifies the example. Column 2 is k, its row number starting at zero. Together these keys identify one case. Columns 3 through 7 are numbers. The reference is the saved calculation. A comparison checks a separate new run.

**Precision.** The grid is the list of inputs. Finite numbers exclude infinity and undefined results. The absolute error is the magnitude of the difference. A tolerance is the largest accepted error. In a number, e-10 means multiply by 10^(-10). Rounding can leave a tiny nonzero residual where a formula gives zero.

**PowerShell.** A shell runs typed commands. Set-Location changes the current folder. A name starting with $ holds a value. $out is the practice folder and $PWD is the current location. A pipe sends results to another command. Quotes group text. New-Item creates a directory and Out-Null hides routine output. The ampersand runs a named program.

**Reading results.** Get-Content reads lines. Select-Object -Index picks lines by zero-based number. Python is the language used to compare files. PASS means the specified comparison succeeded. A PDF is a fixed-layout document. The example label E followed by digits is its number.

### Python

**Python and its tools.** CPython is the standard interpreter for Python code. The -m option runs a module, a named unit of code. py_compile translates source to bytecode, instructions for the interpreter. An assertion stops a failed check. The -O option can disable it. Set-Content writes plain text and ASCII specifies a basic character encoding.

**Figures.** TeX typesets formulas. LaTeX is a collection of TeX commands. TikZ draws from coordinates. pdfLaTeX produces a PDF. Disabling shell escape prevents the drawing from running external commands. Resolve-Path finds a full path. Push-Location saves the old folder and Pop-Location restores it. finally runs even after an error. mpmath computes with adjustable precision.

### Rust

**Rust and Cargo.** Rust is a compiled programming language. Cargo manages a package of Rust code called a crate. The manifest Cargo.toml names the program and its dependencies. Cargo.lock records exact package versions. rustfmt checks layout with cargo fmt --check.

**Build options.** A test checks a stated property. The --locked option forbids changing the lock file and --offline avoids network access. A release build optimizes the compiled executable. The target directory holds generated files. CARGO_TARGET_DIR can override its location. Set-Content writes text and ASCII is a basic character encoding.

### C

**Windows and Linux.** C17 is the 2017 revision of the C language. WSL2 runs a Linux kernel on Windows. Ubuntu is the Linux distribution used here. Bash is its command shell. pwd prints the current folder. PATH lists places to look for programs. A variable such as cc stores a name and $cc retrieves it. An executable file passes the -x test.

**Compiler and tests.** Clang translates C to machine instructions using LLVM compiler tools. LD_LIBRARY_PATH locates shared code. CMake reads CMakeLists.txt, takes sources from -S and creates build files under -B. A -D argument sets an option. Release enables optimization. CTest runs the registered test. The > sign writes output to a file. sed prints the requested lines, counting from one.

### Wolfram

**Wolfram Language.** WolframScript is a command-line program. Its kernel evaluates formulas in the script named after -file. Global symbols are names assigned in that session. Starting a separate process isolates those names. A license enables the installed kernel.

**Locations and errors.** Resolve-Path gives the complete location of the source. Push-Location saves the current folder and changes to the output folder. Pop-Location restores it. A finally block runs even after failure. $LASTEXITCODE stores the last program's status. The -ne comparison means unequal, and throw stops on a reported error.

### Maple

**Maple.** The worksheet is the page where Maple accepts formulas. Its kernel evaluates them. Maple Input is the plain text command format. An execution group is a set of lines evaluated together. A name assigned earlier can change a symbolic calculation, so use a fresh worksheet.

**Directory and input.** PowerShell's -f inserts a value at {0}. Replace changes the path separators to forward slashes. currentdir sets Maple's folder. The := operator assigns a value to a name. destination names the file to be written. read evaluates the indicated source file. A final colon suppresses display of a command's ordinary result.

### Matlab

**MATLAB.** MATLAB is a language and environment for numerical arrays. A function is a named calculation. Its filename stem is the name before .m. An argument is the value supplied in parentheses. Here it is the path of the new table. A license enables the installed software.

**Batch mode.** The -batch option runs the function without an interactive desktop and then exits. Single quotes mark the output filename inside the command. The function checks the shape, meaning the number of rows and columns, and rejects nonfinite entries. The outer double quotes let PowerShell substitute the practice folder.

## Main text

**31 December 2026** · [Graduate manuscript](tidal-technical.md) · [Student manuscript](tidal-guide.md) · [Examples](../../examples/TIDAL.md) · [Comparison](../../examples/tidal-comparison.txt) · [Manifest](manifest.json)

## Purpose and status

The request was to revisit fundamental quantum gravity, interactions and gravitational measurement after the [scalar clock edition at commit 7022a93](https://github.com/once-ere/gemini-nogo/tree/7022a93b203b4a69050ae248308a7f6f10a18298). OpenAI Codex prepared the derivations, proposed detector, extensions, texts, figures and implementations in this repository. The analysis is theoretical. There are no observational data, no independent peer review and no claim of discovery priority. All six implementations come from one project and can share modeling errors.

**Changes of assumptions.** The previous edition evolved a classical metric and imposed a constant dephasing rate in a material clock variable. It preserved stress for a special symmetry. Section 07 proves an obstruction to a fixed nonidentity channel preserving all Hamiltonian expectations on an isolated finite system. Here we use proper time in a local laboratory, quantize the weak propagating field, give the apparatus its own quadrupole, and obtain a reduced channel from joint dynamics. We use independent radiative initial data. These choices do not impose the earlier strong Mach postulate, continue the prior cosmological solution or establish exceptions to other no-go theorems.

**Where the conclusions apply.** Sections 02–17 treat the radiative sector with specified spatial and temporal response. The fixed Hamiltonians of section 03 need no upper bound on the number of gravitons. Section 18 adds a class of nonlinear interactions with stabilizers. Section 19 compares the unitary protocol with a separately postulated random event at a physical memory. The latter law assigns one result at an event. It does not explain its own rate, the Born weights or the choice of record observable. No universal, generally covariant law of reduction has been inferred. No gravitational measurement has been performed.

## Claim and source map

The graduate bibliography on pages 21–22 gives titles, authors and the citation keys used in both books. The external sources establish background and methods. All parameter values, plots, numerical tables and quantitative tests of this protocol are calculated in this project.

| Graduate sections | Basis in the literature | Work performed here |
|---|---|---|
| 02, 11 | [Perche, Ragula and Martín-Martínez](https://arxiv.org/abs/2210.14921) on the TT projector and curvature coupling. [Parikh, Wilczek and Zahariade](https://arxiv.org/abs/2010.08208) on quantum detectors. [Donnelly and Giddings](https://arxiv.org/abs/1607.01025) on gravitational observables. | Expand the local tidal potential, choose oriented quadrupoles, contract the projector and average over propagation direction. Exclude residual static forces by assumption. |
| 03, 18 | [Falconi](https://arxiv.org/abs/1405.6570) on Fock space operators and [Sebestyén and Tarcsay](https://arxiv.org/abs/2505.09588) on representation of forms. | Apply annihilation bounds and Kato–Rellich to regular profiles. Construct a lower-bounded closed form for a symmetric polynomial plus a positive stabilizer. Its coefficient is an extra input. |
| 04–07, 14–17 | [Wineland and colleagues](https://arxiv.org/abs/quant-ph/0212079) on geometric phases and [Ozawa](https://arxiv.org/abs/1505.01083) on indirect measurement. | Encode the fermion pair, derive the pointer and memory actions, prove the compact-pulse obstruction and evaluate the common Gaussian pulse. Compute conditional states, error, disturbance, work and asymptotic laws. |
| 08–10 | [Nacke and colleagues](https://arxiv.org/abs/2303.18213) on super-Ohmic dephasing. | Choose an exponential response to test recovery. Solve a distinct noncommuting Rabi interaction in its parity chain. Derive an analytic truncation bound and check the total energy. |
| 12–13 | [Donoghue](https://arxiv.org/abs/gr-qc/9405057) on gravitational effective field theory and [Bern and colleagues](https://arxiv.org/abs/1507.06118) on the two-loop problem. | Separate device bandwidth dependence from graviton loop effects. Exhibit the freedom to change a curvature-cubed term while preserving the leading free radiative dynamics. This shows why these data cannot determine a fundamental theory. |
| 19 | [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470) on dynamical reduction. | Propose projections on a specified memory during storage. Compare full reversal with and without an event. The projection scheme is distinct from spatial localization and can be imitated by loss of environmental control. |

## Recorded local builds

Each numbered example owns all six implementations and its plotting code. Each CSV has two integer keys followed by five numerical values. The six programs in each folder compute these numbers without reading another implementation's answers. Curves join computed samples. There are no fitted data or random seeds.

| Environment on the development computer | Execution |
|---|---|
| Windows CPython 3.14.5 | Seven standard-library numerical programs, seven plot generators and a separate 60-digit mpmath 1.3.0 comparison. |
| Windows Cargo 1.100.1 | Seven separate packages, each with Cargo.toml, Cargo.lock and src/main.rs. Formatting checks, locked offline tests and release builds followed by execution. |
| Ubuntu 24.04 on WSL2 | Seven C17 CMake projects. CMake 3.28.3 and Ubuntu Clang 20.1.2, warnings as errors, seven passing CTest runs and execution of the Linux binaries. |
| WolframScript | Seven .wls files run through the Windows WolframScript executable using kernel 15.0.1. |
| Maple 2025.1, build 1932578 | All seven .mpl files executed through cmaple.exe and again in the requested maplew.exe desktop worksheet. The two interfaces produced byte-identical files for each example before normalization. |
| MATLAB R2025b, 25.2.0.2998904 | Seven functions run in batch in the requested Windows installation. |
| MiKTeX 26.5 and Poppler 26.11.0 | pdfLaTeX with shell escape disabled. Compiled both volumes, rendered each page for visual inspection and checked the link targets and number of pages. |

During development a reserved identifier interrupted a Maple calculation. A MATLAB format omitted a column. Both were corrected, the affected environments were rerun and the published outputs were checked for complete dimensions and numerical agreement. A correlation axis was extended to include its negative minimum.

### Verify the supplied tables

Use Python 3.10 or newer from the repository root or from the extracted ZIP. The packaging check additionally requires Poppler's pdfinfo.

```sh
python -m pip install -r tools/tidal/requirements.txt
python tools/tidal/check.py
python tools/tidal/package.py --verify
```

The [checker](../../tools/tidal/check.py) recomputes 229 rows of five reference numbers and compares all six sets. It rejects nonfinite values, incorrect row keys, missing folders, shape mismatches and absolute errors above 1e-10. The [stored report](../../examples/tidal-comparison.txt) shows 1,374 rows and 6,870 real values, with maximum absolute difference 4.941e-13. These are absolute errors, including for entries close to zero. Sixty digits is the working precision of the reference. It is not the precision of the CSV files.

| Case | Independent verification |
|---|---|
| [17](../../examples/17-mode/) | Integrate the rotating force and the time-ordered commutator. Check field and interaction energies cancel throughout. |
| [18](../../examples/18-instrument/) | Project complex pointer amplitudes and verify completeness and disturbance. The [extra verification](../../examples/18-instrument/code/python/reversal.py) constructs the copy, record dephasing and inverse as eight-state matrices at 33 couplings and three event probabilities. |
| [19](../../examples/19-memory/) | Differentiate the angular form of the exponent and compare selected times with panel quadrature over the spectral density. |
| [20](../../examples/20-exchange/) | Solve by independent real symmetric diagonalization of 32 and 40 states. Verify norm and total energy to 1e-50 and agreement between truncations to 1e-23 at the sample points. Compare the two-state approximation to a matrix exponential. The analytic state-norm bound is independent of this comparison. |
| [21](../../examples/21-distance/) | Contract the transverse traceless projector in Cartesian components. Integrate its azimuthal average times the direction-dependent phase. Check positivity of the correlation matrix. |
| [22](../../examples/22-cutoff/) | Integrate the response before subtraction and integrate both pulse spectra, independently of the elementary antiderivatives. |
| [23](../../examples/23-pulse/) | Verify the sine transform, integrate the ordered time kernel, then integrate noise and energy over frequency. At widths 0.5, 2 and 8 directly average the complex projected amplitudes for both labels, including conditional off-diagonal entries. |

### Repeat all six implementations

The [Windows driver](../../tools/tidal/run.py) contains the executable paths. It uses WolframScript and Maple under C:\Program Files and MATLAB under D:\Program Files. Licenses, the third-party runtimes and a working Ubuntu-24.04 WSL2 distribution are external dependencies. The [Ubuntu driver](../../tools/tidal/build-c.sh) uses the project's staged Clang if present or an installed Clang. The [earlier setup notes](https://github.com/once-ere/gemini-nogo/blob/701cc6ab2fba1896380f711f2c9290f88cb4e5d1/docs/echo/PROVENANCE.md) describe the staging.

```powershell
python tools/tidal/run.py python rust c wolfram maple matlab
python tools/tidal/run.py worksheet
```

In Maple execute the single input group in the opened TidalExamples.mw worksheet. It reads each .mpl source separately and produces seven desktop tables under the local build directory. Only after successful execution, collect the fresh results with

```powershell
python tools/tidal/check.py --collect
```

Collection compares desktop and command-line Maple byte for byte and validates all languages before replacing the published CSVs and comparison report. Machine-specific absolute worksheet paths are generated locally and excluded from the distribution. Individual READMEs also give isolated commands.

### Regenerate the figures and books

```sh
python tools/tidal/publish.py --pdf --figures
python tools/tidal/package.py
python tools/tidal/package.py --verify
```

The [publisher](../../tools/tidal/publish.py) calls the [shared renderer](../../tools/edition.py). Each example's code/python/plot.py recreates its TikZ art and standalone wrapper. Both TeX books embed their complete drawings. The Markdown previews use Poppler PNG renders. Standalone builds require pdfLaTeX with Latin Modern, AMS packages, TikZ and hyperref. Each recompilation can change PDF metadata.

The [packager](../../tools/tidal/package.py) checks book synchronization, page counts, reference keys, PDF targets, relative links and archive members. The [manifest](manifest.json) records normalized LF text and exact binary hashes, excluding itself and the enclosing ZIP. The archive contains the material needed to run the checks without the earlier books. The absolute links to background literature and prior revisions require network access.
