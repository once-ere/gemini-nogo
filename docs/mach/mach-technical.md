# Can dust determine spacetime?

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

### Further notation for the derivations

**Geometry and spin.** $q$ is a point of the unit three-sphere written as a unit quaternion, a real number and three imaginary components of total squared length one. $q$ and $-q$ represent the same place. $\phi_{\rm azimuth}$ is the azimuthal angle. $\psi_{\rm ref}$ denotes a second spinor in the conserved inner product. $\mathbb S^2$ is a unit two-sphere and $S$ is the shell length profile, so $S^2$ is a squared length.

**Kinematics.** $p,p_{\rm ref}$ denote two momenta in the flat-space theorem. Null momentum has zero squared spacetime length. A boost relates frames moving uniformly relative to one another. Dotted and undotted Greek indices in the supercharge equation identify the two conjugate types of spinor component. A hat as in $\hat 0$ on a component labels a unit frame direction. $\circ$ composes maps, rightmost first. $\mathfrak{so}(3)$ is the algebra of infinitesimal spatial rotations, represented by real antisymmetric three by three matrices.

**Calculus.** $\arcsin$ gives the inverse sine between $-\pi/2$ and $\pi/2$. A circle between maps denotes composition, with the right map applied first. A double dot denotes two derivatives in proper time. A dagger is the adjoint. $\propto$ means proportional to, and $\log$ denotes the natural logarithm. $\partial_a R$ is the derivative of the area radius with respect to coordinate number $a$.

**Symmetry.** A Lie algebra is a vector space of infinitesimal transformations with a bracket recording their failure to commute. An isometry preserves the metric. The map $\Phi_{\rm iso}$ is tested against this condition. A nontrivial continuous time translation would send every material clock to a reading shifted by the same nonzero amount.

### Derivatives and light directions

**Matter.** $N_{\rm rest}$ measures how much rest mass is inside a shell. $N_{\rm cap}$ is its value at the equator. The factor $G$ converts mass to length in units with light speed one. $S_u$ means the derivative of the length profile with respect to $u_{\rm dust}$. A prime on the area radius, radial scale or enclosed mass is a partial derivative with respect to $\chi$ at fixed proper time. For an expression depending on $\chi$ only it is the ordinary derivative. A comma followed by $\ell$ means differentiation in radial proper distance.

**Rays.** $k_{\rm ray}$ is the tangent of a null geodesic with affine parameter $\lambda_{\rm ray}$. Its covariant derivative along itself vanishes. $\theta_{\rm ray}$ is the fractional area derivative with respect to that parameter. The normalized directions $k_\pm$ used for the two expansions have unit time component at the sphere. Along a whole ray that normalization need not be affine. A positive rescaling changes the magnitude of an expansion and preserves its sign.

**Geometry.** The two angles $\theta_{\rm polar}$ and $\phi_{\rm azimuth}$ give direction on a sphere. The bold unit vector gives the same direction in three Cartesian components. $K_i$ is relative acceleration divided by separation along direction $i$. $R_{ab}$ is the Ricci tensor, while $R$ without indices is the area radius. $X_A$ and $\eta_A$ denote the radial scale and phase evaluated on the marginal sphere. The zero subscript indicates evaluation at maximum size. $\operatorname{adj}(i)$ lists vertices joined to vertex $i$ by an edge.

**Discrete spinors.** $\gamma(n_{ij})$ contracts Euclidean gamma matrices with the unit tangent. $U_{{\rm edge},ij}$ carries a spinor from vertex $j$ to vertex $i$. Its inverse transports in the opposite direction. ${\gamma_{\rm grid}}_4$ is the extra Euclidean time matrix. Each matrix squares to the identity and distinct orthogonal directions anticommute. The angle brackets in field expectations denote the mean in the specified quantum state.

### What the two additional tests measure

**I1.** The guiding question asks whether the matter record uniquely determines free fall under fixed laws, whether five particular proofs have the assumptions they require, and how gravity changes falling clouds and light fronts. Examples 24 and 25 isolate the first and last issues. Neither calculates a scattering amplitude.

**Time of maximum size.** A shell is a spherical layer of freely falling matter. Its label $u_{\rm dust}=\sin^2\chi$ is a composition fraction, with material angle $\chi$. Its cycle angle $\eta_{\rm shell}$ is zero at maximum size. $B_{\rm turn}$ is the signed time between the central and outermost turns. In example 24 a shell turns at $B_{\rm turn} u_{\rm dust}$. The center turns at proper time $t=0$. With simultaneous rest $B_{\rm turn}=0$.

**Motion.** Set the central length and light speed to one. The area $4\pi R^2$ defines radius $R$. A dot denotes change per unit proper time at fixed layer. $X_{\rm rad}$ converts a small material angle difference into proper radial separation at the same time. The constant length profile $S=1$ gives the same weighted rest count per unit angle $w_{\rm dust}=3u_{\rm dust}$ in every comparison in example 24.

**Time remaining.** In example 25 the slope $s_{\rm dust}$ gives $S=1+s_{\rm dust}u_{\rm dust}$. The trial time $t_A$ is when a collapsing layer's outward light front would stop growing. The common history ends before or at the central singularity, where density diverges. The endpoint $t=\pi$ is excluded. $\Delta_{\rm window}=\pi-t_A$ is the signed time remaining. A crossing on the positive time branch must have $\Delta_{\rm window}>0$.

**Tides.** $K_r$ is the relative acceleration per unit separation of neighboring layers. $b_{\rm tide}$ is the positive magnitude of the corresponding angular rate of acceleration. Their ratio at rest is positive for an initial radial stretch. It does not measure the rate of change of area along a light front.

<!-- End definitions -->

**A 3+1 construction with a free quantum spinor.** Give an observer a census of matter, organized by a measurable composition fraction. With the laws below, that census fixes the topology, line element and freely falling frames up to gauge. Redistributing a fixed total mass among the layers can change a tidal compression into a stretch. The calculation also locates round surfaces on which even the outward flash of light loses area.

> **Scope of the result.** We obtain strong determination of inertial geometry in a proposed theory of tagged dust. Two selection laws restrict the solutions of Einstein's equations. Removing those laws destroys the proof. Five particular no-go arguments each lose a premise. Their conclusions remain open wherever they can still be formulated.

### What is being proposed?

The earlier projective cosmology [P1] fixed the shape of a homogeneous spatial slice. Here we retain its projective option and replace its homogeneous fluids with inhomogeneous dust. The new ingredient is a selection of closed Lemaître–Tolman solutions by conserved matter data. We claim no new classification of smooth manifolds or priority for the constituent geometries.

| Read | Question | Decisive calculation |
|---|---|---|
| 02–05 | What fixes inertia? | Integrate a count, recover two lengths and prove uniqueness. |
| 06–09 | Is gravity attractive? | Diagonalize relative acceleration and track both null expansions. |
| 10–14 | Which proofs fail? | Identify the actual symmetry group and compute a chiral defect. |
| 15–17 | Can this be checked? | Reproduce seven calculations and trace assumptions to their sources. |

**Conventions.** Signature $(+---)$, $c=\hbar=1$, $G$ explicit, $\Lambda=0$. Proper time and mass multiplied by $G$ have dimensions of length. Dots and primes mean partial derivatives in $t$ and $\chi$ respectively. A round orbit has area $4\pi R^2$. Its areal radius $R$ can differ substantially from proper distance to the center.

## 02  A census without a measuring rod

**Criterion.** Use the strong test of the original audit. For fixed laws, every admissible set of material data must give exactly one inertial geometry up to diffeomorphism, without gravitational initial or boundary data. Empty matter must allow no nondegenerate universe. This concerns the connection and geodesics. Other Mach questions include dragging by independent currents [M1], [M2].

### What can an observer supply?

Two distinguishable types of equal rest mass move together. Their number currents are separately conserved. In the continuum limit ${u_{\mathrm{dust}}}$ is the local number fraction of type one. It labels spherical layers monotonically from 0 to 1 on a cap. Write ${u_{\mathrm{dust}}}=\sin^2\chi$ with $0\leq\chi\leq\pi/2$. This is a change of labels. No distance has been measured. Let ${N_{\rm rest}}$ be accumulated rest mass counted by particles on the cap. Supply ${w_{\mathrm{dust}}}(\chi)=G\,dN_{\rm rest}/d\chi$ and the following discrete matter information.

| Material record | Rule for occupied layers |
|---|---|
| One population | Each $0<{u_{\mathrm{dust}}}<1$ occurs once. The level ${u_{\mathrm{dust}}}=0$ is a single regular center. |
| Two populations | A polarity tag distinguishes two copies with identical counts. They meet smoothly at ${u_{\mathrm{dust}}}=1$. Each has its own center. One can use signed $\cos\chi$ on the double. |

**Global laws.** Require connected compact smooth orientable slices without boundary, ordinary interior orbits $\mathbb S^2$ of a spherical action, no further sheets and a regular quadratic turn of ${u_{\mathrm{dust}}}$ at 1. With two caps the result is $\mathbb S^3$. With one cap a regular seam pairs boundary points without fixed points. The only nonidentity map commuting with every rotation of the sphere is the antipodal map. Indeed, the stabilizer of a pole fixes just the two poles. Equivariance then fixes the map everywhere. The ball with this identification is $\mathbb{RP}^3$.

> The matter census chooses between two topologies under explicit global laws. The list of allowed orbit types and the rule against extra copies are substantive assumptions. A stress tensor observed in a small laboratory cannot provide this census.

## 03  From counts to the Einstein equations

Use hypersurface-orthogonal geodesic dust $U=\partial_t$, $T_{ab}=\rho U_a U_b$ and comoving proper time. The two additional laws are **binding by composition**, $2{E_{\mathrm{shell}}}=-{u_{\mathrm{dust}}}$, and **synchronous rest**, $\dot R(0,\chi)=0$ for every shell at a single dust time. The first fixes the Lemaître–Tolman energy function in a physically labeled coordinate. The second fixes the relative phases of all shells.

### Constraint and evolution

For the unit two-sphere line element $d\Omega_{\rm sphere}^2$, the spherical dust equations [L1] on the open cap read

$$
\begin{aligned}
ds^2&=dt^2-{X_{\mathrm{rad}}}^2 d\chi^2-R^2d\Omega_{\rm sphere}^2,\qquad {X_{\mathrm{rad}}}=R'/\sqrt{1+2{E_{\mathrm{shell}}}}=R'/\cos\chi,\\
\dot R^2&=2{m_{\mathrm{enc}}}/R-{u_{\mathrm{dust}}},\qquad \ddot R=-{m_{\mathrm{enc}}}/R^2,\qquad \dot {m_{\mathrm{enc}}}=0,\\
{m_{\mathrm{enc}}}'&=4\pi G\rho R^2R',\qquad {w_{\mathrm{dust}}}=4\pi G\rho R^2 {X_{\mathrm{rad}}} .
\end{aligned}
$$

The mixed equation gives $\partial_t(R'/{X_{\mathrm{rad}}})=0$. The last equality for ${w_{\mathrm{dust}}}$ follows by integrating density over a proper shell. Conservation gives $\partial_t(\rho {X_{\mathrm{rad}}} R^2)=0$ and $U({u_{\mathrm{dust}}})=0$, so each species is conserved. The invariant mass in length units satisfies $2{m_{\mathrm{enc}}}/R=1+g^{ab}\partial_a R\,\partial_b R$. A regular center imposes ${m_{\mathrm{enc}}}(0)=0$ in the radial variable.

$$
{m_{\mathrm{enc}}}(\chi)=\int_0^\chi {w_{\mathrm{dust}}}(\chi_{\rm run})\cos\chi_{\rm run}\,d\chi_{\rm run},\qquad S({u_{\mathrm{dust}}})=\frac{{m_{\mathrm{enc}}}(\chi)}{\sin^3\chi},\qquad R_0=2S\sin\chi .
$$

**Admissibility test.** Require the recovered $S$ to extend smoothly to $[0,1]$ with ${L_{\mathrm{dust}}}=S(0)>0$ and $S_u=dS/d{u_{\mathrm{dust}}}\geq0$. Equivalently ${w_{\mathrm{dust}}}={u_{\mathrm{dust}}}(3S+2{u_{\mathrm{dust}}}S_u)$ for such an $S$. Then ${X_{\mathrm{rad}}}_0=2(S+2{u_{\mathrm{dust}}}S_u)$ and the initial extrinsic curvature vanishes. The acceleration equation applies at rest by the spatial Einstein equation. The squared constraint alone would allow spurious waiting solutions.

**Constraint check.** At rest let $d\ell={X_{\mathrm{rad}}}_0\,d\chi$. Then $R_{0,\ell}=\cos\chi$. The scalar curvature of $d\ell^2+R_0^2d\Omega_{\rm sphere}^2$ is $-4R_{0,\ell\ell}/R_0+2(1-R_{0,\ell}^2)/R_0^2$. Substitution gives $4\sin\chi/({X_{\mathrm{rad}}}_0R_0)+2{u_{\mathrm{dust}}}/R_0^2=16\pi G\rho_0$, using $2{m_{\mathrm{enc}}}={u_{\mathrm{dust}}}R_0$. The momentum constraint vanishes since the extrinsic curvature and comoving momentum density both vanish.

## 04  A regular spacetime on the common interval

Introduce the shell-dependent parameter ${\eta_{\mathrm{shell}}}$ by the strictly increasing function ${H_{\mathrm{shell}}}$. In this edition ${\eta_{\mathrm{shell}}}$ is generally not a global conformal time. Take

$$
{F_{\mathrm{shell}}}=1+\cos{\eta_{\mathrm{shell}}},\quad {H_{\mathrm{shell}}}={\eta_{\mathrm{shell}}}+\sin{\eta_{\mathrm{shell}}},\quad t=S {H_{\mathrm{shell}}},\quad
R=S\sin\chi\,{F_{\mathrm{shell}}},\qquad -\pi<{\eta_{\mathrm{shell}}}<\pi .
$$

Since $d{H_{\mathrm{shell}}}/d{\eta_{\mathrm{shell}}}={F_{\mathrm{shell}}}$, $\dot R=-\sin\chi\tan({\eta_{\mathrm{shell}}}/2)$ and $\ddot R=-\sin\chi/(S {F_{\mathrm{shell}}}^2)$. These solve both radial equations even at ${\eta_{\mathrm{shell}}}=0$. Differentiation at fixed $t$ gives $\partial_{u_{\rm dust}}{\eta_{\mathrm{shell}}}=-S_u {H_{\mathrm{shell}}}/(S {F_{\mathrm{shell}}})$, hence

$$
{X_{\mathrm{rad}}}=S {F_{\mathrm{shell}}}+2{u_{\mathrm{dust}}}S_u\left({F_{\mathrm{shell}}}+{H_{\mathrm{shell}}}\tan({\eta_{\mathrm{shell}}}/2)\right).
$$

**Regularity.** Both ${F_{\mathrm{shell}}}>0$ and ${H_{\mathrm{shell}}}\tan({\eta_{\mathrm{shell}}}/2)\geq0$. Thus ${X_{\mathrm{rad}}}>0$ and distinct layers on a cap cannot cross. At a center, $R=\chi {X_{\mathrm{rad}}}(t,0)+O(\chi^3)$ with ${X_{\mathrm{rad}}}$ smooth and even. At the turn, $R'={m_{\mathrm{enc}}}'=0$ together. The displayed formula for ${X_{\mathrm{rad}}}$ gives a finite positive limit, avoiding a fictitious shell singularity [L2]. Reflection across the turn and the free antipodal quotient preserve the metric and density. In particular

$$
4\pi G\rho=\frac{3S+2{u_{\mathrm{dust}}}S_u}{S^2 {F_{\mathrm{shell}}}^2 {X_{\mathrm{rad}}}}>0 .
$$

### Which spacetime is selected?

Use the largest open interval containing zero on which **every** dust worldline remains regular, ${I_{\mathrm{time}}}=(-\pi {L_{\mathrm{dust}}},\pi {L_{\mathrm{dust}}})$. The model has $M={I_{\mathrm{time}}}\times\Sigma$ with the selected slice $\Sigma$. Each shell has formal lifespan $2\pi S$. At a center $4\pi G\rho=3/({L_{\mathrm{dust}}}^2{F_{\mathrm{shell}}}^3)$ diverges at both ends of ${I_{\mathrm{time}}}$. Outer regions may admit extensions. The common-interval rule is part of the theory.

On each closed subinterval of ${I_{\mathrm{time}}}$ the spatial metric dominates a positive multiple of any fixed smooth reference metric on compact $\Sigma$. A future causal curve parameterized by $t$ therefore has bounded spatial speed there. An interior endpoint in time gives a spatial limit and a continuation. Every inextendible causal curve meets each slice exactly once, proving global hyperbolicity.

**A singularity test independent of trapping.** The center follows a timelike geodesic of finite proper duration $2\pi {L_{\mathrm{dust}}}$ with unbounded Ricci curvature. This suffices for timelike incompleteness. Compact Cauchy surfaces do not furnish the noncompactness hypothesis of the usual trapped-surface singularity argument.

## 05  The strong test and its price

**Proposition.** For every census satisfying sections 02–03 there exists precisely one solution of these laws up to diffeomorphism and origin of the dust clocks. Its Levi-Civita connection fixes parallel transport, inertial axes up to initial orientation, and unparametrized free fall. This is a statement about a complete restricted theory of classical sources.

**Proof.** The orbit rule fixes the spatial manifold. Section 03 determines ${m_{\mathrm{enc}}}$ by quadrature with no central mass constant. Composition then fixes $R_0$, ${X_{\mathrm{rad}}}_0$ and synchronous rest fixes their velocities. For each noncentral shell the smooth second-order radial equation is locally unique wherever $R>0$. Section 04 constructs that solution on the entire common interval. Limits fix the center and seam. The domain rule disallows arbitrary truncations. With ${w_{\mathrm{dust}}}=0$, regularity gives ${m_{\mathrm{enc}}}=0$. The equation $\dot R^2=-{u_{\mathrm{dust}}}$ forbids every layer with ${u_{\mathrm{dust}}}>0$. With no occupied layers there is no admissible slice. No nonsingular vacuum branch survives.

![Counts rise with composition, giving different areal and radial length functions](figures/matter.png)

*Figure 1. Example 06. For $S={L_{\mathrm{dust}}}(1+{s_{\mathrm{dust}}} {u_{\mathrm{dust}}})$, the count is ${w_{\mathrm{dust}}}={L_{\mathrm{dust}}} {u_{\mathrm{dust}}}(3+5{s_{\mathrm{dust}}} {u_{\mathrm{dust}}})$. Both panels use ${u_{\mathrm{dust}}}$ horizontally and lengths in units of ${L_{\mathrm{dust}}}$, with ${s_{\mathrm{dust}}}=2$. The solid right curve is $R_0$ and the dashed one is ${X_{\mathrm{rad}}}_0$.*

The integrated rest mass per cap is $GN_{\rm cap}=3\pi {L_{\mathrm{dust}}}(1+5{s_{\mathrm{dust}}}/4)/4$, whereas ${m_{\mathrm{enc}}}(\pi/2)={L_{\mathrm{dust}}}(1+{s_{\mathrm{dust}}})$. Rescaling counts by ${a_{\mathrm{rescale}}}>0$ scales every length and lifetime by ${a_{\mathrm{rescale}}}$ and density at corresponding phases by ${a_{\mathrm{rescale}}}^{-2}$.

> **Cost.** The laws exclude rotation, gravitational radiation and free relative bang times. Einstein gravity alone permits varying the turnaround time with radius while keeping ${m_{\mathrm{enc}}}$ and ${E_{\mathrm{shell}}}$ fixed. Smooth small changes supported away from the ends give different local histories with the same counts. The additional laws carry real physical content.

## 06  What an accelerometer can measure

Dust is in free fall, $\nabla_U U=0$. A single ideal accelerometer reads zero. Neighboring freely falling clocks can nevertheless detect curvature. Use the orthonormal spatial triad ${X_{\mathrm{rad}}}^{-1}\partial_\chi$, $R^{-1}\partial_{\theta_{\rm polar}}$, $(R\sin\theta_{\rm polar})^{-1}\partial_{\phi_{\rm azimuth}}$ away from coordinate singularities. It is parallel along $U$. The physical Jacobi lengths of infinitesimally separated comoving particles are proportional to ${X_{\mathrm{rad}}},R,R$.

### Two attractions and one possible stretch

Define $K_i$ as relative acceleration per unit separation. A positive value accelerates the two particles apart. With ${b_{\mathrm{tide}}}={m_{\mathrm{enc}}}/R^3>0$ the principal values are

$$
K_\perp=\frac{\ddot R}{R}=-{b_{\mathrm{tide}}},\qquad
K_r=\frac{\ddot {X_{\mathrm{rad}}}}{{X_{\mathrm{rad}}}}=\frac{(-{m_{\mathrm{enc}}}/R^2)'}{R'}=2{b_{\mathrm{tide}}}-4\pi G\rho .
$$

The expression containing a radial derivative in its denominator is evaluated by continuity at the equator. The trace is $-4\pi G\rho$, strictly negative. A radially stretching cloud can still focus. In terms of the mean density defined by gravitational mass, $\bar\rho=3{m_{\mathrm{enc}}}/(4\pi GR^3)$, radial stretching occurs exactly where $\rho<2\bar\rho/3$.

Let $h_r=\dot {X_{\mathrm{rad}}}/{X_{\mathrm{rad}}}$, $h_\perp=\dot R/R$ and $\Theta=h_r+2h_\perp$. Differentiating the logarithmic rates gives the irrotational Raychaudhuri identity directly,

$$
\dot\Theta=-\frac{\Theta^2}{3}-\frac{2}{3}(h_r-h_\perp)^2-4\pi G\rho .
$$

For a material volume ${V_{\mathrm{volume}}}\propto {X_{\mathrm{rad}}}R^2$, $\dot {V_{\mathrm{volume}}}/{V_{\mathrm{volume}}}=\Theta$. At rest $\ddot {V_{\mathrm{volume}}}/{V_{\mathrm{volume}}}=-4\pi G\rho$. Since $\Theta(0)=0$, the cloud shrinks for every $t>0$ in the model. A negative $\dot\Theta$ alone would not fix the sign of $\ddot {V_{\mathrm{volume}}}$ at later times.

**Light also focuses.** Einstein's equation gives $R_{ab}{k_{\rm ray}}^a{k_{\rm ray}}^b=8\pi G\rho(U\cdot {k_{\rm ray}})^2>0$ for every nonzero null ${k_{\rm ray}}$. For affine radial rays the shear of a round front vanishes by symmetry. Its area expansion obeys $d{\theta_{\rm ray}}/d{\lambda_{\rm ray}}=-{\theta_{\rm ray}}^2/2-8\pi G\rho(U\cdot {k_{\rm ray}})^2$ up to a caustic.

## 07  Changing the sign of a tide

At synchronous rest take $S={L_{\mathrm{dust}}}(1+{s_{\mathrm{dust}}} {u_{\mathrm{dust}}})$ with ${s_{\mathrm{dust}}}\geq0$. The length and density formulas give

$$
{b_{\mathrm{tide}}}_0=\frac{1}{8S^2},\qquad
\frac{4\pi G\rho_0}{{b_{\mathrm{tide}}}_0}=\frac{3+5{s_{\mathrm{dust}}} {u_{\mathrm{dust}}}}{1+3{s_{\mathrm{dust}}} {u_{\mathrm{dust}}}},\qquad
\frac{K_r}{{b_{\mathrm{tide}}}_0}=\frac{{s_{\mathrm{dust}}} {u_{\mathrm{dust}}}-1}{1+3{s_{\mathrm{dust}}} {u_{\mathrm{dust}}}}.
$$

At ${s_{\mathrm{dust}}}=0$ this is the homogeneous dust limit. All three rates of relative acceleration coincide. Holding $GN_{\rm cap}$ fixed while increasing ${s_{\mathrm{dust}}}$ from 0 to 2 rescales ${L_{\mathrm{dust}}}$ by $2/7$. It reverses the sign of the radial tide at each ${u_{\mathrm{dust}}}>1/2$ even though the total amount of rest mass stays the same.

![Radial tide rises through zero at composition one half, while the two angular tides stay negative](figures/tides.png)

*Figure 2. Example 07. Each acceleration per separation is divided by the local positive ${b_{\mathrm{tide}}}_0$. The dashed curve represents both tangential directions. The sampled model uses ${s_{\mathrm{dust}}}=2$.*

### A local invariant checks the interpretation

For ${L_{\mathrm{dust}}}=1$, ${s_{\mathrm{dust}}}=2$, ${u_{\mathrm{dust}}}=1$ the radial value is $1/504$, each angular value is $-1/72$ and $4\pi G\rho_0=13/504$. These are eigenvalues and a density in inverse length squared. The trace is $-13/504$. On the quotient the radial line at the seam has no preferred sign, but the corresponding eigenvalue is well defined.

Spherical reflection symmetry kills the magnetic Weyl tensor. Removing the isotropic Ricci part of the tidal matrix leaves trace-free eigenvalues proportional to $(2,-1,-1)$ with factor $(K_r-K_\perp)/3$ up to curvature sign. Taking eight times their squared sum gives

$$
C_{abcd}C^{abcd}=\frac{16}{3}(K_r-K_\perp)^2
=48\left({b_{\mathrm{tide}}}-\frac{4\pi G\rho}{3}\right)^2 .
$$

The value changes from zero at the center to approximately $0.001344$ at the seam. A coordinate transformation of the homogeneous model cannot produce this signal.

## 08  Two light fronts decide trapping

Take a genuine round two-sphere with $0<\chi<\pi/2$. Choose the outward direction away from the selected center. Normalize the future null normals by $k_+\cdot k_-=2$. Their area expansions follow from ${A_{\mathrm{area}}}=4\pi R^2$,

$$
k_\pm=\partial_t\pm {X_{\mathrm{rad}}}^{-1}\partial_\chi,\qquad
\theta_\pm=\frac{k_\pm {A_{\mathrm{area}}}}{{A_{\mathrm{area}}}}=\frac{2}{R}(\dot R\pm\cos\chi),\qquad
\theta_+\theta_-=\frac{4}{R^2}\left(\frac{2{m_{\mathrm{enc}}}}{R}-1\right).
$$

These normalizations need not be affine. Positive rescaling preserves the signs. When $R<2{m_{\mathrm{enc}}}$, both expansions are negative on collapse and positive on expansion. When $R>2{m_{\mathrm{enc}}}$, they have opposite signs [L3]. In particular inward acceleration can coexist with an outward front gaining area.

![Two expansions cross zero at opposite times and have the same sign at either end of the sample](figures/trapped.png)

*Figure 3. Example 08. Set ${L_{\mathrm{dust}}}=1$, ${s_{\mathrm{dust}}}=2$ and $\cos\chi=1/5$. Shading marks the past and future trapped ranges in the plot. Rates are inverse lengths. Their signs change at opposite times.*

| Dust time | Outward expansion | Inward expansion |
|---|---|---|
| 2.093655 | $+0.007395$ | $-0.137110$ |
| 2.320332 | $0$ at the exact root | $-0.145637$ |
| 2.545153 | $-0.007580$ | $-0.154480$ |

At the crossing $R=2{m_{\mathrm{enc}}}\approx 5.493128$ and $\dot R=-1/5$. The normal still travels locally at the speed of light. Area stops increasing because the geometry contracts. Time reflection sends $\theta_+(t)$ to $-\theta_-(-t)$.

> At $t=0$ the extrinsic curvature of the whole slice vanishes. The null expansions of any two-sided surface contained in it are opposite mean curvatures. Even a distorted surface in that slice cannot be strictly trapped.

## 09  A moving boundary of round spheres

For ${L_{\mathrm{dust}}}=1$, ${s_{\mathrm{dust}}}=2$ on collapse, $\theta_+=0$ gives $\eta_A=\pi-2\chi$. Put ${f_{\mathrm{cross}}}=\pi-2\chi+\sin 2\chi$. The marginal time and slope are

$$
t_A=(1+2{u_{\mathrm{dust}}}){f_{\mathrm{cross}}},\qquad t_A'=4\sin\chi\cos\chi\,{f_{\mathrm{cross}}}-4{u_{\mathrm{dust}}}(1+2{u_{\mathrm{dust}}}).
$$

The sign of $t_A'$ in the interior is that of ${f_{\mathrm{cross}}}-(1+2{u_{\mathrm{dust}}})\tan\chi$, strictly decreasing from positive to negative. Since $t_A(0)=\pi$, $t_A(\pi/4)=\pi+2$ and $t_A(\pi/2)=0$, each $0<t<\pi$ has one marginal sphere per cap. Its larger-$\chi$ neighbors are future trapped.

![Only the descending part of the formal curve enters the spacetime, where it bounds a shaded wedge](figures/tube.png)

*Figure 4. Example 09. The upper horizontal line is the excluded time $\pi$. As time increases from 0 to $\pi$, the open physical branch moves from $\chi=\pi/2$ toward $\chi\approx 1.287075$.*

### Signature and orientation

On the tube $X_A=2{u_{\mathrm{dust}}}(1+6{u_{\mathrm{dust}}})+4\sin\chi\cos\chi\, {f_{\mathrm{cross}}}$. Direct subtraction and addition give

$$
X_A-t_A'=2{u_{\mathrm{dust}}}(3+10{u_{\mathrm{dust}}}),\qquad
X_A+t_A'=8\sin\chi\cos\chi\, {f_{\mathrm{cross}}}+2{u_{\mathrm{dust}}}(2{u_{\mathrm{dust}}}-1).
$$

Both are positive since the branch has ${u_{\mathrm{dust}}}>1/2$. Thus $t_A'^2-X_A^2<0$ and the tube is spacelike. On it $\partial_t\theta_+=-2{m_{\mathrm{enc}}}/R^3<0$, $\theta_-<0$ and $k_-\theta_+=(1+t_A'/X_A)\partial_t\theta_+<0$. This is future outer in the indicated convention.

On $\mathbb S^3$ the equator is itself a sphere, doubly marginal at rest. On $\mathbb{RP}^3$ it is a one-sided projective plane. The two normal directions interchange around a loop there. The center has zero area. Neither quotient endpoint counts as a two-sided sphere. This calculation does not locate an event horizon, classify all tilted surfaces or assume asymptotically flat infinity.

## 10  A quantum field on the recovered geometry

The spatial double can be written as unit quaternions $q=(\cos\chi,\sin\chi\,\mathbf n)$, with $\mathbf n\in \mathbb S^2$ and $0\leq\chi\leq\pi$. The quotient identifies $q$ with $-q$. Left multiplication of an oriented imaginary quaternion basis by $q$ gives three independent vectors equivariant under the antipodal differential. They descend to the quotient. Orthonormalize in the smooth spatial metric and adjoin $U$. This constructs a global tetrad even where spherical coordinates fail.

**Spin convention.** Use the trivial spin lift relative to this oriented framing as a fixed field law. On the quotient the other lift twists around the noncontractible loop. Our selection is a convention for the probe. The classical uniqueness statement is independent of it. A tetrad rotation changes component expressions without changing the metric or free fall.

### Cauchy data and quantization

For a real constant mass ${\mu_{\mathrm{probe}}}\geq0$ use the spin connection of the recovered metric and gamma matrices satisfying $\{\gamma^a,\gamma^b\}=2g^{ab}I$. Write $\bar\psi=\psi^\dagger\gamma^{\hat 0}$ in the adapted frame. The equation and conserved inner product are

$$
(\mathrm{i}\gamma^a\nabla_a-{\mu_{\mathrm{probe}}})\psi=0,\qquad
(\psi,\psi_{\rm ref})_t=\int_{\Sigma_t}\bar\psi\gamma^a U_a\psi_{\rm ref}\,dV_t .
$$

The adjoint equation gives $\nabla_a(\bar\psi\gamma^a\psi_{\rm ref})=0$. The integrand for $\psi_{\rm ref}=\psi$ is $\psi^\dagger\psi$. Compact slices have no flux boundary. The well-posed Dirac evolution therefore extends to unitary maps between the completed Cauchy spaces. These are two-time maps in a varying geometry.

Take the canonical anticommutation relation algebra on the solution Hilbert space. With annihilation antilinear, $\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})^*\}=(f,f_{\rm ref})I$ and $\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})\}=0$. The causal Dirac propagator gives the local field construction [G3]. Global hyperbolicity and spin permit Hadamard states [D1], whose short-distance singularities have the required local form.

> The field is a free probe. Choosing a state requires more information. No expectation value of its stress tensor enters the reconstruction. A self-consistent quantum source could change both the geometry and the strong Mach result.

## 11  Which global symmetries actually fail?

A local spin frame permits Lorentz rotations. A global isometry moving every event like a Minkowski boost would have to preserve the curvature of this solution. The following obstruction is intrinsic, so changing coordinates cannot remove it.

### A clock recovered from curvature

Einstein's equation gives $R^a{}_b=8\pi G\rho(U^aU_b-\delta^a{}_b/2)$. Since $\rho>0$, the unique future unit timelike eigenvector is $U$. Each time-orientation preserving isometry ${\Phi_{\rm iso}}$ preserves $U$ and its dual $dt$. Hence $t\circ{\Phi_{\rm iso}}=t+{C_{\mathrm{shift}}}$ by connectedness. A translation maps the bounded range ${I_{\mathrm{time}}}$ onto itself only when ${C_{\mathrm{shift}}}=0$.

Thus connected global isometries preserve each slice. Commutation with $U$ makes the spatial map independent of $t$. At rest with ${s_{\mathrm{dust}}}=2$ the invariant density is strictly decreasing with ${u_{\mathrm{dust}}}$. Indeed,

$$
\frac{d}{d{u_{\mathrm{dust}}}}\log\rho_0=
\frac{10}{3+10{u_{\mathrm{dust}}}}-\frac{6}{1+6{u_{\mathrm{dust}}}}-\frac{4}{1+2{u_{\mathrm{dust}}}}<0 .
$$

The first two terms already have a negative sum. An isometry fixes ${u_{\mathrm{dust}}}$, acts by a round-sphere isometry on each orbit and cannot rotate different layers independently without generating radial cross terms. The connected group is therefore $SO(3)$, on either spatial choice. Discrete symmetries include time reflection.

### A specific failure for boosts

Take radial events separated by a nonzero sufficiently small $\Delta\chi$ and by $\Delta t={X_{\mathrm{rad}}}_0\Delta\chi/2$ with ${X_{\mathrm{rad}}}_0$ evaluated at the first event at rest. They are spacelike separated in a convex normal neighborhood. Every connected isometry keeps their nonzero dust-time difference. In Minkowski space a boost makes such a pair simultaneous.

> There are no geometrical four-translations or boost generators for the background. One may still transport a spinor, rotate a detector, use local momentum coordinates or evolve data between two times. None supplies the missing spacetime group.

## 12  Scattering and massless particles

### 1. Coleman–Mandula

The theorem [T1] constrains connected ordinary symmetries of a nontrivial analytic scattering matrix with Poincaré symmetry, conditions on particle species and suitable regularity. The Lie algebra separates into spacetime and internal parts under its hypotheses. A necessary starting point is an action of the Poincaré group on the scattering states with its physical spacetime meaning.

**Explicit failure.** Section 11 leaves three spatial generators and zero time translations. No geometric Poincaré subgroup survives. The bounded dust-time history has no prescribed asymptotically Minkowskian scattering regions either. The probe is linear and has no nontrivial connected particle scattering interaction. There is no derived symmetry mixing spin and an internal charge.

### 2. Haag–Łopuszański–Sohnius

The graded extension [T2] allows odd spinorial charges in a relativistic scattering symmetry. One needs the spacetime translation sector of the super-Poincaré setup. In the familiar minimal complex notation its translation bracket is

$$
\{Q_\alpha,\bar Q_{\dot\beta}\}=2\sigma^a_{\alpha\dot\beta}P_a .
$$

**Explicit failure.** The connected algebra here is $\mathfrak{so}(3)$. It contains no abelian four-vector ideal. The trace of this bracket in a chosen inertial frame would require a time translation. Dust evolution between slices does not generate that symmetry. This blocks the indicated graded scattering setting. It places no general ban on graded algebras on other backgrounds.

### 3. Weinberg–Witten

For a Lorentz-covariant conserved current the charged massless bound concerns $|{\lambda_{\mathrm{spin}}}|>1/2$. For a Lorentz-covariant conserved stress tensor carrying four-momentum the bound concerns $|{\lambda_{\mathrm{spin}}}|>1$ [T3]. The proof compares matrix elements between massless one-particle states at different momenta and takes a forward limit.

**Explicit failure for both statements.** There is no commuting spacetime translation four-tuple $P_a$ with a Lorentz orbit of null momentum eigenstates. The comparison of $p$ and $p_{\rm ref}$ by global boosts fails. Local conservation, including that of the Dirac current, remains meaningful. A massless spinor itself lies below both exclusions. This gives no example of a charged massless spin-three-halves particle or a composite graviton.

## 13  A regulator that fails a lattice premise

### 4. Nielsen–Ninomiya

The net-chirality obstruction [T4] and a free Euclidean formulation [T5] use specific hypotheses on a lattice operator. The latter asks for a smooth periodic momentum symbol, suitable continuum behavior, absence of unwanted zeros and ordinary anticommutation with $\gamma_5$. A manifold alone cannot choose the operator.

On the $t=0$ slice take a finite irregular graph of short geodesic edges. Use four-component Euclidean Clifford matrices, a unit tangent $n_{ij}$ at $i$ pointing to $j$, length ${d_{\mathrm{edge}}}_{ij}$ and spin parallel transport $U_{{\rm edge},ij}$ from $j$ to $i$. In parallel frames $\gamma_5$ is constant and anticommutes with $\gamma(n_{ij})$. Take the following spatial blocks with a Wilson term,

$$
{D_{\mathrm{edge}}}_{ij}=\frac{(\gamma(n_{ij})-{r_{\mathrm{W}}}I)U_{{\rm edge},ij}}{2{d_{\mathrm{edge}}}_{ij}},\qquad
{D_{\mathrm{edge}}}_{ii}=\sum_{j\in\operatorname{adj}(i)}\frac{{r_{\mathrm{W}}}I}{2{d_{\mathrm{edge}}}_{ij}} .
$$

Nonedges give zero. Reversing the tangent makes the kinetic part skew-adjoint in counting measure. The Wilson part is a covariant graph Laplacian with positive edge weights for ${r_{\mathrm{W}}}>0$. A centered Euclidean time difference with ${\gamma_{\rm grid}}_4$ can be appended on an auxiliary time grid. It leaves the equal-time spatial blocks unchanged.

![The anticommutator norm is zero without the Wilson term and increases on short edges when it is present](figures/wilson.png)

*Figure 5. Example 10. A radial edge from the center has ${d_{\mathrm{edge}}}=\int_0^\chi {X_{\mathrm{rad}}}_0(\chi_{\rm run})\,d\chi_{\rm run}=8\chi-3\sin 2\chi$. Sixteen edge tests compare ${r_{\mathrm{W}}}=1$ with ${r_{\mathrm{W}}}=0$.*

On any edge $\{\gamma_5,{D_{\mathrm{edge}}}_{ij}\}=-{r_{\mathrm{W}}}\gamma_5 U_{{\rm edge},ij}/{d_{\mathrm{edge}}}_{ij}$. Its Frobenius norm is $2|{r_{\mathrm{W}}}|/{d_{\mathrm{edge}}}_{ij}$ since the spin matrices are unitary. The first nonzero value is about $20.2742$. This explicitly breaks exact naive chirality. There is also no periodic four-momentum symbol on this irregular graph. We have proved neither convergence of this discretization nor absence of doublers.

## 14  What the five tests establish

### 5. Haag and the Hall–Wightman argument

Consider the scalar relativistic comparison motivated by [T6], with the analytic argument of [T7]. One assumes a unitary intertwining appropriate equal-time fields, vacuum and irreducibility conditions, spatial Euclidean covariance and relativistic vacuum correlations with a translation spectrum in the forward cone. Spatial covariance and uniqueness identify vacuum functions on one slice. Boosts carry spacelike pairs to that slice, and analyticity extends the equality. In the standard free comparison this obstructs an interacting theory related by that identification.

**Explicit failure.** The only continuous slice symmetries here are rotations. The spacelike pair in section 11 cannot be made simultaneous by a global isometry. The joint Minkowski translation spectrum is missing. This invalidates the indicated route even for a scalar comparison on this geometry. The free Dirac probe by itself does not define an interacting comparison theory.

### Logical inventory

| Argument | Premise lost here | What remains undecided |
|---|---|---|
| Coleman–Mandula | Poincaré scattering symmetry | Possible internal symmetries of an interacting model |
| Graded extension | Four-vector translations in the scattering algebra | Other graded symmetries |
| Weinberg–Witten | Global massless momentum orbit and forward comparison | Higher-spin dynamics |
| Nielsen–Ninomiya | Exact naive chirality for ${r_{\mathrm{W}}}=1$ and periodic symbol | Spectrum and continuum limit |
| Haag comparison | Spatial translations, boosts and spectral argument | Unitary implementation in a chosen representation |

**Why a blanket exemption fails.** Even at finite volume the continuum Cauchy space has infinitely many orthogonal spinor modes, for instance smooth data supported in disjoint small balls. A finite-dimensional Hilbert space cannot represent all their CAR faithfully. Indeed ${N_{\mathrm{modes}}}$ modes generate the full $2^{N_{\mathrm{modes}}}$ by $2^{N_{\mathrm{modes}}}$ matrix algebra, so every nonzero unital representation needs dimension at least $2^{N_{\mathrm{modes}}}$ for every ${N_{\mathrm{modes}}}$. This obstruction uses none of the failed assumptions. Curved-spacetime spin and statistics results also exist under additional axioms [G7].

> A missing premise removes a particular implication as a proof tool. A counterexample would have to meet every premise and violate the conclusion.

## 15  How to reproduce or challenge the result

**Units and sampling.** Examples 06 through 10 use ${L_{\mathrm{dust}}}=1$, ${s_{\mathrm{dust}}}=2$. The same open-cap calculations apply on either topology. Row indices start at zero. Each file gives the example number, the index and five real fields. The figure lines interpolate samples. Formulae for the physical endpoints take precedence over floating-point residue.

| Example | Sample rule | Independent check |
|---|---|---|
| 06. Census | ${u_{\mathrm{dust}}}=k/16$, 17 rows | Integrate ${w_{\mathrm{dust}}}\cos\chi$ and differentiate the radius. |
| 07. Tides | Same 17 fractions | Differentiate the acceleration and take the tidal trace. |
| 08. Light | ${\eta_{\mathrm{shell}}}=(k-13)\arcsin(1/5)/5$, 27 rows | Differentiate the parametric radius and verify compactness. |
| 09. Tube | $\chi=k\pi/64$, 33 rows | Differentiate $t_A$ and use the mass derivative on the tube. |
| 10. Spin | Two values of ${r_{\mathrm{W}}}$ for $\chi={j_{\mathrm{edge}}}\pi/64$, ${j_{\mathrm{edge}}}=1,\ldots,16$ | Integrate distance and form the full matrix anticommutator. |

**Evidence.** The 42 local programs use Python, Cargo Rust, Clang C17 under Ubuntu on WSL2, WolframScript, Maple and MATLAB. Both Maple interfaces gave identical bytes. A separate Python calculation with 60 decimal digits checked 960 rows and 4,800 scalar values. Maximum absolute discrepancy was below $1.09\times10^{-13}$ against a $10^{-10}$ tolerance. Example 09 includes the formal outside branch and endpoint limits for plotting. Only rows 27–31 lie on the open physical tube.

**Limits of redundancy.** A wrong common formula can pass in six languages. The checks use several independent identities, yet the sign and global uniqueness proofs must still be audited analytically. The source record [P2] gives exact inputs, file names, rebuild commands and hashes. No observational data enter any figure.

### Three ways to change the answer

Allow a radius-dependent time of rest and the same census loses uniqueness. Turn off the Wilson term and the link anticommutator vanishes even though the graph still has no momentum torus. Add a gravitating spinor state and the dust equations no longer close. Each change identifies a particular assumption on which a conclusion depends.

## 16  Provenance of the construction

**Research note, 31 December 2026.** Prepared with OpenAI Codex for this repository. The tagged composition law, global selection rules and the choice of examples are proposals in this edition. The established dust equations, invariant mass test and free field theory have independent sources below. This analysis has not undergone external peer review.

**[P1] Earlier 3+1 projective model.** Fixed repository revision with the previous construction and the original audit of the two Google AI Mode proposals. The present work replaces the matter model and keeps the earlier list of five arguments. It introduces no torsion or cyclic time.

**[P2] Tagged dust computation record.** Index to each independent example, archived tables, software record, verification procedure, manuscripts and figures. This link follows the main branch. The accompanying distribution fixes the files of this edition.

### Relativity and the meaning of Mach's principle

**[L1] A. Krasiński and C. Hellaby.** *Structure formation in the Lemaître–Tolman model* (2001 preprint), equations 2.1–2.4. We specialize to zero cosmological constant, take the positive radial orientation on each cap and measure mass in length units.

**[L2] S. Nájera and R. A. Sussman.** *Geometric and physical properties of closed ever expanding dust models* (2018 preprint). Background on spatial turning values and regularity in closed dust geometries. Here the shells recollapse and regularity follows from the explicit solution.

**[L3] S. A. Hayward.** *Gravitational energy in spherical symmetry* (1994 preprint, revised 2002), proposition 1. The invariant mass criterion supplies the trapping test. Section 08 fixes the time orientation by computing both signs.

**[M1] J. Bičák, J. Katz and D. Lynden-Bell.** *Cosmological perturbation theory, instantaneous gauges and local inertial frames* (2008). Context for the dependence of a Machian claim on the data being prescribed.

**[M2] C. Schmid.** *Mach's Principle: Exact Frame-Dragging by Energy Currents in the Universe* (2008 preprint). A distinct perturbative criterion. Our sources are irrotational, and our theorem is a reconstruction result.

## 17  Sources for quantum fields and the five tests

### Fields in curved spacetime

**[G3] M. Benini and C. Dappiaggi.** *Models of free quantum field theories on curved backgrounds* (2015 preprint), sections 2 and 3.2. Causal propagation and the Dirac field algebra.

**[D1] S. Murro and D. Volpe.** *Intertwining operators for symmetric hyperbolic systems on globally hyperbolic manifolds* (2020 preprint), section 4, especially corollary 4.14. Existence of a Hadamard state. The existence theorem supplies no preferred vacuum.

**[G7] R. Verch.** *A spin-statistics theorem for quantum fields on curved spacetime manifolds in a generally covariant framework* (2001). An example of an obstruction using covariance across a family of backgrounds.

### The precise versions tested

**[T1] S. Coleman and J. Mandula.** *All Possible Symmetries of the S Matrix*, Physical Review 159 (1967), 1251–1256. Opening statement and conditions on the scattering matrix.

**[T2] R. Haag, J. T. Łopuszański and M. Sohnius.** *All possible generators of supersymmetries of the S-matrix*, Nuclear Physics B 88 (1975), 257–274. Graded symmetry generators and the underlying spacetime algebra.

**[T3] S. Weinberg and E. Witten.** *Limits on massless particles*, Physics Letters B 96 (1980), 59–62. The current and stress-tensor claims require separate helicity thresholds.

**[T4] H. B. Nielsen and M. Ninomiya.** *Absence of neutrinos on a lattice. I. Proof by homotopy theory*, Nuclear Physics B 185 (1981), 20–40. Net chirality on a momentum torus.

**[T5] M. Lüscher.** *Exact chiral symmetry on the lattice and the Ginsparg-Wilson relation* (1998), section 2. The four conditions for the ordinary free Euclidean lattice operator fix the version used here.

**[T6] R. Haag.** *On quantum field theories*, Matematisk-fysiske Meddelelser 29, no. 12 (1955). The interaction-picture problem.

**[T7] D. Hall and A. S. Wightman.** *A theorem on invariant analytic functions with applications to relativistic quantum field theory*, Matematisk-fysiske Meddelelser 31, no. 5 (1957). Relativistic vacuum functions and analytic continuation. Section 14 states which comparison argument we test.

## 18  Which law removes the freedom in time?

**Example 24.** Remove only synchronous rest from the local reconstruction. Preserve the census, energy law and central turn at zero. Use $S=1$ and let each shell reach maximum radius at $B_{\rm turn}u_{\rm dust}$. The shell solution in section 04 becomes

$$
t-B_{\rm turn}u_{\rm dust}=\eta_{\rm shell}+\sin\eta_{\rm shell},\qquad
R=\sin\chi(1+\cos\eta_{\rm shell}).
$$

At $t=0$ and $u_{\rm dust}=1/2$, each sample fixes $B_{\rm turn}=-2(\eta_{\rm shell}+\sin\eta_{\rm shell})$. Differentiating first at fixed layer and then at fixed time gives, on that layer,

$$
\dot R=-\tan(\eta_{\rm shell}/2)/\sqrt{2},\qquad
X_{\rm rad}=1+\cos\eta_{\rm shell}+B_{\rm turn}\tan(\eta_{\rm shell}/2).
$$

![The signed speed reverses while the radial distance is even in phase](figures/turns.png)

*Figure 6. Example 24. The 17 samples use $\eta_{\rm shell}=(k-8)/64$ for $0\leq k\leq16$. Each point belongs to a different history at the central turn. The middle point obeys simultaneous rest.*

**Regularity and scope.** Every sampled offset has magnitude below $1/2$. On the whole cap at zero time the implicit equation then gives $|\eta_{\rm shell}|<1/2$. The general radial correction $2u_{\rm dust}B_{\rm turn}\tan(\eta_{\rm shell}/2)$ has magnitude below $\tan(1/4)$. Thus $X_{\rm rad}$ stays positive, including its limiting values. Smooth dependence gives a regular interval around zero. The dependence on $\sin^2\chi$ is smooth at the center and even across the seam.

A nonzero difference between turns on the orthogonal proper-time slices survives a common shift in the origin of time. The condition that all turns coincide is invariant even under time reversal. Comparing zero and nonzero offset therefore shows which extra law removes the freedom. The two opposite offsets alone would only exhibit reversal of time. No global existence result for the modified histories is needed.

## 19  Does the crossing occur in time?

**Example 25.** Restore synchronous rest. Fix $u_{\rm dust}=24/25$ and vary the profile slope. At the marginal sphere $R=2m_{\rm enc}$. Combining this with section 04 gives $1+\cos\eta_A=2u_{\rm dust}$, so the first positive angle is $\eta_A=2\arcsin(1/5)$. Direct substitution gives

$$
t_A=(1+24s_{\rm dust}/25)\left(2\arcsin(1/5)+2\sqrt{24}/25\right).
$$

A future trapped interval for this sphere requires $\Delta_{\rm window}=\pi-t_A>0$. Equivalently,

$$
0\leq s_{\rm dust}<\frac{25}{24}
\left(\frac{\pi}{2\arcsin(1/5)+2\sqrt{24}/25}-1\right)\approx  3.076571 .
$$

The outer light front has zero expansion at the crossing and negative expansion immediately afterwards. Equality at the upper bound puts the root at the excluded endpoint. The radius printed beyond it is a formal continuation of one shell calculation.

![Time left changes sign after the initial radial tide has become positive](figures/window.png)

*Figure 7. Example 25. The dots mark $s_{\rm dust}=3$ and $3.25$. Both have positive radial tide at rest. Only the first has a crossing in the common history.*

Section 07 gives $K_r/b_{\rm tide}=(24s_{\rm dust}-25)/(25+72s_{\rm dust})$ at rest. Its zero at $25/24$ is distinct from the trapping limit. For any fixed finite slope the crossing time tends to zero towards the seam. Excluding the selected sphere therefore does not exclude nearby trapped spheres closer to the seam.

**Independent calculation.** The verification program differentiates the implicit radius in example 24, finds the zero of the outgoing expansion in example 25, integrates the time element and recovers the radial tide from the density. These tests use the equations of sections 03–09 and introduce no observational data.

[G3]: https://arxiv.org/abs/1505.04298
[M1]: https://arxiv.org/abs/0803.4106
[M2]: https://arxiv.org/abs/0806.2085
[T1]: https://courses.physics.ucsd.edu/2014/Fall/physics215a/project/susy-CM.pdf
[T2]: https://doi.org/10.1016/0550-3213(75)90279-5
[T3]: https://doi.org/10.1016/0370-2693(80)90212-9
[T4]: https://doi.org/10.1016/0550-3213(81)90361-8
[T5]: https://arxiv.org/abs/hep-lat/9802011
[T6]: https://cds.cern.ch/record/212242/files/p1.pdf
[T7]: https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-31-5.pdf
[G7]: https://arxiv.org/abs/math-ph/0102035
[P1]: https://github.com/once-ere/gemini-nogo/tree/701cc6ab2fba1896380f711f2c9290f88cb4e5d1
[P2]: https://github.com/once-ere/gemini-nogo/blob/main/examples/MACH.md
[L1]: https://arxiv.org/abs/gr-qc/0106096
[L2]: https://arxiv.org/abs/1804.06944
[L3]: https://arxiv.org/abs/gr-qc/9408002
[D1]: https://arxiv.org/abs/2004.03300
