# A light echo in projective space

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

### Further notation for the derivations

**Matter and waves.** $U$ is the fluid four-velocity, the unit tangent to its paths. Differentiating along it gives $\nabla_U$. $\ell$ measures the physical separation of neighboring observers. ${p_{\rm fluid}}$ is pressure and ${p_{\rm fluid}}_d,{p_{\rm fluid}}_r$ separate the pressureless matter and radiation contributions. An index on $U$ selects a component of this same velocity.

**Energies and angles.** $U_{\rm evol}$ evolves all spinor modes over an interval. $U_n$ is the restriction to mode $n$. $E$ is a conformal energy and $E_n$ its positive value in one mode. $j_{\rm total}$ labels combined orbital and spin angular momentum. $\mathbf J$ collects its orbital generators $J_i$. $f(q)$ is the value of a spinor test function at a representative $q$.

**Finite sets.** $D_{\rm local}$ is the proposed finite dimension of the space carrying all the fermion operators. Each independent mode admits two occupations, empty and filled. Commuting projections allow simultaneous classification by all these choices. The subscript on a lattice momentum labels one of four grid directions.

**Calculus.** $\arctan$ is the principal inverse tangent with values strictly between $-\pi/2$ and $\pi/2$. A double dot denotes two derivatives in proper time. A dagger is the adjoint, the conjugate transpose for matrices. An infinity sign denotes an unbounded limit.

### Reading the mode calculation

**Fluid.** $\rho$ is total energy per physical volume. $p_{\rm fluid}$ is isotropic pressure, the force per area exerted equally in each direction. Subscripts $d,r$ on either density or pressure separate dust and radiation. $\Delta\chi$ is a small difference of angular positions along a spatial geodesic. Its physical length is the scale factor times that difference. $dV_{a^2h}$ denotes the physical volume element.

**Frames and projections.** $\mathrm{Vol}_h$ measures volume with the spatial metric. $\mathrm{Hom}$ collects structure-preserving maps between the indicated groups. $X_{\rm group}$ with a direction index generates differentiation in a left-invariant frame. $C_i$ is Clifford multiplication by its unit direction. A slash through a covariant derivative means contraction with the Dirac matrices. $I_2$ acts on the two spinor blocks. A bold one with an interval subscript projects onto energies in that interval.

**Modes.** $H_\mu$ is the conformal generator with mass parameter $\mu_{\rm mass}$. For a signed spatial eigenvalue, $H_n$ is the two by two restriction. $S_\epsilon$ and $D_\epsilon$ refer to the spin sign $\epsilon_{\rm spin}$. For a normalized test mode $f_j$, $c_{{\rm fermion},j}$ removes the mode and its adjoint inserts it. The occupation projector removes the mode and then reinserts it. It gives one on occupied states and zero on empty states.

**One circuit.** The first column of the two by two propagator $U_n$ gives the final components for input $(1,0)$. The labels U11 and U21 mean its first and second entries. The column norm is one because the evolution preserves inner products. $P_{\rm transfer}(n)$ is the squared magnitude of U21. A zero of the grid operator means there is a nonzero vector it maps to zero.

<!-- End definitions -->

**A 3+1-dimensional construction with matter-determined expansion and a quantized spinor.** Can matter fix the inertial geometry of a universe that supports a Dirac field while familiar particle-physics impossibility proofs lose their premises?

> **Answer.** Yes for a stated cosmological version of Mach's principle and the standard flat-space arguments specified below. The stronger universal demand fails. One of the five results is a question about a regulator, and an elementary impossibility proof still works on this very spacetime.

### The proposed model

Use three spatial dimensions of positive curvature. Identify antipodal points on each round three-sphere. Give the resulting projective space a scale determined by conserved dust and radiation data. Keep time open. Couple a test Dirac field to the fourth root of the radiation density. Then the rescaled spinor has an exactly time-independent Hamiltonian even as its physical mass changes.

![A great semicircle reaches the antipode. A null line joins two separate events on copies of the same observer.](figures/identification.png)

*Figure 1. Left, a lower-dimensional picture of the spatial double cover. Right, one circuit unrolled horizontally. The two edges denote the same comoving place. Time increases upwards. The light ray returns later.*

**Two predictions.** A family of returning rays determines both homogeneous matter parameters from a delay and a redshift derivative. For zero spinor mass every spatial mode has the same evolution matrix over one circuit in conformal time. A radiation-induced mass spoils this exact recurrence.

**Reading map.** Sections 02–05 construct and test the geometry. Sections 06–09 quantize the spinor and derive its spectrum. Sections 10–12 examine the five theorems. Sections 13–15 give numerical tests, sources and scope. Units have $\hbar=c=1$, signature $(+---)$ and $G>0$. The topology and the two-fluid solution are established ingredients. The proposal here is their combination with this mass law and paired echo tests. No priority claim is made.

## 02  A precise spacetime and a physical clock

Take the unit quaternions $\mathbb S^3=SU(2)$ with their round metric of sectional curvature $+1$. The central subgroup $\{1,-1\}$ acts freely by isometries. The quotient and physical spacetime are

$$
\Sigma=\mathbb S^3/\{\pm 1\}=\mathbb{RP}^3\simeq SO(3),\qquad
M=(0,\eta_f)\times\Sigma,\qquad
g=a^2(\eta)(d\eta^2-h).
$$

Here $h$ is the induced unit round metric. The quotient is smooth, orientable and compact. The double cover gives $V_0=\mathrm{Vol}_h(\Sigma)=\pi^2$. Its shortest noncontractible closed geodesic has length $\pi$. Indeed a lift must join $q$ to $-q$, and a great semicircle attains the distance. The derivative of the antipodal map matches its end tangent to its initial tangent. Each round geodesic closes this way.

### Time is a real coordinate

For $a>0$, the metric has one positive and three negative directions. Proper time on a comoving worldline obeys $dt=a\,d\eta$, with $U=\partial_t=a^{-1}\partial_\eta$ future unit. Constant-$\eta$ slices have spatial volume $V_0 a^3$. The gradient of $\eta$ is timelike. The coordinate exists globally even though its range is bounded.

Parametrize a future causal curve by $\eta$. Its $h$-speed is at most one. If its limiting time lay in the open interval, its spatial projection would be Cauchy and have a limit by completeness. Continuing vertically would extend the curve. Thus every inextendible causal curve meets each slice exactly once. This proves global hyperbolicity directly [G1]. There is no identification in time. The singular endpoints found below are excluded.

### Spin and transport

A left-invariant frame on $SU(2)$ descends and gives a global frame on $\Sigma$. Adding $U$ and scaling the spatial frame by $a^{-1}$ gives a time-oriented tetrad. The tangent bundle is trivial, so spin structures exist. Relative to this frame they differ by $\mathrm{Hom}(\pi_1\Sigma,\mathbb Z_2)=\mathbb Z_2$. We must specify a sign ${\epsilon_{\mathrm{spin}}}=\pm1$. The classical fluids cannot distinguish these two choices.

The physical connection is Levi-Civita. The bracket of an invariant frame need not vanish. Its nonzero bracket is compatible with zero torsion. No extra independent connection, torsion source, twisted time or nonlocal product enters the construction.

## 03  Let matter set the scale

**Theory sector.** Require round homogeneous and isotropic slices, a common comoving velocity, no cosmological constant and no sources other than separately conserved noninteracting pressureless dust and radiation. This is a restriction of general relativity. It excludes free gravitational waves before any matter measurements are made. The Dirac probe in section 06 is omitted from the source.

For a perfect fluid $T_{ab}=(\rho+{p_{\rm fluid}})U_a U_b-p_{\rm fluid}g_{ab}$, conservation gives $\dot\rho+3H(\rho+{p_{\rm fluid}})=0$, where $H=\dot a/a$ and a dot denotes a proper-time derivative. With ${p_{\rm fluid}}_d=0$ and ${p_{\rm fluid}}_r=\rho_r/3$ the two constants are

$$
M_{\rm dust}=V_0 a^3\rho_d,\qquad {Q_{\mathrm{rad}}}=V_0 a^4\rho_r,\qquad
{A_{\mathrm{dust}}}=\frac{4\pi G M_{\rm dust}}{3V_0},\qquad {B_{\mathrm{rad}}}^2=\frac{8\pi G {Q_{\mathrm{rad}}}}{3V_0}.
$$

Take ${A_{\mathrm{dust}}},{B_{\mathrm{rad}}}>0$. Dust rest mass is $M_{\rm dust}$. The radiation's total energy is ${Q_{\mathrm{rad}}}/a$, so ${Q_{\mathrm{rad}}}$ is a conserved radiation parameter. Both ${A_{\mathrm{dust}}}$ and ${B_{\mathrm{rad}}}$ have dimensions of length. The curvature normalization fixes the meaning of $a$. Time $\eta$ is dimensionless. These integrated data contain information beyond local density measurements at an unspecified time.

### Einstein equations and the unique maximal history

With primes for conformal derivatives, the Friedmann and acceleration equations give

$$
H^2+\frac1{a^2}=\frac{8\pi G}{3}(\rho_d+\rho_r),\quad
(a')^2+a^2=2{A_{\mathrm{dust}}}a+{B_{\mathrm{rad}}}^2,\quad
a''+a={A_{\mathrm{dust}}} .
$$

The last relation follows also at a turning point from $a''=a(\dot a^2+a\ddot a)$ and $\ddot a/a=-4\pi G(\rho_d+2\rho_r)/3$. Dividing a differentiated constraint by $a'$ would lose precisely that point. Compare the two-fluid framework in [C1].

Every oscillator solution has center ${A_{\mathrm{dust}}}$ and amplitude ${C_{\mathrm{size}}}=\sqrt{{A_{\mathrm{dust}}}^2+{B_{\mathrm{rad}}}^2}$ by the constraint. Translate the past zero to $\eta=0$. The expanding slope there is ${B_{\mathrm{rad}}}$. The unique positive arch and its comoving age are

$$
a={A_{\mathrm{dust}}}(1-\cos\eta)+{B_{\mathrm{rad}}}\sin\eta,\qquad
t={A_{\mathrm{dust}}}(\eta-\sin\eta)+{B_{\mathrm{rad}}}(1-\cos\eta).
$$

The zero is a limiting value of this explicit formula. No regular initial slice at zero size is assumed.

## 04  What is Machian here?

**Conditional result.** Fix the laws and topology of sections 02–03. For each positive pair $(M_{\rm dust},{Q_{\mathrm{rad}}})$ there is one maximal connected positive scale-factor history up to time origin and spatial isometry. It determines the metric and inertial connection up to diffeomorphism. The proof is the oscillator constraint in section 03. The term “Mach's principle” covers several inequivalent criteria [M1] [M2].

| Question | Result and reason |
|---|---|
| Can the sector be empty? | No. With both sources absent, $(a')^2+a^2=0$ permits no real positive scale factor. |
| Can the same sources select another expansion history? | Within the specified sector only by changing the time origin. Marking one instant by density alone leaves two branches. |
| Does matter determine topology or spin? | No. Projective topology, the spin sign and the restriction to round sections are additional inputs. |
| Does matter select all axes? | No. Isotropy leaves an arbitrary initial rotation. Inertial transport after that choice is determined. |

### A measurable meaning of inertia

The total fluid has $\rho+p_{\rm fluid}>0$. Its future unit timelike eigenvector specifies $U$ uniquely. The flow is geodesic, hypersurface orthogonal and shear-free. In proper time, for any time-independent spatial frame $\overline{E_{\rm frame}}_i$ orthonormal for $h$, the Christoffel term is $\nabla_U\overline{E_{\rm frame}}_i=H\overline{E_{\rm frame}}_i$. Consequently ${E_{\rm frame}}_i=a^{-1}\overline{E_{\rm frame}}_i$ is parallel along the fluid worldlines. A freely carried gyroscope keeps its components relative to these axes. The relative acceleration of nearby comoving points separated by $\ell=a\,\Delta\chi$ is

$$
\frac{\ddot\ell}{\ell}=-\frac{{A_{\mathrm{dust}}}}{a^3}-\frac{{B_{\mathrm{rad}}}^2}{a^4}.
$$

This is tidal focusing determined by matter. Homogeneity permits no independent rotating current here. It cannot test exact dragging by arbitrarily moving sources.

> **Boundary of the claim.** The postulate selecting the sector does substantial work. In unrestricted gravity free curvature data can remain. Even in this sector the radiation coupling and quantum state need a choice. The construction proves a restricted form of inertial determination, with no claim that all physics follows from matter alone.

## 05  E1 and E2. A return before recollapse ends

Write ${\phi_{\mathrm{echo}}}=\arctan({A_{\mathrm{dust}}}/{B_{\mathrm{rad}}})$, so $0<{\phi_{\mathrm{echo}}}<\pi/2$ and $a={A_{\mathrm{dust}}}+{C_{\mathrm{size}}}\sin(\eta-{\phi_{\mathrm{echo}}})$. Then $\eta_f=\pi+2{\phi_{\mathrm{echo}}}$, the peak is at $\eta_*=\eta_f/2$ and $a_*={A_{\mathrm{dust}}}+{C_{\mathrm{size}}}$. There $\ddot a=-{C_{\mathrm{size}}}/a_*^2<0$. This is a maximum. At the two ends the radiation density diverges, proper time is finite and the comoving geodesics are incomplete. The spatial slices have no boundary.

![The scale factor rises from zero to eight and then falls to zero, with excluded endpoints.](figures/history.png)

*Figure 2. E1 uses ${A_{\mathrm{dust}}}=3$, ${B_{\mathrm{rad}}}=4$, hence ${C_{\mathrm{size}}}=5$. Proper time is the area under the curve. A zero of the expansion at positive density is possible here because curvature enters the constraint.*

### First returning null ray

Changing a metric conformally preserves unparametrized null geodesics. On the cylinder a null ray traverses a unit-speed great circle. Its first return to a comoving emitter occurs at $\eta_r=\eta_e+\pi$, provided $0<\eta_e<2{\phi_{\mathrm{echo}}}$. There is never time for a second circuit. For pure radiation ${A_{\mathrm{dust}}}=0$ the available interval is exactly $\pi$ and even the first circuit fails for any interior emission.

Put ${d_{\mathrm{echo}}}=\eta_e-{\phi_{\mathrm{echo}}}$. Since $t(\eta)={A_{\mathrm{dust}}}\eta+{B_{\mathrm{rad}}}-a'(\eta)$, light emitted at size $a_{\rm launch}$ and received at $a_{\rm return}$ satisfies

$$
a_{\rm launch}={A_{\mathrm{dust}}}+{C_{\mathrm{size}}}\sin {d_{\mathrm{echo}}},\qquad a_{\rm return}={A_{\mathrm{dust}}}-{C_{\mathrm{size}}}\sin {d_{\mathrm{echo}}},\qquad
\Delta t={A_{\mathrm{dust}}}\pi+2{C_{\mathrm{size}}}\cos {d_{\mathrm{echo}}},\qquad
1+{z_{\mathrm{red}}}=\frac{a_{\rm return}}{a_{\rm launch}}.
$$

Successive pulses have $d\eta_r=d\eta_e$, hence $dt_r/dt_e=a_{\rm return}/a_{\rm launch}$. This proves the redshift formula for identical reference clocks. A detector whose own frequency varies with the spinor mass would need calibration. Section 06 uses this relation to infer the matter content.

## 06  Recovering matter and setting the mass

![Two scale factors cross at the same emission offset as the maximum of the travel time.](figures/echo.png)

*Figure 3. E2 samples 31 emission offsets ${d_{\mathrm{echo}}}$ for the same universe as E1. Both horizontal axes use ${d_{\mathrm{echo}}}$. The return changes from redshift to blueshift at the delay maximum. Outer ticks are rounded.*

### A two-parameter inverse problem

Suppose an observer knows the topology and recognizes the first return, with nearby pulses labeled by their emission proper times. The zero of ${z_{\mathrm{red}}}$ occurs only at ${d_{\mathrm{echo}}}=0$. Measure the delay ${L_{\mathrm{delay}}}$ there and the negative slope ${K_{\mathrm{shift}}}=-d{z_{\mathrm{red}}}/dt_e$ there. Since $dt_e/d{d_{\mathrm{echo}}}=a_{\rm launch}$,

$$
{L_{\mathrm{delay}}}=\pi {A_{\mathrm{dust}}}+2{C_{\mathrm{size}}},\quad {K_{\mathrm{shift}}}=2{C_{\mathrm{size}}}/{A_{\mathrm{dust}}}^2,\qquad
{A_{\mathrm{dust}}}=\frac{2{L_{\mathrm{delay}}}}{\pi+\sqrt{\pi^2+4{K_{\mathrm{shift}}}{L_{\mathrm{delay}}}}},\quad {C_{\mathrm{size}}}={K_{\mathrm{shift}}}{A_{\mathrm{dust}}}^2/2,\quad {B_{\mathrm{rad}}}=\sqrt{{C_{\mathrm{size}}}^2-{A_{\mathrm{dust}}}^2}.
$$

The positive root is unique. Require ${C_{\mathrm{size}}}>{A_{\mathrm{dust}}}>0$. Data with ${K_{\mathrm{shift}}}{A_{\mathrm{dust}}}\le2$ fail this strictly two-fluid model. E2 gives ${L_{\mathrm{delay}}}=3\pi+10$, ${K_{\mathrm{shift}}}=10/9$ and recovers $(3,4)$. The measurement uses a family of pulses, since a single pulse supplies no derivative. It measures parameters conditional on the laws and the path identification. No claim about detecting cosmic topology in our sky is implied.

### A radiation-dependent test fermion

Introduce an external scalar mass with dimensionless coupling ${y_{\rm mass}}\ge0$,

$$
{m_{\mathrm{fermion}}}(\eta)={y_{\rm mass}}\,\rho_r^{1/4}={\mu_{\mathrm{mass}}}/a,\qquad {\mu_{\mathrm{mass}}}={y_{\rm mass}}({Q_{\mathrm{rad}}}/V_0)^{1/4}.
$$

This is a phenomenological choice motivated by the radiation energy scale. It makes $a{m_{\mathrm{fermion}}}$ constant without a preferred coordinate in the mass prescription. It does not derive the electron mass or the value of ${y_{\rm mass}}$. For ${\mu_{\mathrm{mass}}}=2$ at the E1 peak the physical mass is $1/4$ in inverse length units. A varying external mass allows energy exchange. A self-consistent source would require the fluid response and a renormalized stress tensor.

## 07  An exact free Dirac quantum theory

Write $\bar g=d\eta^2-h$ and distinguish the Dirac operator of each metric by a subscript. Use gamma matrices satisfying $\{\gamma^a,\gamma^b\}=2\,\mathrm{diag}(1,-1,-1,-1)^{ab}I$. With spin frames identified by conformal rescaling, the four-dimensional transformation law [G4] gives

$$
(\mathrm{i}\not{\nabla}_g-{m_{\mathrm{fermion}}})\psi
=a^{-5/2}(\mathrm{i}\not{\nabla}_{\bar g}-{\mu_{\mathrm{mass}}}){\chi_{\rm spinor}},\qquad
{\chi_{\rm spinor}}=a^{3/2}\psi .
$$

The time derivative before rescaling contains $3a'/(2a)$. The factor $a^{3/2}$ removes it and preserves the positive Dirac norm since $dV_{a^2h}=a^3dV_h$. On the two copies of the rank-two spatial spin bundle $S_\epsilon$, in a constant choice of spin basis,

$$
\mathrm{i}\partial_\eta{\chi_{\rm spinor}}=H_\mu{\chi_{\rm spinor}},\quad
H_\mu=\begin{pmatrix}{\mu_{\mathrm{mass}}}&D_\epsilon\\D_\epsilon&-{\mu_{\mathrm{mass}}}\end{pmatrix},
\quad H_\mu^2=(D_\epsilon^2+{\mu_{\mathrm{mass}}}^2)I_2.
$$

The spatial operator is self-adjoint on $H^1$ by ellipticity on a closed spin manifold. The evolution $U_{\rm evol}({s_{\mathrm{interval}}})=\exp(-\mathrm{i}{s_{\mathrm{interval}}}H_\mu)$ is unitary on $\mathcal K=L^2(\Sigma,S_\epsilon\oplus S_\epsilon;dV_h)$. Its physical-time generator for rescaled data is $H_\mu/a$. The conformal energy $E$ labels a mode. Its proper-time phase rate is $E/a$.

### Algebra, state and causality

Use the complex CAR algebra on $\mathcal K$, with $c_{\rm fermion}(f)$ antilinear and $(f,f_{\rm ref})$ linear in $f_{\rm ref}$. Define the gauge-invariant quasifree state by

$$
\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})^*\}=(f,f_{\rm ref})I,\qquad \{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})\}=0,\qquad
\langle c_{\rm fermion}(f)c_{\rm fermion}(f_{\rm ref})^*\rangle=(f,\mathbf1_{(0,\infty)}(H_\mu) f_{\rm ref}).
$$

The complementary covariance and Wick rule determine the other moments. Section 08 excludes zero modes. The projection gives a pure state. It is obtained by restriction from the static cylinder vacuum and conformal transport. The static Hadamard property and its preservation under this transformation apply on the open interval [G4]. No smooth extension through a singular end is used.

Green hyperbolicity and causal propagation [G3] give graded locality for the spacetime field and ordinary locality for even observables. Identifying spatial points creates additional null routes. It introduces no instantaneous interaction or closed timelike curve.

## 08  E3. Spectrum of the two spin structures

Work in the descended left frame. Let ${X_{\rm group}}_i$ be left-invariant fields generated by $-\mathrm{i}\sigma_i$ on $SU(2)$, where $\sigma_i$ are Pauli matrices. Then $[{X_{\rm group}}_i,{X_{\rm group}}_j]=2\varepsilon_{ijk}{X_{\rm group}}_k$ and $\nabla_{{X_{\rm group}}_i}{X_{\rm group}}_j=\varepsilon_{ijk}{X_{\rm group}}_k$ for the bi-invariant unit metric. With $C_i=\mathrm{i}\sigma_i$, the oriented Clifford product $C_1C_2C_3=I$ gives

$$
D_\epsilon=\sum_i C_i {X_{\rm group}}_i+\tfrac14\sum_{ijk}\varepsilon_{ijk}C_i C_j C_k
=\sum_i \mathrm{i}\sigma_i {X_{\rm group}}_i+\tfrac32 I,\qquad f(-q)={\epsilon_{\mathrm{spin}}} f(q).
$$

Here the three-index symbol is the alternating tensor. The scalar sign ${\epsilon_{\mathrm{spin}}}$ labels the gluing in this frame. Reversing Clifford conventions can reverse the spectral signs. Compare the general lens-space multiplicity problem in [C2].

### Count before taking the quotient

By the Peter–Weyl decomposition, matrix coefficients of spin $j=l/2$ for integer $l\ge0$ have a spectator multiplicity $l+1$. Differentiating right multiplication acts on the other factor by $-2\mathrm{i}J_i$. The differential term becomes $4\mathbf S\cdot\mathbf J$ with $\mathbf S=\boldsymbol\sigma/2$. On total spin $j_{\rm total}=j\pm1/2$ it contributes $2[j_{\rm total}(j_{\rm total}+1)-j(j+1)-3/4]$.

| Branch | Eigenvalue and multiplicity on the cover |
|---|---|
| Upper, all $l$ | $l+3/2$ with multiplicity $(l+1)(l+2)$ |
| Lower, $l\ge1$ | $-(l+1/2)$ with multiplicity $(l+1)l$ |

The central element acts by $(-1)^l$. Keep only $(-1)^l={\epsilon_{\mathrm{spin}}}$. For fixed magnitude $n+3/2$, the upper candidate has $l=n$ and the lower has $l=n+1$. Exactly one survives. The entire quotient spectrum is therefore

$$
\lambda_n={\epsilon_{\mathrm{spin}}}(-1)^n(n+3/2),\qquad
d_n=(n+1)(n+2),\qquad n=0,1,\ldots .
$$

For each spatial eigenvector the four-component evolution has two energies $\pm E_n$, $E_n=\sqrt{{\mu_{\mathrm{mass}}}^2+\lambda_n^2}$. Both signs have multiplicity $d_n$. The spin choice changes the signed spatial operator. An energy measurement alone cannot tell the two choices apart.

## 09  E4. The spinor returns with a phase

Consider a conformal interval of length $\pi$ entirely inside the history. Let $\tau_i$ denote the Pauli matrices acting on the two copies of $S_\epsilon$. In the mode of index $n$,

$$
U_n({s_{\mathrm{interval}}})=\cos(E_n{s_{\mathrm{interval}}})I-\mathrm{i}\frac{\sin(E_n{s_{\mathrm{interval}}})}{E_n}
(\lambda_n\tau_1+{\mu_{\mathrm{mass}}}\tau_3).
$$

The exact formula follows from $H_n^2=E_n^2I$. For ${\mu_{\mathrm{mass}}}=0$, $\cos(\pi E_n)=0$ and $\sin(\pi E_n)=(-1)^{n+1}$. The signs in section 08 cancel the alternation. Completeness gives an identity on the entire rescaled Cauchy space,

$$
U_{\rm evol}(\pi)=\mathrm{i}{\epsilon_{\mathrm{spin}}}\tau_1,\qquad
\psi(\eta+\pi)=\left(\frac{a(\eta)}{a(\eta+\pi)}\right)^{3/2}
\mathrm{i}{\epsilon_{\mathrm{spin}}}\tau_1\psi(\eta) .
$$

The equality uses comoving frame identification. The volume change cancels the real prefactor in the norm. There is no requirement that the data equal themselves after a spatial circuit. The two times are different.

![Massless components transfer with unit weight. Massive transfer weights vary with the index.](figures/transfer.png)

*Figure 4. Transfer from the first block to the second for two mass laws as a function of index $n$. The massless points all lie at one.*

### What the numbers measure

For initial column $(1,0)$, the squared second component is $P_{\rm transfer}(n)=\lambda_n^2\sin^2(\pi E_n)/E_n^2$. With ${\mu_{\mathrm{mass}}}=2$, $E_0=5/2$ and $P_{\rm transfer}(0)=9/25$. The next weight is approximately $0.213516$. The uniform exchange is lost. This is a basis-specific test of the propagator. It is independent of ${\epsilon_{\mathrm{spin}}}$ and does not measure pair production. In fact $U_{\rm evol}$ commutes with the positive-energy projection of section 07. A claim to observe the overall spin sign would need a specified interference experiment.

## 10  What happens to scattering symmetries?

**Logical test.** A theorem proves ${H_{\mathrm{premise}}}\Rightarrow {C_{\mathrm{claim}}}$. If this universe lacks a premise, that argument supplies no inference to ${C_{\mathrm{claim}}}$ for the model. It also supplies no inference to $\neg {C_{\mathrm{claim}}}$. One must identify the physical object an alleged exception would realize. There are five different questions.

### 1. Coleman–Mandula

In the ordinary massive setting of [T1], a connected symmetry of nontrivial scattering contains Poincaré transformations, respects one-particle states, acts appropriately on multiparticle states and commutes with the S-matrix. The proof also uses a finite number of species below each finite mass, regular generator kernels and analyticity with genuine scattering away from exceptional energies. It yields a local direct product with internal symmetries.

Our comoving observer has finite proper lifetime. Neither end supplies a Minkowski scattering region. The compact spatial spectrum supplies no continuous three-momentum mass shell. The probe is free. In particular, there is no nontrivial particle scattering to satisfy the assumption concerning incident pairs. The auxiliary static cylinder defines a polarization. It cannot furnish the missing physical scattering experiment.

**Direct check.** The constant phase transformation of the spinor commutes with every complex-linear spin lift of an orientation-preserving spatial isometry. A commuting internal symmetry thus survives despite the failure of the hypotheses. A new mixed symmetry would need actual generators.

### 2. Haag–Łopuszański–Sohnius

The graded classification [T2] concerns symmetries acting on relativistic scattering states with a graded addition rule. In the standard massive setting the allowed odd generators have spinorial character. Their anticommutators can produce translation generators and admissible central charges. Supersymmetry is among the allowed possibilities.

There is no physical representation of four commuting Minkowski translations on asymptotic particle states here, and the fluid background supplies no superpartner multiplet. The off-diagonal matrix in section 09 exchanges blocks of a single spinor. It is an even evolution operator, with no boson-to-fermion action.

> **A distinct restriction survives.** Verch [G7] proves a spin-statistics result for suitably locally covariant field families on spin spacetimes, with causal propagation and standard Minkowski behavior. Our one background alone does not implement all those axioms. The result illustrates why loss of a flat scattering proof cannot license arbitrary statistics.

## 11  Energy, helicity and the lattice test

### 3. Weinberg–Witten

The two statements in [T3] use Lorentz-covariant conserved operators with appropriate matrix elements on physical massless helicity states. The forward limit must reproduce the relevant charge or four-momentum. A current cannot endow helicity magnitude greater than $1/2$ with such a nonzero charge. A stress tensor cannot supply such momentum above helicity magnitude one. No interacting S-matrix is needed for this argument.

The missing ingredient is the global Minkowski momentum and helicity representation. A comoving observer measures a local orthonormal frame, and the massless field remains locally relativistic. Yet discrete levels on $\Sigma$ cannot be boosted into the family of null momentum eigenstates in that proof. The conformal generator $H_\mu$ is no Poincaré four-vector. The model produces no massless high-spin carrier.

### 4. Nielsen–Ninomiya

The spatial quotient is continuous. It defines neither a mesh nor a lattice Dirac symbol. The original net-chirality result [T4] and the free Euclidean formulation in [T5] constrain specific regulators. In the latter case one cannot combine an analytic periodic symbol, correct linear continuum behavior, a single zero and exact naive chiral anticommutation.

![Sixteen momentum corners grouped by the number of pi components. Green groups have positive orientation and orange groups negative.](figures/corners.png)

*Figure 5. E5 is a separate flat Euclidean regulator test. Each dot is one corner, with counts 1, 4, 6, 4, 1. This graph uses four momentum coordinates and makes no causal claim about a discrete time.*

Take dimensionless momentum ${u_{\mathrm{grid}}}_\nu$ modulo $2\pi$. The central-difference symbol $\mathrm{i}\sum_\nu{\gamma_{\rm grid}}_\nu\sin {u_{\mathrm{grid}}}_\nu$ vanishes at all sixteen corners. With ${h_{\mathrm{corner}}}$ entries equal to $\pi$, orientation is $(-1)^{h_{\mathrm{corner}}}$. Adding a scalar Wilson term ${W_{\rm Wilson}}=\sum_\nu(1-\cos {u_{\mathrm{grid}}}_\nu)$ gives ${D_{\mathrm{grid}}}^\dagger {D_{\mathrm{grid}}}=(\sum_\nu\sin^2{u_{\mathrm{grid}}}_\nu+{W_{\rm Wilson}}^2)I$ and removes all zeros except the origin. It changes the chiral anticommutator to $2{W_{\rm Wilson}}\gamma_5$. No chiral lattice realization on the curved manifold has been established.

## 12  Interacting fields and a surviving no-go proof

### 5. Haag and the Hall–Wightman argument

Consider the representative scalar Minkowski version [T6] [T7]. Assume a unitary identifying sufficiently well-defined equal-time canonical data, irreducibility on the slice, Euclidean covariance and uniqueness of the invariant vacuum, with the relativistic spectrum, covariance and locality assumptions. Equal-time vacuum correlations then agree. Boosts and analytic continuation constrain the spacetime correlations. In the usual free comparison case one cannot obtain a genuinely interacting field through that exact identification.

In this universe there are Cauchy slices. What fails is the global boost argument that carries suitable spacelike configurations to equal times, together with the joint Minkowski translation spectrum it uses. The spinor construction supplies no interacting second theory. Its conformal field redefinition compares linear equations with related masses. It is no construction of the interaction picture.

**Compactness leaves infinitely many modes.** The list in section 08 is unbounded. Finite spatial volume cannot justify using uniqueness statements for a finite number of canonical degrees of freedom. The following argument needs no boost, no global time translation and no S-matrix.

### Proposition. No exact finite-dimensional representation

Suppose the unital CAR algebra of section 07 acted on a nonzero finite-dimensional Hilbert space of dimension ${D_{\mathrm{local}}}$. Choose any ${N_{\mathrm{modes}}}$ orthonormal modes and set $c_{{\rm fermion},j}=c_{\rm fermion}(f_j)$. The projections ${P_{\rm occupied}}_j=c_{{\rm fermion},j}^* c_{{\rm fermion},j}$ commute. Simultaneous diagonalization decomposes the space into the $2^{N_{\mathrm{modes}}}$ possible occupation sectors.

The self-adjoint operator $c_{{\rm fermion},j}+c_{{\rm fermion},j}^*$ squares to the identity. It interchanges occupations zero and one for mode $j$ and commutes with every other occupation projection. It gives an isomorphism between any two sectors differing at that bit. Thus all sectors have the same positive dimension and $2^{N_{\mathrm{modes}}}$ divides ${D_{\mathrm{local}}}$. Since ${N_{\mathrm{modes}}}$ is arbitrary, this is impossible.

> **Why the universal request fails.** This elementary no-go statement holds on the proposed spacetime itself and, more broadly, for continuum fields with arbitrarily many orthogonal CAR modes. It is independent of the five named theorems. A finite numerical cutoff can approximate a limited set of observables, at the cost of changing the algebra.

## 13  Numerical tests and their limits

![Signed eigenvalues alternate in sign for the two spin lifts at the first eight spectral magnitudes](figures/levels.png)

*Figure 6. The E3 spectrum. At every index, changing spin structure reverses the spatial eigenvalue. Squaring removes the sign. These are eight points from an infinite analytic spectrum.*

### Five independent experiments in six languages

All samples use the units of section 01. E1–E2 take ${A_{\mathrm{dust}}}=3$, ${B_{\mathrm{rad}}}=4$. In E3–E4 the massive case fixes ${y_{\rm mass}}$ so ${\mu_{\mathrm{mass}}}=2$. E5 uses lattice spacing one. Each row carries a case key and five numerical fields. In the project, open the folder for that example in [P2], then its code folder and the desired language.

| Test | Reproducible check |
|---|---|
| E1. History, 65 rows | The clock runs for $3(\pi+2{\phi_{\mathrm{echo}}})+8=21.2857846$ units. The conformal constraint residual vanishes analytically. |
| E2. Echo, 31 rows | For ${d_{\mathrm{echo}}}=\pm{\phi_{\mathrm{echo}}}/2$, both delays are $18.911611$. The two redshifts are about $-0.690282$ and $2.228744$, respectively. |
| E3. Levels, 16 rows | The first two multiplicities are 2 and 6. The corresponding massive energies are $5/2$ and $\sqrt{41}/2$. |
| E4. Return, 32 rows | For $n=0$, ${\epsilon_{\mathrm{spin}}}=+1$, ${\mu_{\mathrm{mass}}}=2$ the first column is $(-4\mathrm{i}/5,-3\mathrm{i}/5)$ at one circuit. |
| E5. Corners, 16 rows | The Wilson mass takes values $0,2,4,6,8$. Only one corner retains zero norm. |

**Verification.** Python, Rust, C, Wolfram Language, Maple and MATLAB agreed with a 60-digit calculation to absolute error below $2.4\times10^{-14}$ across 4,800 fields. The reference uses quadrature, a weight count from angular momentum addition and a matrix exponential. It also checks the echo inversion. The tolerance was $10^{-10}$. The sources and repository record how to repeat the tests. Agreement cannot prove a global theorem or validate the model against nature.

## 14  Provenance of the physical construction

**Research note of 31 December 2026.** OpenAI Codex prepared this analysis in response to the request for a universe with three spatial directions and one time direction. The construction is a proposal for investigation. It has received no independent peer review. The numbers are computed predictions for dimensionless or explicitly scaled inputs, with no fit to observations.

**[P1] Prior review of two Google AI Mode responses.** The earlier repository revision records the mapping-torus and teleparallel proposals, including the limits of the surviving source material. It motivated three design decisions here. Open time preserves Cauchy evolution. A nondegenerate round metric supplies actual spatial distances. Both Einstein equations are checked at the turning point. The present combined model and derivations are our response to the question.

**[P2] Computational examples.** Each numbered folder contains its own six programs, computed results, plotting script and TikZ source. The project provenance record identifies the local software, validation procedure and limits. The printed links to this collection follow the repository's main branch. The archived edition includes the actual sources used.

### Geometry, cosmology and spin

**[C1] V. Faraoni, S. Jose and S. Dussault.** *Multi-fluid cosmology in Einstein gravity: analytical solutions* (2021). See the conservation and Friedmann equations in section 2 and the historical discussion in section 5.5. Section 03 derives the positive-curvature solution directly.

**[C2] S. Boldt and E. A. Lauret.** *An explicit formula for the Dirac multiplicities on lens spaces*, Journal of Geometric Analysis 27 (2017), 689–725. General framework for spin lens spaces. Section 08 derives the order-two quotient in an explicit Clifford convention.

**[G1] A. N. Bernal and M. Sánchez.** *Smoothness of time functions and the metric splitting of globally hyperbolic spacetimes* (2005), Theorem 1.1. Background on real Cauchy time. Section 02 includes a direct causal-curve proof.

**[M1] J. Bičák, J. Katz and D. Lynden-Bell.** *Cosmological perturbation theory, instantaneous gauges and local inertial frames* (2008). The choice of data matters when formulating a Machian condition.

**[M2] C. Schmid.** *Mach's Principle: Exact Frame-Dragging by Energy Currents in the Universe* (2008 preprint). The perturbative dragging question differs from the background uniqueness proved in section 04.

## 15  Sources for fields and impossibility results

### Spinor quantization

**[G3] M. Benini and C. Dappiaggi.** *Models of free quantum field theories on curved backgrounds* (2015 preprint), sections 2 and 3.2. Green operators, the Dirac equation and the CAR algebra.

**[G4] C. Gérard and T. Stoskopf.** *Hadamard property of the in and out states for Dirac fields on asymptotically static spacetimes* (2021 preprint). Sections 2.2, 2.3.7 and 2.4 supply the conformal transformation rules and static vacuum result. We use the cylinder vacuum locally on the interval. The physical metric does not have static ends.

**[G7] R. Verch.** *A spin-statistics theorem for quantum fields on curved spacetime manifolds in a generally covariant framework* (2001). This result needs a family of fields obeying additional covariance and propagation axioms.

### Precise scope of the five tests

**[T1] S. Coleman and J. Mandula.** *All Possible Symmetries of the S Matrix*, Physical Review 159 (1967), 1251–1256. The opening theorem states the scattering assumptions and local product conclusion.

**[T2] R. Haag, J. T. Łopuszański and M. Sohnius.** *All possible generators of supersymmetries of the S-matrix*, Nuclear Physics B 88 (1975), 257–274. Sections 1–2 discuss the graded framework and conditions.

**[T3] S. Weinberg and E. Witten.** *Limits on massless particles*, Physics Letters B 96 (1980), 59–62. The two bounds concern different conserved operators.

**[T4] H. B. Nielsen and M. Ninomiya.** *Absence of neutrinos on a lattice. I. Proof by homotopy theory*, Nuclear Physics B 185 (1981), 20–40. Net chirality in a class of lattice theories.

**[T5] M. Lüscher.** *Exact chiral symmetry on the lattice and the Ginsparg-Wilson relation* (1998), section 2. The four conditions refer to a free Euclidean symbol. Section 11 uses a Wilson term as a diagnostic.

**[T6] R. Haag.** *On quantum field theories*, Matematisk-fysiske Meddelelser 29, no. 12 (1955). Motivation for the interaction-picture question.

**[T7] D. Hall and A. S. Wightman.** *A theorem on invariant analytic functions with applications to relativistic quantum field theory*, Matematisk-fysiske Meddelelser 31, no. 5 (1957). The application to vacuum functions supplies the analytic setting of section 12. We make no assertion covering every version of Haag's theorem.

[G1]: https://arxiv.org/abs/gr-qc/0401112
[G3]: https://arxiv.org/abs/1505.04298
[G4]: https://arxiv.org/abs/2108.11955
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
[C1]: https://arxiv.org/abs/2107.12488
[C2]: https://arxiv.org/abs/1412.2599
[P1]: https://github.com/once-ere/gemini-nogo/tree/3cbdf93c36b78ffdbd1dfdf84602face7bddf445
[P2]: https://github.com/once-ere/gemini-nogo/tree/main/examples
