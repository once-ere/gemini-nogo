# Source record and verification notes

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

### Two proposals and their tests

**Names in the original answers.** The phrase Machian Spin-Torsion Solvmanifold is the proposal's name for a space built by twisting a compact spatial geometry after a time period. A solvmanifold is a quotient of a solvable Lie group by a discrete subgroup. Solvable means repeated formation of commutator algebras eventually gives zero. Neither the name nor solvability establishes a link between matter and inertia.

**Twist and closure.** Monodromy is the transformation made on going once around the time circle. The return time $T_{\rm lap}$ identifies a later event with a transformed earlier event. A fixed point of the spatial transformation stays put. A circle repeats points, whereas the unwrapped line distinguishes all elapsed periods.

**Second proposal.** Teleparallel means using a flat connection that can have torsion. In coordinates, torsion is the difference of the connection coefficients with the two input directions exchanged. A noncommutative product is one whose result may depend on order. A proposed clock by itself measures only time. A spatial ruler must also distinguish different points on one time slice.

**Waves and signs.** A periodic wave has the same value after a circuit. An antiperiodic one reverses sign. For a positive integer $n_{\rm waves}$ of complete waves on a loop of unit length, the wavelength is $1/n_{\rm waves}$. A lattice takes samples at separate points. The angle $u_{\rm grid}$ is wave momentum times lattice spacing in units with reduced Planck constant one. The grid plot shows the sine of that angle. A central difference estimates slope from two neighbors. Different waves can agree on all those samples.

**Bounce test.** A bounce is a positive minimum of the scale factor with contraction followed by expansion. $x_{\rm rate}$ is a squared rate divided by its bound and $y_{\rm density}$ is the matter term divided by that bound. $f_{\rm density}$ is density divided by bounce density in the separate radiation example. A zero rate also needs the correct change of sign.

### Twisted space and spin geometry

**Spatial group.** $H_{\rm group}$ is the Heisenberg group. $v=(x,y)$ is the column of horizontal coordinates, $z$ the central one. $v_{\rm ref}=(x_{\rm ref},y_{\rm ref})$ and $z_{\rm ref}$ specify a second point. $\Omega(v,v_{\rm ref})=x y_{\rm ref}-y x_{\rm ref}$ is signed area. The lattice $\Gamma$ supplies discrete translations identifying points. $\Gamma\backslash H_{\rm group}$ identifies points by left multiplication by lattice elements. Its points are right cosets of the lattice. A nilmanifold comes from a group in which repeated nested commutators eventually vanish.

**Forms and maps.** $\alpha,\beta,\eta_{\rm form}$ are horizontal and vertical one-forms. $\wedge$ antisymmetrizes their product. The horizontal column $\xi$ changes to $\xi_t$ using the matrix power of $A_{\rm map}$. $F_{\rm map}$ is its spatial action. $M_{\rm cyc}$ is the quotient after the time translation and twist. $p_{\rm fixed}$ is the fixed point and $p_{\rm point}$ is any spatial point. A hat on $F_{\rm map}$ denotes a compatible lift to spinors. $U_{\rm evol}(T_{\rm lap},0)$ propagates them over one period. $\varphi_{\rm turn}$ is the angle in the auxiliary circle example. The closed timelike path uses the time parameter $t$. The operation $\bmod 1$ retains the fractional part.

**Topology.** A mapping torus glues ends of a cylinder by a map. A bundle attaches a space called its fiber to each base point. A Chern number counts integrated twisting with a chosen orientation. $w_1,w_2$ are the first two Stiefel-Whitney classes, testing orientation and, after orientation, the obstruction to a spin structure. The vanishing of those obstructions permits spinors but supplies no preferred sign.

**Axes.** $l_x,l_y,l_z$ are three positive length scales. $\theta_{\rm frame}^i$ are the scaled forms, ${E_{\rm frame}}_i$ their dual vector fields. The Lie bracket measures noncommutation of differentiations. $q_{\rm twist}=l_z/(l_x l_y)$ fixes bracket strength. $C_{\rm bound}$ is a positive comparison constant between metrics. $R_h$ is spatial scalar curvature. ${\Gamma_{\rm conn}}_{ijk}$ are connection coefficients in these axes.

**Torsion.** $K_{\rm torsion}$ is the change from Levi-Civita to the torsionful connection. $T^\lambda{}_{\mu\nu}$ is torsion. Lowering the first index gives $T_{abc}$ in a frame. The two-index tensor $T_{ab}$ denotes stress and energy. $T^a$ is the torsion two-form in direction $a$. The axial current $J_5$ includes the chirality matrix. $\kappa_{\rm Cartan}=8\pi G$ in the Einstein-Cartan action. The torsion amplitude $u_{\rm torsion}$ changes the spatial spin operator. Einstein-Cartan theory varies the connection as well as the metric. The tilde on $\widetilde\nabla$ and $\widetilde R_{\rm scalar}$ includes torsion in the derivative and curvature scalar.

### Initial data and quantum representations

**Initial data.** $K$ records bending of a time slice, $\tau$ its spatial trace, $\rho$ the local energy density and ${J_{\rm matter}}$ the matter momentum density. The Hamiltonian and momentum constraints restrict these data before time evolution. $H_{\rm slice}=\tau/3$ fixes the trace part. $D$ is spatial covariant differentiation in the constraint equations. A zero subscript on $H_{\rm slice}$ selects the initial comparison value. $H_{\rm shear}$ is one third of the trace after adding the independently specified shear.

**What matter determines.** ${\sigma_{\rm free}}$ is a symmetric tensor with zero trace and divergence. $LW$ is the trace-free symmetric gradient of vector $W$. Its divergence contributes to momentum. A conformal Killing field lies in the null space of $L$. $j_{\rm flow}$ is the amplitude of the applied momentum, $w_{\rm flow}$ the corresponding vector coefficient, $s_{\rm shear}$ the induced off-diagonal curvature and $d_{\rm free}$ the independently adjustable shear.

**Energy levels.** $D_\Sigma$ is the spatial Dirac operator. $C_i=\mathrm{i}\sigma_i$ supplies its derivative matrices. Integer wave numbers $r_{\rm wave},s_{\rm wave}$ count horizontal oscillations. $\lambda_\pm$ are its two spatial eigenvalues in the displayed sector. $m_{\rm fermion}$ is rest mass. $P_m$ selects positive frequencies for that mass. $L_{\rm shape}$ sets the two equal horizontal lengths and $\chi_{\rm shape}$ is the ratio of vertical to horizontal lengths. $H_{\rm Dirac}(m_{\rm fermion})$ generates time evolution of the free spinor of that mass.

**Comparison of vacua.** $m_{\rm ref}$ is a second fermion mass. Replacing the mass index $m$ by $m_{\rm ref}$ selects that mass in energies and projections. $E_m$ is positive energy at a given spatial eigenvalue. $d_\lambda^2$ measures the squared difference of projectors on one mode. The Hilbert-Schmidt norm squared, marked HS, sums squared matrix magnitudes over an orthonormal basis. $N_{\rm shell}$ labels square shells of wave numbers. Divergence rules out a Hilbert-Schmidt difference.

**Scattering and lattice.** $\lambda_{\rm spin}$ is helicity. $Q_{\rm symmetry}$ is the conserved charge paired with Killing vector ${X_{\rm field}}$. ${\ell_{\rm grid}}$ is grid spacing and $p$ momentum in the lattice test. The four self-adjoint matrices ${\gamma_{\rm grid}}_\mu$ square to $I$ and anticommute in distinct Euclidean directions. $D_{\rm grid}$ is the lattice Dirac operator. The Ginsparg-Wilson equation changes exact anticommutation by a term proportional to grid spacing.

### The proposed matter kernel

**Paths.** $\tau_{\rm label}$ labels clock slices. $\sigma_{\rm path}$ is the squared infimum of the proposed weighted path length. An infimum is the greatest lower bound. $\nu_{\rm end}$ and $j_{\rm end}$ index spacetime and spatial directions at the second argument, respectively. $P_{\rm path}$ is the proposed mixed derivative tensor and $\alpha_{\rm path}$ its gradient-product coefficient. $\mathcal N$ is the intended normalization. A zero determinant means the candidate directions cannot span the required space. $x_{\rm event},y_{\rm event}$ denote spacetime events. $z_{\rm sample}$ runs over a time slice in the normalization integral.

**Product.** ${\theta_{\rm bracket}}^{ij}$ is an antisymmetric array defining a bracket of coordinates. The Jacobi identity requires the cyclic sum of nested brackets to vanish. Associativity means regrouping three factors does not change their product. A star between functions denotes the proposed deformed multiplication. $w_{\rm measure}$ is the integration weight being tested for cyclicity, or invariance under cyclic reordering.

**Frame variation.** $e_{\rm frame}$ is the tetrad determinant. In the displayed connection gauge $T_a$ traces torsion. $W_{\rm kernel}^{-1}(x_{\rm event},y_{\rm event})$ denotes an inverse kernel in the proposal. $F_{\rm int}(x_{\rm event})$ integrates it over its second argument. A functional derivative measures first-order action change under a field variation. A transpose of a kernel exchanges its arguments.

**Fermions.** $B_{\rm scalar}=\bar\psi\psi$ is a scalar made from two spinors. $K_{\rm pair}$ couples two points. ${\lambda_{\rm pair}}$ in the interaction multiplies this term. A zero subscript marks the chosen background. $\xi_{\rm width}$ is the Gaussian range. A Fourier transform resolves waves by momentum. $p_{\rm ref}$ is the second momentum paired with $p$. Bold $\mathbf p,\mathbf p_{\rm ref}$ are spatial vectors. Their components use ordinary type. $M_{\rm eff}$ is the effective mass and $\mu_{\rm axial}$ the spin-dependent energy coefficient.

**Dispersion.** A dispersion relation gives frequency or energy versus momentum. $\boldsymbol\alpha,{\beta_{\rm Dirac}}$ in the energy matrix are the usual Dirac velocity and mass matrices. $\Sigma_3$ measures spin sign along the third axis. For momentum vector $\mathbf p$, $p_z,p_\perp$ give longitudinal momentum and transverse magnitude. $\omega$ denotes angular frequency. $\Omega_\pm$ are proposed tensor frequencies for wave number $p_{\rm wave}$. $c_g$ controls propagation and $\mu_{\rm eff}$ the handed splitting. Negative squared frequency gives exponential growth.

### Cosmology and spherical gravity

**Expansion equations.** $B_{\rm max}=H_{\max}^2$ bounds squared expansion. $D_{\rm density}$ denotes the source proportional to total density $\rho_{\rm tot}$ with coupling $G_{\rm eff}$. $\rho_{\rm crit}$ and $a_{\rm crit}$ are the proposed critical density and scale. The discriminant is the expression under a quadratic root. ${\delta_{\rm size}}$ measures fractional departure from the lower size $a_{\min}$. $\Lambda_{\rm UV}$ is a maximum high-frequency scale in the short-distance calculation.

**Radiation test.** $a_b,\rho_b,t_b$ denote the size, density and time at the comparison bounce. $D_b=8\pi G\rho_b/3$. $u_{\rm bounce}$ and $v_{\rm bounce}$ are dimensionless time offsets scaled by $2\sqrt{D_b}$ and the comparison frequency $\omega_{\rm bounce}$ respectively. A Taylor coefficient multiplies a power of the small departure from that time.

**Spherical metric.** $r$ is areal radius, meaning area $4\pi r^2$. $M_{\rm hole}$ is the mass parameter, $b_{\rm core}$ has dimensions of length squared and $f_{\rm metric}$ is the static metric coefficient. $v_{\rm in}$ is ingoing null time. A null expansion measures fractional area change along a light front. Both future expansions negative define a future trapped surface. A global event horizon additionally depends on the whole future.

**Thermodynamics.** A root of the static coefficient is a candidate horizon. A repeated root gives the extremal case. $T_H$ denotes horizon temperature and $S_{\rm entropy}$ entropy in the stated first-law test. A prime here differentiates with radius. $R_{\rm fall,0}$ in the collapse calculation is the initial shell radius and $R_{\rm fall}$ its later radius.

**Replacement frame.** $X_{\rm label}^A$ are four independent scalar labels. $L_{\rm frame}$ converts their differentials into one-forms $e^a$. $\eta_{ab}$ is the constant flat metric in those axes. $\vartheta$ scales an antisymmetric product of commuting derivative fields. The proposed repair adds these independent inputs as assumptions.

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

**Edition 2026-12-31.2** · 31 December 2026 · [Graduate manuscript](docs/technical.md) · [Student guide](docs/guide.md) · [File inventory and citation URLs](provenance/manifest.json)

The question was whether a spacetime could support a Dirac-like quantum field, realize Mach's principle and remove the assumptions behind five impossibility results in high-energy physics. The answer depends on the proposed equations, the meaning of inertia and the hypotheses of each theorem. This record distinguishes those inputs from the choices made in the analysis.

OpenAI Codex prepared the manuscripts, calculations, software and original diagrams for this project. This is an AI-assisted mathematical review without independent peer review or experimental validation. Here “independent” means that the calculations were derived afresh and checked against the supplied formulas and research literature. The two versions for different readers share the same analysis.

## 1. What survives of the two AI answers?

The baseline is [repository revision 3af4c38](https://github.com/once-ere/gemini-nogo/tree/3af4c38e2883e6d71155daffa98bf030c38e251f). The three links below point into that revision. It predates the corrections in this edition.

| Key | Record | What it can establish |
|---|---|---|
| [P1] | Earlier graduate report of the live Google AI Mode result, consulted on 31 December 2026 | Secondary record of the *Machian Spin-Torsion Solvmanifold*. The original live answer was read through the search link. No separate verbatim transcript was retained. A fresh search can produce a different response. |
| [P2] | Saved Google AI Mode printout, 77 PDF pages | Primary input for the *Machian Teleparallel Non-Commutative Spinor Manifold*. The displayed date is 29 December 2026. Its typeset formulas and page order identify the specific claims under review. Some page bottoms are covered by the search interface. |
| [P3] | Saved 48-page text export of the teleparallel response | A second rendering of the same answer, useful for inspecting formula source, obscured lines, index order and grouping. It gives no independent support for the physics. |

Pages below count from 1, including the first PDF page. File creation times are the PDF metadata values displayed in Pacific Standard Time. These dates describe the exports and do not establish when Google first generated the text.

| File | Creation time on 31 December 2026 | Bytes | Git blob at the baseline |
|---|---|---:|---|
| P2 | 13:17:25 PST | 6,613,652 | `f3fd2f71b998186cbbe1cf335e32f52c92fda9da` |
| P3 | 13:19:23 PST | 712,695 | `fcd0659793db97cec549daedeb6d2a3cda4a30fe` |

SHA-256 over the exact input bytes gives the following identifiers.

```text
80a968830552c9eec8be237be1ee1c6d05b98e0d141339b6927ff72b2946b6cf  P2
33916a6850dd8a027905084fbb8906244a22c34a94640460a85a5b386ca2aee9  P3
```

No hash of the live answer is available. The distribution links to the existing input records and omits the original PDFs, account information and session URLs from its contents.

## 2. Attribution and scope of the reconstruction

The mapping-torus proposal supplies an idea for a family of models. Without a verbatim record, the table limits its attributions to the account in [P1]. The precise examples in the present manuscripts are the review's choices. A numerical result for that representative does not settle the same question for every possible member of the family.

| Claim or ingredient | Choice or test made here | Graduate pages | Guide pages | Research keys |
|---|---|---|---|---|
| Heisenberg space with a time twist | Choose a half-integral center, left quotient, positive integral base automorphism and global moving frame. Exhibit a closed clock. The compactness obstruction is general. | 2–3 | 2 | G1 |
| Spinors and torsion | Open time, specify connection conventions and a positive mass. Construct the free CAR state on a static metric. Vary the spin sign separately. | 4–6, 25 | 3, 14 | G2–G6 |
| Inertial structure comes from matter | State a test of strong Machian determination. Exhibit empty initial data and two different shear norms for the same initial dust. Solve one part of the momentum constraint. | 7–8 | 4 | M1–M4 |
| Coleman–Mandula | Test scattering assumptions. Give a commuting phase example. | 9 | 5 | T1 |
| Haag–Łopuszański–Sohnius | Check graded generators and the scope of the scattering classification. Distinguish a curved-space statistics theorem. | 9 | 5 | T2, G7 |
| Weinberg–Witten | Separate the current and stress-tensor arguments. Check the status of physical helicity states and global charges. | 10, 18 | 6, 11 | T3 |
| Nielsen–Ninomiya | Distinguish a quotient by a lattice from a lattice Dirac operator. Count the central-difference zeros in an illustrative regulator. | 11, 18 | 6 | T4–T5 |
| Haag | Review the scalar proof, then test the separate finite-volume claim with two free Dirac masses on the same equal-time algebra. | 12–13, 18 | 7 | T6–T9, G8 |

**Strong Mach test.** We ask whether matter alone determines inertial geometry up to gauge, excluding independent gravitational data and a nondegenerate vacuum. The vacuum example applies to the spin-free gravitational sector with zero cosmological constant. The shear example fixes initial matter measurements. It leaves open formulations based on complete cosmic histories. A prescribed background, a gravitational initial-data set and a self-consistent coupled quantum solution are different levels of description.

## 3. Page concordance for the saved proposal

Follow a row from the two source locators to the audit. Where the documents differ in layout, P2 fixes the visual formula and P3 supplies a second reading. The principal claims are grouped by physical question. Page ranges locate the source discussion and do not imply that every subsidiary assertion there was checked.

| Subject | P2 | P3 | Check and result | Graduate | Guide |
|---|---:|---:|---|---:|---:|
| Setup, compactness and frame | 1–4 | 1–3 | Separate compact spacetime from compact spatial sections. Test on real time. | 3, 15 | 2, 9 |
| Action, trace and kernel | 6–9 | 4–6 | Differentiate the inverse frame and determinant. Vary a fixed kernel before addressing field dependence. | 16–17, 27 | 13 |
| Stress tensor and helicity | 10–14 | 6–9 | Asymmetry alone cannot establish a physical massless spin-two state. | 10, 18 | 6, 11 |
| Bivector and product | 15–16 | 9–10 | Spatiality leaves Jacobi unproved. Test an explicit counterexample and give a commuting pair that works formally. | 16, 21 | — |
| Relational distance and normalization | 16–18 | 10–11 | Every tangential path has zero cost. The spatial determinant and its square root vanish. | 15, 27 | 9, 13 |
| Mass, kernel shift and axial splitting | 19–22 | 12–14 | Check the integrated phase and square the assumed Hamiltonian. | 17 | 11 |
| Two-fermion tensor mode | 23–27 | 14–17 | Angular momentum selection supplies no binding energy or pole residue. | 18 | 11 |
| Heat coefficients | 29–30 | 18–19 | With the displayed multiplicities the coefficient is 1/96 in units of the squared cutoff divided by pi squared. | 19 | — |
| Homogeneous dynamics | 33–36 | 20–22 | Spatial bivector contraction vanishes for the stated time-space torsion. The two proposed rearrangements on P2 p. 35 give opposite inequalities for positive densities. | 19 | 10 |
| Wave propagation | 37–40 | 23–25 | Test the high-frequency splitting under the later assumed mode equation. A cosmological phase still requires evolution. | 18 | — |
| Expansion equation and bounce | 41–48 | 25–30 | The positive source excludes a smooth stop. P2 p. 46 gives the discriminant, P3 p. 29 gives the proposed minimum. Substitution yields −3. | 19 | 10 |
| Series and proposed profile | 47–48, 75 | 29–30, 47 | Check the spurious constant in the force expansion and the quartic coefficient of the proposed profile. Compare with a distinct radiation law from S6. | 19, 26 | 15 |
| Tensor stability | 49–52 | 31–32 | Find the low-momentum band with negative squared frequency, conditional on the allowed modes. | 18 | — |
| Trapped spheres and core | 53–57 | 33–35 | Introduce a squared length for dimensional consistency and check the Hayward geometry. | 20 | 11 |
| Dynamical stability | 58–61 | 36–38 | Static regularity leaves the flux and backreaction problem open. | 20 | 11 |
| Thermodynamics | 62–66 | 39–41 | Check the mass derivative on P2 p. 64 against P3 p. 39 and state the first-law assumption. | 20 | — |
| Shell motion | 67–70 | 42–44 | Solve the turning equation and test the large initial-radius limit. | 20 | — |
| Closing summary | 71–75 | 44–47 | P2 p. 73 lists four results. The separate Haag question comes from P1. | 18, 24 | 13 |

## 4. Correction record

1. **Spatial weight.** The earlier report [P1] dropped the square root of the absolute determinant in the normalization. P2 p. 18 and P3 p. 11 show the square root. Graduate pp. 15 and 27 restore it. The spatial block is identically zero, so the division by zero persists.
2. **Torsion trace.** The earlier report called an index free. P2 p. 7 shows the gamma matrix contracting the trace. P2 p. 6 specifies the torsion tensor. P3 p. 4 specifies the contraction order. Graduate pp. 16 and 27 derive the sign in those conventions and check it on a diagonal tetrad. Changing the trace convention would change the sign.
3. **Bounce comparison.** The additional tests on graduate pp. 19 and 26 locate a failure of the Taylor expansion and identify a different effective equation that admits the printed shape. Equation (11) in [Singh, Vandersloot and Vereshchagin](https://arxiv.org/pdf/gr-qc/0606032#page=3) supplies the comparison law. The radiation specialization, normalization and checks belong to this analysis. They do not derive that law from the saved proposal.

## 5. From references to figures and files

The [graduate bibliography](docs/technical.md) gives authors, titles, locators and the intended use of each research citation on pp. 21–23 and 27. G denotes geometry and fields, M gravitation and inertia, T theorem sources, S the saved-model tests, and P the proposal records. The [manifest](provenance/manifest.json) lists all 27 research URLs and three P links. Only cited entries appear in the student guide. PDF link checks compare embedded destinations with Markdown. Availability of external websites can change.

All figures are original TikZ constructions. They illustrate mathematical models and contain no observational data. Each named script directly specifies the geometry or functions plotted. The LaTeX files embed the drawing instructions. Markdown uses [PNG renderings](docs/figures/).

| Figure source | Quantity or construction | Graduate / guide figure |
|---|---|---|
| [clocks](tools/clocks.tikz) | Cyclic identification and distinct events on a cover | 1 / 1 |
| [doubling](tools/doubling.tikz) | Sine symbol on a momentum period | 2 / 2 |
| [modes](tools/modes.tikz) | One, two and five cycles on one length | — / 3 |
| [bounce](tools/bounce.tikz) | Quadratic constraint and two roots at 0.16 | 3 / 4 |
| [signs](tools/signs.tikz) | Real parts of one cycle and half a cycle on a unit interval | 4 / 5 |
| [turn](tools/turn.tikz) | Exact radiation solution and fractional expansion rate in dimensionless units | 5 / 6 |

## 6. Reproduction and limits of the checks

The build used Python 3.14.5, SymPy 1.14.0, MiKTeX 26.5 with pdfTeX 1.40.29, and Poppler 26.11.0 on Windows. For dependencies and rebuilding see the [README](README.md). Run from the project root.

```console
python tools/release.py
python tools/edition.py --check
python tools/check_model.py
```

- The first command checks the distributed files against the manifest and compares the ZIP if present. It checks each original when present and reports absent source records. This offline step uses only the Python standard library.
- The second compares the generated TeX source against the Markdown and TikZ inputs. The third reruns the symbolic identities and finite examples. Compare [actual console output](provenance/checks.txt) with your run. Do not disable Python assertions.
- The [calculation script](tools/check_model.py) checks finite algebra, limits and series. The shell sums illustrate the growth on p. 13. The proof uses a lower bound for infinitely many shells. Causal extension, existence of developments, quantization and the applicability of theorems require the arguments and cited hypotheses in the text.
- For a new build run `python tools/edition.py --pdf --figures` and then `python tools/release.py --build` in the full repository with both original inputs. The second command checks source hashes and page counts, compares TeX and citation targets, reruns the algebra, then regenerates the record and ZIP.
- PDF and PNG digests use exact bytes. Text digests use LF line endings after CRLF normalization. The manifest excludes itself and the outer ZIP to avoid circular values. File hashes allow comparison with this edition. They do not certify authorship or mathematical correctness. PDF metadata, font versions and renderer differences can change bytes on recompilation.

[P1]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/docs/technical.md
[P2]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/create%20a%20new%20spacetime%20manifold%20that%20supports%20a%20dirac-like%20quantum%20field%20theory%2C%20Mach%27s%20principle%2C%20but%20violates%20the%20hypotheses%20that%20support%20proofs%20of%20No-Go%20Theorems%20in%20High-Energy%20Physics%3B%20i.e.%2C%20proofs%20of%20No-Go%20Theorems%20in%20High-Energy%20Physics%20cannot%20b.pdf
[P3]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/Gmail%20-%20gng.pdf
