# Source record and laboratory procedure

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

### Clocks, interference and energy

**Physical time.** A scalar field gives a number at each event. Here ${\phi_{\rm clock}}$ obeys a wave equation. Its rescaled value ${\tau_{\rm clock}}$ labels spatial slices and $u_{\rm clock}$ is the elapsed reading between two slices. $B_{\rm obs}$ denotes an arbitrary field observable. A usable clock increases along future motion. $\gamma_{\rm loss}$ is the rate of phase loss per unit reading. A zero rate removes the extra effect.

**Flavor and contrast.** $A$ and $B$ are internal states of equal mass. $q_{\rm flavor}=Z/2$ assigns charges $+1/2,-1/2$. A random phase rotation changes the relative angle of the two wave amplitudes. Dephasing reduces their average interference without changing their individual probabilities in this basis. The remaining contrast is $V=\exp(-\gamma_{\rm loss}u_{\rm clock})$.

**Detection.** At analyzer angle ${\delta_{\rm scan}}$ a positive reading has probability $P({\delta_{\rm scan}})=(1+V\cos{\delta_{\rm scan}})/2$. The highest and lowest values are $P_{\rm high}$ and $P_{\rm low}$. Purity is the sum of squared eigenvalues of the state. It ranges from one half to one for these two alternatives.

**Pairs.** A two-letter label gives the flavor in the left packet followed by that in the right. Matching compares AA with BB. Opposite compares AB with BA. The first pair differs in total charge by two, the second by zero. A shared rotation preserves interference in the second pair. Negativity, a measure of entanglement, sums the absolute negative eigenvalues after transposing only one member's matrix indices.

**Energy test.** $I$ leaves the components unchanged. The Pauli matrix $X$ exchanges them and $Z$ changes the second sign. $\epsilon_{\rm mix}$ is the energy coefficient of $X$ and $E_{\rm mean}$ is mean energy. If the extra phase law changes energy, the model needs a corresponding source or sink.

### Radiation and expansion

**Occupations.** $k_{\rm mom}$ is the magnitude of momentum in coordinates carried by expansion. $T_{\rm warm}$ is the warmer temperature scale in energy units. $x_{\rm mom}=k_{\rm mom}/T_{\rm warm}$. The mean occupations $n_+,n_-$ give probabilities of filling the warmer and cooler fermion modes. Their sum contributes energy and their difference contributes interference in the flavor basis.

**Expansion.** The scale factor $a$ is size relative to the initial size. $H=\dot a/a$ is fractional expansion per unit proper time. $L_{\rm clock}$ sets time and length units. $y_{\rm time}=t/L_{\rm clock}$ and $h_{\rm rate}=L_{\rm clock} H$ are numerical time and expansion rate. $z_{\rm inv}=1/a$ runs toward zero in the infinite future.

**Contributions.** $s_{\rm clock}$ sets the clock speed and $r_{\rm rad}$ measures radiation. The source $D_{\rm source}=s_{\rm clock}^2/a^6+r_{\rm rad}/a^4$ gives classical rate ${h_{\rm classical}}=\sqrt{D_{\rm source}}$. The clock speed per unit scaled time is $s_{\rm clock}/a^3$. The finite change in reading over endless proper time is the integral of this decreasing rate.

**Trace anomaly.** The trace is the signed combination of density and pressures obtained by contracting the stress tensor. The massless classical trace can vanish while a quantum curvature correction remains. The coefficient $\alpha_{\rm trace}$ multiplies the fourth power of the expansion rate in this model. Use the solution approaching the classical rate when the correction vanishes. One part per million is a relative change of $10^{-6}$.

**Limits.** ${u_{\rm classical}}$ is elapsed clock time without the correction. The factor $F_{\rm corr}$ modifies its integrand. On the visibility plot the arrow $\to$ leads from a radiation coefficient to the contrast approached at late times. The inverse hyperbolic sine $\operatorname{arsinh}(x_{\rm scalar})$ equals $\ln(x_{\rm scalar}+\sqrt{1+x_{\rm scalar}^2})$. The integral uses $x_{\rm inv}$ for intermediate inverse scale. Its name does not affect the answer.

### Quantum evolution on clock slices

**Geometry.** ${n_{\rm normal}}_a$ is the future normal to constant clock slices. The lapse ${N_{\rm lapse}}$ measures normal proper time per clock unit. The shift ${N_{\rm shift}}^i$ specifies the tangential change of the spatial coordinates $x_{\rm chart}^i$, where $i=1,2,3$. $\Box_g=\nabla_a\nabla^a$ is the wave operator. $T^{\phi_{\rm clock}}$ is the clock stress tensor. $\lambda_{\rm time}$ is an alternative increasing time parameter.

**State and noise.** $\Psi=(\psi_A,\psi_B)$ is the two-flavor field of mass $m_{\rm fermion}$. $U_{\rm free}$ is its ordinary evolution between slices. The density matrix $\rho_{\rm state}$ stores probabilities on the diagonal and interference amplitudes elsewhere. $\mu_{u_{\rm clock}}$ is a Gaussian probability distribution for phase ${\xi_{\rm phase}}$ of mean zero and variance $2\gamma_{\rm loss}u_{\rm clock}$. $\mathcal D_{u_{\rm clock}}$ averages these rotations.

**Channels.** A quantum channel preserves normalization and positivity even with a separate auxiliary system. A semigroup law says that successive intervals compose by addition. A double commutator gives the infinitesimal loss law. $\rho_{\rm flavor}$ is the two-flavor state after ignoring motion. $v_{\rm interval}$ denotes a second elapsed clock reading.

**Field observables.** $\alpha_{\rm rot}(\xi_{\rm phase})$ is an algebra automorphism, an invertible transformation preserving products and adjoints. $\mathcal E_{u_{\rm clock}}$ averages its action on observables. $\omega_{\rm average}(u_{\rm clock})$ gives their expectations. $Q$ generates the rotations. $N_A,N_B$ count particles and $\bar N_A,\bar N_B$ count antiparticles in the same flavors. $d_{\rm charge}$ is the difference of total charges. The isometry $J_{\rm embed}$ includes one-particle states in Fock space.

**Pairs and causality.** The two packet positions are left and right. A subscript L or R on a rotation or state indicates the corresponding packet. $\Phi$ labels the matching superposition and $\Psi_{\rm pair}$ the opposite superposition. A common random phase produces correlations. A reduced state sums over unseen degrees of freedom. No signaling means controllable choices in one region leave a spacelike separated observer's local statistics unchanged.

### Curvature and energy accounting

**Semiclassical coupling.** The metric is classical and its source includes the expectation of $T^\Psi_{ab}$, the stress tensor of the two-flavor field. The subscript ren denotes a renormalized quantity obtained after subtracting the prescribed singular terms. $b_1,b_2$ weight local curvature variations $I_{ab},J_{ab}$ from scalar curvature squared and Weyl curvature squared. $\Lambda$ is the cosmological constant. The Bianchi identity forces the gravitational side to have zero divergence, so the source must have zero divergence as well. $C_{abcd}$ is the Weyl tensor, the trace-free part of curvature. $\mathbf x$ collects three comoving Cartesian coordinates.

**Radiation.** $\eta$ is conformal time with $dt=a\,d\eta$. The conformal field rescaling removes the homogeneous expansion contribution from the massless equation. The radiation energy density $\rho_{\rm rad}$ scales as inverse size to the fourth power. Its pressure $p_{\rm rad}$ is one third of the density. $\rho$ denotes local energy density.

**Vacuum terms.** $E_{\rm Euler}$ is the Euler curvature combination displayed in section 10. $A_{\rm trace}$ multiplies it in the trace equation. ${\beta_{\rm vac}}=6A_{\rm trace}$ multiplies $H^4$ in the density $\rho_{\rm anomaly}$. Its pressure is $p_{\rm anomaly}$. The prescription for the coefficient of the wave operator applied to scalar curvature fixes a finite subtraction freedom.

**Units.** $g_*=8\pi G/(3L_{\rm clock}^2)$ converts a density in the reference units to the scaled gravity equation. $\alpha_{\rm trace}=g_*{\beta_{\rm vac}}$. The discriminant $1-4\alpha_{\rm trace}D_{\rm source}$ controls the reality of the two algebraic roots. The positive square root continuous at zero correction selects the branch studied here.

**Conservation test.** A fluctuation is a deviation from an expectation. Equality of the mean source does not determine higher correlations or an individual detector reading. The example with mixing deliberately tests a situation where the extra law changes the average energy.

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

**31 December 2026** · [Graduate manuscript](clock-technical.md) · [High school manuscript](clock-guide.md) · [Program index](../../examples/CLOCK.md) · [Numerical report](../../examples/clock-comparison.txt) · [File manifest](manifest.json)

## Research question and status

The user requested one 3+1 description of Einstein gravity, first quantization and second quantization, emphasizing changes to quantum theory. OpenAI Codex prepared the proposal, derivations, expositions, code and plots for this repository. The [tagged dust edition](https://github.com/once-ere/gemini-nogo/tree/1f3465bb76d7b1b24c1b25b1d3037a7d7d9c18fe) used a free quantum probe. This study takes the next step of including the quantum field in the gravitational source. It allows dynamically independent gravitational data and does not impose the earlier strong Mach criterion.

The combination of an energetic scalar clock, a universal phase channel for a chosen doublet, an instantaneous invariant stress prescription and the expanding solution is proposed for investigation. This edition makes no priority claim. No laboratory or astronomical data were used. The calculations have not been independently peer reviewed. All six implementations were prepared in the same project, so shared conceptual errors remain possible.

**Scope.** The metric is classical. The changed quantum rule has a random-unitary representation and can also describe an open system. Its interpretation as fundamental information loss is a postulate. The free field source is insensitive to this phase loss. Changes in the quantum energy distribution do affect the metric and therefore the operational phase history. A general interacting quantum gravity theory, a model of a gravitating measurement apparatus and general existence for the semiclassical metric equations are outside the result.

## Mapping the claims to sources

The reference keys in both books have the same meaning. The graduate edition on pages 17–18 gives the bibliography. Links below identify the external results that informed the work.

| Ingredient | Evidence and decisions | Graduate sections |
|---|---|---|
| Scalar time and phase law | A chosen physical clock solves the classical wave equation. The variance per scalar interval and the choice of global vector flavor generator are proposed inputs. The [bounded semigroup framework](https://link.springer.com/article/10.1007/BF01608499) explains the master equation. Positivity follows directly from averaging rotations. | 02–04 |
| Dirac dynamics | [Benini and Dappiaggi](https://arxiv.org/abs/1505.04298) on free fields and Cauchy evolution. We lift the channel by internal automorphisms and check its one-particle restriction. [Lidar, Chuang and Whaley](https://arxiv.org/abs/quant-ph/9807004) give background on protected subspaces. | 03–06 |
| Stress and conservation | [Zahn](https://arxiv.org/abs/1210.4031) and [Dappiaggi, Hack and Pinamonti](https://arxiv.org/abs/0904.0612) on renormalization. The two fields receive identical subtractions. The invariance and negative control are derived in the text. | 07–08 |
| Radiation and trace | [Gérard and Stoskopf](https://arxiv.org/abs/2108.11955) give conformal transformation rules. [Van Nieuwenhuizen, Nojiri and Odintsov](https://arxiv.org/abs/hep-th/9901119), equation 44, supply the spinor anomaly coefficients. This calculation uses the ordinary free limit, doubles the Dirac coefficient and fixes the net curvature-derivative term. | 09–10 |
| Backreaction | The Friedmann branch, its derivative, the finite clock integral, bounds and monotonicity are derived for this model. The general lifting statement requires a pre-existing semiclassical solution. [Meda, Pinamonti and Siemssen](https://arxiv.org/abs/2007.14665) address a different field in cosmology. | 11–14 |
| Physical limits | [Oppenheim and Reznik](https://arxiv.org/abs/0902.2361) discuss locality and conservation in modified quantum dynamics. [Hu and Verdaguer](https://arxiv.org/abs/gr-qc/0211090) discuss fluctuations beyond mean gravity. Our local-operation test holds for the specified channel on a fixed background. | 14–15 |

## Computation on the development computer

The six tasks are independent. Each language program computes its own five fields for every row. None reads another program's numeric answers. Each plot consumes only its own verified Python CSV. The figures interpolate sample points or draw analytic bounds from those values. No random simulation or fitted curve is used.

| Environment | Recorded local execution |
|---|---|
| Windows CPython 3.14.5 | Standard-library numerical programs and drawing generators. The independent verifier uses mpmath 1.3.0. |
| Windows Cargo 1.100.1 | Six locked offline crates. Formatting, one invariant test per crate, release build and execution. No external Rust dependencies. |
| Ubuntu 24.04 on WSL2 | CMake 3.28.3, Clang 20.1.2, Linux x86-64. Six C17 projects, warnings as errors, six passing CTest runs. |
| WolframScript | Windows Wolfram kernel 15.0.1. Six files evaluated by the installed WolframScript executable. |
| Maple | 2025.1, build 1932578. Executed all six sources with cmaple.exe and again with the requested maplew.exe desktop worksheet. The original files from both interfaces agreed byte for byte before newline normalization. |
| MATLAB | R2025b, version 25.2.0.2998904. Six functions executed via the requested Windows installation in batch. |
| Publication | MiKTeX 26.5 and Poppler 26.11.0. Two passes for each book and six separate figure builds with shell escape disabled. Rendered every book page for visual review. |

### Check the archived tables

Run the following commands at the repository root or from a clean ZIP extraction using Python 3.10 or later. The package test additionally requires Poppler's pdfinfo on the search path.

```sh
python -m pip install -r tools/clock/requirements.txt
python tools/clock/check.py
python tools/clock/package.py --verify
```

The [60-digit calculation](../../tools/clock/check.py) tests the row identities and shapes, rejects nonfinite entries, and compares absolute errors against 1e-10. The 214 cases per implementation give 1,284 rows and 6,420 non-key numbers across six languages. The largest discrepancy in this run was 7.010e-15. The global threshold is intentionally looser to allow machine differences. The recorded per-language maxima refer to the supplied tables.

- **11 and 12.** Integrate three Gaussian moments directly. Diagonalize the one-particle density matrix. Construct four fermion annihilators on all 16 occupations, test signs and anticommutation, recover the charge differences, check positivity of the channel matrix and compute the partial-transpose spectrum.
- **13.** Differentiate the energy from a direct matrix trace. The negative control must lose energy at the predicted rate to pass.
- **14.** Integrate both distributions over the entire positive momentum axis. The plotted interval ends at 12, so summing just the displayed samples would miss the tail.
- **15.** Find the Einstein branch by root solving. Differentiate its energy and Hubble rate. Check the spatial equation and anomalous trace independently to residuals below 1e-50 at all 33 scales.
- **16.** Substitute the inverse hyperbolic sine variable to remove the leading clock weight, integrate with arbitrary precision and check the classical bounds and ordering in radiation. The endpoint is a mathematical limit.

### Repeat the native builds

The [Windows driver](../../tools/clock/run.py) records executable paths. It uses the requested installs under C:\Program Files for WolframScript and Maple, and D:\Program Files for MATLAB. It invokes the [C driver](../../tools/clock/build-c.sh) in Ubuntu-24.04. This computer has the earlier project-local Ubuntu Clang staging under the ignored build directory. A clean build can use a standard Ubuntu Clang installation on the path. The [earlier setup record](https://github.com/once-ere/gemini-nogo/blob/701cc6ab2fba1896380f711f2c9290f88cb4e5d1/docs/echo/PROVENANCE.md) includes details. Proprietary environments, licenses and compilers are external dependencies.

```powershell
python tools/clock/run.py python rust c wolfram maple matlab
python tools/clock/run.py worksheet
```

Execute the generated input group in the opened ClockExamples.mw worksheet. The worksheet loads the six Maple files individually into the evaluation session. The following collection step compares both Maple interfaces and all fresh tables before replacing published results.

```powershell
python tools/clock/check.py --collect
```

Each example also has standalone instructions in its own README. The two fields before the five numbers are the example ID and the zero-based case number. All tables omit headers to keep command-line output identical in structure.

### Rebuild the publications

```sh
python tools/clock/publish.py --pdf --figures
python tools/clock/package.py
python tools/clock/package.py --verify
```

The [publisher](../../tools/clock/publish.py) uses the shared [Markdown renderer](../../tools/edition.py). Drawing commands and the standalone figure wrapper come from each example's code/python/plot.py. The generated TikZ drawings are embedded in both books. The Markdown uses PNG versions. A standalone book needs pdfLaTeX, Latin Modern, AMS packages, TikZ and hyperref. PDF metadata can change when the books are recompiled.

The [packager](../../tools/clock/package.py) checks the page counts, manuscript keys, PDF link targets, package-local links and the complete inventory. It normalizes text line endings to LF before hashing. Binary files retain their exact bytes. The manifest excludes its own hash and the enclosing ZIP. Build outputs containing machine-specific paths, including the Maple worksheet, are regenerated locally.
