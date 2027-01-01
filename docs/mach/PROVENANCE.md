# Provenance and reproduction of the tagged dust study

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

### Matter labels and distances

**Tagged dust.** The particles carry two conserved labels. Their relative abundance marks spherical layers without a ruler. $u_{\rm dust}=\sin^2\chi$ is the fraction of one label at material angle $\chi$. The center has angle zero and the equator has angle $\pi/2$. A cap is this center-to-equator region. Its other half is supplied by reflection or a specified identification.

**Counting matter.** ${N_{\rm rest}}$ measures cumulative rest mass. The amount per angular step times Newton's constant is $w_{\rm dust}=G\,dN_{\rm rest}/d\chi$. Enclosed gravitational mass in length units $m_{\rm enc}$ integrates this weight times $\cos\chi$. Rest mass and gravitational mass thus have different weights. $S=m_{\rm enc}/\sin^3\chi$ is continued to the center by a limit.

**Scale and profile.** The central value $L_{\rm dust}$ of $S$ fixes length. $s_{\rm dust}$ measures how rapidly the example profile $S=L_{\rm dust}(1+s_{\rm dust}u_{\rm dust})$ changes with composition. $S_u$ denotes the derivative with respect to composition. $N_{\rm cap}$ is rest mass in one cap. The dimensionless ratio $a_{\rm rescale}$ multiplies all lengths in a scaling test.

**Size and distance.** An area $A_{\rm area}=4\pi R^2$ defines areal radius $R$. $X_{\rm rad}$ converts a change of angle into radial distance. A zero subscript marks maximum size. Two added rules require $2m_{\rm enc}/R_0=u_{\rm dust}$ away from the center and simultaneous rest at $t=0$. They restrict the allowed solutions. They do not follow just from counting matter.

**Motion.** $\eta_{\rm shell}$ is the shell's phase of expansion or contraction. $F_{\rm shell}=1+\cos\eta_{\rm shell}$ and $H_{\rm shell}=\eta_{\rm shell}+\sin\eta_{\rm shell}$ set size and time. The interval $I_{\rm time}$ runs strictly between $-\pi L_{\rm dust}$ and $\pi L_{\rm dust}$.

### Attraction and trapping

**Local tides.** $b_{\rm tide}=m_{\rm enc}/R^3$ measures curvature. $K_\perp$ and $K_r$ are accelerations per unit separation tangent to a sphere and along a radius. Negative squeezes and positive stretches. Adding the three directions gives $-4\pi G\rho$ for mass density $\rho$. The Weyl tensor $C_{abcd}$ measures the part of curvature distinct from Ricci curvature. Here its squared contraction measures unequal tides.

**Expansion of matter.** $U$ is the dust velocity. $h_r,h_\perp$ are fractional rates of change of radial and angular lengths. Their sum with two angular terms is the volume expansion $\Theta$. $V_{\rm volume}$ denotes the small material volume. A dot differentiates at fixed shell with respect to proper time. A prime on a field differentiates at fixed time with respect to $\chi$.

**Light fronts.** The future null directions $k_+,k_-$ follow light away from and toward the center. $\theta_\pm$ are their fractional area rates in the stated normalization. A future trapped sphere has both negative. A marginal one here has zero outward rate and negative inward rate. $R=2m_{\rm enc}$ is the equality to test on contraction. Locating a global event horizon would need additional information about the future.

**Boundary.** A tube is the family of marginal spheres as the layer changes. $t_A$ is the formal crossing time, $f_{\rm cross}$ its angular factor, $\eta_A$ its shell phase and $X_A$ the radial scale there. $t_A'=dt_A/d\chi$ is the change in crossing time per unit shell angle. $X_A^2-(t_A')^2>0$ means a spacelike tube. Only crossings inside the allowed time interval count.

**Graph.** An edge joins two points by a spatial geodesic of length $d_{\rm edge}$. The Wilson coefficient $r_W$ adds a scalar term that breaks ordinary chiral symmetry. The Frobenius norm is the square root of the sum of squared entry magnitudes. The measured anticommutator norm is $2|r_W|/d_{\rm edge}$ for this link.

### Dust geometry and the spinor test

**Spherical solutions.** Lemaître-Tolman dust describes spherically symmetric, pressureless matter. $E_{\rm shell}$ here denotes shell energy per mass in the radial equation. Setting $2E_{\rm shell}=-u_{\rm dust}$ is the model's choice. $\ell$ is proper radial distance. $\rho_0$ is density at rest and $\bar\rho$ is the density inferred by dividing the gravitational mass by a Euclidean ball volume. These can differ.

**Regularity.** Shell crossing would bring distinct material layers into contact at finite radius. Positivity of the radial scale in the stated interval prevents the corresponding degeneration here. A removable coordinate zero at the equator is handled by a limit. ${\lambda_{\rm ray}}$ in the light-ray equation is an affine parameter, chosen so the tangent transports itself along the ray. The Raychaudhuri equation gives the change of expansion along the rays.

**Symmetry.** ${\Phi_{\rm iso}}$ is a candidate isometry and $C_{\rm shift}$ a possible additive shift of time. The Ricci eigenvector specifies the matter direction. A rotational orbit is the sphere reached by acting on a point with all rotations. $\lambda_{\rm spin}$ measures helicity and $N_{\rm modes}$ counts retained fermion modes. Angular coordinates are $\theta_{\rm polar},\phi_{\rm azimuth}$. The unit vector $\mathbf n$ gives a point on a unit two-sphere. $d\Omega_{\rm sphere}^2$ is the squared line element on a unit round two-sphere.

**Spinor.** $\mu_{\rm probe}$ is the mass of a test Dirac field with no assumed effect on this dust solution. The antipodal map acts on the covering sphere. Equivariance requires transformed spinor values to agree with the chosen lift. $dV_t$ is the volume measure on the time slice.

**Discrete operator.** $i,j$ index vertices, $n_{ij}$ is a unit edge tangent and $U_{{\rm edge},ij}$ transports spinor components between frames. $D_{\rm edge}$ denotes a matrix block of the graph operator. Ordered subscripts select its row and column vertices. Equal labels give a diagonal block. In a calculation on a single link the endpoints are understood. $j_{\rm edge}$ numbers the sampled lengths. The ordinary chiral defect is the size of the anticommutator with $\gamma_5$. A nonzero value establishes the failure of that premise. It supplies no continuum limit. $\chi_{\rm run}$ is the material angle integrated from the center to the selected layer.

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

**31 December 2026** · [Graduate text](mach-technical.md) · [Student text](mach-guide.md) · [Numerical experiments](../../examples/MACH.md) · [Results](../../examples/mach-comparison.txt) · [Content hashes](manifest.json)

## Origin of the claims

OpenAI Codex prepared the model, proofs, illustrations and software at the user's request. The [original audit](https://github.com/once-ere/gemini-nogo/blob/3cbdf93c36b78ffdbd1dfdf84602face7bddf445/PROVENANCE.md) distinguishes two Google AI Mode responses. The [earlier projective study](https://github.com/once-ere/gemini-nogo/tree/701cc6ab2fba1896380f711f2c9290f88cb4e5d1) fixed spatial shape and reconstructed a homogeneous expansion history. This edition changes the source model, retains the projective option and uses the original audit's strong criterion of inertial determination. No statement is attributed to a reconstructed or unavailable Gemini conversation.

The inhomogeneous solution uses known spherical dust metrics. The selection by composition, the global rules, and their joint application to these five tests are proposed here. This is a theoretical study with no observational fit, external peer review or claim of priority. No numerical agreement can establish that the extra laws are true.

| Item | Evidence and limits | Graduate pages |
|---|---|---|
| Material census and spatial identification | One or two sets of tagged layers. Smooth closure, spherical action and absence of extra sheets are laws. An equivariant boundary pairing yields projective space. | 2 |
| Selection of a dust solution | The [Lemaître–Tolman equations](https://arxiv.org/abs/gr-qc/0106096) admit arbitrary free profiles. We fix the energy by composition and the relative phase by a common time of rest. The spatial constraint is checked separately. | 3–4 |
| Regularity | The scale across the turn is computed before taking its limit. Compare [Nájera and Sussman](https://arxiv.org/abs/1804.06944). The time domain is the common regular interval. It need not be a maximal extension. | 4 |
| Mach criterion | A complete census fixes the classical geometry in this theory. Empty spacetime is excluded. [Bičák, Katz and Lynden-Bell](https://arxiv.org/abs/0803.4106) discuss data choices. [Schmid](https://arxiv.org/abs/0806.2085) studies the distinct test involving dragging by currents. | 2–5 |
| Attraction | The tidal eigenvalues come from comoving separations. Their trace gives the focusing term. Holding total rest mass fixed while changing the count profile can reverse the radial tide. | 6–7 |
| Trapping | The [invariant mass test](https://arxiv.org/abs/gr-qc/9408002) agrees with both computed area rates. Signature and orientation are derived for the specified profile. No global event horizon is inferred. | 8–9 |
| Quantum field | The Dirac probe uses [free field quantization](https://arxiv.org/abs/1505.04298) and [Hadamard existence](https://arxiv.org/abs/2004.03300). Spin convention and choice of state are distinct from classical gravitational data. The probe does not source gravity. | 10 |
| Five no-go arguments | The intrinsic clock rules out global boosts and time shifts. The selected graph stencil explicitly breaks ordinary chiral symmetry. Technical references T1–T7 identify the formulations. The result concerns those hypotheses and gives no theorem counterexample. | 11–14, 17 |

## What was run on this computer

Each [numbered example](../../examples/MACH.md) has its own six source directories inside `code/`. Programs compute their own numbers, without reading the results of another language. The common driver invokes them and the independent checker reads their records. The 42 output tables contain 17 + 17 + 27 + 33 + 32 + 17 + 17 rows per language. A separately run Maple desktop copy is compared before archiving one Maple table per example.

| Runtime or tool | Local record |
|---|---|
| CPython 3.14.5 on Windows | Standard library for the programs and drawing scripts. The independent verifier uses mpmath 1.3.0. |
| Rust with Cargo 1.100.1 | Formatting check, locked offline tests and release builds of seven independent crates, each with its own Cargo.toml, Cargo.lock and src/main.rs. |
| C17 under WSL2 | Ubuntu 24.04, CMake 3.28.3 and Clang 20.1.2. Strict warnings and seven passing CTest runs. The checker validates every emitted field. |
| WolframScript, kernel 15.0.1 | One Wolfram Language source per example with numerical conversion for CSV. |
| Maple 2025.1, build 1932578 | Both the desktop worksheet with maplew.exe and command-line cmaple.exe ran all seven files. The desktop and batch CSVs agreed byte for byte. |
| MATLAB R2025b, 25.2.0.2998904 | Seven functions evaluated with MATLAB batch mode. |
| MiKTeX 26.5, pdfTeX 1.40.29, Poppler 26.11.0 | Separate figure builds, two passes on each book, PDF page counts and link checks. All pages were rendered for visual inspection. Shell escape was disabled. |

The C driver uses the previously staged Ubuntu Clang 20 packages under the ignored build directory when present. On a standard Ubuntu installation it uses Clang from the search path or the CC variable. The compiler, libraries, proprietary environments and licenses are external prerequisites. [The earlier environment record](https://github.com/once-ere/gemini-nogo/blob/701cc6ab2fba1896380f711f2c9290f88cb4e5d1/docs/echo/PROVENANCE.md) includes the local Clang setup. The driver records the Windows executable paths used for this edition.

## Repeat the checks

From the repository root or a clean extraction, install the pinned numerical dependency and check the existing records. Python 3.10 or later is required. The package check additionally uses Poppler's pdfinfo.

```sh
python -m pip install -r tools/mach/requirements.txt
python tools/mach/check.py
python tools/mach/package.py --verify
```

Examples 24 and 25 are comparisons added in response to the project instruction I1. Both follow from the shell equations in this study. Example 24 deliberately drops simultaneous rest and compares local histories near the central turn. Example 25 retains the law and changes the matter distribution. The reference calculation differentiates an implicit solution at fixed time and finds the zero of the outward area change by solving an equation numerically. The programs quote time in units of the central length with light speed one. No new observational data enter.

The [verifier](../../tools/mach/check.py) rejects extra or missing rows, incorrect keys, wrong field counts, nonfinite entries and absolute discrepancies above 1e-10. It compares 4,800 values with 60-digit reference calculations. The largest observed discrepancy was 1.089e-13 in the tube example. Differentiating the radius and acceleration at the seam uses second derivatives to avoid division by zero. Compactness, common time bounds, the physical tube signature and the two spinor matrix norms are checked independently.

A further consistency check solves the implicit phase equation and differentiates both metric coefficients directly at all combinations of blue fraction 0.12, 0.59 and 0.96 and time −2.7, 0, 1.6 and 2.7. It checks the time-time, time-radial, radial and angular Einstein equations and the radial derivative identity. Residuals are below 1e-48 in these units. This finite check complements the analytic reasoning. It cannot establish a global theorem.

### Regenerate the tables

On Windows, use the [build driver](../../tools/mach/run.py) with Ubuntu-24.04 under WSL2, the [CMake script](../../tools/mach/build-c.sh) and the listed runtimes. Each example README also gives commands for that example alone.

```powershell
python tools/mach/run.py python rust c wolfram maple matlab
python tools/mach/run.py worksheet
```

Run the generated input group in the opened Maple desktop worksheet. It reads the seven distinct Maple files and writes seven further outputs into build/mach. Then collect the results. Collection compares the fresh desktop and batch outputs and validates every implementation before replacing any published tables.

```powershell
python tools/mach/check.py --collect
```

### Regenerate both books

```sh
python tools/mach/publish.py --pdf --figures
python tools/mach/package.py
python tools/mach/package.py --verify
```

The [publication script](../../tools/mach/publish.py) uses the shared [Markdown renderer](../../tools/edition.py). Every numbered folder has a Python drawing script, a TikZ drawing and a standalone drawing wrapper. Figure 4 locates the open endpoint by bisection and shows the excluded branch dashed. PNGs illustrate the Markdown. Each generated LaTeX file contains the full vector drawings. Each can be compiled on its own with pdfLaTeX, Latin Modern, AMS packages, TikZ and hyperref.

The [packager](../../tools/mach/package.py) checks local links, embedded PDF targets against reference definitions and expected page counts. It records SHA-256 hashes after normalizing text to LF. PDF and PNG hashes use exact bytes. The manifest omits its own hash and the enclosing ZIP. PDF timestamps can change upon recompilation. The edited Markdown, generated sources, figures, example programs, CSVs and verification tools are included. Local scratch files, build caches, absolute-path Maple worksheets and external publications are excluded.
