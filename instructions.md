# Build and check the examples

## Definitions and notation

### Using the index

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

### C17

**Windows and Linux.** C17 is the 2017 revision of the C language. WSL2 runs a Linux kernel on Windows. Ubuntu is the Linux distribution used here. Bash is its command shell. pwd prints the current folder. PATH lists places to look for programs. A variable such as cc stores a name and $cc retrieves it. An executable file passes the -x test.

**Compiler and tests.** Clang translates C to machine instructions using LLVM compiler tools. LD_LIBRARY_PATH locates shared code. CMake reads CMakeLists.txt, takes sources from -S and creates build files under -B. A -D argument sets an option. Release enables optimization. CTest runs the registered test. The > sign writes output to a file. sed prints the requested lines, counting from one.

### WolframScript

**Wolfram Language.** WolframScript is a command-line program. Its kernel evaluates formulas in the script named after -file. Global symbols are names assigned in that session. Starting a separate process isolates those names. A license enables the installed kernel.

**Locations and errors.** Resolve-Path gives the complete location of the source. Push-Location saves the current folder and changes to the output folder. Pop-Location restores it. A finally block runs even after failure. $LASTEXITCODE stores the last program's status. The -ne comparison means unequal, and throw stops on a reported error.

### Maple

**Maple.** The worksheet is the page where Maple accepts formulas. Its kernel evaluates them. Maple Input is the plain text command format. An execution group is a set of lines evaluated together. A name assigned earlier can change a symbolic calculation, so use a fresh worksheet.

**Directory and input.** PowerShell's -f inserts a value at {0}. Replace changes the path separators to forward slashes. currentdir sets Maple's folder. The := operator assigns a value to a name. destination names the file to be written. read evaluates the indicated source file. A final colon suppresses display of a command's ordinary result.

### MATLAB

**MATLAB.** MATLAB is a language and environment for numerical arrays. A function is a named calculation. Its filename stem is the name before .m. An argument is the value supplied in parentheses. Here it is the path of the new table. A license enables the installed software.

**Batch mode.** The -batch option runs the function without an interactive desktop and then exits. Single quotes mark the output filename inside the command. The function checks the shape, meaning the number of rows and columns, and rejects nonfinite entries. The outer double quotes let PowerShell substitute the practice folder.

### 01 / Expansion

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Dust and radiation.** Dust means freely falling matter with negligible pressure. Radiation has pressure equal to one third of its energy density. A_dust and B_rad are positive lengths fixed by the conserved amount of dust and radiation. B_rad squared is proportional to radiation density times the fourth power of size.

**Clocks and size.** a is the scale factor, the length of one unit on the spatial map. A comoving observer stays at fixed map coordinates. Proper time t is that observer's clock reading. Conformal time eta obeys dt = a d(eta) when light speed is one. A prime on a means derivative with respect to eta.

**Expansion and recollapse.** a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive slope means growth. The slope changes from positive to negative at maximum size. atan is inverse tangent on the interval from minus pi/2 to pi/2.

**Friedmann constraint.** The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The gravity equation sets it to zero. A small computed value measures rounding error. The two a = 0 rows are limiting values, outside the spacetime.

**Reading the program.** The constants dustLength and radiationLength (DUST and RADIATION in Rust) are A_dust and B_rad. The angle phi equals atan(A_dust/B_rad). A size or age function takes conformal time eta. The age is proper time t. The slope is the derivative of a with respect to eta.

### 02 / Light Echo

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Spatial identification.** On the unit three-sphere, opposite points q and -q represent the same physical place. They are two lifts, or representatives, of that place. Light travels half a great circle, angle pi, between them. Each ray returns at a later time.

**Time and size.** a is the scale converting map lengths to physical lengths. Conformal time eta counts light travel on the unit map. Proper time t is wristwatch time, with dt = a d(eta). A_dust and B_rad are lengths set by pressureless matter and radiation. The size is A_dust (1 - cos(eta)) + B_rad sin(eta).

**Emission phase.** phi_echo = atan(A_dust/B_rad) is the principal inverse tangent of the ratio. The offset d_echo equals the launch value of eta minus phi_echo. Add pi to launch time in conformal units to get return time.

**Redshift and delay.** a_launch is the size at emission and a_return is the size at reception. z_red = a_return/a_launch - 1 is the fractional change in wavelength. Positive means stretching. The delay is the integral of a over the light trip in conformal time. Its value alone need not fix the redshift.

**Reading the program.** The constants dustLength and radiationLength (DUST and RADIATION in Rust) are A_dust and B_rad. The size function takes conformal time. Python uses eta_e and eta_r for the two times. Rust uses a_launch and a_return for the sizes. Only the size ratio gives one plus the redshift.

### 03 / Spin Spectrum

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Spinor and identification.** A spinor is a wave with components that transform together under rotations. A full rotation reverses its sign. Represent each place by two opposite points of a unit three-sphere. The gluing sign epsilon_spin tells how to identify the spinor values there in the chosen frame.

**Frame and sign convention.** Transport a basis by left multiplication on the sphere viewed as the group of unit quaternions. In this frame the spatial Dirac operator, the first derivative operator for spinors, acts on constant spinors as +3/2. Its derivative matrices are i times the three Pauli spin matrices, with i^2 = -1.

**Modes and spectrum.** n = floor(k/2) labels a wave pattern. floor rounds down. Even k uses epsilon_spin = +1, odd k uses -1. An eigenvalue is the factor multiplying a pattern under the operator. Here lambda_n = epsilon_spin (-1)^n (n + 3/2). Its multiplicity (n + 1)(n + 2) counts independent patterns with this value.

**Energy.** mu_mass is mass times the scale factor. Energy in conformal units is the positive square root of lambda_n^2 + mu_mass^2. Dividing by the scale factor gives the corresponding local energy. Squaring discards the sign.

**Reading the program.** A local l, ell, lam or lambda stores lambda_n. A sign s, eps or sgn denotes epsilon_spin. An odd row chooses its negative value. The constant 4 under the square root is mu_mass squared, with mu_mass equal to 2.

### 04 / Spinor Return

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Components and modes.** A spinor is a wave with components mixed by spin rotations. The two entries here are amplitudes in a chosen pair of basis states. n labels a wave pattern. epsilon_spin is the gluing sign relating spinors at opposite representatives of one place. The signed spatial frequency is lambda_n = epsilon_spin (-1)^n (n + 3/2).

**Evolution.** mu_mass is mass times the scale factor. The Hamiltonian is the matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass) and both other entries equal lambda_n. Its positive energy E_n is the square root of lambda_n^2 + mu_mass^2.

**Return.** One circuit lasts pi in conformal time, the time light measures on the unit map. U_n propagates the coefficients of mode n. Its column labels U11 and U21 give the first and second final coefficients for input (1,0). With i^2 = -1 they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i lambda_n sin(pi E_n)/E_n.

**Transfer weight.** For real components x_real and x_imag of a complex amplitude x_real + i x_imag, squared magnitude is x_real^2 + x_imag^2. The two weights sum to one. The second weight depends on the choice of basis. It does not count newly created particles.

**Reading the program.** The local mass m or mu is mu_mass. The off-diagonal entry l, ell, lam or lambda is lambda_n. H or h is the two-component Hamiltonian and U or u its evolution over one circuit. In C, c and d are the real and imaginary parts of U11 and b is the imaginary part of U21.

### 05 / Lattice

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Grid and momenta.** A lattice is a regular grid. Here four Euclidean directions have positive squared lengths. Momentum angles u_grid run around a circle in each direction. A binary digit of k selects 0 or pi. The count h_corner is the number of pi choices.

**Kinetic term.** A centered difference estimates a derivative from its two neighbors. On a wave it supplies a factor proportional to sin(u_grid). The table calls the sum of the four squared sines the kinetic norm. It is a squared length. It vanishes at all 16 corners.

**Zeros and doubling.** A zero mode is a nonzero wave on which the massless operator gives zero. Extra low-energy patterns near distinct zeros are called doublers. The orientation (-1)^h_corner is the sign of the product of the four slopes of sine. Its sign tells whether the number of reversed directions is odd or even.

**Wilson term.** W_Wilson is a momentum-dependent mass, the sum of 1 - cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid, D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with the sum multiplying the identity matrix. Dagger means transpose and complex conjugation. Only the origin keeps zero mass.

**Reading the program.** Each bit of k selects zero or pi for one u_grid. A local h counts the pi entries and w is W_Wilson. A variable called kin or kinetic is a sum of squared sines. The orientation uses the product of cosines, including their signs.

### 06 / Matter

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Material labels.** Dust means freely falling matter with negligible pressure. A shell collects particles with the same composition. The blue fraction u_dust is the share carrying one of two conserved tags. The angle chi runs from the center to the equator, with u_dust = sin(chi)^2.

**Mass and distance.** Use light speed one. G is Newton's gravitational constant. L_dust is the central length and s_dust controls the density profile. S = L_dust (1 + s_dust u_dust). w_dust is G times the rest mass per unit chi. It equals L_dust u_dust (3 + 5 s_dust u_dust).

**Enclosed mass.** m_enc is gravitational mass expressed as a length. Integrate w_dust cos(chi) over chi from the center to obtain S sin(chi)^3. The cosine distinguishes this mass from the sum of rest masses.

**Geometry at rest.** A sphere of areal radius R has area 4 pi R^2. At maximum size R_0 = 2 S sin(chi). X_rad times a small change in chi gives proper radial distance. X_rad = 2 L_dust (1 + 3 s_dust u_dust) there, including its continuous limit at the equator.

**Reading the program.** The input u is u_dust. The expression 1 + 2 u is S, stored as scale, s, a or b. The variable mass or m is m_enc. The third numerical result is this enclosed mass. The fourth is R_0, twice S times the square root of u.

### 07 / Attraction

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Shell and scales.** A spherical layer of pressureless matter is labeled by blue fraction u_dust = sin(chi)^2, where chi is its angle from the center. S = L_dust (1 + s_dust u_dust) is a length. L_dust sets the central length. s_dust controls how the profile changes with composition.

**Tidal acceleration.** A tide is relative acceleration per unit separation of neighboring freely falling particles. Positive stretches, negative squeezes. At maximum size b_tide = 1/(8 S^2). Each of two tangential rates K_perp equals -b_tide. The radial rate K_r equals b_tide (s_dust u_dust - 1)/(1 + 3 s_dust u_dust).

**Focusing.** G is Newton's constant and rho is rest mass per proper volume. K_r + 2 K_perp = -4 pi G rho. At rest this is the volume acceleration divided by volume. The graph divides rates by b_tide, while the table gives the rates themselves.

**Weyl curvature.** This part of spacetime curvature describes unequal distortions beyond the local density contribution. In C_abcd C^abcd, C is the Weyl tensor. Raise all four indices with the inverse metric and sum each repeated index over four coordinates. This gives (16/3)(K_r - K_perp)^2, in inverse fourth powers of length.

**Reading the program.** The input u is u_dust. Python inv and MATLAB b are b_tide. In C the variable t is the negative of that scale, r is K_r and b is 4 pi G rho. In Rust the sample uses t for K_perp. The density column already includes 4 pi G.

### 08 / Trapped Spheres

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Shell clock.** Dust is freely falling pressureless matter. Its composition fraction u_dust = sin(chi)^2 labels a shell at angle chi. L_dust sets the length unit and s_dust sets the profile. S = L_dust (1 + s_dust u_dust). asin gives the principal inverse sine.

**Areal radius.** eta_shell is the phase relative to maximum size. Dust clock time is t = S (eta_shell + sin(eta_shell)). A sphere of area 4 pi R^2 has R = S sin(chi) (1 + cos(eta_shell)). The shell speed is dR/dt = -sin(chi) tan(eta_shell/2).

**Null expansions.** Null means moving at light speed. Each expansion is fractional area change per unit advance of a light front, normalized to unit dust time at emission. theta_plus and theta_minus equal 2 (dR/dt plus or minus cos(chi))/R. Plus goes away from the center, minus toward it.

**Trapped or marginal.** A future trapped sphere has both expansions negative. If the outward one is zero and the inward one negative, the sphere is marginal. Tiny computed values near zero require a mathematical sign check. This local test alone does not locate a global event horizon.

**Reading the program.** The local angle eta, e or x is eta_shell. Its sine divided by one plus its cosine equals tan(eta_shell/2). The velocity v or vel is dR/dt. Add 0.2 to this velocity for the outward front and subtract it for the inward front before multiplying by 2/R.

### 09 / Trapping Tube

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Labels and clock.** chi measures material angle from the center. A shell has composition u_dust = sin(chi)^2. L_dust fixes the central length and s_dust sets the mass profile. Dust time t is zero when all shells are at rest. The model keeps only -pi L_dust < t < pi L_dust.

**Crossing.** A marginal sphere has zero outward fractional area growth along future light rays and negative inward growth. The family of such spheres forms a tube. For the chosen parameters the formal crossing time is t_A = (1 + 2 u_dust)(pi - 2 chi + sin(2 chi)).

**Causal character.** X_rad is radial distance per unit angle at fixed time. X_A is its value at crossing. The slope t_A' is change in crossing time per unit angle. In units with light speed one, positive X_A^2 - (t_A')^2 means the tube is spacelike. Nearby points along it cannot signal each other locally.

**Physical interval.** Keep the contracting part with 0 < t_A < pi in the chosen units. The dashed continuation lies outside the model. Bisection locates a boundary by repeatedly halving an interval that brackets the crossing.

**Reading the program.** The argument x is chi and u is u_dust. The slope variable, also called dt or d, is the derivative of t_A with respect to chi. The value radial, X in C and a in Rust, is X_A. The last column subtracts the squared slope from X_A squared. The graph plots crossing time against angle.

### 10 / Wilson Graph

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Geodesic edge.** An edge joins two points along a locally straight spatial path. chi is its endpoint angle. With central length L_dust = 1 and density parameter s_dust = 2, integrating radial distance per angle gives d_edge = 8 chi - 3 sin(2 chi). j_edge = floor(k/2) + 1 counts distances. floor rounds down.

**Dirac matrix.** A spinor is a column of amplitudes transformed by rotations. In axes carried parallel along the edge, gamma_n is the four-component derivative matrix in its direction. I is the identity. The link between distinct sites D_edge = (gamma_n - r_W I)/(2 d_edge) couples the two endpoints. The Wilson coefficient r_W adds a scalar term.

**Chirality.** gamma_5 distinguishes the two handed parts of a spinor. Ordinary chiral symmetry requires gamma_5 D_edge + D_edge gamma_5 = 0. The left side is the anticommutator. It measures failure of this condition when nonzero.

**Matrix sizes.** The Frobenius norm is the square root of the sum of squared absolute entries. It gives sqrt(1 + r_W^2)/d_edge for the link and 2 abs(r_W)/d_edge for the anticommutator. sqrt means positive square root and abs means absolute value.

**Reading the program.** In this calculation the link is one off-diagonal block of the graph operator. A local x is chi, r is r_W and d is d_edge. The two choices of matrix ordering exchange which pair of components is adjacent. This leaves both sums of squared entries unchanged.

### 11 / Particle

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Two alternatives.** A flavor is an internal label of a particle. Call the two possibilities A and B. A wave packet is a localized combination of waves. The basis moves with the packet to remove its common free evolution.

**Scalar clock.** A scalar assigns one real value to each spacetime event. Its change u_clock acts as elapsed time. gamma_loss is the loss rate per unit clock reading. Dephasing means loss of a stable relative wave angle, without changing the two flavor probabilities here.

**Analyzer.** The analyzer compares two waves at relative angle delta_scan = 2 pi u_clock. A click means a positive reading. V = exp(-gamma_loss u_clock) is the fringe visibility, the difference between maximum and minimum click probabilities divided by their sum. A click has probability (1 + V cos(delta_scan))/2.

**State and purity.** A density matrix stores probabilities on its diagonal and interference amplitudes elsewhere. Its eigenvalues are the probabilities in axes where the matrix is diagonal, here (1 + V)/2 and (1 - V)/2. Purity is their squared sum (1 + V^2)/2. A pure state has purity one.

**Reading the program.** The local t or tau is u_clock and v is V. A variable named px, p or fringe is the click probability at the current angle. The smaller eigenvalue (1 - V)/2 is called lambda in MATLAB. It equals the minimum probability over all analyzer angles.

### 12 / Pairs

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Two packets.** A fermion is a particle for which exchanging two identical particles reverses the wave amplitude's sign. Each of two localized packets holds one fermion. Its two possible internal labels A and B carry numerical charges +1/2 and -1/2 that control how phases rotate.

**Paired alternatives.** Write the left label first. Matching compares AA with BB, whose charges sum to +1 and -1. Opposite compares AB with BA, each of total charge zero. The plus sign between alternatives means coherent addition of amplitudes, each weighted by 1/sqrt(2) for a normalized equal pair.

**Contrast.** u_clock is elapsed scalar clock reading. gamma_loss sets the dephasing rate. One shared random phase multiplies interference by exp(-gamma_loss u_clock times the squared total charge difference). Independent phases instead add the two squared local differences. Visibility V is the remaining fraction of initial contrast.

**Negativity.** Each occupied packet acts as a qubit, a two-state system. Transpose the density matrix in just the right label. The sum of absolute values of its negative eigenvalues measures entanglement. For the matching state this equals half its visibility. Sixteen occupations count all empty or filled choices for four single-particle states.

**Reading the program.** The time t or tau is u_clock. An array q lists total charges of AA, AB, BA and BB in that order. The argument of the exponential depends on the square of a difference of entries. Read the last output as half the matching contrast.

### 13 / Energy

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Operators.** I leaves the two components unchanged. Pauli matrix X swaps them and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase charges. Applying a matrix to its eigenstate multiplies that state by a number. The initial positive X eigenstate is an equal sum of both components.

**Energy.** The Hamiltonian H_energy generates time evolution and represents energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The mean energy is the average predicted over repeated preparations.

**Phase loss.** u_clock is elapsed scalar time. gamma_loss is the dephasing rate. X polarization, the mean sign of an X reading, decays as V = exp(-gamma_loss u_clock). The density matrix stores the state. It commutes with the Hamiltonian here, meaning either order of multiplication gives the same result.

**Deficit.** The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and the deficit is (1 - V)/4. Energy conservation would require another system to gain this amount. The unchanged clock supplies no such term.

**Reading the program.** The local t or tau is u_clock. H or h includes mixing and Q or z is q_flavor. In matrix calculations rho is the two-state density matrix. A variable off gives one off-diagonal entry, V/2. The deficit subtracts the current mixed energy from its initial value 2.25.

### 14 / Radiation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Fermions.** A fermion mode is a single available wave state, occupied zero or one times. Its mean occupation is the probability of finding it filled. Flavor labels A and B distinguish two internal states of equal mass.

**Momentum scale.** x_mom is momentum divided by the warmer temperature expressed in energy units. k is the row number. n_plus = 1/(exp(x_mom) + 1) and n_minus = 1/(exp(2 x_mom) + 1) are thermal occupations of the sum and difference of the flavors at temperatures in the ratio two to one.

**Radiation source.** The radiation column is 0.64 times 120 x_mom^3 (n_plus + n_minus) divided by [7 pi^4 (1 + 1/16)]. Its integral over all nonnegative momenta is the dimensionless radiation coefficient r_rad = 0.64. The cooler contribution has weight (1/2)^4 = 1/16. The integral includes the tail beyond the last row.

**Coherence.** An off-diagonal entry of a density matrix gives an interference amplitude between different states. Visibility V measures the remaining contrast. Here V = 1/2 and coherence is V (n_plus - n_minus)/2. The energy depends on the sum, so it cannot determine this difference.

**Reading the program.** A local x is x_mom. The variables p and m, also called plus and minus, are n_plus and n_minus. The constant norm or normFD is the integral of their sum weighted by the cube of x. It includes both temperatures.

### 15 / Expansion

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Scale and rate.** a is the ratio of present to initial size. H is its fractional change per unit proper time t. L_clock is the reference length, also a time when light speed is one. h_rate = L_clock H is dimensionless. The derivative column uses time t/L_clock.

**Classical sources.** The scalar clock is a field whose changing value measures time. Its strength s_clock and the radiation weight r_rad give D_source = s_clock^2/a^6 + r_rad/a^4. The classical expanding solution is h_classical = sqrt(D_source), the positive square root.

**Trace anomaly.** The classical massless Dirac field used here has zero stress tensor trace, a signed sum of energy density and pressures. The quantum average can have a curvature contribution. In this model its coefficient alpha_trace gives h_rate^2 = D_source + alpha_trace h_rate^4.

**Physical solution.** Choose the root continuous at zero correction. Fixed-point iteration repeatedly substitutes the previous estimate. The spatial Einstein equation relates acceleration to pressure. The last column is 10^6 (h_rate/h_classical - 1) in parts per million, abbreviated ppm.

**Reading the program.** The coefficient alpha is alpha_trace. A local d is D_source. The variable x in the C, Rust and MATLAB calculations is h_rate squared. Python h and Maple speed are h_rate itself. The slope is the derivative of h_rate with respect to t/L_clock.

### 16 / Visibility

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Scale and time.** a is size relative to the start. z_inv = 1/a is the inverse scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a physical field whose value labels time. Its reading changes more slowly per unit proper time as the universe expands.

**Expansion law.** s_clock controls the clock energy, r_rad gives radiation strength and alpha_trace weights the quantum correction to the stress tensor trace. The dimensionless expansion rate h_rate is the smaller positive solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.

**Elapsed clock reading.** u_clock is the integral of s_clock/(a^4 h_rate) from size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from the final inverse scale to one. For positive radiation the latter integrand tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can stay finite.

**Visibility.** V = exp(-gamma_loss u_clock) is the remaining fraction of interference contrast. gamma_loss is the rate of phase loss. The three columns use different radiation strengths. Infinite proper time is represented only by a limiting row.

**Reading the program.** The input z is z_inv and r is r_rad. The integration variable is inverse scale. In C, x and w store the numerical integration nodes and weights. A result called t or time is u_clock for r_rad = 0.64. It is a scalar reading, distinct from proper time.

### 17 / Mode

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Mode and vacuum.** A mode is one independent wave pattern, modeled as an oscillator. Its vacuum is the lowest energy state with zero excitations. Occupation is the mean excitation count. One energy unit equals the energy of one excitation. t_mode is physical time times the mode's angular frequency.

**Source and pointer.** The source is the system being measured. The pointer stores the response. Each has two states. Pauli matrices X, Y and Z measure signs along three axes. X swaps the states, Z changes the second sign, and Y swaps the two amplitudes and multiplies the new first by -i and second by i, where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.

**Displacement.** A branch means one source and pointer sign combination. One branch drives the field while the other stays in vacuum. The complex displacement is a coordinate of the driven wave in the plane of two oscillator components. Its squared magnitude gives that branch's occupation.

**Reading.** The overlap is the magnitude of the inner product of the two possible field states. It equals one when they coincide. The signal is the mean negative Y reading of the pointer. A relative phase, or difference of wave angles, can survive a return to vacuum. Interaction energy is stored in the coupling between systems.

**Reading the program.** The local t is t_mode. A complex a or displacement is the oscillator shift in the positive pointer branch. The local n or number is the mean occupation over both branches, half the squared magnitude of this shift. The interaction energy is its negative in these units.

### 18 / Instrument

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Source and pointer.** A source is a two-state system to be measured. A pointer is a second system whose final sign supplies a reading. Pauli matrix Z assigns +1 and -1 to the source alternatives. X swaps them. Mean Z is the plus probability minus the minus probability. Mean X probes interference.

**Strength.** g_source and g_pointer set source and pointer coupling to a wave mode. For g_source = 1/4 the measurement strength m_read = sin(2 pi g_pointer) is the difference in plus-reading probabilities for definite source signs. The likelihoods are (1 + m_read)/2 and (1 - m_read)/2.

**Conditioning.** With initial mean Z equal to 0.6, the chance of a plus reading is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with that reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that a reading has occurred. It does not explain why one particular result occurred.

**Disturbance and reversal.** Average X includes both results. Divide by its initial value 0.8 to obtain the retained contrast v_keep. A sharp reading distinguishes the signs perfectly. In the reversal test a sharp measurement has p_plus equal to the initial plus weight and r_keep is the probability of no random projection of the memory. A projection keeps only the recorded alternative.

**Reading the program.** The program uses pointerCoupling in Maple, MATLAB and Wolfram, and g_pointer elsewhere. The strength m_read is a difference between two conditional probabilities. In MATLAB the two terms pos and neg are joint probabilities. Their sum is p_plus. Maple computes that sum directly. The last output is 0.8 times v_keep.

### 19 / Memory

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Continuum and spectrum.** A continuum has a continuous range of angular frequencies omega. The spectral density J_spec weights the squared coupling per frequency interval. In cutoff units it is (ln(2)/6) omega^5 exp(-omega). The cutoff sets the scale above which the exponential suppresses faster modes.

**Loss exponent.** x_time is time times the cutoff frequency. For a difference of one between the two forces, chi_loss = ln(2) times [1 - Re((1 - i x_time)^(-4))]. Here i^2 = -1 and Re takes the real part of a complex number. ln is the natural logarithm.

**Visibility.** V = exp(-chi_loss) is interference contrast divided by its initial value. Its rate of change equals minus V times the slope of chi_loss. A negative slope raises contrast while a nonnegative exponent keeps contrast at most one.

**Memory.** Earlier forces affect later motion of the same field modes. Partial recovery of contrast can occur as their phases realign. The comparison model forgets a fixed fraction in each equal time step and gives 2^(-x_time).

**Reading the program.** The input t is x_time. Python chi and C a give chi_loss. The rate column is the derivative of chi_loss with respect to x_time. To get the slope of visibility multiply that column by minus the current visibility.

### 20 / Exchange

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Matter and field.** The excited matter state lies 1.2 energy units above its ground state. A quantum is one excitation of the wave oscillator. Vacuum means zero quanta. t_mode measures time in inverse angular frequency units. A transition exchanges energy between matter, field and coupling.

**Interaction.** X swaps the two matter levels. b lowers oscillator occupation, and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links neighboring occupation numbers with opposite matter states. The interaction column is its mean energy.

**Truncation.** Parity here fixes the matter level from whether occupation is even or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a matrix means finding independent patterns with definite energy. Repeating with 40 states checks sensitivity to the cutoff.

**Rotating-wave approximation.** Keep only transitions that conserve the number of matter plus field excitations. Starting excited in vacuum leaves two states. The full model also allows both systems to gain or lose a quantum together. The ground-state probability times 1.2 must equal field plus interaction energy for this initial state.

**Reading the program.** The input t is t_mode. The position in the state vector counts oscillator quanta from zero. Odd occupation selects the matter ground state, so its probability pg or ground sums those weights. In MATLAB mix is the interaction matrix and H includes both free energies.

### 21 / Distance

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Geometry.** A quadrupole describes the directional part of the second moment of mass after removing its direction-independent part. Parallel devices have aligned axes. d_sep is separation and omega is angular frequency. With light speed one, x_sep = omega d_sep is the phase across that separation.

**Projection.** Retain the part perpendicular to the wave direction and subtract its average diagonal component in that plane. This is the transverse traceless projection. For direction cosine mu_dir relative to the separation axis its averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.

**Correlation.** B_corr is the weighted average of cos(x_sep mu_dir), divided by the same integral with cosine replaced by one. The two normalized collective responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is 1 - abs(B_corr), where abs means absolute value.

**Contrast.** Matching means the two changes have the same sign. Opposite means reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and 2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign of the correlation.

**Reading the program.** The local x or sep is x_sep. Integration runs over the direction cosine mu_dir, usually called u or mu. A local b is B_corr. The last result is the smaller response eigenvalue, whereas the two preceding results are visibilities.

### 22 / Cutoff

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Cutoff.** Lambda_cut is the maximum angular frequency included. A point quadrupole idealizes a directional mass moment with no spatial extent. Its coupling weight per frequency here is J_spec(omega) = omega^5/pi below the cutoff. The positive frequency argument of the response on the imaginary axis is set to one.

**Response.** Integrate omega^6/(1 + omega^2) from zero to Lambda_cut. The raw column uses this normalization. Subtract Lambda_cut^5/5 - Lambda_cut^3/3 + Lambda_cut. These local terms correspond to responses involving only the current value and derivatives of the applied force. The remaining value is -atan(Lambda_cut), the negative inverse tangent.

**Switching.** An abrupt rectangular force has sharp ends. A Gaussian at elapsed time t has the smooth bell shape exp(-t^2/2) in these units. For abrupt switching take the long-time limit before increasing the cutoff. The abrupt loss exponent is Lambda_cut^4/(4 pi).

**Visibility.** A loss exponent chi_loss leaves a fraction exp(-chi_loss) of the original interference. The smooth exponent tends to one, while the abrupt one grows as the fourth power of cutoff. Removing terms from the response does not remove this physical loss of contrast.

**Reading the program.** The input y is Lambda_cut in the chosen frequency units. The variable raw gives the response integral before subtraction. The result sub or rempart removes the three powers of the cutoff. The smooth result measures the loss exponent for Gaussian switching.

### 23 / Pulse

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Pulse and spectrum.** T_pulse is the Gaussian width in inverse frequency units. Here t is elapsed time in the same units. The controlled force is A_pulse exp(-t^2/(2 T_pulse^2)). A_pulse is its peak amplitude. J_spec(omega) = omega^5 exp(-omega^2) weights coupling per angular frequency. The exponential models the finite spatial extent of the devices.

**Calibration.** The source and pointer share a response profile. A two-body phase is a wave angle multiplying the product of their two signs. Set it to pi/4 by adjusting the peak, assuming no extra direct interaction. Calibration means choosing that peak separately for each width. The ratio p_width = T_pulse^2/(1 + T_pulse^2) runs from zero toward one.

**Displacement and error.** d_noise = pi A_pulse^2 T_pulse^2/(1 + T_pulse^2)^3 measures how much information remains in the final field. A source eigenstate has a definite input sign. Its error probability is (1 - exp(-4 d_noise))/2, the chance of reading the other sign.

**Energy and scale.** The mean radiated energy is 15 sqrt(pi) d_noise divided by 4 sqrt(1 + T_pulse^2). sqrt is the positive square root. The vertical axis is logarithmic, so equal steps multiply values by the same factor. Infinite Gaussian tails mean the pulse never stops exactly.

**Reading the program.** The variable t is the width T_pulse. The ratio p is p_width. The value d, called chi in C and Wolfram, is d_noise. The amplitude is A_pulse. When phase is computed before the amplitude, it is the phase for unit amplitude.

### 24 / Turn Times

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Dust and labels.** Dust means freely falling particles with negligible pressure. The composition fraction u_dust labels a layer. Its value is 1/2 at the test layer. Counted rest mass per angular step in gravitational units is w_dust = 3 u_dust. Set light speed and central length to one. Time and length then share a unit.

**Turn time.** A layer turns when it stops expanding. B_turn is the signed time of the outermost turn relative to the center. Each layer turns at t = B_turn u_dust, where t is proper time from the central turn. The angle eta_shell measures progress around the expansion and collapse cycle. Zero is the turn.

**Measured geometry.** R is the radius inferred from surface area 4 pi R^2. Its time derivative is positive on expansion. X_rad converts a small change in the material angle into a proper radial distance at a fixed time. A positive X_rad keeps neighboring layers ordered.

**I1 and the comparison.** I1 asks whether matter alone fixes free fall under fixed laws. Synchronous rest means all layers turn together. Only the middle row obeys that law. Other rows deliberately drop it while keeping the same particle counts and binding law.

**Reading the program.** The local phase is eta_shell and offset is B_turn. The shape factor is one plus the cosine of the phase. The speed is the time derivative of R. The last result, scale or radialScale, gives X_rad at fixed time, including the change of turn time across layers.

### 25 / Time Limit

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Dust and gravity.** Dust means freely falling particles with negligible pressure. A shell is a spherical layer. Set light speed and central length to one. The fraction u_dust labels the shell and is fixed at 24/25. The nonnegative number s_dust changes the length profile S = 1 + s_dust u_dust.

**Attraction.** The areal radius R gives surface area 4 pi R^2. K_r is radial separation acceleration per unit separation. The positive scale b_tide is the magnitude of the angular acceleration per unit separation. A positive ratio K_r / b_tide means radial stretching at simultaneous rest.

**Trapping.** A future trapped sphere has both future light fronts losing area. At the trial time t_A the outward front first stops growing during collapse. R then equals twice the enclosed gravitational mass in length units. Time t is proper time measured from simultaneous rest.

**I1 and the time limit.** I1 asks for trapping inside the recovered spacetime. Its central worldline ends at t = pi, excluded. Delta_window is pi minus t_A. Only a positive value admits this crossing and a later trapped interval for the chosen layer.

**Reading the program.** The variable profile or riseIndex is s_dust. Multiplying by 24/25 gives rise, the change of S from one. The value trial is t_A and remaining is Delta_window. The radius is evaluated at the formal crossing. The tide ratio is evaluated at rest.

## Choose an example

[Complete searchable PDF](instructions.pdf) · [Local verification record](docs/build-verification.md) · [Rebuild these guides](tools/manuals/README.md)

Choose a row and language. Each link opens the instructions beside that program. The first command assumes PowerShell at the project root. Skip it if your terminal is already in the language folder.

The C guides switch to Ubuntu in WSL2. Maple uses a new desktop worksheet. Each guide writes a fresh table under build/practice and compares it with the saved output. After running the guides, [audit these files together](tools/manuals/README.md#check-the-individual-runs).

| Example | Python | Rust | C17 | WolframScript | Maple | MATLAB | All six |
|---|---|---|---|---|---|---|---|
| [01 Expansion](examples/01-expansion/README.md) | [Python](examples/01-expansion/code/python/instructions.md) | [Rust](examples/01-expansion/code/rust/instructions.md) | [C17](examples/01-expansion/code/c/instructions.md) | [WolframScript](examples/01-expansion/code/wolfram/instructions.md) | [Maple](examples/01-expansion/code/maple/instructions.md) | [MATLAB](examples/01-expansion/code/matlab/instructions.md) | [PDF](examples/01-expansion/instructions.pdf) |
| [02 Light Echo](examples/02-light-echo/README.md) | [Python](examples/02-light-echo/code/python/instructions.md) | [Rust](examples/02-light-echo/code/rust/instructions.md) | [C17](examples/02-light-echo/code/c/instructions.md) | [WolframScript](examples/02-light-echo/code/wolfram/instructions.md) | [Maple](examples/02-light-echo/code/maple/instructions.md) | [MATLAB](examples/02-light-echo/code/matlab/instructions.md) | [PDF](examples/02-light-echo/instructions.pdf) |
| [03 Spin Spectrum](examples/03-spin-spectrum/README.md) | [Python](examples/03-spin-spectrum/code/python/instructions.md) | [Rust](examples/03-spin-spectrum/code/rust/instructions.md) | [C17](examples/03-spin-spectrum/code/c/instructions.md) | [WolframScript](examples/03-spin-spectrum/code/wolfram/instructions.md) | [Maple](examples/03-spin-spectrum/code/maple/instructions.md) | [MATLAB](examples/03-spin-spectrum/code/matlab/instructions.md) | [PDF](examples/03-spin-spectrum/instructions.pdf) |
| [04 Spinor Return](examples/04-spinor-return/README.md) | [Python](examples/04-spinor-return/code/python/instructions.md) | [Rust](examples/04-spinor-return/code/rust/instructions.md) | [C17](examples/04-spinor-return/code/c/instructions.md) | [WolframScript](examples/04-spinor-return/code/wolfram/instructions.md) | [Maple](examples/04-spinor-return/code/maple/instructions.md) | [MATLAB](examples/04-spinor-return/code/matlab/instructions.md) | [PDF](examples/04-spinor-return/instructions.pdf) |
| [05 Lattice](examples/05-lattice/README.md) | [Python](examples/05-lattice/code/python/instructions.md) | [Rust](examples/05-lattice/code/rust/instructions.md) | [C17](examples/05-lattice/code/c/instructions.md) | [WolframScript](examples/05-lattice/code/wolfram/instructions.md) | [Maple](examples/05-lattice/code/maple/instructions.md) | [MATLAB](examples/05-lattice/code/matlab/instructions.md) | [PDF](examples/05-lattice/instructions.pdf) |
| [06 Matter](examples/06-matter/README.md) | [Python](examples/06-matter/code/python/instructions.md) | [Rust](examples/06-matter/code/rust/instructions.md) | [C17](examples/06-matter/code/c/instructions.md) | [WolframScript](examples/06-matter/code/wolfram/instructions.md) | [Maple](examples/06-matter/code/maple/instructions.md) | [MATLAB](examples/06-matter/code/matlab/instructions.md) | [PDF](examples/06-matter/instructions.pdf) |
| [07 Attraction](examples/07-attraction/README.md) | [Python](examples/07-attraction/code/python/instructions.md) | [Rust](examples/07-attraction/code/rust/instructions.md) | [C17](examples/07-attraction/code/c/instructions.md) | [WolframScript](examples/07-attraction/code/wolfram/instructions.md) | [Maple](examples/07-attraction/code/maple/instructions.md) | [MATLAB](examples/07-attraction/code/matlab/instructions.md) | [PDF](examples/07-attraction/instructions.pdf) |
| [08 Trapped Spheres](examples/08-trapped-spheres/README.md) | [Python](examples/08-trapped-spheres/code/python/instructions.md) | [Rust](examples/08-trapped-spheres/code/rust/instructions.md) | [C17](examples/08-trapped-spheres/code/c/instructions.md) | [WolframScript](examples/08-trapped-spheres/code/wolfram/instructions.md) | [Maple](examples/08-trapped-spheres/code/maple/instructions.md) | [MATLAB](examples/08-trapped-spheres/code/matlab/instructions.md) | [PDF](examples/08-trapped-spheres/instructions.pdf) |
| [09 Trapping Tube](examples/09-trapping-tube/README.md) | [Python](examples/09-trapping-tube/code/python/instructions.md) | [Rust](examples/09-trapping-tube/code/rust/instructions.md) | [C17](examples/09-trapping-tube/code/c/instructions.md) | [WolframScript](examples/09-trapping-tube/code/wolfram/instructions.md) | [Maple](examples/09-trapping-tube/code/maple/instructions.md) | [MATLAB](examples/09-trapping-tube/code/matlab/instructions.md) | [PDF](examples/09-trapping-tube/instructions.pdf) |
| [10 Wilson Graph](examples/10-wilson-graph/README.md) | [Python](examples/10-wilson-graph/code/python/instructions.md) | [Rust](examples/10-wilson-graph/code/rust/instructions.md) | [C17](examples/10-wilson-graph/code/c/instructions.md) | [WolframScript](examples/10-wilson-graph/code/wolfram/instructions.md) | [Maple](examples/10-wilson-graph/code/maple/instructions.md) | [MATLAB](examples/10-wilson-graph/code/matlab/instructions.md) | [PDF](examples/10-wilson-graph/instructions.pdf) |
| [11 Particle](examples/11-particle/README.md) | [Python](examples/11-particle/code/python/instructions.md) | [Rust](examples/11-particle/code/rust/instructions.md) | [C17](examples/11-particle/code/c/instructions.md) | [WolframScript](examples/11-particle/code/wolfram/instructions.md) | [Maple](examples/11-particle/code/maple/instructions.md) | [MATLAB](examples/11-particle/code/matlab/instructions.md) | [PDF](examples/11-particle/instructions.pdf) |
| [12 Pairs](examples/12-pairs/README.md) | [Python](examples/12-pairs/code/python/instructions.md) | [Rust](examples/12-pairs/code/rust/instructions.md) | [C17](examples/12-pairs/code/c/instructions.md) | [WolframScript](examples/12-pairs/code/wolfram/instructions.md) | [Maple](examples/12-pairs/code/maple/instructions.md) | [MATLAB](examples/12-pairs/code/matlab/instructions.md) | [PDF](examples/12-pairs/instructions.pdf) |
| [13 Energy](examples/13-energy/README.md) | [Python](examples/13-energy/code/python/instructions.md) | [Rust](examples/13-energy/code/rust/instructions.md) | [C17](examples/13-energy/code/c/instructions.md) | [WolframScript](examples/13-energy/code/wolfram/instructions.md) | [Maple](examples/13-energy/code/maple/instructions.md) | [MATLAB](examples/13-energy/code/matlab/instructions.md) | [PDF](examples/13-energy/instructions.pdf) |
| [14 Radiation](examples/14-radiation/README.md) | [Python](examples/14-radiation/code/python/instructions.md) | [Rust](examples/14-radiation/code/rust/instructions.md) | [C17](examples/14-radiation/code/c/instructions.md) | [WolframScript](examples/14-radiation/code/wolfram/instructions.md) | [Maple](examples/14-radiation/code/maple/instructions.md) | [MATLAB](examples/14-radiation/code/matlab/instructions.md) | [PDF](examples/14-radiation/instructions.pdf) |
| [15 Expansion](examples/15-expansion/README.md) | [Python](examples/15-expansion/code/python/instructions.md) | [Rust](examples/15-expansion/code/rust/instructions.md) | [C17](examples/15-expansion/code/c/instructions.md) | [WolframScript](examples/15-expansion/code/wolfram/instructions.md) | [Maple](examples/15-expansion/code/maple/instructions.md) | [MATLAB](examples/15-expansion/code/matlab/instructions.md) | [PDF](examples/15-expansion/instructions.pdf) |
| [16 Visibility](examples/16-visibility/README.md) | [Python](examples/16-visibility/code/python/instructions.md) | [Rust](examples/16-visibility/code/rust/instructions.md) | [C17](examples/16-visibility/code/c/instructions.md) | [WolframScript](examples/16-visibility/code/wolfram/instructions.md) | [Maple](examples/16-visibility/code/maple/instructions.md) | [MATLAB](examples/16-visibility/code/matlab/instructions.md) | [PDF](examples/16-visibility/instructions.pdf) |
| [17 Mode](examples/17-mode/README.md) | [Python](examples/17-mode/code/python/instructions.md) | [Rust](examples/17-mode/code/rust/instructions.md) | [C17](examples/17-mode/code/c/instructions.md) | [WolframScript](examples/17-mode/code/wolfram/instructions.md) | [Maple](examples/17-mode/code/maple/instructions.md) | [MATLAB](examples/17-mode/code/matlab/instructions.md) | [PDF](examples/17-mode/instructions.pdf) |
| [18 Instrument](examples/18-instrument/README.md) | [Python](examples/18-instrument/code/python/instructions.md) | [Rust](examples/18-instrument/code/rust/instructions.md) | [C17](examples/18-instrument/code/c/instructions.md) | [WolframScript](examples/18-instrument/code/wolfram/instructions.md) | [Maple](examples/18-instrument/code/maple/instructions.md) | [MATLAB](examples/18-instrument/code/matlab/instructions.md) | [PDF](examples/18-instrument/instructions.pdf) |
| [19 Memory](examples/19-memory/README.md) | [Python](examples/19-memory/code/python/instructions.md) | [Rust](examples/19-memory/code/rust/instructions.md) | [C17](examples/19-memory/code/c/instructions.md) | [WolframScript](examples/19-memory/code/wolfram/instructions.md) | [Maple](examples/19-memory/code/maple/instructions.md) | [MATLAB](examples/19-memory/code/matlab/instructions.md) | [PDF](examples/19-memory/instructions.pdf) |
| [20 Exchange](examples/20-exchange/README.md) | [Python](examples/20-exchange/code/python/instructions.md) | [Rust](examples/20-exchange/code/rust/instructions.md) | [C17](examples/20-exchange/code/c/instructions.md) | [WolframScript](examples/20-exchange/code/wolfram/instructions.md) | [Maple](examples/20-exchange/code/maple/instructions.md) | [MATLAB](examples/20-exchange/code/matlab/instructions.md) | [PDF](examples/20-exchange/instructions.pdf) |
| [21 Distance](examples/21-distance/README.md) | [Python](examples/21-distance/code/python/instructions.md) | [Rust](examples/21-distance/code/rust/instructions.md) | [C17](examples/21-distance/code/c/instructions.md) | [WolframScript](examples/21-distance/code/wolfram/instructions.md) | [Maple](examples/21-distance/code/maple/instructions.md) | [MATLAB](examples/21-distance/code/matlab/instructions.md) | [PDF](examples/21-distance/instructions.pdf) |
| [22 Cutoff](examples/22-cutoff/README.md) | [Python](examples/22-cutoff/code/python/instructions.md) | [Rust](examples/22-cutoff/code/rust/instructions.md) | [C17](examples/22-cutoff/code/c/instructions.md) | [WolframScript](examples/22-cutoff/code/wolfram/instructions.md) | [Maple](examples/22-cutoff/code/maple/instructions.md) | [MATLAB](examples/22-cutoff/code/matlab/instructions.md) | [PDF](examples/22-cutoff/instructions.pdf) |
| [23 Pulse](examples/23-pulse/README.md) | [Python](examples/23-pulse/code/python/instructions.md) | [Rust](examples/23-pulse/code/rust/instructions.md) | [C17](examples/23-pulse/code/c/instructions.md) | [WolframScript](examples/23-pulse/code/wolfram/instructions.md) | [Maple](examples/23-pulse/code/maple/instructions.md) | [MATLAB](examples/23-pulse/code/matlab/instructions.md) | [PDF](examples/23-pulse/instructions.pdf) |
| [24 Turn Times](examples/24-turn-times/README.md) | [Python](examples/24-turn-times/code/python/instructions.md) | [Rust](examples/24-turn-times/code/rust/instructions.md) | [C17](examples/24-turn-times/code/c/instructions.md) | [WolframScript](examples/24-turn-times/code/wolfram/instructions.md) | [Maple](examples/24-turn-times/code/maple/instructions.md) | [MATLAB](examples/24-turn-times/code/matlab/instructions.md) | [PDF](examples/24-turn-times/instructions.pdf) |
| [25 Time Limit](examples/25-time-limit/README.md) | [Python](examples/25-time-limit/code/python/instructions.md) | [Rust](examples/25-time-limit/code/rust/instructions.md) | [C17](examples/25-time-limit/code/c/instructions.md) | [WolframScript](examples/25-time-limit/code/wolfram/instructions.md) | [Maple](examples/25-time-limit/code/maple/instructions.md) | [MATLAB](examples/25-time-limit/code/matlab/instructions.md) | [PDF](examples/25-time-limit/instructions.pdf) |
