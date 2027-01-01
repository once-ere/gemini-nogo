# Dirac fields on a twisted universe

## Definitions and notation

### I1 — the question guiding this project

Here **3+1** means three spatial dimensions and one time dimension. **Strong Mach’s principle** means that for fixed laws, the complete matter record determines the geometry of free fall uniquely up to a change of coordinates, with no independent gravitational data and no empty spacetime. A **no-go theorem** rules out a conclusion under stated assumptions, called hypotheses. A **future trapped surface** is a closed two-dimensional surface for which both future families of perpendicular light rays initially lose area. We test **attraction** by measuring changes in the separation and volume of freely falling particles.

> Now strengthen your 3+1 model to satisfy the strong version of Mach's principle and explicitly violate the hypotheses of each of the five no-go theorems. Keep the same documentation, verification and folder structure. analyze trapped surfaces and gravitational attraction on your new manifold.

**What the construction establishes.** The spherical dust model meets that particular test of Mach’s principle within its restricted laws. It requires a count of matter on every layer, a law relating layer composition to binding energy, simultaneous rest and rules for joining the layers. The quantum field is a probe whose energy does not change that geometry. The other studies test ingredients and limits of this proposal. They do not jointly establish a general theory of quantum gravity.

[Why each example matters for I1](#why-each-example-matters-for-i1) · [Dust study for students](https://github.com/once-ere/gemini-nogo/blob/main/docs/mach/mach-guide.pdf) · [Derivations and hypotheses](https://github.com/once-ere/gemini-nogo/blob/main/docs/mach/mach-technical.pdf)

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

## Why each example matters for I1

The five results concern different assumptions. The nonuniform dust geometry has rotations about its center. It lacks the full set of global boosts and spacetime translations of flat spacetime. This obstructs the standard particle scattering assumptions of Coleman–Mandula and Haag–Łopuszański–Sohnius, the momentum comparison in Weinberg–Witten and the equal-time argument using boosts in Haag’s theorem. Nielsen–Ninomiya concerns the discrete description of fermions. Its assumptions must be checked on the actual grid or graph. A failed assumption limits the reach of a particular proof. It does not contradict the theorem or rule out a different proof.

### Closed space and quantum propagation

**[01 / When does the universe stop growing?](https://github.com/once-ere/gemini-nogo/tree/main/examples/01-expansion)**

Follow expansion from one zero of the scale factor to the next. A finite lifetime gives a concrete reason to question scattering arguments that require freely moving particles in the remote past and future.

**[02 / Can a returning light pulse change color?](https://github.com/once-ere/gemini-nogo/tree/main/examples/02-light-echo)**

Send a light pulse around a closed spatial path. Its return time and wavelength test how global identifications affect observations even when local light propagation is ordinary.

**[03 / Which wave patterns survive the spatial identification?](https://github.com/once-ere/gemini-nogo/tree/main/examples/03-spin-spectrum)**

Compare the two possible spinor signs on identified points. Identical distances can allow different quantum spectra. A rule fixing the geometry still needs a prescription for the spinor sign.

**[04 / How much of the spinor moves into its second component?](https://github.com/once-ere/gemini-nogo/tree/main/examples/04-spinor-return)**

Advance a spinor through one circuit and measure transfer between its components. This checks that a finite observation can be predicted without an infinite-time scattering experiment.

**[05 / Why does a lattice give extra zero modes?](https://github.com/once-ere/gemini-nogo/tree/main/examples/05-lattice)**

Count the extra low-energy states of a regular grid and add a momentum-dependent mass. This isolates the price in chiral symmetry paid to remove extra species in the Nielsen–Ninomiya test.

### Testing matter, attraction and trapping directly

**[06 / Can matter labels determine distances in this model?](https://github.com/once-ere/gemini-nogo/tree/main/examples/06-matter)**

Reconstruct mass and two lengths from the number of particles on each shell. This is the first direct check of what the specified matter record determines once the binding and rest laws are fixed.

**[07 / Can matter stretch radially while its volume shrinks?](https://github.com/once-ere/gemini-nogo/tree/main/examples/07-attraction)**

Compare changes of radial and angular separations. A small cloud can lose volume even as neighboring particles move farther apart radially. This specifies which sense of attraction the model predicts.

**[08 / When are both future light fronts shrinking?](https://github.com/once-ere/gemini-nogo/tree/main/examples/08-trapped-spheres)**

Follow the areas of both future light fronts. The outward front must shrink too before a collapsing sphere counts as future trapped. Inward acceleration alone cannot decide this.

**[09 / Which points lie on the physical trapping boundary?](https://github.com/once-ere/gemini-nogo/tree/main/examples/09-trapping-tube)**

Compare the motion of the surface where one light front stops growing with the local speed of light. This tests whether that surface can be treated as a one-way boundary and which crossings occur during the common history.

**[10 / Does a Wilson link preserve ordinary chirality?](https://github.com/once-ere/gemini-nogo/tree/main/examples/10-wilson-graph)**

Compare a graph with and without the Wilson term. Its failure to preserve the chosen chiral symmetry identifies a missing premise. It leaves open the particle content of a continuum limit.

**[24 / Can the same matter counts give different motions?](https://github.com/once-ere/gemini-nogo/tree/main/examples/24-turn-times)**

Hold the census fixed and relax only the common time of maximum size. Opposite velocities are possible at the same radius. The difference between the turn times of two layers identifies exactly which freedom the simultaneous-rest law removes.

**[25 / Does the light front turn before the spacetime ends?](https://github.com/once-ere/gemini-nogo/tree/main/examples/25-time-limit)**

Keep one layer label and vary the matter profile. Slope 3 permits trapping before the center collapses. At 3.25 the calculated time falls outside the model. Both layers stretch radially at rest. This separates the local attraction test from the existence of a trapped surface.

### What a clock and an energy density can determine

**[11 / How does lost contrast affect a detector click?](https://github.com/once-ere/gemini-nogo/tree/main/examples/11-particle)**

Compare the interference contrast with the probability of one specific detector result. A material clock labels the elapsed time, while the detector orientation also affects the reading.

**[12 / Which pair of fermions keeps its interference?](https://github.com/once-ere/gemini-nogo/tree/main/examples/12-pairs)**

Give two particles the same random phase or independent phases. Their correlations distinguish shared fluctuations from two separate ones. A shared fluctuation alone cannot identify gravity as its cause.

**[13 / Where does the energy balance fail?](https://github.com/once-ere/gemini-nogo/tree/main/examples/13-energy)**

Let the phase rotations fail to conserve the chosen energy. The resulting energy change tests whether a proposed matter source could satisfy the conservation law required by Einstein’s equation.

**[14 / Which part of the distribution sources expansion?](https://github.com/once-ere/gemini-nogo/tree/main/examples/14-radiation)**

Compare thermal populations with their interference. The radiation energy depends on their sum and loses the information in their difference. A density record alone need not determine a quantum state.

**[15 / How large is the trace anomaly correction?](https://github.com/once-ere/gemini-nogo/tree/main/examples/15-expansion)**

Compare two expansion rates for the same matter prescription, with and without the stated quantum correction. This tests how the gravitational law enters any claim of reconstruction from matter.

**[16 / How much interference survives unlimited expansion?](https://github.com/once-ere/gemini-nogo/tree/main/examples/16-visibility)**

Change the radiation content and follow the maximum elapsed scalar time. This tests whether a clock constructed from matter can predict how much interference remains in an expanding universe.

### What a gravitational measurement can establish

**[17 / What information remains after the wave returns?](https://github.com/once-ere/gemini-nogo/tree/main/examples/17-mode)**

Couple two devices to one oscillating gravitational mode. Tracking the field’s return and the energy balance checks a reversible mechanism by which relative acceleration could carry information.

**[18 / What does a sharper reading cost the source?](https://github.com/once-ere/gemini-nogo/tree/main/examples/18-instrument)**

Read out a pointer after the interaction. Comparing the chance of a reading with the source state conditioned on it prevents a detector probability from being mistaken for a property of the original source.

**[19 / Can an interference pattern partly return?](https://github.com/once-ere/gemini-nogo/tree/main/examples/19-memory)**

Compare the time-dependent loss of interference with a constant-rate prediction. A recovery of contrast tests the assumption that earlier field motion can be discarded.

**[20 / Where does the energy released by the source go?](https://github.com/once-ere/gemini-nogo/tree/main/examples/20-exchange)**

Allow matter and the field to exchange energy. Compare the full retained basis with a two-state approximation to see when the simplified gravitational response ceases to be reliable.

**[21 / Does separation reverse which pair is protected?](https://github.com/once-ere/gemini-nogo/tree/main/examples/21-distance)**

Vary the distance between two devices. Correlated and opposite responses measure how a shared wave field differs from independent local disturbances.

**[22 / What changes when we include faster waves?](https://github.com/once-ere/gemini-nogo/tree/main/examples/22-cutoff)**

Raise the largest frequency included in the calculation. Comparing sudden and smooth switching distinguishes sensitivity to the measuring procedure from a claim about high-frequency gravity.

**[23 / Can slower pulses reduce both errors and radiation?](https://github.com/once-ere/gemini-nogo/tree/main/examples/23-pulse)**

Lengthen the driving pulse at fixed target phase. The remaining field displacement and error probability quantify the cost of a finite-time measurement. They leave the choice of a single observed result unexplained.

## How to interpret this edition

The [terminology review](https://github.com/once-ere/gemini-nogo/blob/main/docs/terminology-review.md) identifies ambiguous phrases and shows how the revised names distinguish quantities. Each study and program guide includes its own definitions.

The [symbol register](docs/symbols.csv) gives the meaning of each name. The [comparison with the original 626 entries](docs/symbol-changes.csv) preserves the earlier spellings and definitions. The [line index](docs/symbol-locations.csv) lists source files and line numbers. The [formula comparison](docs/formula-pairs.csv) pairs each mathematical expression with its LaTeX line and the opening lines for its symbols. The [review of all 25 examples](docs/terminology-review.md#one-numerical-check-per-example) explains a specific numerical distinction in each calculation. A repeated number means multiple matches on that line. Equation entries include mathematical expressions in drawings. Text and program matches are candidates for inspection because ordinary words, code and mathematical symbols can share a spelling.

For example, the return study asks for the probability of finding a spinor in the second component after a circuit. In the index, search for `P_transfer` to find the formula and its introduction. A translation generator and a probability can both carry the index zero. Writing the mode number as the argument of the probability keeps them distinct.

The wording about a universal nonlinear theory concerns the limits of the equations. The project treats restricted gravity models. It neither derives a law selecting a unique measurement record nor proves such a law impossible. In particular, a conditional prediction given a reading already assumes the reading.

The definitions distinguish quantities once given the same letter. For instance H is now the expansion rate, H_energy is the Hamiltonian, and H_shell is a dimensionless timing function. A claim previously described only as an evasion is evaluated by identifying which theorem assumption fails and what remains undecided.

## Build and run the examples

**[Choose an example and language](https://github.com/once-ere/gemini-nogo/blob/main/instructions.md)** · [Download the indexed PDF](https://github.com/once-ere/gemini-nogo/raw/refs/heads/main/instructions.pdf) · [Local build and verification results](https://github.com/once-ere/gemini-nogo/blob/main/docs/build-verification.md)

Each of the 25 examples has six commented programs. Open `instructions.md` or `instructions.pdf` beside the program you want to run. The first two pages define the physical quantities and commands. The third page gives the commands and a test against the saved output. The fourth explains the columns, two sample rows and the graph. Fresh runs go under `build/practice/`.

For a first run, try [example 20 in Python](https://github.com/once-ere/gemini-nogo/blob/main/examples/20-exchange/code/python/instructions.md). It tracks how energy moves between matter and a field. The same example is available for [Rust, C, WolframScript, Maple and MATLAB](https://github.com/once-ere/gemini-nogo/blob/main/examples/20-exchange/instructions.md).

## Reading a quantum tide

[Graduate PDF, 36 pages](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/tidal-technical.pdf) · [High school PDF, 20 pages](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/tidal-guide.pdf) · [Markdown and LaTeX](https://github.com/once-ere/gemini-nogo/tree/main/docs/tidal) · [Download the complete study](https://github.com/once-ere/gemini-nogo/raw/refs/heads/main/output/tidal-measurement.zip)

**Can a quantum gravitational wave leave a record after the wave returns to its starting state?** One mode can do so exactly. In a continuous frequency band, a nonzero finite pulse cannot close every displacement in this model. A calibrated family of smooth pulses approaches an ideal readout with error falling as the inverse fifth power of pulse width.

The new 3+1 weak-field calculation includes the source, both gravitational polarizations and a detector. It accounts for energy exchange, proves stability for a class of nonlinear interactions and derives an experimental distinction between reversible recording and a proposed random projection of the record. The projection rule is an extra hypothesis. The model leaves the short-distance completion of nonlinear Einstein gravity undetermined.

[Seven examples, 17–23](https://github.com/once-ere/gemini-nogo/blob/main/examples/TIDAL.md) · [Verification of 42 programs](https://github.com/once-ere/gemini-nogo/blob/main/examples/tidal-comparison.txt) · [Sources and build procedure](https://github.com/once-ere/gemini-nogo/blob/main/docs/tidal/PROVENANCE.md)

## Can coherence gravitate?

[Graduate PDF, 31 pages](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/clock-technical.pdf) · [High school PDF, 18 pages](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/clock-guide.pdf) · [Markdown and LaTeX](https://github.com/once-ere/gemini-nogo/tree/main/docs/clock) · [Download the complete study](https://github.com/once-ere/gemini-nogo/raw/refs/heads/main/output/quantum-clock.zip)

**A 3+1 semiclassical proposal.** A physical scalar clock sets the rate at which a pair of Dirac fields loses relative phase information. The one-particle and quantum-field descriptions agree in their common sector. The new channel preserves local stress in the symmetric free model. The quantum field's energy affects the expansion, which affects the clock and hence the remaining contrast.

The general construction is conditional on an ordinary semiclassical solution. We solve a homogeneous expanding family with quantum radiation and its trace anomaly. The central example retains about 25 percent of the original visibility at late times. One two-particle state is protected from shared phase noise. A deliberately incompatible mixing term exposes an energy deficit. The metric remains classical, and no claim of a complete theory of quantum gravity follows.

[Examples 11–16](https://github.com/once-ere/gemini-nogo/blob/main/examples/CLOCK.md) · [Verification of 36 programs](https://github.com/once-ere/gemini-nogo/blob/main/examples/clock-comparison.txt) · [Sources and build procedure](https://github.com/once-ere/gemini-nogo/blob/main/docs/clock/PROVENANCE.md)

## Can dust determine spacetime?

[Graduate PDF, 33 pages](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/mach-technical.pdf) · [High school PDF, 21 pages](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/mach-guide.pdf) · [Markdown and LaTeX](https://github.com/once-ere/gemini-nogo/tree/main/docs/mach) · [Download both books, programs and results](https://github.com/once-ere/gemini-nogo/raw/refs/heads/main/output/mach-dust.zip)

**A stronger 3+1 model.** Given a full census of tagged dust, the proposed laws select the spatial topology, metric and inertial connection. They allow no nondegenerate empty solution. This implements a strong Mach criterion within a restricted theory. The extra laws tie binding energy to composition and synchronize the time of maximum expansion. A free quantum Dirac field probes this background. Its gravitational backreaction is outside the model.

A cloud of freely falling particles can stretch radially while shrinking in volume. On the layer with 96 percent of the first tag, the outward light front stops gaining area at time 2.320331865 in the stated units. The book derives the spacelike boundary of the future trapped round spheres and identifies a failed premise in each of five no-go arguments. The lattice calculation needs an explicit Wilson term. None of these tests disproves a theorem.

[Examples 06–10 and 24–25](https://github.com/once-ere/gemini-nogo/blob/main/examples/MACH.md) · [Six-language verification](https://github.com/once-ere/gemini-nogo/blob/main/examples/mach-comparison.txt) · [Sources and reproducibility](https://github.com/once-ere/gemini-nogo/blob/main/docs/mach/PROVENANCE.md)

## Previous 3+1 model and five standalone examples

[A light echo in projective space](https://github.com/once-ere/gemini-nogo/tree/main/examples) develops a matter-constrained universe with a free Dirac field, calculates two kinds of return and tests all five no-go claims. The result satisfies a restricted cosmological version of Mach's principle. It supplies no universal exemption from no-go proofs.

[Graduate PDF](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/echo-technical.pdf) · [High school PDF](https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/echo-guide.pdf) · [Markdown, LaTeX and source record](https://github.com/once-ere/gemini-nogo/tree/main/docs/echo) · [Download the model and programs](https://github.com/once-ere/gemini-nogo/raw/refs/heads/main/output/projective-echo.zip)

Each numbered folder in `examples/` has its own `code/` directory containing `python/`, `c/`, `rust/`, `wolfram/`, `maple/` and `matlab/`. Each program runs just that example. The [recorded comparison](https://github.com/once-ere/gemini-nogo/blob/main/examples/comparison.txt) covers all 30 implementations.

## Earlier review of Gemini’s two proposals

An independent audit of two Google AI Mode answers to the same physics question. The live link proposed a *Machian Spin-Torsion Solvmanifold*. The saved 77-page printout proposed a *Machian Teleparallel Non-Commutative Spinor Manifold*. The two editions distinguish these proposals and use the same reference keys. Both can be read independently.

**31 December 2026 · Revised edition.** [Source record and correction history](PROVENANCE.md) · [Repository ZIP of both editions, scripts and diagrams](output/twisted-universe.zip) · [Verification output](provenance/checks.txt)

| Audience | PDF | Markdown | Self-contained LaTeX |
|---|---|---|---|
| Ph.D. students in physics and applied mathematics | [Graduate edition, 43 pages](output/pdf/technical.pdf) | [Read online](docs/technical.md) | [Source](docs/technical.tex) |
| High school students | [Illustrated guide, 21 pages](output/pdf/guide.pdf) | [Read online](docs/guide.md) | [Source](docs/guide.tex) |

**Main result.** An explicit realization has a spin structure and a closed timelike curve. Opening the time direction preserves the spatial topology and permits a free Dirac quantum field on a prescribed background. The geometry fails to enforce the proposal's strong version of Mach's principle. No counterexample to any of the five theorems follows. In particular, the question of lattice doubling requires a lattice operator.

**Saved proposal.** Its matter-clock distance vanishes within every connected time slice. The resulting normalization is zero. The printed expansion equation also rules out the proposed bounce with positive source. The graduate edition derives a corrected one-body dispersion law, tests the proposed graviton and black hole calculations, and gives a limited repair with explicit spatial reference fields.

## Reading map

| Question | Graduate pages | Student pages |
|---|---|---|
| Which parts of the geometry work? | 2–3 | 2 |
| How do spin, torsion and the free quantum field fit together? | 4–6 | 3 |
| Can the same matter data admit different geometry? | 7–8 | 4 |
| Which hypotheses do the five theorems need? | 9–12 | 5–7 |
| Does finite space force a unique quantum representation? | 13 | 7 |
| Which calculations or experiments can I repeat? | 14 | 8 |
| Does the saved proposal construct a metric from matter? | 15–16, 21 | 9 |
| What happens to the particle and gravity predictions? | 17–18, 20 | 11 |
| Is the proposed cosmic bounce possible? | 19 | 10 |
| Where are the research papers? | 21–23, 27 | 12, 15 |
| Which original answers and equations can I inspect? | 24, 27 | 13 |
| What if a wave returns with a minus sign? | 25 | 14 |
| Which changed law would allow the proposed bounce curve? | 26 | 15 |

## Scope and attribution

The live answer is known here through an earlier report. The specific lattice, monodromy matrix, metric, spin convention and examples are choices made for this audit. The saved teleparallel proposal survives as a 77-page Google printout and a 48-page text export. Its closing summary lists four results. The live version also raised Haag's theorem. The [provenance record](PROVENANCE.md) separates the two answers, maps source pages to tests, identifies the input files by digest and distinguishes the literature from the new calculations.

The revised edition restores a square root in the normalization, corrects the earlier reading of a contracted torsion index and checks the trace sign explicitly. It also shows why the suggested bounce curve solves a different effective equation. The static field and gravitational initial data answer separate questions. This AI-assisted analysis has not undergone peer review. A coupled interacting quantum theory of matter and gravity remains open.

## Reproduce the checks

Run `python tools/release.py` to verify the [manifest](provenance/manifest.json) using the Python standard library. This also works after extracting the ZIP, which omits the two original PDFs. Run `python tools/edition.py --check` to compare the LaTeX files with the manuscripts and diagrams.

From the workspace root, run `python tools/check_model.py` with Python and SymPy installed. The [verification script](tools/check_model.py) was tested with SymPy 1.14. It computes brackets, connection coefficients, curvature, Clifford terms, the gravitational constraints, lattice orientations and a projection-distance formula. It prints finite partial sums alongside the analytic divergence proof on graduate page 13. It also checks the spatial projector, Jacobi counterexample, axial Hamiltonian, bounce discriminant, horizon mass, temperature, entropy derivative, shell turning point, torsion trace, boundary sign and exact radiation solution. Finite computations alone cannot prove the causal or infinite-dimensional claims.

## Edit or rebuild

- The Markdown files are the editable manuscripts. Use a renderer that supports dollar-delimited math, tables and reference links. Keep [the figures](docs/figures/) next to the Markdown files.
- Each supplied TeX file contains its diagrams as TikZ code. Compile it twice with pdfLaTeX to regenerate that PDF independently. The required packages include Latin Modern, AMS math and symbols, array, TikZ and hyperref. Microtype is optional.
- To update both formats together, edit the Markdown and any [TikZ figures](tools/), then run `python tools/edition.py --pdf --figures`. This uses Python 3.10 or newer, pdfLaTeX and the Poppler commands `pdfinfo` and `pdftoppm`. The script writes temporary files under `build/pdfs/`, refreshes the TeX and figures under `docs/`, and writes both PDFs under `output/pdf/`.
- The converter supports the Markdown syntax used here. Each numbered second-level heading starts a new page. To generate LaTeX alone, run `python tools/edition.py`. Regeneration replaces local edits to the generated TeX.
- To refresh the [archive](output/twisted-universe.zip) after compilation, run `python tools/release.py --build` from the full repository. This step requires both original PDFs, SymPy and Poppler. The release script checks source digests, page counts, embedded link destinations and the calculation output before packaging. It compares the archive against the finished files.
