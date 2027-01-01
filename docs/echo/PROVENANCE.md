# Source record for the projective-space model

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

### Matter, inertia and symmetry

**Mach's principle.** The weak question is whether matter influences inertial axes. The strong test here asks whether the specified matter data and laws determine inertial geometry uniquely, up to changes of description. The matter data, allowed geometries and equivalence rule are parts of the test. Requiring matter to exist is weaker than proving uniqueness.

**Allowed transformations.** A gauge transformation changes description while preserving physical predictions. A diffeomorphism smoothly relabels points and has a smooth inverse. A Killing vector generates an infinitesimal metric symmetry. A freely falling observer carries nonrotating axes by parallel transport. Frame dragging is an influence of moving matter on these axes.

**Topology.** $\mathbb S^{d_{\rm dim}}$ is a sphere of dimension $d_{\rm dim}$. A covering space represents each point below by one or more points above. A quotient identifies points by a rule. Projective space $\mathbb{RP}^3$ pairs opposite points of $\mathbb S^3$. A compact space admits a finite subcover of any open cover. It can support infinitely many wave patterns.

**Rotations.** $SO(3)$ is the group of proper rotations in three dimensions. $SU(2)$ is its double cover, representable by unit quaternions. A spin structure specifies consistent lifts of oriented frames for spinors. In the projective examples $\epsilon_{\rm spin}=\pm1$ relates antipodal representatives in the chosen frame. The metric alone cannot specify that sign.

**Matter model.** Dust is freely falling matter with negligible pressure. A comoving coordinate stays fixed on a matter trajectory. Homogeneity makes all places equivalent under spatial symmetries. Isotropy makes all directions about a point equivalent. The scale factor $a$ converts fixed spatial coordinates to physical lengths. $H=\dot a/a$ measures fractional expansion per unit proper time.

### What the five theorems test

**Logical scope.** A no-go theorem excludes a possibility under stated assumptions. In $H_{\rm premise}\Rightarrow C_{\rm claim}$ the first symbol collects assumptions and the second is the resulting statement. If one assumption fails, this proof cannot decide that case. Refutation would require all assumptions and a false conclusion.

**Coleman and Mandula.** The Poincaré group combines translations, rotations and changes of inertial velocity in flat spacetime. The scattering matrix or S-matrix maps incoming particles to outgoing ones. Subject to spectrum, regularity and nontrivial scattering assumptions, the theorem separates ordinary continuous spacetime symmetries from internal ones changing particle labels.

**Haag, Lopuszanski and Sohnius.** A graded symmetry has even and odd generators and uses an anticommutator for two odd ones. Supersymmetry permits odd generators connecting bosons and fermions. The theorem classifies these extensions under scattering assumptions. $P_\mu$ generates translations. $Q_\alpha$ is a spinor generator and its bar denotes conjugation. In this bracket $\sigma^\mu$ lists the identity and three Pauli matrices. $\epsilon_{\alpha\beta}$ is the antisymmetric spinor form. $I,J$ as indices number generators. Central charges $Z^{IJ}$ commute with the generators.

**Weinberg and Witten.** Helicity is spin along motion. With the required Lorentz transformation laws and matrix elements, a massless particle of absolute helicity above one half cannot carry the corresponding conserved charge. Above one it cannot carry the stipulated four-momentum through a Lorentz-covariant conserved stress tensor. These are separate tests.

**Nielsen and Ninomiya.** A lattice replaces continuous positions by sites. A regulator controls short distances. Locality, translation symmetry, the relevant reality and chiral conditions and the desired continuum limit constrain how many species occur. Doubling means extra patterns behaving like particles near zeros of the lattice operator.

**Haag.** A unitary identification at a fixed time relates fields by the same reversible change of basis. With the required vacuum, covariance and other field assumptions it can force an apparently interacting field to be free. Finite volume alone guarantees no such identification.

### The expanding space and its light signal

**Size and clocks.** A point on the unit three-sphere is $q$. Its opposite $-q$ represents the same place. The unit projective space has volume $V_0=\pi^2$. Conformal time $\eta$ measures how far light travels on that unit map. Wristwatch time satisfies $dt=a\,d\eta$. A prime as in $a'$ takes the derivative of the scale factor $a$ with respect to $\eta$. A dot differentiates with respect to $t$. The symbol $U$ in the fluid equations is the velocity of a comoving observer.

**Matter.** $\rho_d,\rho_r$ are matter and radiation energy densities. Their pressures are zero and $\rho_r/3$. $M_{\rm dust}$ is total dust mass. $Q_{\rm rad}$ is radiation energy times size. These conserved quantities fix $A_{\rm dust}=4\pi G M_{\rm dust}/(3V_0)$ and $B_{\rm rad}^2=8\pi G Q_{\rm rad}/(3V_0)$. Both length parameters are positive. $C_{\rm size}$ is the square root of their squared sum.

**Light echo.** An echo is light reaching the emitter again at a later event. $\phi_{\rm echo}$ is the inverse tangent of the dust length divided by the radiation length. $\eta_f$ ends the allowed interval and $\eta_*$ gives maximum size $a_*$. $\eta_e,\eta_r$ are the conformal times of emission and reception. $t_e,t_r$ are the corresponding proper times. $d_{\rm echo}$ measures the offset of emission from $\phi_{\rm echo}$.

**Measurements.** $a_{\rm launch}$ is the scale at emission and $a_{\rm return}$ the scale at reception. On $t,\eta$ the corresponding labels are $e,r$. $1+z_{\rm red}=a_{\rm return}/a_{\rm launch}$ compares the wavelengths, and $\Delta t$ measures the travel time. $L_{\rm delay}$ is the delay for zero redshift and $K_{\rm shift}$ is minus the redshift slope against emission time there. A negative redshift means a shorter returning wavelength. A limit at zero size is outside the model.

**Particle energy.** The mass law is a separate physical assumption. ${y_{\rm mass}}$ fixes its strength. $\mu_{\rm mass}=a m_{\rm fermion}$ is the particle mass $m_{\rm fermion}$ in conformal units. A wave with conformal energy $E_n$ has local energy $E_n/a$.

### Spin, return and lattice zeros

**Modes.** $n$ counts spatial levels from zero. The spatial Dirac eigenvalue $\lambda_n$ has magnitude $n+3/2$ with sign fixed by $\epsilon_{\rm spin}$ and whether $n$ is even or odd. $d_n=(n+1)(n+2)$ is the number of independent states with that eigenvalue. Energy $E_n$ is the positive square root of $\lambda_n^2+\mu_{\rm mass}^2$. Changing the gluing sign reverses the spatial eigenvalue and leaves the energy unchanged.

**Return.** $U_n$ advances the pair of amplitudes by the specified interval $s_{\rm interval}$ of conformal time. A circuit takes $\pi$. A lower component of magnitude $0.6$ gives weight $0.36$. $P_{\rm transfer}(n)$ is this squared magnitude for initial vector $(1,0)$. It depends on the basis. It does not count creation of particles.

**Grid.** The four angles $u_{\rm grid}$ label momenta in a flat grid comparison. At a corner each angle is zero or $\pi$. $h_{\rm corner}$ counts the latter choices. Each gives an extra sign reversal to the slope. ${W_{\rm Wilson}}$ is the Wilson mass, twice that count at a corner. It lifts extra zeros of $D_{\rm grid}$ by adding a momentum-dependent scalar to the operator. Each of the four directions has a self-adjoint matrix ${\gamma_{\rm grid}}_\nu$ squaring to the identity. Matrices for distinct directions anticommute.

**Why the grid is finite.** With $N_{\rm modes}$ independent fermion modes each can be empty or occupied. This gives $2^{N_{\rm modes}}$ configurations. Restricting to a finite set of modes is a separate choice from restricting the spatial volume.

### Spinor calculation and representations

**Spatial frame.** $\overline{E_{\rm frame}}_i$ and ${E_{\rm frame}}_i$ denote the unit-map and physical orthonormal axes. The fundamental group $\pi_1\Sigma$ records loops up to continuous deformation and $\mathbb Z_2$ is the two-element group of sign choices. A homomorphism preserves group multiplication. The spin bundle $S_\epsilon$ carries spinors with the stated sign and $D_\epsilon$ differentiates them spatially.

**Conformal rescaling.** $\bar g$ removes the factor $a^2$ from the spacetime metric. $\chi_{\rm spinor}=a^{3/2}\psi$ removes the spatial volume weight from the wavefunction. The positive-energy projection selects the vacuum for the generator $H_\mu$ of conformal evolution. $\mathcal K$ contains the square-integrable pairs of spinors. $c_{\rm fermion}(f)$ is the fermion field smeared against $f$.

**Angular momentum.** ${X_{\rm group}}_i$ are left-invariant differentiations. $C_i=\mathrm{i}\sigma_i$ are spatial Clifford matrices. $l$ is a nonnegative integer and $j=l/2$ gives orbital angular momentum with generators $J_i$. $\mathbf S$ denotes spin one half. The total angular momentum has label $j_{\rm total}=j\pm1/2$ when the indicated representation exists. The alternating symbol fixes orientation. The sign of the central group element restricts parity.

**Mode matrices.** $\boldsymbol\sigma$ collects the three Pauli matrices. $\tau_i$ for $i=1,2,3$ are their copies acting on upper and lower components. $H_n$ is the generator restricted to one level. A zero mass gives complete transfer after one circuit. The same calculation for nonzero mass depends on level. Local field algebra distinguishes a region from its causal complement by the propagation of disturbances. $\not{\nabla}$ contracts the derivative with gamma matrices.

**Finite approximation.** $c_{{\rm fermion},j}$ removes one occupied mode and ${P_{\rm occupied}}_j=c_{{\rm fermion},j}^*c_{{\rm fermion},j}$ projects onto its occupied state. A finite occupation algebra admits a matrix realization. An infinite set of modes requires a separate test of representation equivalence.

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

**31 December 2026** · [Graduate text](echo-technical.md) · [Student text](echo-guide.md) · [Program index](../../examples/README.md) · [Verification](../../examples/comparison.txt)

## Origin and decisions

The request asked for a spacetime with three spacelike and one timelike direction, a Dirac-like quantum field, Mach's principle and an assessment of no-go proofs. OpenAI Codex prepared this proposal, derivations, software, figures and two expositions. It has not undergone independent peer review. This record makes no claim of first discovery or empirical confirmation.

The immediate predecessor is the [preserved audit at 3cbdf93](https://github.com/once-ere/gemini-nogo/tree/3cbdf93c36b78ffdbd1dfdf84602face7bddf445). Its [source history](https://github.com/once-ere/gemini-nogo/blob/3cbdf93c36b78ffdbd1dfdf84602face7bddf445/PROVENANCE.md) distinguishes a reported live Google AI Mode answer from two saved renderings of another answer. Neither response is evidence for the mathematical correctness of this new model. The new equations are specified independently.

| Ingredient | Origin and status | Graduate pages |
|---|---|---|
| Three-dimensional round projective sections, open time and vanishing cosmological constant | Chosen model class. The underlying manifold and its spin structures are known. The causal-curve proof uses the conformal cylinder. | 2 |
| Separately conserved dust and radiation | Standard Friedmann equations. The parametric solution is derived from the oscillator and the constraint. See [Faraoni, Jose and Dussault](https://arxiv.org/abs/2107.12488). | 3, 5 |
| Meaning of Mach's principle | Chosen test of uniqueness and of the empty limit within a fixed sector. Compare [Bičák, Katz and Lynden-Bell](https://arxiv.org/abs/0803.4106) and [Schmid](https://arxiv.org/abs/0806.2085). The homogeneous calculation has no rotating perturbations. | 4 |
| Null return and recovery of the two parameters | Derived from the shortest noncontractible geodesic and the two-fluid solution. The delay and derivative refer to comoving proper time. | 5–6 |
| Mass proportional to the fourth root of radiation density | Phenomenological choice. Exact conformal reduction follows from [Gérard and Stoskopf](https://arxiv.org/abs/2108.11955), sections 2.2, 2.3.7 and 2.4. The state is transported from the static cylinder. | 6–7 |
| Spin spectrum | Independent angular momentum calculation in the stated left frame. Compare the general lens-space formulas of [Boldt and Lauret](https://arxiv.org/abs/1412.2599). | 8, 13 |
| Massless exchange and massive transfer | Consequences of the signed spectrum and the specified block Hamiltonian. No detector probability or creation rate is inferred from a block weight. | 9 |
| Five theorem tests | The named formulations and the exact citations T1–T7 appear on p. 15. E5 is a diagnostic calculation on a separate flat Euclidean momentum torus. | 10–12 |
| Finite-dimensional obstruction | Direct proof using commuting number projections and the CAR. It requires arbitrarily many orthogonal modes. | 12 |

The universal version of the request is untenable. A continuum spinor with the stated CAR obeys a no-go statement proved in this model. Relaxing the Poincaré scattering hypotheses cannot answer a lattice question. Strong determination of topology, spin signs and the full gravitational initial data by matter has not been established. The classical sector predicts the geometry only after homogeneity, isotropy, topology and the field equations are fixed.

## Numerical chain of custody

The new edition consists of **five independent example directories**. Each contains one Python program, one CMake project in C, one Cargo crate, one WolframScript file, one Maple source file and one MATLAB function. They compute their own values. No program reads another language's answers. The local plotting scripts use the verified Python records. All plotted points are mathematical samples. The first figure is a schematic, with no fitted parameters.

| Stage | Recorded local environment | Verification |
|---|---|---|
| Python | CPython 3.14.5 on Windows | Standard library calculations. The verifier uses mpmath 1.3.0. |
| Rust | Cargo 1.100.1 on Windows | Five offline release builds, one passing Cargo test per crate. No third-party crates. |
| C | Ubuntu 24.04.5 LTS under WSL2, Linux 6.6.87.2, CMake 3.28.3, Ubuntu Clang 20.1.2 | Five C17 builds with warnings treated as errors. CTest executed each binary. All output rows were then checked independently. |
| Wolfram Language | WolframScript with Windows kernel 15.0.1 | Exact expressions followed by numerical CSV output. E1 simplifies the constraint symbolically. E4 uses MatrixExp. |
| Maple | Maple 2025.1, build 1932578 | The requested maplew.exe worksheet executed each separate file. Each table was byte-identical to a second run with cmaple.exe before newline normalization. |
| MATLAB | R2025b, 25.2.0.2998904 | Five individual functions evaluated in batch. E2 uses numerical quadrature. E4 uses expm and checks unitarity. |
| Publication | MiKTeX 26.5, pdfTeX 1.40.29, Poppler 26.11.0 | Embedded TikZ in the LaTeX, PNG in Markdown, two passes for each guide and separate builds of the five drawing files. |

The WSL environment had CMake, standard system headers, the LLVM 20 runtime and no upstream clang on its search path. The local build used Ubuntu package downloads extracted under the ignored build directory. No global compiler was replaced. A normal Clang installation on the Ubuntu search path also works. These were the project-local setup commands in Ubuntu from the repository root.

```sh
mkdir -p build/llvm
cd build/llvm
apt-get download clang-20 libclang-cpp20 libclang-common-20-dev
for archive in *.deb; do dpkg-deb -x "$archive" runtime; done
```

## What was actually checked?

The [independent reference calculation](../../tools/projective/check.py) uses 60 decimal digits of working precision and rejects missing or extra cases, incorrect keys, non-finite numbers and absolute errors greater than 0.0000000001. It solves for the endpoint, integrates proper time, differentiates the redshift numerically, recovers both matter parameters, counts angular momentum branches, exponentiates the Hamiltonian and evaluates the corner Jacobians. The test checks signs and phases as well as squared weights.

The tests cover 65 + 31 + 16 + 32 + 16 = 160 cases per language. There are 960 data rows and 4,800 numerical fields after the two integer keys. The largest observed absolute deviation was approximately 2.376 × 10⁻¹⁴ in E2. E1 includes two formal limiting rows. No field theory is defined at those singular endpoints. Near-zero values may differ in their last digits across machines.

The implementation checks cannot prove the infinite-mode claims, certify observational viability or demonstrate quantum backreaction. The figures and the two expositions share a single analysis. Agreement among implementations tests the encoded mathematics and cannot justify the model assumptions.

The [archive manifest](manifest.json) records source and output fingerprints. Text is normalized to LF before hashing. The manifest and the enclosing ZIP are excluded from their own file list. Recompiling may change PDF metadata. The original two AI-response PDFs, private notes, language build caches and absolute-path worksheet are excluded. The generated worksheet is reproducible with the driver.
