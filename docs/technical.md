# Dirac fields on a twisted universe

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

**Fermions.** $B_{\rm scalar}=\bar\psi\psi$ is a scalar made from two spinors. $K_{\rm pair}$ couples two spacetime events. $K_{\rm spatial}$ is a translation-invariant kernel on space alone. $\mathbf x_{\rm space}$ and $\mathbf y_{\rm space}$ are spatial position vectors. $\star_{\mathbf y_{\rm space}}$ differentiates both factors in the integration variable $\mathbf y_{\rm space}$. ${\lambda_{\rm pair}}$ in the interaction multiplies this term. A zero subscript marks the chosen background. $\xi_{\rm width}$ is the Gaussian range. A Fourier transform resolves waves by momentum. $p_{\rm ref}$ is the second momentum paired with $p$. Bold $\mathbf p,\mathbf p_{\rm ref}$ are spatial vectors. Their components use ordinary type. $M_{\rm eff}$ is the effective mass and $\mu_{\rm axial}$ the spin-dependent energy coefficient.

**Dispersion.** A dispersion relation gives frequency or energy versus momentum. $\boldsymbol\alpha,{\beta_{\rm Dirac}}$ in the energy matrix are the usual Dirac velocity and mass matrices. $\Sigma_3$ measures spin sign along the third axis. For momentum vector $\mathbf p$, $p_z,p_\perp$ give longitudinal momentum and transverse magnitude. $\omega$ denotes angular frequency. $\Omega_\pm$ are proposed tensor frequencies for wave number $p_{\rm wave}$. $c_g$ controls propagation and $\mu_{\rm eff}$ the handed splitting. Negative squared frequency gives exponential growth.

### Cosmology and spherical gravity

**Expansion equations.** $B_{\rm max}=H_{\max}^2$ bounds squared expansion. $D_{\rm density}$ denotes the source proportional to total density $\rho_{\rm tot}$ with coupling $G_{\rm eff}$. $\rho_{\rm crit}$ and $a_{\rm crit}$ are the proposed critical density and scale. The discriminant is the expression under a quadratic root. ${\delta_{\rm size}}$ measures fractional departure from the lower size $a_{\min}$. $\Lambda_{\rm UV}$ is a maximum high-frequency scale in the short-distance calculation.

**Radiation test.** $a_b,\rho_b,t_b$ denote the size, density and time at the comparison bounce. $D_b=8\pi G\rho_b/3$. $u_{\rm bounce}$ and $v_{\rm bounce}$ are dimensionless time offsets scaled by $2\sqrt{D_b}$ and the comparison frequency $\omega_{\rm bounce}$ respectively. A Taylor coefficient multiplies a power of the small departure from that time.

**Spherical metric.** $r$ is areal radius, meaning area $4\pi r^2$. $M_{\rm hole}$ is the mass parameter, $b_{\rm core}$ has dimensions of length squared and $f_{\rm metric}$ is the static metric coefficient. $v_{\rm in}$ is ingoing null time. A null expansion measures fractional area change along a light front. Both future expansions negative define a future trapped surface. A global event horizon additionally depends on the whole future.

**Thermodynamics.** A root of the static coefficient is a candidate horizon. A repeated root gives the extremal case. $T_H$ denotes horizon temperature and $S_{\rm entropy}$ entropy in the stated first-law test. A prime here differentiates with radius. $R_{\rm fall,0}$ in the collapse calculation is the initial shell radius and $R_{\rm fall}$ its later radius.

**Replacement frame.** $X_{\rm label}^A$ are four independent scalar labels. $L_{\rm frame}$ converts their differentials into one-forms $e^a$. $\eta_{ab}$ is the constant flat metric in those axes. $\vartheta$ scales an antisymmetric product of commuting derivative fields. The proposed repair adds these independent inputs as assumptions.

### Further notation for the derivations

**Spaces and maps.** $g_{\rm cyc}$ is the metric on the space with identified time. $\Sigma$ is the spatial slice. $S_{\rm spin}$ is the bundle of spatial spinors, a two-dimensional complex vector space over each spatial point. $\psi_{\rm ref}$ is a second solution when pairing two spinors. $v_0$ is a two-component constant spinor. The kernel integral $F_{\rm int}$ weights the local gravitational action. $S_{\rm mat}$ is the matter action.

**Generators.** $\beta_{\rm Dirac}=\gamma^0$ is the matrix multiplying the mass in the Hamiltonian convention used here. $J^\mu$ denotes a conserved spacetime current. The charge $Q_{\rm symmetry}$ integrates the current made from the stress tensor and a symmetry vector ${X_{\rm field}}$. $\ell_{\rm grid}$ measures the spacing of neighboring lattice sites. $m$ on $P_m$ and $E_m$ labels the chosen fermion mass.

**Tests.** $\ker$ collects vectors mapped to zero. $\min$ and $\max$ denote attained lower and upper bounds, while $\inf$ gives the greatest lower bound whether attained or not. Modular equality tests whether the difference is an integer multiple of the modulus. $\gg$ means much greater than, and $\propto$ means equal up to an overall factor. A star between functions denotes the proposed deformed product.

**Scales.** $c$ is light speed. $H=\dot a/a$ gives the expansion rate. Ingoing time $v_{\rm in}$ is constant on ingoing radial light fronts. $S_{\rm entropy}$ is the entropy inferred from the proposed first law with the core parameter held fixed. A zero mode is a nonzero vector with eigenvalue zero.

### Operators, maps and sums

**Geometric operations.** ${V_{\rm vector}}_1,{V_{\rm vector}}_2,{V_{\rm vector}}_3$ are vector fields. $\mathcal R({V_{\rm vector}}_1,{V_{\rm vector}}_2)$ is the curvature endomorphism, the extra change in a vector when two covariant derivatives are interchanged after removing the bracket term. Tracing its output against the first input gives the Ricci tensor $\mathrm{Ric}$. A tilde on the connection or curvature indicates the connection with torsion. $R_{h_t}$ is the scalar curvature of the spatial metric at time $t$. The superscript $\rm spin$ on a connection means its action on spinors. $\gamma^{ab}$ denotes half the commutator of two Dirac matrices.

**Maps and fields.** $R_{\rm rot}$ denotes an ordinary spatial rotation with angle indicated by the subscript. $U_{\rm evol}$ propagates spinor data. The lift $\widehat{F_{\rm map}}_{p_{\rm point}}$ acts on a spinor at point $p_{\rm point}$. $V_{\rm lift}$ acts on spinors over a spatial isometry. $U_{\rm phase}$ multiplies spinors by a constant unit complex number with argument $\vartheta_{\rm phase}$. $X_{\rm field}$ is a test vector field. For the charge $Q_{\rm symmetry}$ it must generate an isometry.

**Spectrum.** $D_m$ is the spacetime Dirac operator with mass term subtracted. $\mathcal K$ is the completed space of Cauchy data. $\lambda$ is a signed spatial eigenvalue and $\lambda_\pm$ its two branches. $E_{{\rm shape},\pm}$ are the positive energies for the two branches as the aspect ratio changes. $E_{{\rm axial},\pm}$ instead refer to the two branches split by a coupling to spin along a chosen axis. The sign after a comma selects a branch.

**Counting.** $h_{\rm corner}$ counts momentum components at the half-period zero of the sine. HS means Hilbert–Schmidt. The squared norm sums squared matrix entries over an orthonormal basis. Each term on the selected branch is bounded below by $C_{\rm sum}/N_{\rm shell}^2$ beyond a fixed starting shell. $C_{\rm sum}$ is positive and independent of the shell. The lower limit of the sum is the first shell retained.

### Fields in the source calculation

**Weighted paths.** $\gamma_{\rm path}$ is a curve joining two fixed events. The integration parameter $s_{\rm path}$ runs from zero to one. The differential of the time label evaluated on the curve tangent gives the rate of change of that label. $\rho_{\rm cond}$ is the scalar condensate used as the path weight and its subscript zero marks a constant value. Its absolute value enters the length. The ordinary matter energy density $\rho$ in the gravitational constraints is a separate input.

**Torsion and the cutoff.** $T_{\rm torsion}$ denotes the torsion scalar in the proposed action. It differs from the torsion tensor with three indices and from the stress tensor with two. $s_{\rm heat}$ is the auxiliary variable multiplying a second-order operator in an exponential used to regulate its spectrum. It has units of length squared. $\Lambda_{\rm UV}$ has units of inverse length. $W_{\rm kernel}^{-1}$ denotes the proposed inverse integral operator. The integral over its second argument gives $F_{\rm int}$. $T_0$ contracts the torsion tensor on its first two indices with time as its last index. $\psi_0$ denotes a background spinor. $\ell$ is proper radial distance.

**Metric parameters.** $\theta_{\rm area}$ denotes the area scale in the source and $\beta_{\rm core}$ its proposed dimensionless multiplier. The product of that multiplier with the squared area has the wrong dimensions for $b_{\rm core}$. The latter is an independently specified squared length. The tensor $\theta_{\rm bracket}$ specifies an antisymmetric bracket on functions. It acts on derivatives in two directions. The operator $\star$ denotes the proposed deformed product. $d\Omega_{\rm sphere}^2$ is the squared line element on a unit round two-sphere.

**Lifts and lattice points.** ${j_{\rm lattice}}_1,{j_{\rm lattice}}_2,{j_{\rm lattice}}_3$ are the integer coordinates of a lattice element before halving the central coordinate. The sign character $\epsilon_{\rm lift}$ assigns each such element a sign and sends products to products. Its values specify the alternative boundary condition on spinors. The coordinate $z$ is the central direction. A mode independent of it has no central frequency.

**Spin and symmetry.** $\epsilon_{\alpha\beta}$ is the alternating two-component spinor form. $\varepsilon_{abcd}$ is the volume tensor with $\varepsilon_{0123}=+1$ in the chosen oriented orthonormal frame. The identity $I_2$ acts on two blocks. A bold one with an interval subscript is a spectral projection selecting that interval.

<!-- End definitions -->

**An independent audit of the Machian Spin-Torsion Solvmanifold.** Google AI Mode proposed a compact spacetime with Heisenberg spatial sections, cyclic time, monodromy and Einstein–Cartan torsion. It attributed inertia to matter and claimed that five high-energy no-go results lose their force. We reconstruct a precise representative, test the implications and give a causal replacement.

> **Verdict.** The spatial geometry survives. The cyclic spacetime cannot support the usual global Cauchy construction. Unwrapping time yields a well-defined free Dirac quantum field. Neither topology nor the proposed dynamics enforces strong Machian determination. No counterexample to any of the five results has been established.

### What each claim would require

| Result | Status in the proposed and repaired models |
|---|---|
| Coleman–Mandula | The Poincaré scattering hypotheses are absent. A mixed symmetry would need a construction. |
| Haag–Łopuszański–Sohnius | The graded scattering classification lacks its setting. No new superalgebra or statistics follows. |
| Weinberg–Witten | The required global helicity states and forward matrix elements are missing. No high-spin carrier is exhibited. |
| Nielsen–Ninomiya | The continuum prescription leaves the lattice question undecided. It specifies no regulator. |
| Haag | The usual Minkowski proof lacks its assumptions. Finite spatial volume fails to imply representation uniqueness. |

### The distinction that drives the audit

A theorem establishes ${H_{\mathrm{premise}}}\Rightarrow {C_{\mathrm{claim}}}$. Showing $\neg {H_{\mathrm{premise}}}$ leaves ${C_{\mathrm{claim}}}$ undecided by that theorem. A model with $\neg {H_{\mathrm{premise}}}$ and $\neg {C_{\mathrm{claim}}}$ could realize a new physical possibility outside its scope. A counterexample to the theorem itself would require ${H_{\mathrm{premise}}}$ and $\neg {C_{\mathrm{claim}}}$. Some conclusions here lose even their meaning when the relevant particles or observables are unavailable.

**Reading order.** Sections 02–06 construct the geometry and field. Sections 07–08 test Mach's principle. Sections 09–13 analyze the five theorems. Section 14 collects open questions. Sections 15–21 audit the distinct teleparallel model. Sections 21–24 give sources and provenance, 25–26 test alternative assumptions, and 27 records corrections. We use $\hbar=c=1$ and signature $(+---)$.

**A second failure.** The saved answer defines distance using a single matter clock. On every connected time slice its proposed normalization vanishes, even with matter present. Its cosmological bounce is also excluded by its own constraint.

## 02  A mapping torus and its spin structure

Write $v=(x,y)$ and $\Omega(v,v_{\rm ref})=x y_{\rm ref}-y x_{\rm ref}$. Take the simply connected real Heisenberg group and a lattice in symmetric coordinates,

$$
{H_{\mathrm{group}}}=\mathbb R^2\times\mathbb R,\qquad
(v,z)(v_{\rm ref},z_{\rm ref})=(v+v_{\rm ref},z+z_{\rm ref}+\tfrac12\Omega(v,v_{\rm ref})),\qquad
\Gamma=\mathbb Z^2\times\tfrac12\mathbb Z .
$$

For lattice vectors the cross term is half-integral. Inversion negates all three coordinates. Reducing the two horizontal coordinates and then the central coordinate gives a compact fundamental cell. Use the **left** quotient $\Sigma=\Gamma\backslash {H_{\mathrm{group}}}$ so the left-invariant forms descend,

$$
\alpha=dx,\qquad \beta=dy,\qquad
{\eta_{\mathrm{form}}}=dz+\tfrac12(y\,dx-x\,dy),\qquad d{\eta_{\mathrm{form}}}=-\alpha\wedge\beta .
$$

The projection to $(x,y)\bmod 1$ makes $\Sigma$ a circle bundle over a two-torus. The central period is $1/2$. The normalized curvature $d(2{\eta_{\mathrm{form}}})$ has integral $-2$ over the oriented base. In particular the bundle is nontrivial. This lattice is a convenient explicit choice. The original response specified none.

### The twist has a neutral direction

$$
{A_{\mathrm{map}}}=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad F_{\rm map}(v,z)=({A_{\mathrm{map}}}v,z),\qquad
M_{\rm cyc}=(\mathbb R\times\Sigma)/\langle (t,p_{\rm point})\mapsto(t+{T_{\mathrm{lap}}},F_{\rm map}p_{\rm point})\rangle .
$$

Here ${T_{\mathrm{lap}}}>0$. Since $\det {A_{\mathrm{map}}}=1$, $F_{\rm map}$ preserves $\Omega$ and the lattice. The induced diffeomorphism fixes the identity coset $p_{\rm fixed}$. The eigenvalues on the base are $(3\pm\sqrt5)/2$, but the central eigenvalue is $1$. Gemini's suggested hyperbolicity holds on the base only. The real powers of this positive symmetric ${A_{\mathrm{map}}}$ define an action on ${H_{\mathrm{group}}}$. The semidirect product with $\mathbb R$, quotiented on the left by the corresponding lattice, realizes this mapping torus as a solvmanifold.

### Why spin works here

Put $\xi=(\alpha,\beta)^{\mathsf T}$ and $\xi_t={A_{\mathrm{map}}}^{-t/{T_{\mathrm{lap}}}}\xi$. Pullback under the deck map sends $\xi_{t+T_{\rm lap}}$ to $\xi_t$ and preserves ${\eta_{\mathrm{form}}}$ and $dt$. These four forms trivialize the cotangent bundle. Thus $w_1=w_2=0$, and the time-oriented metric below has a spin lift. In general one must check that a fiber spin structure is preserved up to isomorphism and choose a lift for the gluing. Orientation alone checks only $w_1$.

**Why the distinction matters.** On $\mathbb S^1\times \mathbb S^2$, send $(\varphi_{\rm turn},p_{\rm point})$ to $(\varphi_{\rm turn},{R_{\rm rot}}_{\varphi_{\rm turn}} p_{\rm point})$, where $\varphi_{\rm turn}$ is an angle and ${R_{\rm rot}}_{\varphi_{\rm turn}}$ rotates about the polar axis by $\varphi_{\rm turn}$. This orientation-preserving diffeomorphism fixes the north-pole circle pointwise. Along it the derivative rotates its normal plane once. Its lift changes sign after one circuit, exchanging the two spin structures. Neither extends over that mapping torus. Our explicit frame avoids precisely this obstruction.

## 03  The causal obstruction and its repair

For positive lengths ${l_{\mathrm{x}}},{l_{\mathrm{y}}},{l_{\mathrm{z}}}$, choose the following representative of Gemini's metric prescription. A square of a one-form denotes its symmetric tensor square.

$$
h_t={l_{\mathrm{x}}}^2(\xi_t^1)^2+{l_{\mathrm{y}}}^2(\xi_t^2)^2+{l_{\mathrm{z}}}^2{\eta_{\mathrm{form}}}^2,\qquad
g_{\rm cyc}=dt^2-h_t .
$$

The coframe calculation ensures descent. Although $dt$ descends, $t$ has no single-valued real lift on the quotient. The path $t\mapsto [t,p_{\rm fixed}]$ closes after ${T_{\mathrm{lap}}}$ and has tangent norm squared $+1$. Its elapsed proper time is ${T_{\mathrm{lap}}}$. An arbitrary twist need not fix a point, but changing the twist cannot make a compact boundaryless spacetime globally hyperbolic. Global hyperbolicity gives a splitting by a real Cauchy time, $M\simeq\mathbb R\times\Sigma$ [G1]. A compact $M$ cannot have such a splitting.

![A time circle returns to one event. A line retains distinct events at all elapsed periods.](figures/clocks.png)

*Figure 1. On the left the identity coset supplies a closed observer. On the right the deck transformation relates distinct events on the temporal cover.*

### Two useful versions with open time

**Faithful lift.** Drop the identification and keep $g=dt^2-h_t$ on $M=\mathbb R\times\Sigma$. The deck map remains a discrete isometry. The temporal loop and the spacetime monodromy as a topological identification disappear. Alternatively replace $t/{T_{\mathrm{lap}}}$ in the exponent by a smooth switch from 0 to 1, constant outside a finite interval. This gives static ends for comparing states [G4].

**Solvable reference model.** Set $h_t=h(0)=h$. This ultrastatic product keeps the nontrivial spatial circle bundle and sacrifices the evolving twist. Its spectrum and ground state are accessible. Use this version below unless otherwise stated.

**Proof for both.** On every finite time slab, smoothness and compactness give $h_t\geq {C_{\mathrm{bound}}} h$ for some ${C_{\mathrm{bound}}}>0$. A future causal curve parametrized by $t$ has $h$-speed at most ${C_{\mathrm{bound}}}^{-1/2}$. A finite time endpoint would give a spatial limit and a causal extension. Thus each inextendible causal curve meets every slice exactly once. This proves the Cauchy property without assuming geodesic completeness.

**If one keeps the circle.** Let $U_{\rm evol}({T_{\mathrm{lap}}},0)$ evolve spinors on the faithful lift and let $\widehat{F_{\rm map}}_{p_{\rm point}}$ be the chosen spin gluing map. Descending data $f$ must satisfy $(U_{\rm evol}({T_{\mathrm{lap}}},0)f)(F_{\rm map}p_{\rm point})=\widehat{F_{\rm map}}_{p_{\rm point}} f(p_{\rm point})$. This is a global consistency condition on initial data. No argument has been given that arbitrary data satisfy it. Special consistent solutions would still leave the Cauchy obstruction intact.

## 04  From the Dirac equation to a quantum field

On the ultrastatic product choose the spin structure periodic in the global spatial frame. Write $e_a{}^\mu$ for an orthonormal tetrad, $\gamma^{ab}=[\gamma^a,\gamma^b]/2$ and $\{\gamma^a,\gamma^b\}=2\,\mathrm{diag}(1,-1,-1,-1)^{ab}I$. Define $\omega_{\mu ab}=g(e_a,\nabla_\mu e_b)$ with $\nabla$ Levi-Civita. Our free equation with ${m_{\mathrm{fermion}}}>0$ is

$$
D_m\psi=\left[\mathrm{i}\gamma^a e_a{}^\mu
\left(\partial_\mu+\tfrac14\omega_{\mu bc}\gamma^{bc}\right)-{m_{\mathrm{fermion}}}\right]\psi=0 .
$$

**Cauchy dynamics.** The principal symbol squares to the metric quadratic form up to the Fourier sign convention. Composing with the opposite mass gives a wave operator up to sign and lower-order terms. Global hyperbolicity supplies the advanced and retarded Green operators and unique smooth evolution [G3]. For solutions the current $\bar\psi\gamma^\mu\psi_{\rm ref}$ has zero divergence. Stokes' theorem gives a positive, slice-independent inner product

$$
(\psi,\psi_{\rm ref})_t=\int_{\Sigma_t}\bar\psi\gamma^\mu {n_{\rm normal}}_\mu\psi_{\rm ref}\,dV_h,\qquad
\bar\psi=\psi^\dagger\gamma^0 ,
$$

where $n_{\rm normal}$ is the future unit normal. In an adapted frame the integrand is $\psi^\dagger\psi_{\rm ref}$. The completed Cauchy space is $\mathcal K=L^2(\Sigma,S_{\rm spin}\oplus S_{\rm spin})$ for the rank-two spatial spin bundle $S_{\rm spin}$.

### The algebra and one physical state

Use the complex canonical anticommutation relations (CAR), with $c_{\rm fermion}(f)$ antilinear and the inner product linear in its second entry,

$$
\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})^*\}=(f,f_{\rm ref})I,\qquad \{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})\}=0 .
$$

The causal propagator associates spacetime smearings to solutions. Causal support gives anticommutation at spacelike separation and commutation of even observables there. For the spatial self-adjoint Dirac operator $D_\Sigma$, a choice of constant spin basis gives

$$
H_{\rm Dirac}(m_{\rm fermion})=\begin{pmatrix}{m_{\mathrm{fermion}}}&D_\Sigma\\D_\Sigma&-{m_{\mathrm{fermion}}}\end{pmatrix},
\quad H_{\rm Dirac}(m_{\rm fermion})^2=(D_\Sigma^2+{m_{\mathrm{fermion}}}^2)I_2,\quad
P_m=\mathbf 1_{(0,\infty)}(H_{\rm Dirac}(m_{\rm fermion})).
$$

The Hamiltonian has Sobolev domain $H^1$. The ground state has two-point function

$$
\langle c_{\rm fermion}(f)c_{\rm fermion}(f_{\rm ref})^*\rangle=(f,P_m f_{\rm ref}).
$$

The filled projection is $1-P_m$. Fermionic Wick expansion fixes the higher moments. This pure quasifree state is Hadamard, with the physical short-distance singularity [G4]. A general time-dependent lift needs its own choice of state. This construction establishes a free theory on a prescribed metric.

## 05  What the torsion term can do

There are three different structures in play. The map $F_{\rm map}$ glues a manifold. Curvature measures the failure of parallel transport to return a vector unchanged around small loops. Torsion is the antisymmetric part of an affine connection in a coordinate basis. Fixing one of these structures does not fix the other two.

### Normalize the connection before varying it

For a metric-compatible connection write $\widetilde\nabla_\mu V_{\rm vector}^\lambda=\nabla_\mu V_{\rm vector}^\lambda+{K_{\mathrm{torsion}}}^\lambda{}_{\mu\nu}V_{\rm vector}^\nu$ and ${K_{\mathrm{torsion}}}_{\mu ab}=g(e_a,{K_{\mathrm{torsion}}}_\mu e_b)=-{K_{\mathrm{torsion}}}_{\mu ba}$. The component order in these two expressions differs because $\mu$ is the derivative slot. Then

$$
T^\lambda{}_{\mu\nu}={K_{\mathrm{torsion}}}^\lambda{}_{\mu\nu}-{K_{\mathrm{torsion}}}^\lambda{}_{\nu\mu},\qquad
\widetilde\nabla^{\rm spin}_\mu=\partial_\mu+
\tfrac14(\omega_{\mu ab}+{K_{\mathrm{torsion}}}_{\mu ab})\gamma^{ab}.
$$

The same spin representation acts on both connection pieces. With these definitions an extra factor $1/2$ on the contorsion in Gemini's equation is unwarranted. Changing conventions requires defining the rescaled tensor. A prescribed smooth totally antisymmetric torsion adds a zeroth-order term and leaves the characteristic cone unchanged. The trace-free case avoids an extra torsion-trace issue in integration by parts.

### When matter sources torsion

Take minimal Einstein–Cartan gravity, independent tetrad and metric-compatible connection, no torsion kinetic term and the real, symmetrized Dirac Lagrangian. Use $\mathcal R({V_{\rm vector}}_1,{V_{\rm vector}}_2)=[\nabla_{{V_{\rm vector}}_1},\nabla_{{V_{\rm vector}}_2}]-\nabla_{[{V_{\rm vector}}_1,{V_{\rm vector}}_2]}$, $\mathrm{Ric}({V_{\rm vector}}_2,{V_{\rm vector}}_3)=\mathrm{tr}({V_{\rm vector}}_1\mapsto \mathcal R({V_{\rm vector}}_1,{V_{\rm vector}}_2){V_{\rm vector}}_3)$ and $T_{\mu\nu}=2\,\delta S_{\rm mat}/(\sqrt{|\det g|}\,\delta g^{\mu\nu})$ in the metric formulation. With ${\kappa_{\mathrm{Cartan}}}=8\pi G$, the density divided by $\sqrt{|\det g|}$ reads

$$
-\frac{\widetilde R_{\rm scalar}}{2{\kappa_{\mathrm{Cartan}}}}+
\frac{\mathrm{i}}{2}\left(\bar\psi\gamma^\mu\widetilde\nabla^{\rm spin}_\mu\psi-
(\widetilde\nabla^{\rm spin}_\mu\bar\psi)\gamma^\mu\psi\right)-m_{\rm fermion}\bar\psi\psi .
$$

After a divergence is removed the gravity term is quadratic in contorsion, while the spin coupling is linear. The Cartan equation is algebraic. For minimal Dirac matter its solution has $T_{abc}\propto{\kappa_{\mathrm{Cartan}}}\varepsilon_{abcd}J_5^d$ with $J_5^d=\bar\psi\gamma^d\gamma^5\psi$ and $\gamma^5=\mathrm{i}\gamma^0\gamma^1\gamma^2\gamma^3$. Eliminating torsion produces a contact term proportional to ${\kappa_{\mathrm{Cartan}}} J_5^a {J_5}_a$ [G5] [G6]. Only the tensor structure is used here.

> **Vacuum test.** Removing the spin source sets this torsion to zero. It leaves the gluing map intact and allows nondegenerate vacuum geometry. With a spin source the resulting cubic spinor equation is nonlinear. Quantizing that interaction and establishing mass generation are separate problems.

## 06  A spectrum that can be checked by hand

Let $\theta_{\rm frame}^1={l_{\mathrm{x}}}\alpha,\ \theta_{\rm frame}^2={l_{\mathrm{y}}}\beta,\ \theta_{\rm frame}^3={l_{\mathrm{z}}}{\eta_{\mathrm{form}}}$ be the orthonormal spatial coframe, with dual ${E_{\rm frame}}_i$ and ${q_{\mathrm{twist}}}={l_{\mathrm{z}}}/({l_{\mathrm{x}}}{l_{\mathrm{y}}})>0$. The sole independent nonzero bracket is $[{E_{\rm frame}}_1,{E_{\rm frame}}_2]={q_{\mathrm{twist}}}{E_{\rm frame}}_3$. The Koszul formula gives, with $\nabla_i=\nabla_{{E_{\rm frame}}_i}$,

$$
\begin{aligned}
\nabla_1 {E_{\rm frame}}_2&=-\nabla_2 {E_{\rm frame}}_1=({q_{\mathrm{twist}}}/2){E_{\rm frame}}_3,&
\nabla_1 {E_{\rm frame}}_3&=\nabla_3 {E_{\rm frame}}_1=-({q_{\mathrm{twist}}}/2){E_{\rm frame}}_2,\\
\nabla_2 {E_{\rm frame}}_3&=\nabla_3 {E_{\rm frame}}_2=({q_{\mathrm{twist}}}/2){E_{\rm frame}}_1,&
\nabla_i {E_{\rm frame}}_i&=0\quad\text{(no sum)} .
\end{aligned}
$$

With the curvature convention above, $\mathcal R({E_{\rm frame}}_1,{E_{\rm frame}}_2){E_{\rm frame}}_2=-({q_{\mathrm{twist}}}^2/4+{q_{\mathrm{twist}}}^2/2){E_{\rm frame}}_1$. The sectional curvatures in planes $12,13,23$ are $-3{q_{\mathrm{twist}}}^2/4,{q_{\mathrm{twist}}}^2/4,{q_{\mathrm{twist}}}^2/4$, hence $R_h=-{q_{\mathrm{twist}}}^2/2$. This anisotropy concerns spatial isometries. Local orthonormal frames still have Lorentz gauge freedom.

### An exact subsector

Choose spatial Clifford multiplication $C_j=\mathrm{i}\sigma_j$ with Pauli matrices $\sigma_j$, so $C_1C_2C_3=I$. Write ${\Gamma_{\rm conn}}_{ijk}=h(\nabla_i {E_{\rm frame}}_j,{E_{\rm frame}}_k)$. In the periodic frame the Riemannian Dirac operator is

$$
D_\Sigma=\sum_i C_i {E_{\rm frame}}_i+
\tfrac14\sum_{ijk}{\Gamma_{\rm conn}}_{ijk}C_i C_j C_k
=\sum_i C_i {E_{\rm frame}}_i+\tfrac {q_{\mathrm{twist}}}4 I .
$$

Indeed the three derivative directions contribute ${q_{\mathrm{twist}}},{q_{\mathrm{twist}}},-{q_{\mathrm{twist}}}$ to the triple sum before multiplication by $1/4$. Reversing the Clifford convention reverses the overall sign of $D_\Sigma$. Compare the full spectrum with [G2], allowing for conventions.

A spinor independent of $z$ is periodic in $x,y$. On $e^{2\pi \mathrm{i}({r_{\mathrm{wave}}}x+{s_{\mathrm{wave}}}y)}v_0$ with $({r_{\mathrm{wave}}},{s_{\mathrm{wave}}})\in\mathbb Z^2$ and constant two-spinor $v_0$, the spatial matrix and eigenvalues are

$$
\tfrac {q_{\mathrm{twist}}}4 I-2\pi\left(\tfrac {r_{\mathrm{wave}}}{l_{\mathrm{x}}}\sigma_1+\tfrac {s_{\mathrm{wave}}}{l_{\mathrm{y}}}\sigma_2\right),
\qquad \lambda_\pm=\tfrac {q_{\mathrm{twist}}}4\pm2\pi\sqrt{{r_{\mathrm{wave}}}^2/{l_{\mathrm{x}}}^2+{s_{\mathrm{wave}}}^2/{l_{\mathrm{y}}}^2}.
$$

The four-component energies are $\pm\sqrt{{m_{\mathrm{fermion}}}^2+\lambda_\pm^2}$. For ${l_{\mathrm{x}}}={l_{\mathrm{y}}}={L_{\mathrm{shape}}}$, ${l_{\mathrm{z}}}=8\pi {L_{\mathrm{shape}}}$, mode $(1,0)$ has $\lambda_-=0$. A massless test field then has a zero mode. The geometry alone guarantees no positive gap throughout this family. A finite-volume excitation energy and the coefficient ${m_{\mathrm{fermion}}}$ of a local mass term are different observables.

### An exactly solvable torsion variant

Keep the metric fixed and add $\frac{{u_{\mathrm{torsion}}}}{2}\varepsilon_{ijk}{E_{\rm frame}}_k$ to $\nabla_i {E_{\rm frame}}_j$, summing over $k$, with constant real ${u_{\mathrm{torsion}}}$ of inverse-length dimension and no time components. This gives a metric connection with spatial torsion ${u_{\mathrm{torsion}}}\varepsilon_{ijk}{E_{\rm frame}}_k$. Its spatial Dirac operator shifts by $({u_{\mathrm{torsion}}}/8)\sum\varepsilon_{ijk}C_i C_j C_k=3{u_{\mathrm{torsion}}}I/4$. Replace $D_\Sigma$ by $D_\Sigma+3{u_{\mathrm{torsion}}}I/4$ in section 04. The shift is bounded and self-adjoint. The massive Hamiltonian still squares to a positive operator bounded below by ${m_{\mathrm{fermion}}}^2$. This is externally prescribed torsion. The Cartan equation would require a matching spin source.

## 07  A vacuum counterexample on the same space

**Operational choice.** Mach's principle has several formulations [M1] [M2]. Test the strong version invoked in the proposal. Matter alone must select inertial geometry up to gauge, with no independent gravitational initial data and no nondegenerate empty universe. By contrast, a weaker question asks which components of an initial slice respond to a specified current after other data have been fixed.

For the prescribed metric in section 04, $\psi=0$ is a classical solution on exactly the same geometry. The quantum vacuum also differs conceptually from turning off a classical field. It may have nonzero renormalized stress energy. For dynamical gravity, the spin-free vacuum sector of the minimal theory in section 05 reduces to ordinary vacuum general relativity. Test that sector directly.

### The constraint equations

Set $\Lambda=0$. Use positive $h$ and define the sign of the momentum density ${J_{\rm matter}}$ by the second equation. For second fundamental form $K$ (distinct from the contorsion in section 05), $\tau=\mathrm{tr}_h K$, energy density $\rho$ and spatial derivative $D$, the constraints are

$$
R_h+\tau^2-|K|_h^2=16\pi G\rho,\qquad
D^j(K_{ij}-\tau h_{ij})=8\pi G {J_{\rm matter}}_i .
$$

Choose the nilmanifold metric of section 06 and $K={H_{\mathrm{slice}}}h$ with constant ${H_{\mathrm{slice}}}$. Then ${J_{\rm matter}}=0$, $\tau=3{H_{\mathrm{slice}}}$ and $|K|^2=3{H_{\mathrm{slice}}}^2$, giving

$$
16\pi G\rho=-{q_{\mathrm{twist}}}^2/2+6{H_{\mathrm{slice}}}^2 .
$$

**Empty data.** Take ${H_{\mathrm{slice}}}=\pm {q_{\mathrm{twist}}}/\sqrt{12}$. Both constraints hold with $\rho={J_{\rm matter}}=0$. Choose vacuum, with no matter fields at all. The smooth vacuum development theorem gives a globally hyperbolic spacetime containing these data [M3] [M4]. Its spatial metric is nondegenerate. No claim of eternal regularity, ultrastatic evolution or descent to the time circle is needed.

**Positive matter data.** Take ${H_{\mathrm{slice}}}={q_{\mathrm{twist}}}/2$. Now $\rho={q_{\mathrm{twist}}}^2/(16\pi G)>0$, consistent for instance with initially comoving dust. Integrating gives $\int_\Sigma\rho\,dV_h=\rho\,{l_{\mathrm{x}}}{l_{\mathrm{y}}}{l_{\mathrm{z}}}/2>0$. The gravitational terms balance this energy. Compactness supplies no law requiring the matter contribution alone to integrate to zero.

### A separate test of the proposed metric

In the lifted metric of section 03, $\det A_{\rm map}=1$ fixes the spatial volume form in time. Thus $\tau=\pm\partial_t\log\sqrt{\det h_t}=0$. The new horizontal coframe preserves the area form, so $R_{h_t}=-{q_{\mathrm{twist}}}^2/2$ as before. The torsion-free Einstein constraint would require $16\pi G\rho=-{q_{\mathrm{twist}}}^2/2-|K|^2<0$. The ultrastatic case has $K=0$. Both are useful prescribed backgrounds. Neither is a self-consistent nonnegative-density solution under these assumptions. The vacuum data above use a different evolution.

## 08  How much can a matter current determine?

The momentum constraint offers a precise replacement for a vague global inertia claim. On a closed slice with constant $\tau$, write the trace-free part of $K$ as a divergence-free tensor ${\sigma_{\rm free}}$ plus a longitudinal part $LW$ [M3],

$$
K=\tfrac{\tau}{3}h+{\sigma_{\rm free}}+LW,\quad
(LW)_{ij}=D_i W_j+D_j W_i-\tfrac23 h_{ij}D_k W^k,\quad
D^j(LW)_{ij}=8\pi G {J_{\rm matter}}_i .
$$

Here $\sigma_{\rm free}$ is also trace-free. Integrating by parts for any smooth ${X_{\rm field}}$ gives

$$
8\pi G\int_\Sigma {X_{\rm field}}^i{J_{\rm matter}}_i\,dV_h
=-\tfrac12\int_\Sigma (L X_{\rm field})^{ij}(LW)_{ij}\,dV_h .
$$

The source must be orthogonal to conformal Killing fields. This condition replaces an ill-defined sum of vectors from different tangent spaces. For general nonconstant $\tau$, testing the original momentum constraint against Killing fields still gives zero. There is no general componentwise zero-momentum law.

The elliptic self-adjoint operator $\mathrm{div}\,L$ has kernel $\ker L$ by this identity. On a closed manifold the Fredholm alternative gives $W$ modulo this kernel for compatible smooth ${J_{\rm matter}}$. Thus $LW$ is unique given $h$ and the source. Solving the other constraint remains necessary.

### An explicit current on the nilmanifold

Let ${J_{\rm matter}}={j_{\mathrm{flow}}}\theta_{\rm frame}^1$ with constant ${j_{\mathrm{flow}}}$, take $W={w_{\mathrm{flow}}}{E_{\rm frame}}_1$, ${\sigma_{\rm free}}=0$ and $\tau=3{H_{\mathrm{slice}}}$. The connection in section 06 gives $(LW)_{23}=(LW)_{32}=-{q_{\mathrm{twist}}}{w_{\mathrm{flow}}}$, with all other entries zero. The divergence is $-{q_{\mathrm{twist}}}^2{w_{\mathrm{flow}}}\theta_{\rm frame}^1$. Consequently

$$
{w_{\mathrm{flow}}}=-\frac{8\pi G {j_{\mathrm{flow}}}}{{q_{\mathrm{twist}}}^2},\qquad
{s_{\mathrm{shear}}}=K_{23}=\frac{8\pi G {j_{\mathrm{flow}}}}{{q_{\mathrm{twist}}}},\qquad
16\pi G\rho=6{H_{\mathrm{slice}}}^2-\frac{{q_{\mathrm{twist}}}^2}{2}-2{s_{\mathrm{shear}}}^2 .
$$

For fixed ${j_{\mathrm{flow}}}$ and ${q_{\mathrm{twist}}}$ take $|{H_{\mathrm{slice}}}|$ large enough that $\rho>|{j_{\mathrm{flow}}}|$. These are admissible matter projections, for example for tilted dust with speed $|{j_{\mathrm{flow}}}|/\rho$ and rest density $\rho-{j_{\mathrm{flow}}}^2/\rho$. Changing ${j_{\mathrm{flow}}}$ at fixed ${H_{\mathrm{slice}}}$ changes the required density too. This is a constraint calculation with a specified source, independent of the free Dirac model.

### Same initial matter, different shear

Set ${j_{\mathrm{flow}}}=0$ and start with the positive dust data ${H_{\mathrm{slice}}}_0={q_{\mathrm{twist}}}/2$ of section 07. Now add ${\sigma_{\rm free}}=\mathrm{diag}({d_{\mathrm{free}}},-{d_{\mathrm{free}}},0)$ in the orthonormal frame and choose $H_{\rm shear}^2={H_{\mathrm{slice}}}_0^2+{d_{\mathrm{free}}}^2/3$. The connection gives $\mathrm{div}\,{\sigma_{\rm free}}=0$. Its squared norm $2{d_{\mathrm{free}}}^2$ cancels the increase $6(H_{\rm shear}^2-{H_{\mathrm{slice}}}_0^2)$ in the trace contribution. The same $h$, density and initial dust velocity admit different shear norms, an invariant distinction on the marked slice.

> **Limit.** The current fixes one part of the shear. Complete matter histories were never held fixed. A prediction for gyroscope precession would require evolution and a physical reference frame.

## 09  What scattering symmetries can establish

### 1. Coleman–Mandula

**Scope.** Consider the ordinary massive four-dimensional setting of [T1]. A connected unitary symmetry group contains a subgroup locally isomorphic to the Poincaré group. Symmetries preserve one-particle states, act by tensor products on multiparticle states and commute with the scattering operator. One needs positive-energy particle types with finite species count below each finite mass bound, weak analyticity of elastic amplitudes, genuine scattering for incident pairs away from exceptional energies, and regularity of the generator kernels as distributions. The conclusion is a local direct product of Poincaré and internal symmetries.

**Test.** The cyclic version has neither a Cauchy evolution nor the usual temporal asymptotic regions. The lifted models have Cauchy evolution. The ultrastatic model has time translations, but the spatial curvature from section 06 excludes the full group of Minkowski motions as spacetime isometries. Spatial momenta do not provide ordinary continuous mass shells. Also, the free theory lacks the required nontrivial scattering. An arbitrary abstract symmetry of a Hilbert space cannot fill these roles.

For an explicit surviving symmetry, let $U_{\rm phase}\psi=e^{\mathrm{i}\vartheta_{\rm phase}}\psi$. Every spin lift $V_{\rm lift}$ of a spin-preserving spatial isometry commutes with this constant phase. Thus even with the missing hypotheses there is an elementary commuting example. A nontrivial mixture would require new conserved generators, their algebra and an action on physical observables.

### 2. Haag–Łopuszański–Sohnius

**Scope.** This result classifies graded symmetries visible on the S-matrix [T2]. Generators act additively with the grading on asymptotic states. The massive analysis assumes a finite set of particle types per mass multiplet and the usual nontrivial relativistic scattering framework without long-range complications. With translations $P_\mu$, Weyl indices $\alpha,\dot\beta$ and flavor indices $I,J$, the familiar allowed structure includes

$$
\{Q^I_\alpha,\bar Q_{\dot\beta J}\}
=2\delta^I{}_J\sigma^\mu_{\alpha\dot\beta}P_\mu,\qquad
\{Q^I_\alpha,Q^J_\beta\}=\epsilon_{\alpha\beta}Z^{IJ}
$$

up to normalization, with possible central charges. The idealized massless conformal case has separate qualifications. The result allows supersymmetry.

**Test.** Neither geometry supplies the requisite scattering representation. A frame with torsion gives neither odd charges nor a bosonic superpartner sector. To assert a new symmetry one must define its charges, verify conservation, the graded Jacobi identities, positivity and invariance of the dynamics. The repaired CAR field obeys ordinary fermion statistics.

**An independent restriction.** Verch's curved-spacetime spin-statistics theorem [G7] concerns a locally covariant family of fields on globally hyperbolic spin backgrounds with causal propagation, a fixed field type and standard Minkowski behavior. Wrong statistics would force triviality under its assumptions. One background alone cannot establish those assumptions. Losing the flat scattering setup does not by itself authorize exotic statistics.

## 10  What a massless particle can carry

### 3. Weinberg–Witten

The two restrictions in [T3] concern matrix elements of local operators between physical massless states in a Lorentz-invariant Minkowski theory. Let ${\lambda_{\mathrm{spin}}}$ now denote helicity. Use the usual normalization of momentum eigenstates and require the appropriate Lorentz-covariant matrix elements, conservation and a well-defined forward limit that reproduces the charge or momentum.

| Operator and charge | Restriction |
|---|---|
| Conserved four-current $J^\mu$ | A massless particle with helicity magnitude greater than $1/2$ cannot carry a nonzero charge of that current. |
| Conserved stress tensor $T^{\mu\nu}$ | A massless particle with helicity magnitude greater than $1$ cannot carry four-momentum generated by that tensor. |

### Why the thresholds differ

For distinct, noncollinear future null momenta, boost to the center-of-momentum frame where their spatial parts are opposite. Equal-helicity initial and final states have opposite angular momentum projections on their common axis. The matrix element must accommodate a projection change of $2|{\lambda_{\mathrm{spin}}}|$. A four-vector supplies projections at most one in magnitude and a rank-two tensor at most two. Covariance transports the resulting zero back. Taking the forward limit conflicts with a nonzero charge or momentum above the corresponding bound. This argument uses no interacting S-matrix.

### Apply the test to the repaired geometry

Local changes of orthonormal frame still act by Lorentz transformations. What is missing is the global family of flat-space momentum and helicity states and their transformation law that the argument uses. The massive field constructed here provides no massless high-spin candidate in the first place.

A local covariantly conserved matter tensor is perfectly possible. For a symmetric on-shell tensor $T_{\mu\nu}$ with $\nabla_\mu T^{\mu\nu}=0$ and a Killing vector ${X_{\rm field}}$ in the torsion-free model,

$$
\nabla_\mu(T^{\mu\nu}{X_{\rm field}}_\nu)=T^{\mu\nu}\nabla_{(\mu}{X_{\rm field}}_{\nu)}=0,\qquad
Q_{\rm symmetry}=\int_{\Sigma_t}{n_{\rm normal}}_\mu T^{\mu\nu}{X_{\rm field}}_\nu\,dV_h .
$$

**Example.** The ultrastatic Killing field $\partial_t$ defines a conserved matter energy. This single charge falls short of a Poincaré four-vector of translation generators. Gemini's suggestion that only pseudotensors or zero-energy constraints remain conflates matter stress with the separate localization problem for gravitational energy. Any emergent flat-space limit must be checked again.

## 11  Doubling depends on a lattice operator

### 4. Nielsen–Ninomiya

The original result [T4] constrains the net chirality of Weyl species in a class of lattice models. For a precise test, take the free four-dimensional Euclidean translation-invariant Dirac formulation in section 2 of [T5]. With lattice spacing ${\ell_{\rm grid}}$, these four requirements cannot hold simultaneously.

**Locality and periodicity.** The momentum symbol ${D_{\mathrm{grid}}}(p)$ is analytic and periodic in every component with period $2\pi/{\ell_{\rm grid}}$.

**Continuum behavior.** Near zero, ${D_{\mathrm{grid}}}(p)=\mathrm{i}\sum_\mu{\gamma_{\rm grid}}_\mu p_\mu+O({\ell_{\rm grid}} |p|^2)$ with Euclidean Clifford matrices.

**Single zero.** The symbol is invertible away from zero modulo the periods.

**Naive chiral symmetry.** $\gamma_5{D_{\mathrm{grid}}}+{D_{\mathrm{grid}}}\gamma_5=0$ exactly.

### A diagnostic you can calculate

For the central difference, ${D_{\mathrm{grid}}}(p)=\mathrm{i}\sum_\mu{\gamma_{\rm grid}}_\mu\sin({\ell_{\rm grid}} p_\mu)/{\ell_{\rm grid}}$. Each component has two inequivalent zeros, so four dimensions give $2^4=16$ corners modulo periodicity. The derivative signs at a corner multiply to $(-1)^{h_{\rm corner}}$ if $h_{\rm corner}$ components equal $\pi/{\ell_{\rm grid}}$. There are eight of each orientation. This is a demonstration for that operator, independent of any proposed discretization of $\Sigma$.

![Periodic sine symbol with one rising and one falling zero per period](figures/doubling.png)

*Figure 2. Set u equal to momentum times lattice spacing. The two marked endpoints are identified. The slopes of the two inequivalent zeros have opposite signs.*

### What would resolve the claim?

The discrete subgroup $\Gamma$ identifies points of a smooth space. It supplies no numerical mesh, spinor hopping rule or ultraviolet cutoff. Noncommuting translations alone do not count chiral modes. Specify a family ${D_{\mathrm{grid}}}_{\ell_{\rm grid}}$, its spin transport, adjoint, locality, chiral relation and continuum spectrum. For a gauge theory check anomaly consistency too. A known change is the Ginsparg–Wilson relation $\{\gamma_5,{D_{\mathrm{grid}}}\}={\ell_{\rm grid}} {D_{\mathrm{grid}}}\gamma_5{D_{\mathrm{grid}}}$ [T5]. Realizing such a regulator here would require further work.

## 12  What Haag's theorem compares

### 5. Haag and the Hall–Wightman argument

**Representative version.** To avoid attaching one list of axioms to every variant, use the neutral scalar Minkowski formulation [T6] [T7]. Take sufficiently well-defined equal-time canonical fields with irreducible equal-time representations, Euclidean covariance on a spatial slice and a unique invariant vacuum in each theory. Suppose a single unitary intertwines the two sets of canonical data at the same time. Include the standard relativistic covariance, vacuum, locality and positive-energy spectrum assumptions of the Wightman setting.

**Equal time.** Spatial translations and rotations act in the same way on the identified fields. Irreducibility fixes their implementing transformations up to phases. With the usual Euclidean group relations and vacuum uniqueness the vacuum vectors correspond up to a phase. Equal-time vacuum correlators agree.

**Beyond equal time.** In four-dimensional Minkowski space Lorentz covariance transports equal-time information to suitable spacelike configurations. Analytic continuation using the spectrum condition then gives equality of the vacuum functions through order four in the Hall–Wightman result. For the two-point function one can see the key step directly. A spacelike separation can be boosted to zero time separation. With one massive field free, the free two-point function implies freeness under the Jost–Schroer hypotheses [T8].

> **Consequence.** This obstructs an exact interaction picture with the stated properties. It does not exclude interacting quantum field theories or perturbative calculations. The scalar proof identifies the issue. Applying a spinor version requires its own hypotheses.

### Why the finite-volume argument fails

On the time circle there is no such global time slice for ordinary Cauchy evolution. On the repaired product there are Cauchy slices, but no full Minkowski boost action or associated joint translation spectrum. Section 04 also supplies no interacting comparison field. A symmetry-based step in this proof is therefore unavailable.

Stone–von Neumann concerns regular irreducible representations of the Weyl canonical commutation relations for finitely many canonical pairs with fixed central character. The Dirac field uses CAR. For finitely many fermion modes the algebra is a matrix algebra. Compactifying space leaves infinitely many modes. Neither finite-dimensional uniqueness argument applies.

**Test the stronger claim directly.** Even when the one-particle spaces can be identified, the operators representing the same observables need not be unitarily intertwined. The next calculation uses two free masses to disprove the claimed guarantee. It makes no assumption about existence of an interacting representation.

## 13  A compact-space counterexample to uniqueness

Fix the ultrastatic metric, periodic spin frame and identity identification of the **equal-time** CAR algebra. Consider two positive masses ${m_{\mathrm{fermion}}}\ne m_{\rm ref}$. Section 04 gives pure quasifree polarizations $P_m,P_{m_{\rm ref}}$. The projection case of the CAR equivalence criterion (Theorem 1 of [T9]) requires $P_m-P_{m_{\rm ref}}$ to be Hilbert–Schmidt. For projections the square roots are the projections themselves. The complementary projections give the same test, and pure representations are irreducible.

### Reduce the question to two by two matrices

For each spatial eigenvector with eigenvalue $\lambda$, put $E_m=\sqrt{\lambda^2+{m_{\mathrm{fermion}}}^2}$. The corresponding block of the positive projection and the squared Hilbert–Schmidt distance between blocks are

$$
\begin{aligned}
P_m(\lambda)&=\tfrac12\left[I+\frac{\lambda\sigma_1+{m_{\mathrm{fermion}}}\sigma_3}{E_m}\right],\\
d_\lambda^2&=\mathrm{tr}\big[(P_m(\lambda)-P_{m_{\rm ref}}(\lambda))^2\big]\\
&=1-\frac{\lambda^2+{m_{\mathrm{fermion}}}m_{\rm ref}}{E_m E_{m_{\rm ref}}}
=\frac{({m_{\mathrm{fermion}}}-m_{\rm ref})^2}{2\lambda^2}+O(|\lambda|^{-4}).
\end{aligned}
$$

This follows from $\mathrm{tr}(\sigma_i\sigma_j)=2\delta_{ij}$. A useful exact check is $(E_m E_{m_{\rm ref}})^2-(\lambda^2+{m_{\mathrm{fermion}}}m_{\rm ref})^2=\lambda^2({m_{\mathrm{fermion}}}-m_{\rm ref})^2$. Every summand is nonnegative.

### The center-independent modes already diverge

Take only the plus branch from section 06 and the integer pairs with $\max(|{r_{\mathrm{wave}}}|,|{s_{\mathrm{wave}}}|)={N_{\mathrm{shell}}}\ge1$. The shell contains $(2{N_{\mathrm{shell}}}+1)^2-(2{N_{\mathrm{shell}}}-1)^2=8{N_{\mathrm{shell}}}$ orthogonal spatial modes. For fixed ${l_{\mathrm{x}}},{l_{\mathrm{y}}},{l_{\mathrm{z}}}$, their positive eigenvalues grow between two positive multiples of ${N_{\mathrm{shell}}}$. Therefore, for some constant $C_{\rm sum}>0$ and sufficiently large ${N_{\mathrm{shell}}}_0$,

$$
\|P_m-P_{m_{\rm ref}}\|_{\rm HS}^2
\ \ge\ \sum_{N_{\rm shell}={N_{\rm shell}}_0}^{\infty}8{N_{\mathrm{shell}}}\,\frac{C_{\rm sum}}{{N_{\mathrm{shell}}}^2}
\ =\ \infty .
$$

> **Conclusion.** On this same compact spatial manifold the two Fock representations fail the equivalence test under the stated identification. This is an ultraviolet obstruction. Long wavelengths play no role.

Each vacuum is a state for its own mass and evolution. D'Antoni and Hollands [G8] prove local quasi-equivalence of quasifree Hadamard states for a fixed free Dirac field. We changed the mass and tested global intertwining under a specified identification of Cauchy data. This is stronger than abstract isomorphism of Hilbert spaces. The counterexample to finite-volume uniqueness is independent of Haag's theorem.

**Numerical check.** In common units take ${l_{\mathrm{x}}}={l_{\mathrm{y}}}={l_{\mathrm{z}}}=1$, ${m_{\mathrm{fermion}}}=1$ and $m_{\rm ref}=2$. The plus-branch partial sums over shells 1 through 8, 32 and 128 are 0.1963030, 0.3024184 and 0.4116735. The shell bound proves divergence even though the growth is slow.

## 14  A research model with explicit limits

### Choose the model that answers the question

| Layer | Inputs and justified output |
|---|---|
| Geometry | The specified lattice, base twist and coframe give a compact spin mapping torus. A closed timelike observer excludes global hyperbolicity. |
| Free field | The cover restores a Cauchy problem. Its ultrastatic specialization gives a free Hadamard state and the explicit sector in section 06. |
| Gravity | The same spatial manifold carries separate vacuum and matter data. After fixing geometric inputs, the momentum constraint determines longitudinal shear. |
| Interactions | Einstein–Cartan elimination suggests a local effective interaction. No coupled quantum solution or dynamically generated fermion mass has been derived. |

### A quantitative experiment

For ${l_{\mathrm{x}}}={l_{\mathrm{y}}}={L_{\mathrm{shape}}}$ and ${l_{\mathrm{z}}}={\chi_{\mathrm{shape}}} {L_{\mathrm{shape}}}$, compare the two center-independent modes at $(1,0)$ on the ultrastatic product. Their energy magnitudes obey

$$
{L_{\mathrm{shape}}}^2 E_{{\rm shape},\pm}^2=({m_{\mathrm{fermion}}}{L_{\mathrm{shape}}})^2+({\chi_{\mathrm{shape}}}/4\pm2\pi)^2,\qquad
{L_{\mathrm{shape}}}^2(E_{{\rm shape},+}^2-E_{{\rm shape},-}^2)=2\pi{\chi_{\mathrm{shape}}} .
$$

The common mass term cancels. The difference of squared frequencies is a direct diagnostic of the supplied geometry in this model. At ${\chi_{\mathrm{shape}}}=8\pi$ the lower energy equals ${m_{\mathrm{fermion}}}$. Holding ${m_{\mathrm{fermion}}}$ fixed and changing ${\chi_{\mathrm{shape}}}$ moves the levels without creating a new mass term. This prediction is internal to the model. No observation of cosmological topology is claimed.

### What a stronger theory would have to supply

**Inertia.** Choose a specific matter action and evolution, prescribe which gravitational data remain free, and compute relational observables. One example is the precession of a Fermi–Walker transported axis relative to identified matter worldlines. A uniqueness claim must exclude inequivalent geometries with identical specified matter data. A no-vacuum postulate would require new dynamics or restrictions justified independently.

**Particles and symmetries.** Define which observables count as particles, charges and collision amplitudes. A decompactification or local flat limit can restore assumptions lost in finite volume. Test that limit explicitly before inferring a new particle sector. Similarly, test the ultraviolet regulator separately from the cosmological topology.

**Reproducibility.** The accompanying Python check evaluates the Lie brackets, curvature, spin term, current example, shell counts, projections and lattice signs. It checks algebraic steps. The causal and infinite-sum conclusions rely on the proofs above.

## 15  The saved proposal and its missing space

**A second answer.** The 77-page Google AI Mode printout [P2] dated December 29, 2026 proposes a *Machian Teleparallel Non-Commutative Spinor Manifold*. Its summary is on pages 71–75. It uses a matter-defined coframe and a deformed product. The live answer studied in sections 02–14 used a mapping torus and Einstein–Cartan coupling. Here “printout” means [P2]. We cross-check its equations against the 48-page text export [P3].

### The coframe fails even in homogeneous matter

A compact globally hyperbolic spacetime without boundary is already excluded by section 03. Give the new construction the benefit of real time ${\tau_{\mathrm{label}}}$ and connected compact spatial leaves. In adapted coordinates, the prescription on printout pages 16–18 uses

$$
{\sigma_{\mathrm{path}}}(x_{\rm event},y_{\rm event})=\inf_{\gamma_{\rm path}}\left(\int_0^1
|{\rho_{\rm cond}}({\gamma_{\rm path}}(s_{\rm path}))\,d{\tau_{\mathrm{label}}}(\tfrac{d\gamma_{\rm path}}{ds_{\rm path}})|\,ds_{\rm path}\right)^2,\qquad
{P_{\mathrm{path}}}_{\mu\nu_{\rm end}}=-\partial_\mu\partial_{\nu_{\rm end}}{\sigma_{\mathrm{path}}}+
{\alpha_{\mathrm{path}}}\,\partial_\mu{\sigma_{\mathrm{path}}}\,\partial_{\nu_{\rm end}}{\sigma_{\mathrm{path}}} ,
$$

where the end index refers to $y_{\rm event}$ and ${\rho_{\rm cond}}$ denotes a scalar condensate. For any two points on one leaf take a path in that leaf. The integrand vanishes. By nonnegativity ${\sigma_{\mathrm{path}}}=0$ on the whole equal-time product of that leaf with itself. Its tangential derivatives there, including the mixed spatial derivatives, vanish wherever defined. Consequently

$$
{P_{\mathrm{path}}}_{i j_{\rm end}}=0,\qquad
\mathcal N(x_{\rm event})=\int_{\Sigma_{\tau_{\rm label}(x_{\rm event})}}d^3z_{\rm sample}\,\sqrt{|\det {P_{\mathrm{path}}}_{i j_{\rm end}}(x_{\rm event},z_{\rm sample})|}\,{\rho_{\rm cond}}(z_{\rm sample})=0.
$$

The proposed kernel divides by $\mathcal N$. With constant ${\rho_{\rm cond}}_0$ any path monotone in time attains the lower bound $|{\rho_{\rm cond}}_0|^2({\tau_{\mathrm{label}}}_{x_{\rm event}}-{\tau_{\mathrm{label}}}_{y_{\rm event}})^2$. Even away from equal time, ${P_{\mathrm{path}}}$ then has rank at most one. Replacing the normalization alone cannot yield a rank-four coframe from a purely temporal projector.

### What the vacuum limit actually says

At zero matter this prescription is undefined. Even an independently imposed $e^a{}_\mu=0$ destroys the inverse tetrad in the Dirac operator and the Lorentzian metric used to define causality. Such a point could be excluded from a theory's configuration space. It cannot serve as an ordinary solution of the displayed equations. The strong Mach claim therefore fails at the level of existence, before any uniqueness question.

## 16  Test the product, connection and variation

### A spatial bivector still needs the Jacobi identity

On printout pages 15–16 the coordinate commutator is proportional to a spin-dependent ${\theta_{\rm bracket}}^{\mu\nu}$. Antisymmetry and ${\theta_{\rm bracket}}^{\mu\nu}\partial_\nu{\tau_{\mathrm{label}}}=0$ make it spatial. An associative deformation with first-order bracket ${\theta_{\rm bracket}}$ requires the ordinary Poisson identity [S1],

$$
{\theta_{\rm bracket}}^{i\ell}\partial_\ell{\theta_{\rm bracket}}^{jk}
+{\theta_{\rm bracket}}^{j\ell}\partial_\ell{\theta_{\rm bracket}}^{ki}
+{\theta_{\rm bracket}}^{k\ell}\partial_\ell{\theta_{\rm bracket}}^{ij}=0 .
$$

This follows by expanding the Jacobi identity of the associative commutator. A general nonzero right side contradicts it. For example on a spatial chart take $\{x,y\}=1$, $\{y,z\}=-y$, $\{z,x\}=x$. The cyclic sum on $x,y,z$ is $-2$. This tests the proposed inference from spatiality. For the specific spin functional, Jacobi must be proved or imposed. A formal star product by itself supplies neither a normed $C^*$ completion nor a positive quantum state. A trace density ${w_{\mathrm{measure}}}$ with cyclic integration requires $\partial_i({w_{\mathrm{measure}}}{\theta_{\rm bracket}}^{ij})=0$ already at first order, by integration by parts.

### The displayed actions do not give the displayed equations

**Teleparallel connection.** A flat Lorentz connection admits local zero gauge. Global zero gauge requires trivial holonomy. Transforming the frame alone can affect the theory [S2]. Levi-Civita curvature can remain nonzero. In zero gauge put ${e_{\mathrm{frame}}}=\det(e^a{}_\mu)$ and use $T^\lambda{}_{\mu\nu}=e_a{}^\lambda(\partial_\mu e^a{}_\nu-\partial_\nu e^a{}_\mu)$. Differentiating the determinant and inverse gives

$$
\frac{\partial_\mu({e_{\mathrm{frame}}} e_a{}^\mu)}{{e_{\mathrm{frame}}}}=e_a{}^\nu e_b{}^\mu(\partial_\nu e^b{}_\mu-\partial_\mu e^b{}_\nu)=-e_a{}^\nu T^\lambda{}_{\lambda\nu}=-T_a .
$$

On printout page 7, $\mathrm{i}\gamma^a$ contracts the trace. With the torsion on page 6 and the trace order in [P3] on page 4, variation of the symmetrized commutative kinetic term gives $-\mathrm{i}\gamma^a T_a/2$ in the operator. The opposite trace convention would reverse that sign.

**Kernel variation.** In the commutative limit with fixed $W_{\rm kernel}^{-1}$, the gravity term on page 6 is proportional to the following weighted integral.

$$
\int d^4x_{\rm event}\,{e_{\mathrm{frame}}}(x_{\rm event})T_{\rm torsion}(x_{\rm event})F_{\rm int}(x_{\rm event}),\qquad
F_{\rm int}(x_{\rm event})=\int d^4y_{\rm event}\,W_{\rm kernel}^{-1}(x_{\rm event},y_{\rm event}).
$$

Its variation gives a weighted local Euler equation including derivatives of $F_{\rm int}$. It cannot in general give the convolution of Euler equations on page 8. A field-dependent kernel requires its own variation.

**Retardation.** Varying $\frac12\int B_{\rm scalar}(x_{\rm event})K_{\rm pair}(x_{\rm event},y_{\rm event})B_{\rm scalar}(y_{\rm event})\,dx_{\rm event}\,dy_{\rm event}$ gives $(K_{\rm pair}+K_{\rm pair}^{\mathsf T})B_{\rm scalar}/2$ for fixed measure and kernel. Retarding only one factor does not yield a purely retarded equation. A time step function alone also includes spacelike points. Choose an initial-value prescription and specify spatial versus spacetime integration.

## 17  Recalculate the claimed fermion dispersion

### First distinguish two types of mass

In the ordinary fixed-kernel limit of the bilinear interaction on printout pages 6–7, let ${B_{\mathrm{scalar}}}=\bar\psi\psi$ and ${K_{\mathrm{pair}}}$ be symmetric. The variation of

$$
-{\lambda_{\rm pair}}\int {B_{\mathrm{scalar}}}(x_{\rm event}){K_{\mathrm{pair}}}(x_{\rm event},y_{\rm event}){B_{\mathrm{scalar}}}(y_{\rm event})\,dx_{\rm event}\,dy_{\rm event}
$$

gives $-2{\lambda_{\rm pair}}({K_{\mathrm{pair}}}{B_{\mathrm{scalar}}})(x_{\rm event})\psi(x_{\rm event})$. On a constant background ${B_{\mathrm{scalar}}}_0$, the linearization contains both

$$
-2{\lambda_{\rm pair}}({K_{\mathrm{pair}}}{B_{\mathrm{scalar}}}_0)\,\delta\psi(x_{\rm event})
\quad\text{and}\quad
-2{\lambda_{\rm pair}}({K_{\mathrm{pair}}}\delta {B_{\mathrm{scalar}}})(x_{\rm event})\,\psi_0,\qquad
\delta {B_{\mathrm{scalar}}}=\delta\bar\psi\,\psi_0+\bar\psi_0\,\delta\psi .
$$

Suppressing $\delta {B_{\mathrm{scalar}}}$ leaves a constant mass for a normalized translation-invariant kernel. The replacement by a convolution on $\delta\psi$ itself on printed page 20 changes the interaction. If the coframe, measure, kernel or product depends on the fields, further variations are required.

### Grant the convolution as a new ansatz

For constant real spatial ${\theta_{\rm bracket}}$ and smooth, rapidly decreasing kernel $K_{\rm spatial}$ on flat space, the Moyal plane-wave multiplier for momenta $\mathbf p_{\rm ref},\mathbf p$ is $\exp(-\mathrm{i}{p_{\rm ref}}_i{\theta_{\rm bracket}}^{ij}p_j/2)$. Spatial integration pairs $\mathbf p_{\rm ref}=-\mathbf p$ with $\mathbf p$, so the phase is unity. Equivalently, the shift in the Gaussian lies perpendicular to $\mathbf p$. With the normalized Gaussian of width ${\xi_{\mathrm{width}}}$ on page 21,

$$
\int d^3\mathbf y_{\rm space}\, K_{\rm spatial}(\mathbf x_{\rm space}-\mathbf y_{\rm space})\star_{\mathbf y_{\rm space}} e^{\mathrm{i}\mathbf p\cdot\mathbf y_{\rm space}}
=e^{\mathrm{i}\mathbf p\cdot\mathbf x_{\rm space}}e^{-{\xi_{\mathrm{width}}}^2|\mathbf p|^2/4}.
$$

There is no extra transverse damping factor in this integral. Constant spinors also commute with scalar plane waves. A polarized exchange self-energy would need an actual propagator and an exchange calculation.

### Grant an independent axial potential as well

Treat the stated momentum-space ${M_{\mathrm{eff}}},{\mu_{\mathrm{axial}}}$ as real scalar functions. Multiplication of the printed equation by $\gamma^0$ gives ${H_{\mathrm{energy}}}=\boldsymbol\alpha\cdot\mathbf p+{\beta_{\rm Dirac}} {M_{\mathrm{eff}}}+{\mu_{\mathrm{axial}}}\Sigma_3$, with $\Sigma_3=\gamma^0\gamma^3\gamma^5$. Its square has cross term $2{\mu_{\mathrm{axial}}}(p_z\gamma^5+{M_{\mathrm{eff}}}{\beta_{\rm Dirac}}\Sigma_3)$. The two matrices inside anticommute and square to $I$. Hence

$$
E_{{\rm axial},\pm}^2=p_\perp^2+\left(\sqrt{p_z^2+{M_{\mathrm{eff}}}^2}\pm{\mu_{\mathrm{axial}}}\right)^2 .
$$

The angle-dependent mass factor on page 22 is erroneous. At rest the two squared energies are $(|{M_{\mathrm{eff}}}|\pm{\mu_{\mathrm{axial}}})^2$. These branches describe a stipulated one-body operator. They do not establish a condensate calculation, chiral lattice spectrum or ultraviolet finiteness.

## 18  From a tensor operator to a graviton

### Recheck the five theorem claims for this version

**Scattering.** The table on printout page 73 promotes the Coleman–Mandula conclusion to an assumption. A coordinate commutator supplies no coproduct, conserved generators or scattering symmetry. Haag–Łopuszański–Sohnius starts with graded charges acting on scattering states. A nonlocal interaction alone does not test those assumptions. Correlations at spacelike separation need not imply a nonzero spacelike commutator.

**Massless states.** An asymmetric tetrad source is one candidate operator. Asymmetry alone cannot disprove Weinberg–Witten. Even a nonsymmetric rank-two operator has rotation weights of magnitude at most two. One must test whether an appropriate conserved covariant operator exists on physical states, including any admissible improvement. Violating a hypothesis still supplies no particle.

**Doubling and Haag.** Gaussian suppression of a continuum mass leaves the high-momentum kinetic symbol. It supplies no lattice dispersion or count of zeros. The saved summary omits Haag's theorem, distinct from the graded result. No unitary interaction-picture map is given. Sections 11–13 explain both obstacles.

### Test the proposed tensor mode

On printed pages 23–27 a transverse, traceless bilinear and a two-fermion wave packet select angular momentum. An exact collinear pair has no transverse orbital motion. A finite-width packet can carry orbital angular momentum, but a bound state needs an isolated pole with the correct residue or a solved bound-state equation. The binding energy canceling the transverse kinetic contribution was inserted without that calculation.

Assume for testing the two-helicity kernel on page 51, with ${p_{\mathrm{wave}}}=|\mathbf p|>0$, $c_g^2>0$ and a fixed direction. Then

$$
\Omega_\pm^2=c_g^2{p_{\mathrm{wave}}}^2\pm4\mu_{\rm eff}{p_{\mathrm{wave}}},\qquad
\min_\pm\Omega_\pm^2<0\quad\text{for}\quad 0<{p_{\mathrm{wave}}}<4|\mu_{\rm eff}|/c_g^2 .
$$

A positive coefficient of $\omega^2$ checks the sign of this kinetic term only. Page 52 recognizes the unstable band. Excluding it requires the actual physical spectrum and a dimensionally consistent bound. For $c_g^2 {p_{\mathrm{wave}}}\gg4|\mu_{\rm eff}|$, the leading splitting $4\mu_{\rm eff}/c_g$ is frequency independent. Extrapolating it to all wavelengths, or to a cosmological phase without an evolution model, is unwarranted. Gauge constraints and other propagating sectors still require analysis.

## 19  Can the universe bounce in these equations?

### Audit the route to the cosmological equation

The usual local heat coefficients require an appropriate elliptic operator after Euclidean continuation [S3]. A field-dependent integral kernel and higher-derivative symbol require independent justification of that expansion. Even taking the printed coefficient of $s_{\rm heat}T_{\rm torsion}$ to be $1/3$, the proper-time prefactor on pages 29–30 gives $\frac12(4\pi)^{-2}(1/3)\Lambda_{\rm UV}^2=\Lambda_{\rm UV}^2/(96\pi^2)$ for the leading term. The reported coefficient is twice this, absent another multiplicity. Additional bare and logarithmic terms prevent inferring a universal power of density.

For the diagonal flat FLRW coframe in zero gauge, torsion has only time-space legs. With spatial ${\theta_{\rm bracket}}$, ${\theta_{\rm bracket}}^{\mu\nu}{\theta_{\rm bracket}}^{\rho\sigma}T^a{}_{\mu\rho}T_{a\nu\sigma}$ vanishes. This term cannot produce the quartic expansion-rate term claimed on printed page 34. A preferred spatial bivector also requires a check of isotropy or an averaging rule.

### Test the constraint on its own terms

Let ${B_{\mathrm{max}}}=H_{\max}^2(a)>0$ be finite, ${D_{\mathrm{density}}}=8\pi G_{\rm eff}\rho_{\rm tot}/3>0$ and $H=\dot a/a$. Printout page 35 gives $H^2(1-H^2/{B_{\mathrm{max}}})={D_{\mathrm{density}}}$, hence $H^2>{D_{\mathrm{density}}}$ for any real solution. The purported equivalent $H^2={D_{\mathrm{density}}}/(1+\rho_{\rm tot}/\rho_{\rm crit})$ gives $H^2<{D_{\mathrm{density}}}$ for positive densities. For the quartic set ${x_{\mathrm{rate}}}=H^2/{B_{\mathrm{max}}}$, ${y_{\mathrm{density}}}={D_{\mathrm{density}}}/{B_{\mathrm{max}}}$. Then ${x_{\mathrm{rate}}}=(1\pm\sqrt{1-4{y_{\mathrm{density}}}})/2$.

![A downward parabola with two intersections below the peak, one at the peak and none above](figures/bounce.png)

*Figure 3. Branches meet at a nonzero expansion-rate magnitude. A smooth bounce would require the origin.*

A smooth positive minimum needs $H=0$, hence ${D_{\mathrm{density}}}=0$. At the discriminant endpoint $H^2={B_{\mathrm{max}}}/2$, so changing branches cannot continuously reverse the sign of $H$. Page 46 gives discriminant $1-(a_{\rm crit}/a)^{11}$. At $a_{\min}=2^{-2/11}a_{\rm crit}$ ([P3] page 29) it equals $-3$. Thus the claimed minimum is outside the real domain.

**Independent check.** Put ${\delta_{\rm size}}=(a-a_{\min})/a_{\min}$. On page 47 the acceleration is proportional to $1-(1+{\delta_{\rm size}})^{-11}=11{\delta_{\rm size}}+O({\delta_{\rm size}}^2)$. The extra constant in the printed expansion is spurious. Taken as an exact smooth second-order equation, this force with zero initial velocity at the minimum gives the constant solution by local uniqueness. Section 26 shows how the proposed curve can arise under a different law.

## 20  What survives of the black hole calculation?

The lapse on printout pages 55–65 is the static Hayward form [S4]. Test it as a metric ansatz with fixed $G>0$ and an independent squared length ${b_{\mathrm{core}}}>0$,

$$
{f_{\mathrm{metric}}}(r)=1-\frac{2G{M_{\mathrm{hole}}} r^2}{r^3+2G{M_{\mathrm{hole}}} {b_{\mathrm{core}}}}.
$$

This ${b_{\mathrm{core}}}$ replaces $\beta_{\rm core}\theta_{\rm area}^2$ in the printout. If $\theta_{\rm area}$ has units of area and $\beta_{\rm core}$ is dimensionless as stated, that product has units of length to the fourth power. The replacement repairs the units of this metric only.

### Geometry that does follow

Near zero, ${f_{\mathrm{metric}}}=1-r^2/{b_{\mathrm{core}}}+O(r^5)$ and the Kretschmann scalar tends to $24/{b_{\mathrm{core}}}^2$. For the ingoing metric $ds^2={f_{\mathrm{metric}}}\,dv_{\rm in}^2-2\,dv_{\rm in}\,dr-r^2d\Omega_{\rm sphere}^2$, take future null normals $\partial_{v_{\rm in}}+({f_{\mathrm{metric}}}/2)\partial_r$ and $-\partial_r$. Their expansions are ${f_{\mathrm{metric}}}/r$ and $-2/r$. Thus ${f_{\mathrm{metric}}}<0$ makes the round spheres future trapped. The horizon relation and outer temperature with the usual static normalization are

$$
{M_{\mathrm{hole}}}(r)=\frac{r^3}{2G(r^2-{b_{\mathrm{core}}})},\qquad
T_H=\frac{r^2-3{b_{\mathrm{core}}}}{4\pi r^3}.
$$

The minimum horizon mass is $3\sqrt{3{b_{\mathrm{core}}}}/(4G)$ at $r=\sqrt{3{b_{\mathrm{core}}}}$. Above it there are two horizons. These are properties of a specified metric. The equations of the saved model have yet to produce that metric.

### Three claims that require correction

**Thermodynamics.** Differentiation gives ${M_{\mathrm{hole}}}'=r^2(r^2-3{b_{\mathrm{core}}})/[2G(r^2-{b_{\mathrm{core}}})^2]$. Page 64 loses a factor $r^2/(r^2-{b_{\mathrm{core}}})$. Even imposing the work-free law at fixed ${b_{\mathrm{core}}}$, one gets $dS_{\rm entropy}/dr=2\pi r^5/[G(r^2-{b_{\mathrm{core}}})^2]$. Its leading logarithm in $S_{\rm entropy}$ is $(2\pi {b_{\mathrm{core}}}/G)\log(r^2/{b_{\mathrm{core}}})$, twice the stated coefficient. A physical first law must account for matter work and the actual action. No universal one-loop correction follows here.

**Stability.** A finite static curvature does not control the blueshift of dynamical perturbations [S5]. Making a fermion mass small at high momentum leaves the kinetic propagation. The required flux suppression and bounded backreaction remain unproved.

**Collapse.** On page 68, setting $\dot {R_{\mathrm{fall}}}=0$ requires ${R_{\mathrm{fall}}}^2/({R_{\mathrm{fall}}}^3+2G{M_{\mathrm{hole}}}{b_{\mathrm{core}}})={R_{\mathrm{fall}}}_0^2/({R_{\mathrm{fall}}}_0^3+2G{M_{\mathrm{hole}}}{b_{\mathrm{core}}})$. For large ${R_{\mathrm{fall}}}_0$ the small root scales as $\sqrt{2G{M_{\mathrm{hole}}}{b_{\mathrm{core}}}/{R_{\mathrm{fall}}}_0}$. The quoted growing cube root fails this test. In the marginally bound limit the equation has no finite positive turning point. Reaching a root would also require a real trajectory and valid junction conditions.

## 21  A controlled repair of the saved model

### Use three spatial labels as well as a clock

A single matter clock leaves a rank deficiency. One kinematic alternative on a patch uses four independent scalar readings $X_{\rm label}^A$ whose Jacobian is nonsingular. Define $e^a={L_{\mathrm{frame}}}^a{}_A(X_{\rm label})dX_{\rm label}^A$ with $\det {L_{\mathrm{frame}}}\ne0$ and $g=\eta_{ab}e^a\otimes e^b$. The clock gradient must be timelike. On compact spatial sections global real coordinate labels cannot all be nonsingular. Use compatible charts, or a map into a material manifold with a global coframe.

For example, pull back the coframe of section 02 along a local diffeomorphism into $\mathbb R\times\Sigma$. With $e^0=dX_{\rm label}^0$ and the static spatial coframe, the choice of zero spin connection gives zero curvature for that connection and $T^3=-{q_{\mathrm{twist}}}\,e^1\wedge e^2$. The same tetrad induces the curved Levi-Civita geometry of section 06. The Dirac coupling must specify which connection it uses. For the theory of section 04 use the Levi-Civita connection, equivalently the flat connection minus its contorsion.

For a formal spatial deformation on this product, the commuting vector fields ${E_{\rm frame}}_1,{E_{\rm frame}}_3$ give the Poisson bivector $\vartheta {E_{\rm frame}}_1\wedge {E_{\rm frame}}_3$ for constant $\vartheta$. The two commuting derivations define an associative formal product by exponentiating $\frac{\mathrm{i}\vartheta}{2}({E_{\rm frame}}_1\otimes {E_{\rm frame}}_3-{E_{\rm frame}}_3\otimes {E_{\rm frame}}_1)$ before multiplication. Keep this optional algebra separate from the proven free CAR construction. The target coframe and deformation scale are extra data. This repair provides no strong Machian uniqueness.

### Sources for the additional tests

**[S1] M. Kontsevich.** *Deformation quantization of Poisson manifolds, I* (1997 preprint). Formal associative quantization and the Poisson condition.

**[S2] M. Krššák and E. N. Saridakis.** *The covariant formulation of f(T) gravity* (2015 preprint). The roles of tetrad and inertial spin connection.

**[S3] D. V. Vassilevich.** *Heat kernel expansion: user's manual* (2003). Laplace-type hypotheses and heat coefficients.

**[S4] S. A. Hayward.** *Formation and evaporation of non-singular black holes* (2005 preprint). The regular static metric and its trapping horizons.

**[S5] E. Poisson and W. Israel.** *Inner-horizon instability and mass inflation in black holes*, Physical Review Letters 63 (1989), 1663. The mechanism that a proposed stabilization must address.

## 22  Sources on geometry, fields and inertia

The research links lead to cited papers. Section 24 distinguishes the two Google AI Mode responses from the reconstruction and tests in this report. The names of the proposed models carry no claim of mathematical novelty.

### Causality, spin and free quantization

**[G1] A. N. Bernal and M. Sánchez.** *Smoothness of time functions and the metric splitting of globally hyperbolic spacetimes* (2005), Theorem 1.1. The global splitting conclusion rules out a compact spacetime without boundary.

**[G2] B. Ammann and C. Bär.** *The Dirac Operator on Nilmanifolds and Collapsing Circle Bundles* (1998 preprint), section 3, Theorem 3.1. Full spectral treatment for Heisenberg manifolds with spin structures. Section 06 here derives only a reducing subspace.

**[G3] M. Benini and C. Dappiaggi.** *Models of free quantum field theories on curved backgrounds* (2015 preprint), sections 2 and 3.2. Classical Cauchy evolution, Green operators and the Dirac algebra.

**[G4] C. Gérard and T. Stoskopf.** *Hadamard property of the in and out states for Dirac fields on asymptotically static spacetimes* (2021 preprint), Theorem 1.1. The strictly static massive case has identical in and out polarizations. Our smooth finite switch has exactly static ends and compact slices.

### Spin and torsion

**[G5] F. W. Hehl and B. K. Datta.** *Nonlinear spinor equation and asymmetric connection in general relativity*, Journal of Mathematical Physics 12 (1971), 1334–1339. Algebraic spin coupling and the resulting local nonlinear equation.

**[G6] L. Freidel, D. Minic and T. Takeuchi.** *Quantum Gravity, Torsion, Parity Violation and all that* (2005). Compare the minimal coupling and ordinary Einstein–Cartan limit with more general couplings before identifying coefficients.

### Inertial frames

**[M1] J. Bičák, J. Katz and D. Lynden-Bell.** *Cosmological perturbation theory, instantaneous gauges and local inertial frames* (2008). Discusses the choice of variables and the meaning of Machian constraints.

**[M2] C. Schmid.** *Mach's Principle: Exact Frame-Dragging by Energy Currents in the Universe* (2008 preprint). The result concerns linear perturbations of Friedmann–Robertson–Walker universes. Those hypotheses do not transfer to the nilmanifold by compactness.

## 23  Sources on constraints and no-go results

### Gravitational initial data

**[M3] D. Maxwell.** *The Conformal Method and the Conformal Thin-Sandwich Method Are the Same* (2014 preprint). See equation (1.1) for vacuum constraints and Proposition 2.3 for York splitting.

**[M4] J. Sbierski.** *On the Existence of a Maximal Cauchy Development for the Einstein Equations* (2013 preprint). Gives a proof of the Choquet-Bruhat–Geroch development theorem used for the vacuum example.

### Scattering and massless particles

**[T1] S. Coleman and J. Mandula.** *All Possible Symmetries of the S Matrix*, Physical Review 159 (1967), 1251–1256. The opening theorem and assumptions fix the intended scope of the direct-product conclusion.

**[T2] R. Haag, J. T. Łopuszański and M. Sohnius.** *All possible generators of supersymmetries of the S-matrix*, Nuclear Physics B 88 (1975), 257–274. Sections 1–2 give the algebra, assumptions and limits of the massive analysis.

**[T3] S. Weinberg and E. Witten.** *Limits on massless particles*, Physics Letters B 96 (1980), 59–62. Distinguishes the current and stress-tensor restrictions.

### Lattice operators

**[T4] H. B. Nielsen and M. Ninomiya.** *Absence of neutrinos on a lattice. I. Proof by homotopy theory*, Nuclear Physics B 185 (1981), 20–40. Original net-chirality result.

**[T5] M. Lüscher.** *Exact chiral symmetry on the lattice and the Ginsparg-Wilson relation* (1998). Section 2 states a four-condition free Dirac formulation. Section 3 describes the modified relation.

### Representation theory

**[T6] R. Haag.** *On quantum field theories*, Matematisk-fysiske Meddelelser 29, no. 12 (1955). Original interaction-picture problem.

**[T7] D. Hall and A. S. Wightman.** *A theorem on invariant analytic functions with applications to relativistic quantum field theory*, Matematisk-fysiske Meddelelser 31, no. 5 (1957). See the introduction and application to vacuum expectations.

**[T8] J. Mund.** *An Algebraic Jost-Schroer Theorem for Massive Theories* (2010 preprint). The introduction distinguishes the classical two-point criterion used here from the paper's algebraic generalization.

**[T9] H. Araki.** *On Quasifree States of CAR and Bogoliubov Automorphisms*, Publications of the Research Institute for Mathematical Sciences 6 (1971), 385–442. Theorem 1 gives the quasifree equivalence criterion.

## 24  Which proposal does each result test?

**Record of 31 December 2026.** This AI-assisted analysis was prepared with OpenAI Codex. The starting question asked for a spacetime supporting a Dirac-like field and Mach's principle in which high-energy no-go proofs lose their hypotheses. Google AI Mode returned materially different proposals. Treating them as one system would falsely supply each with structure the other assumes.

**[P1] Earlier report of the live response.** The linked report at revision 3af4c38 records the mapping-torus proposal. We have no preserved verbatim copy of that live answer. Attributions to it are secondary. The lattice, matrix $A_{\rm map}$, equivariant metric, spin lift and explicit examples are choices in this audit. Results depending on them apply to this representative. The compactness obstruction of section 03 is more general.

**[P2] Saved Google printout.** This 77-page document displays 29 December. It is the primary record for the teleparallel model. Its closing summary lists four results. The live version also raised Haag's theorem. We keep that fifth question separate.

**[P3] Text export.** The 48-page export retains much of the formula source. It records the same proposal as [P2]. Agreement between these copies checks transcription only.

### Locate the calculation

| Test in this edition | Printout pages [P2] | Export pages [P3] |
|---|---|---|
| 15–16. Clock, kernel | 15–18 | 9–11 |
| 16. Torsion, variation | 6–9 | 4–6 |
| 17. Spin splitting | 19–22 | 12–14 |
| 18. Graviton claim | 10–14, 23–27 | 6–9, 14–17 |
| 19. Coefficients, bounce | 29–36, 41–48 | 18–22, 25–30 |
| 20. Horizons, collapse | 53–70 | 33–44 |
| Summary of model | 71–75 | 44–47 |

**How to check the record.** The first twelve hexadecimal digits of the file digests are 80a968830552 and 33916a6850dd for [P2] and [P3]. The accompanying PROVENANCE.md gives full SHA-256 values, a detailed crosswalk and replication instructions. The research citations establish particular mathematical inputs. None independently validates either proposal.

## 25  Change the spin structure, keep the metric

Does the zero mode of section 06 survive a change of spin structure? Work on the ultrastatic product, with zero torsion and ${l_{\mathrm{x}}}={l_{\mathrm{y}}}={L_{\mathrm{shape}}}$, ${l_{\mathrm{z}}}=8\pi {L_{\mathrm{shape}}}$. Keep the same left-invariant frame. Twist the periodic spin lift by a sign character of the lattice,

$$
\epsilon_{\rm lift}(({j_{\rm lattice}}_1,{j_{\rm lattice}}_2),{j_{\rm lattice}}_3/2)=(-1)^{{j_{\rm lattice}}_1} .
$$

This is a homomorphism since the first coordinate adds. The center acts trivially, so spinors independent of $z$ still exist. Their $x$ dependence must acquire a minus sign after one period. Hence ${r_{\mathrm{wave}}}$ in section 06 becomes ${r_{\mathrm{wave}}}+1/2$ for ${r_{\mathrm{wave}}}\in\mathbb Z$ [G2].

![Two cosine profiles over one period of the spatial coordinate, one returning to plus one and the other ending at minus one](figures/signs.png)

*Figure 4. Real parts of the horizontal factors with frequencies 1 and 1/2. The sign relates frame components at identified points.*

The minus branch vanishes precisely at $(2{r_{\mathrm{wave}}}+1)^2+4{s_{\mathrm{wave}}}^2=4$. The left side is $1$ modulo $4$, so the periodic zero mode has no replacement in this sector. For ${s_{\mathrm{wave}}}=0$ the nearest half-integer radius misses $1$ by $1/2$. For $|{s_{\mathrm{wave}}}|\ge1$ the smallest radius is $\sqrt{5}/2$, attained with $|{s_{\mathrm{wave}}}|=1$ and $|{r_{\mathrm{wave}}}+1/2|=1/2$. Thus

$$
\min_{z\text{-independent}}|\lambda|=\frac{2\pi}{{L_{\mathrm{shape}}}}\left(\frac{\sqrt{5}}{2}-1\right).
$$

**Scope.** This calculation leaves the other central modes open. Both choices use fermionic anticommutators. Moreover, ${A_{\mathrm{map}}}(1,0)=(2,1)$ changes the character's sign on this generator, so this spin structure cannot descend through the original cyclic gluing. The product and the mapping torus have different compatibility conditions.

## 26  A positive control for the bounce test

A useful test should accept a solution when the physics permits one. As a separate example, take the effective spatially flat expansion law in equation (11) of [S6]. Hold $G$ constant and choose conserved radiation, $\dot\rho+4H\rho=0$. Write $\rho_b>0$ for the critical density, $a_b>0$ for the minimum scale factor and $D_b=8\pi G\rho_b/3$. The new law is

$$
H^2=\frac{8\pi G}{3}\rho\left(1-\frac{\rho}{\rho_b}\right),
\qquad \rho=\rho_b\left(\frac{a_b}{a}\right)^4 .
$$

Set ${u_{\mathrm{bounce}}}=2\sqrt{D_b}(t-t_b)$. The following functions solve both equations.

$$
\frac{a}{a_b}=(1+{u_{\mathrm{bounce}}}^2)^{1/4},\qquad
\frac{\rho}{\rho_b}=\frac{1}{1+{u_{\mathrm{bounce}}}^2},\qquad
\frac{H}{\sqrt{D_b}}=\frac{{u_{\mathrm{bounce}}}}{1+{u_{\mathrm{bounce}}}^2}.
$$

![A smooth positive minimum of relative size and an expansion rate that crosses zero from below at the same instant](figures/turn.png)

*Figure 5. Both panels use dimensionless time ${u_{\mathrm{bounce}}}$. The left shows $a/a_b$ and the right shows $H/\sqrt{D_b}$. The minimum and sign change coincide.*

Differentiate $\log a$ to recover $H$. Substitution gives $D_b {u_{\mathrm{bounce}}}^2/(1+{u_{\mathrm{bounce}}}^2)^2$ on both sides of the expansion law and $\dot H(t_b)=2D_b>0$. This verifies the crossing without dividing by $H$ at zero. At ${u_{\mathrm{bounce}}}=\pm1$ the density is half its maximum and the two rates are opposite.

**Why the curve looks plausible.** The profile on [P2] page 75 equals this solution if $D_b=\omega_{\rm bounce}^2/2$ and $a_b=a_{\min}$. Yet even the printed series on [P3] page 29 differs. In ${v_{\mathrm{bounce}}}=\omega_{\rm bounce}(t-t_b)$ the profile gives $(1+2{v_{\mathrm{bounce}}}^2)^{1/4}=1+{v_{\mathrm{bounce}}}^2/2-3{v_{\mathrm{bounce}}}^4/8+O({v_{\mathrm{bounce}}}^6)$, whereas the printed quartic coefficient is $-11/24$. A plausible shape cannot resolve the incompatible equations.

> **What changed?** Here the source vanishes at a positive density. In section 19 the correction multiplies the squared rate while the source stays positive. The example isolates the necessary change in that argument. It gives no derivation from the teleparallel action or evidence that our universe bounced.

## 27  Corrections and replication

### Rechecking the earlier report

**The square root in section 15.** The earlier audit [P1] omitted the square root of the absolute spatial determinant in the integration weight. Compare [P2] page 18 and [P3] page 11. The corrected factor still vanishes because every entry of the spatial block vanishes. Taking the square root changes neither its rank nor the division by zero.

**The contracted trace in section 16.** The earlier audit incorrectly called the torsion trace uncontracted. The rendered equation on [P2] page 7 places it inside the parentheses multiplied by $\mathrm{i}\gamma^a$. The torsion definition on page 6 and the trace order on [P3] page 4 fix the sign. Check it on $e^a{}_\mu=\mathrm{diag}(1,a,a,a)$ in zero gauge. With $H=\dot a/a$,

$$
T^i{}_{0j}=H\delta^i_j,\qquad T_0=T^\lambda{}_{\lambda0}=-3H,\qquad
e_{\rm frame}^{-1}\partial_\mu(e_{\rm frame} e_0{}^\mu)=3H .
$$

The symmetrized kinetic term therefore yields $+3H/2$ inside the time derivative operator. The printed $+T_0/2$ gives the opposite sign in these conventions. This test keeps the tetrad fixed in the spinor variation and takes the commutative limit.

### Replication and limits

The supplied algebra script in the tools folder uses SymPy for identities and finite sums for illustration. Compare its output with provenance/checks.txt. The release script compares the two input digests when the originals are available. It also checks pagination, citation targets and the file manifest. These checks cannot prove global hyperbolicity, construct an interacting state or replace independent scientific review.

### Additional research sources

**[G7] R. Verch.** *A spin-statistics theorem for quantum fields on curved spacetime manifolds in a generally covariant framework* (2001). Explains why the covariance assumptions matter in section 09.

**[G8] C. D'Antoni and S. Hollands.** *Nuclearity, local quasiequivalence and split property for Dirac quantum fields in curved spacetime* (2001 preprint). Local equivalence result used in section 13.

**[S6] P. Singh, K. Vandersloot and G. V. Vereshchagin.** *Non-singular bouncing universes in loop quantum cosmology* (2006), equation (11). Section 26 specializes the effective equation to radiation.

[G1]: https://arxiv.org/abs/gr-qc/0401112
[G2]: https://arxiv.org/abs/math/9801091
[G3]: https://arxiv.org/abs/1505.04298
[G4]: https://arxiv.org/abs/2108.11955
[G5]: https://doi.org/10.1063/1.1665738
[G6]: https://arxiv.org/abs/hep-th/0507253
[M1]: https://arxiv.org/abs/0803.4106
[M2]: https://arxiv.org/abs/0806.2085
[M3]: https://arxiv.org/abs/1402.5585
[M4]: https://arxiv.org/abs/1309.7591
[T1]: https://courses.physics.ucsd.edu/2014/Fall/physics215a/project/susy-CM.pdf
[T2]: https://doi.org/10.1016/0550-3213(75)90279-5
[T3]: https://doi.org/10.1016/0370-2693(80)90212-9
[T4]: https://doi.org/10.1016/0550-3213(81)90361-8
[T5]: https://arxiv.org/abs/hep-lat/9802011
[T6]: https://cds.cern.ch/record/212242/files/p1.pdf
[T7]: https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-31-5.pdf
[T8]: https://arxiv.org/abs/1012.1454
[T9]: https://www.jstage.jst.go.jp/article/kyotoms1969/6/3/6_3_385/_article
[S1]: https://arxiv.org/abs/q-alg/9709040
[S2]: https://arxiv.org/abs/1510.08432
[S3]: https://arxiv.org/abs/hep-th/0306138
[S4]: https://arxiv.org/abs/gr-qc/0506126
[S5]: https://doi.org/10.1103/PhysRevLett.63.1663
[P1]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/docs/technical.md
[P2]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/create%20a%20new%20spacetime%20manifold%20that%20supports%20a%20dirac-like%20quantum%20field%20theory%2C%20Mach%27s%20principle%2C%20but%20violates%20the%20hypotheses%20that%20support%20proofs%20of%20No-Go%20Theorems%20in%20High-Energy%20Physics%3B%20i.e.%2C%20proofs%20of%20No-Go%20Theorems%20in%20High-Energy%20Physics%20cannot%20b.pdf
[P3]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/Gmail%20-%20gng.pdf
[S6]: https://arxiv.org/abs/gr-qc/0606032
[G7]: https://arxiv.org/abs/math-ph/0102035
[G8]: https://arxiv.org/abs/math-ph/0106028
