# Can coherence gravitate?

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

### Further notation for the derivations

**Intervals.** $\tau_{\rm clock}$ is the rescaled scalar reading. The subscripts 1 and 2 indicate the initial and final slices. The subscript $u_{\rm clock}$ on a distribution or channel specifies the elapsed scalar time. A second interval has duration $v_{\rm interval}$. At spacetime point $x_{\rm event}$ the elapsed reading is $u_{\rm clock}(x_{\rm event})$. The uncorrected value is $u_{\rm classical}$.

**Channel and field.** $V_\Phi$ is the contrast of the matching-flavor superposition $\Phi$ under common fluctuations. $V_{\Psi_{\rm pair}}$ is the contrast of the opposite-flavor pair. $V_{\rm independent}$ is the two-particle contrast with independent fluctuations. $\omega_{\rm free}$ is the freely propagated state before averaging. A subscript denoted by $\rm ren$ indicates subtraction of the short-distance singular part and a specified choice of finite local terms. $\psi_{\rm flat}=a^{3/2}\psi$ is the spinor after removal of cosmological dilution. $J_{\rm embed}$ inserts a single particle into the field state space. $I_{ab}$ and $J_{ab}$ are geometric tensors.

**Integration.** $w_{\rm int}=\operatorname{arsinh}(s_{\rm clock}x_{\rm inv}/\sqrt{r_{\rm rad}})$ is the real integration coordinate for positive radiation contribution. The transformed differential absorbs the leading square-root factor. $F_{\rm corr}$ is the remaining correction. Simpson integration fits parabolas across pairs of equal intervals. Gauss integration uses weighted points selected to integrate polynomials exactly through a specified degree.

**Operations.** $\Pr$ denotes probability. $\hat{}$ above a letter marks an operator or a unit direction as specified. A dagger is the adjoint. $\to$ denotes a limit or a map between spaces. $\infty$ denotes an unbounded endpoint. A subscript on an operator selects a parameter or a component.

### Clock evolution and observation

**Initial state.** $\omega_{\rm initial}$ is the chosen field state before phase averaging. $\omega_{\rm free}$ is that preparation evolved by the ordinary Dirac equation. The angular frequency symbol of an oscillator is a separate quantity. The two-argument propagation map $U_{\rm free}$ sends the earlier data to the later slice. The lapse $N_{\rm lapse}$ advances proper time in the normal direction. Components of $N_{\rm shift}$ advance the spatial coordinates in the slicing convention of the line element.

**Phase.** $\xi_{\rm phase}$ is a random angle drawn from the stated Gaussian probability law. $\alpha_{\rm rot}$ rotates an observable by that angle using the charge generator. The angle is integrated with its Gaussian probability measure. $U_L,U_R$ are the corresponding rotations on the two packets. $\rho_{\rm flavor}$ is the two by two state after summing over the motion. An effect $E_{\rm effect}$ is a positive operator bounded by the identity. Its probability $\Pr(E_{\rm effect})$ is the trace of its product with the state.

**Energy.** $H_{\rm mix}=2I+\epsilon_{\rm mix} X$ generates the two-state test motion in scalar time. $H_{\rm energy}$ denotes a general Hamiltonian. A time derivative written with $u_{\rm clock}$ in the denominator is per elapsed scalar reading. A dot on a cosmological quantity is a derivative in proper time. The subscript $\rm anomaly$ marks the trace contribution. A flavor label $A$ on a spinor always refers to the first internal state.

**Integration.** $a_{\rm int}$ runs through the scale factors in the age integral. The expansion rate $h_{\rm classical}$ and the elapsed time $u_{\rm classical}$ omit the anomaly correction. Proper time starts from a reference value at scale factor one. $dV_\Sigma$ is the volume element of a whole spatial slice. The subscript ren on a stress expectation denotes its finite value in the stated subtraction convention.

<!-- End definitions -->

**One clock for Dirac particles, quantum fields and a classical metric.** Suppose the universe progressively loses information about a relative flavor phase. Does the lost information have to show up as missing energy in Einstein's equation? Here is a case where the answer is no, followed by a nearby case where the answer is yes.

> **Result.** A collective phase channel on two free Dirac fields preserves the full local gravitational source. It agrees exactly with a mixed-state law for a single particle wherever that sector is available. A homogeneous solution with quantum radiation exhibits feedback in the opposite direction. More radiation increases the expansion rate, shortens the interval on a physical scalar clock and leaves more coherence at late times.

### What kind of unification is this?

This is a proposed **semiclassical effective model**. Geometry and a physical clock are classical. The fermions are quantum. We change the rule for evolving quantum states, retain the Born rule and source the metric by a conserved renormalized expectation. The interaction between the sectors includes the field energy and the trace anomaly. Geometry in this model cannot read the particular flavor phase we erase.

No result here establishes a fundamental quantum theory of the metric. We specify equations on general 3+1 backgrounds and prove a conditional construction there. We solve the coupled equations explicitly in a spatially flat expanding family. Free gravitational data remain admissible. The strong matter-only selection law of the preceding dust study [P1] would be an additional restriction.

| Sections | Question | Main test |
|---|---|---|
| 02–04 | What replaces pure-state evolution? | Positivity, probability and one-particle interference |
| 05–08 | Does the field theory agree? | Fermion signs, protected pairs and the local stress tensor |
| 09–13 | Is the metric actually sourced? | Quantum radiation, curvature correction and a finite clock interval |
| 14–18 | What would count against it? | Operational limitations, numerical checks and provenance |

**Conventions.** We use $c=\hbar=1$, signature $(-+++)$ and $G_{ab}=R_{ab}-g_{ab}R_{\rm scalar}/2$. This signature differs from the previous study. All numbers are model calculations. No parameter has been estimated from observations.

## 02  A physical standard of time

Let $M$ be an oriented, time-oriented, globally hyperbolic spin four-manifold. Introduce a real, minimally coupled, canonically normalized massless scalar ${\phi_{\rm clock}}$. On a region of interest assume its gradient is timelike and its increasing level sets are Cauchy surfaces. Set

$$
{\tau_{\rm clock}}=\sqrt{4\pi G/3}\,{\phi_{\rm clock}},\qquad
\Box_g{\phi_{\rm clock}}=0,\qquad
T^{\phi_{\rm clock}}_{ab}=\nabla_a{\phi_{\rm clock}}\nabla_b{\phi_{\rm clock}}-\tfrac12g_{ab}\nabla_c{\phi_{\rm clock}}\nabla^c{\phi_{\rm clock}} .
$$

The numerical factor makes ${\tau_{\rm clock}}$ dimensionless and fixes its normalization by the scalar kinetic term. The unit future normal is ${n_{\rm normal}}_a=-\nabla_a{\tau_{\rm clock}}/\sqrt{-\nabla_c{\tau_{\rm clock}}\nabla^c{\tau_{\rm clock}}}$. In adapted coordinates the general line element is

$$
ds^2=-N_{\rm lapse}^2d{\tau_{\rm clock}}^2+h_{ij}(dx_{\rm chart}^i+{N_{\rm shift}}^i d{\tau_{\rm clock}})(dx_{\rm chart}^j+{N_{\rm shift}}^j d{\tau_{\rm clock}}).
$$

The lapse ${N_{\rm lapse}}$ is positive and $h$ is positive definite. No spatial symmetry, preferred coordinate chart or static limit enters the quantum rule. The foliation is physical. A change of coordinates preserves the scalar readings. Arbitrarily replacing the scalar by another clock changes the model.

### The other dynamical variables

Take a doublet $\Psi=(\psi_A,\psi_B)$ of equal mass ${m_{\mathrm{fermion}}}\geq0$ with identical minimal gravitational couplings. A flavor rotation sends the two components through opposite phases. Denote the corresponding one-particle generator by ${q_{\mathrm{flavor}}}=\operatorname{diag}(1,-1)/2$. On the field algebra the rotation also acts on antiparticles with the opposite charges.

The proposed extra parameter is a dimensionless rate ${\gamma_{\mathrm{loss}}}\geq0$ per unit of ${\tau_{\rm clock}}$. For consecutive surfaces let ${u_{\mathrm{clock}}}={\tau_{\rm clock}}_2-{\tau_{\rm clock}}_1\geq0$. A comoving detector observes a rate in its own proper time ${\lambda_{\mathrm{time}}}$ of ${\gamma_{\mathrm{loss}}}\,d{\tau_{\rm clock}}/d{\lambda_{\mathrm{time}}}$. This rule makes the clock an energetic source as well as a time standard.

> **Domain.** A massless scalar need not stay monotone in a general solution. If its gradient becomes null or a level stops being Cauchy, this model needs new initial or matching information. Global hyperbolicity by itself does not guarantee such a scalar.

## 03  First quantization with phase loss

Use gamma matrices with $\{\gamma^a,\gamma^b\}=-2g^{ab}I$ and Dirac equation $(\mathrm{i}\gamma^a\nabla_a-{m_{\mathrm{fermion}}})\Psi=0$. In a frame adapted to $n_{\rm normal}$, $\bar\Psi=\Psi^\dagger\gamma^{\hat 0}$. The flux norm is

$$
\|\Psi\|^2_\Sigma=-\int_\Sigma {n_{\rm normal}}_a\bar\Psi\gamma^a\Psi\,dV_\Sigma .
$$

The integrand is $\Psi^\dagger\Psi$ in that frame. Conservation of the polarized current and well-posed Cauchy evolution [D1] give a unitary propagator $U_{\rm free}$ between the completed data spaces. Use compactly supported smooth data first. Flavor degeneracy implies $U_{\rm free}{q_{\mathrm{flavor}}}={q_{\mathrm{flavor}}}U_{\rm free}$ with the appropriate copies on the two slices.

### Modified quantum postulate

A normalized density operator ${\rho_{\rm state}}$ evolves by ordinary propagation followed by a common random rotation. In the charge basis, ${q_{\rm flavor}}_i$ is the eigenvalue on state $i$. The Gaussian measure $\mu_{u_{\rm clock}}$ has mean zero and variance $2{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}$. At zero variance it is the point mass at zero. Define

$$
\begin{aligned}
{\rho_{\rm state}}_2&=\mathcal D_{u_{\rm clock}}(U_{\rm free}{\rho_{\rm state}}_1U_{\rm free}^\dagger),\\
\mathcal D_{u_{\rm clock}}({\rho_{\rm state}})&=\int_{\mathbb R}e^{-\mathrm{i}{\xi_{\rm phase}} {q_{\mathrm{flavor}}}}{\rho_{\rm state}}\,e^{\mathrm{i}{\xi_{\rm phase}} {q_{\mathrm{flavor}}}}\,d\mu_{u_{\rm clock}}({\xi_{\rm phase}}),\\
(\mathcal D_{u_{\rm clock}}{\rho_{\rm state}})_{ij}&=e^{-{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}({q_{\mathrm{flavor}}}_i-{q_{\mathrm{flavor}}}_j)^2}{\rho_{\rm state}}_{ij}.
\end{aligned}
$$

The last equality follows by a Gaussian Fourier transform, including when the entries are operators on wave packets. This average is the state law. Individual random histories are one mathematical representation of it. The measurement rule remains $\Pr(E_{\rm effect})=\operatorname{tr}({\rho_{\rm state}} E_{\rm effect})$ for $0\leq E_{\rm effect}\leq I$.

Every integrand is a unitary channel even after adjoining an idle ancillary system. Averaging proves complete positivity and trace preservation. Gaussian variances add, so $\mathcal D_{v_{\rm interval}}\mathcal D_{u_{\rm clock}}=\mathcal D_{u_{\rm clock}+v_{\rm interval}}$. In the interaction picture,

$$
\frac{d{\rho_{\rm state}}}{d{\tau_{\rm clock}}}=-{\gamma_{\mathrm{loss}}}[{q_{\mathrm{flavor}}},[{q_{\mathrm{flavor}}},{\rho_{\rm state}}]]
=2{\gamma_{\mathrm{loss}}}\left({q_{\mathrm{flavor}}}{\rho_{\rm state}} {q_{\mathrm{flavor}}}-\tfrac12\{{q_{\mathrm{flavor}}}^2,{\rho_{\rm state}}\}\right).
$$

This is a bounded Lindblad generator [Q1]. Ordinary quantum evolution is recovered at ${\gamma_{\mathrm{loss}}}=0$. Continuing the dissipative law backwards can violate positivity.

## 04  A one-particle interference experiment

Prepare the same normalized packet in both flavors with internal state $(A+B)/\sqrt2$. Remove common propagation by transporting the analyzer. For its phase ${\delta_{\rm scan}}$, project onto $(A+e^{\mathrm{i}{\delta_{\rm scan}}}B)/\sqrt2$. With $V=e^{-{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}}$ the state and signal are

$$
\rho_{\rm flavor}=\tfrac12\begin{pmatrix}1&V\\V&1\end{pmatrix},\qquad
P({\delta_{\rm scan}})=\tfrac12(1+V\cos{\delta_{\rm scan}}),\qquad
\operatorname{tr}(\rho_{\rm flavor}^2)=\tfrac12(1+V^2).
$$

The eigenvalues $(1\pm V)/2$ sum to one. Equal populations do not determine the visibility. Even after coherence has decayed, measuring $A$ or $B$ alone still gives equal probabilities.

![The probability oscillates within two envelopes closing toward one half](figures/particle.png)

*Figure 1. Example 11. The chosen analyzer follows ${\delta_{\rm scan}}=2\pi {u_{\mathrm{clock}}}$ with ${\gamma_{\mathrm{loss}}}=2$. Dashed limits are the largest and smallest outcomes possible at that clock reading when the phase is varied.*

### An exact link to a state preparation

At ${u_{\mathrm{clock}}}=1/2$ the packet has $V=e^{-1}$. The analyzer points toward the orthogonal initial combination and clicks with probability $(1-e^{-1})/2\approx 0.31606$. The purity is about 0.56767. A unitary rotation of the isolated packet could move the fringe but could not lower its purity.

The packet space of section 03 includes both frequency signs. A particle interpretation needs extra structure, for instance a fixed positive-frequency splitting transported from a chosen slice. The massless conformally flat case below supplies a natural comparison to Minkowski modes. On more general metrics the quantum field formulation carries the physics even when initial and final particle conventions disagree.

> **Measurement assumption.** The interference experiment requires a flavor-sensitive phase standard. We treat preparation and final analysis as ideal boundary operations. A detector made entirely of degrees of freedom co-rotating with this noise can lose sensitivity to it.

## 05  Second quantization of the same law

An annihilator removes a fermion. It is antilinear in the test state, so multiplying that state by a complex number multiplies the operator by its complex conjugate. With the inner product antilinear in the first slot, the canonical anticommutation relations (CAR) are

$$
\{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})^*\}=(f,f_{\rm ref})I,\qquad \{c_{\rm fermion}(f),c_{\rm fermion}(f_{\rm ref})\}=0.
$$

The mode notation may use a Fock representation with a flavor-invariant polarization. More generally use the Cauchy CAR algebra and its free evolution isomorphisms [D1]. Flavor rotations define automorphisms $\alpha_{\rm rot}(\xi_{\rm phase})$ preserving support, the adjoint and the CAR.

### A channel on the algebra

In the interaction picture define the Heisenberg map and state update by

$$
\mathcal E_{u_{\rm clock}}(B_{\rm obs})=\int\alpha_{\rm rot}(\xi_{\rm phase})(B_{\rm obs})\,d\mu_{u_{\rm clock}}({\xi_{\rm phase}}),\qquad
\omega_{\rm average}(u_{\rm clock})(B_{\rm obs})=\omega_{\rm initial}(\mathcal E_{u_{\rm clock}} B_{\rm obs}).
$$

This average is unital and completely positive by matrix positivity of every automorphism. It is defined first on finite field polynomials and extends by norm continuity to the CAR algebra. Free time transport commutes with $\alpha_{\rm rot}(\xi_{\rm phase})$, hence with the average. This construction requires no global trace or unitary implementation in a particular curved-spacetime vacuum.

In a particle and antiparticle basis with an invariant vacuum a formal charge on the finite-excitation domain is

$$
Q=\tfrac12(N_A-N_B-\bar N_A+\bar N_B).
$$

There $\alpha_{\rm rot}(\xi_{\rm phase})(B_{\rm obs})=e^{\mathrm{i}{\xi_{\rm phase}} Q}B_{\rm obs} e^{-\mathrm{i}{\xi_{\rm phase}} Q}$. The density operator equivalent uses the opposite sign in the left exponential. An operator of charge difference ${d_{\mathrm{charge}}}$ acquires the factor $e^{-{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}} {d_{\mathrm{charge}}}^2}$. We use the bounded averaged map even when $Q$ itself is unbounded or unavailable.

### Check the one-particle sector

Embed a packet as $J_{\rm embed}f=c_{\rm fermion}^\dagger(f)|0\rangle$. The CAR make $J_{\rm embed}$ isometric and $QJ_{\rm embed}=J_{\rm embed}{q_{\mathrm{flavor}}}$ on the particle doublet. In a transported polarization the field channel takes $J_{\rm embed}{\rho_{\rm state}} J_{\rm embed}^\dagger$ to $J_{\rm embed}\mathcal D_{u_{\rm clock}}({\rho_{\rm state}})J_{\rm embed}^\dagger$ after identifying the free data. The result follows inside the integral, before averaging. Counting a separate first-quantized source as well would double the energy.

**Product warning.** Generally $\mathcal E_{u_{\rm clock}}(B_{\rm obs}^*B_{\rm obs})\ne\mathcal E_{u_{\rm clock}}(B_{\rm obs})^*\mathcal E_{u_{\rm clock}}(B_{\rm obs})$. Apply the map to the whole observable. Replacing each creation operator by its average and multiplying can destroy the CAR normalization.

## 06  Two fermions test the common phase

Use one fermion in each of two orthogonal packets, left and right. For flavor labels $i,j$, set

$$
|ij\rangle=c_{{\rm fermion},Li}^\dagger c_{{\rm fermion},Rj}^\dagger|0\rangle .
$$

Each mode carries a flavor qubit in this sector. In the order $AA,AB,BA,BB$ the charge eigenvalues are $1,0,0,-1$. Antisymmetry is already enforced by creation operators.

For normalized plus combinations $\Phi=(AA+BB)/\sqrt2$ and ${\Psi_{\rm pair}}=(AB+BA)/\sqrt2$, define visibility as twice the modulus of the initially populated off-diagonal entry. Then

$$
V_\Phi=e^{-4{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}}=V^4,\qquad V_{\Psi_{\rm pair}}=1,\qquad
V_{\rm independent}=e^{-2{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}}=V^2 .
$$

The last prediction uses independent rotations on the two packets, with the same one-particle variance. It applies to either pair. In the proposed theory the $AB,BA$ subspace has one common charge and every state in it is protected [Q2].

![Protected pair stays at one, matching pair falls fastest and independent noise lies between](figures/pairs.png)

*Figure 2. Example 12. At ${u_{\mathrm{clock}}}=1/4$ with ${\gamma_{\mathrm{loss}}}=2$, the protected, independent and matching-flavor visibilities are 1, 0.367879 and 0.135335 respectively.*

A second check uses the ordinary two-qubit partial transpose within the fixed local occupancy encoding. Its spectrum for $\Phi$ after the channel is $1/2,1/2,V_\Phi/2,-V_\Phi/2$. The negativity, the sum of absolute negative eigenvalues, equals $V_\Phi/2$. We make no basis-independent claim about partial transpose on arbitrary fermionic algebras.

> This comparison probes the correlation of the phases. A classical fluctuating field shared by both packets could reproduce these three numbers. The signal alone cannot establish a gravitational origin or a fundamental modification of quantum mechanics.

## 07  How the field sources geometry

Choose a Hadamard state $\omega_{\rm initial}$ for the degenerate free doublet. Fix a covariant point-splitting prescription for its renormalized stress tensor, preserving conservation and the vector flavor symmetry [D2], [D3]. Fix finite gravitational couplings once. The proposed metric equation is

$$
G_{ab}+\Lambda g_{ab}+b_1 I_{ab}+b_2 J_{ab}
=8\pi G\left(T^{\phi_{\rm clock}}_{ab}+\langle T^\Psi_{ab}\rangle_{\rm ren}\right).
$$

Here $I_{ab},J_{ab}$ are the metric variations, divided by $\sqrt{-\det g}$, of the integrals of $R_{\rm scalar}^2$ and $C_{abcd}C^{abcd}$ with volume measure. Variation is with respect to $g^{ab}$. The coefficients have units of length squared. These conserved local terms represent finite renormalization freedom. Count each coefficient only once across the two sides.

### Why the conservation law survives

At a fixed clock reading extend the evolved Cauchy state by the ordinary free Dirac equation for the purpose of defining a local Wick observable. Each rotated two-point function differs from the universal Hadamard singularity by a smooth bispinor. The singular term is proportional to the identity in flavor. Constant rotations followed by a finite-dimensional flavor average preserve that form. Higher correlators can cease to be quasifree.

The flavor trace of the point-split two-point function is unchanged identically, before coincidence and before the differential operator acts. The same holds for the subtraction and curvature terms. Thus for each point $x_{\rm event}$,

$$
\langle T^\Psi_{ab}(x_{\rm event})\rangle_{\omega_{\rm average}(u_{\rm clock}(x_{\rm event})),\,\rm ren}
=\langle T^\Psi_{ab}(x_{\rm event})\rangle_{\omega_{\rm free},\,\rm ren}.
$$

The state on the right is the ordinary free continuation from the same initial data on the same metric. Equality as functions of $x_{\rm event}$ removes even the derivative of the clock-dependent weight. Consequently $\nabla^a\langle T^\Psi_{ab}\rangle=0$. Also $\nabla^a T^{\phi_{\rm clock}}_{ab}=(\Box_g{\phi_{\rm clock}})\nabla_b{\phi_{\rm clock}}=0$. The contracted Bianchi identity is satisfied.

> This prescription defines the source using instantaneous states. Differentiating noisy phase paths at two different times would define another observable and could introduce singular terms. We assume no such stochastic derivative in the stress tensor.

## 08  Where conservation fails

The symmetry hypothesis has observable consequences. Consider a two-level control with dimensionless generator $H_{\rm mix}=2I+{\epsilon_{\mathrm{mix}}} X$ and ${q_{\mathrm{flavor}}}=Z/2$, using Pauli matrices. In this test the Hamiltonian and the energy observable coincide in clock units. Start with the positive $X$ eigenstate. The state stays diagonal in the $X$ basis, so its Hamiltonian commutator vanishes.

$$
\begin{aligned}
\frac{d\rho_{\rm state}}{du_{\rm clock}}&=-\mathrm{i}[H_{\rm mix},{\rho_{\rm state}}]-{\gamma_{\mathrm{loss}}}[{q_{\mathrm{flavor}}},[{q_{\mathrm{flavor}}},{\rho_{\rm state}}]],\\
\langle H_{\rm mix}\rangle&=2+{\epsilon_{\mathrm{mix}}} e^{-{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}},\qquad
\frac{d\langle H_{\rm mix}\rangle}{d{u_{\mathrm{clock}}}}=-{\gamma_{\mathrm{loss}}}{\epsilon_{\mathrm{mix}}} e^{-{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}}.
\end{aligned}
$$

In general the extra power for constant ${H_{\mathrm{energy}}}$ is $-{\gamma_{\mathrm{loss}}}\langle[{q_{\mathrm{flavor}}},[{q_{\mathrm{flavor}}},{H_{\mathrm{energy}}}]]\rangle$. In finite dimensions it vanishes for every state at positive rate precisely when $[{q_{\mathrm{flavor}}},{H_{\mathrm{energy}}}]=0$, as seen in the ${q_{\mathrm{flavor}}}$ basis.

![Energy stays fixed without mixing and drops below its initial value with a mixing term](figures/energy.png)

*Figure 3. Example 13. For ${\epsilon_{\mathrm{mix}}}=1/4$ and ${\gamma_{\mathrm{loss}}}=2$ the orange curve starts at 2.25. The dashed line marks that initial value. The blue control has ${\epsilon_{\mathrm{mix}}}=0$ and stays at 2.*

At ${u_{\mathrm{clock}}}=1$ the mixing case has lost $(1-e^{-2})/4\approx 0.216166$. Treating the loss as energy paid to another system would require its dynamics and local stress tensor. The free scalar already has a separately conserved stress and cannot absorb this deficit under its given equation.

**Scope of the control.** A finite-system calculation detects a failed energy balance. Conservation of a total Hamiltonian alone would be too weak for Einstein's equation. Section 07 uses invariance of the local stress tensor itself. It covers the symmetric free doublet and leaves generic flavor-changing interactions outside its proof.

## 09  Radiation from a coherent quantum state

Specialize to $ds^2=-dt^2+a(t)^2d\mathbf x^2$ on an interval times $\mathbb R^3$, with $a=1$ initially, $\Lambda=0$ and two massless Dirac species. The conformal transformation $d\eta=dt/a$, $\psi=a^{-3/2}\psi_{\rm flat}$ removes the spin connection term $3H/2$ [D4]. Use flat-space momentum ${k_{\mathrm{mom}}}$ in these conformal coordinates.

Prepare a homogeneous isotropic quasifree state in the flavor basis $(A\pm B)/\sqrt2$. Give particles and antiparticles of both spins comoving occupation functions $n_+=1/(e^{x_{\mathrm{mom}}}+1)$ and $n_-=1/(e^{2{x_{\mathrm{mom}}}}+1)$, with ${x_{\mathrm{mom}}}={k_{\mathrm{mom}}}/{T_{\mathrm{warm}}}$. Here ${T_{\mathrm{warm}}}$ is a comoving energy scale. Exponential ultraviolet decay makes the difference from the conformal vacuum smooth.

The diagonal occupations in the $A,B$ basis are both $(n_++n_-)/2$. The off-diagonal entry is $(n_+-n_-)V/2$. The same field that loses phase coherence therefore has a nonzero source. The state-dependent part of its energy density is

$$
\rho_{\rm rad}=\frac{4}{2\pi^2 a^4}\int_0^\infty {k_{\mathrm{mom}}}^3(n_++n_-)\,d{k_{\mathrm{mom}}}
=\frac{7\pi^2 {T_{\mathrm{warm}}}^4}{60a^4}(1+2^{-4}).
$$

The factor four counts spin and antiparticles within each species. Expanding the Fermi factor in alternating exponentials gives $\int_0^\infty {x_{\mathrm{mom}}}^3/(e^{x_{\mathrm{mom}}}+1)\,d{x_{\mathrm{mom}}}=7\pi^4/120$. Isotropy gives $p_{\rm rad}=\rho_{\rm rad}/3$.

![Two occupation curves and the energy spectrum of their sum](figures/radiation.png)

*Figure 4. Example 14. Occupations fall monotonically, while the energy per unit dimensionless momentum peaks away from zero because the integrand includes ${x_{\mathrm{mom}}}^3$. The right panel uses the dimensionless radiation normalization of section 11. The integral includes the tail beyond 12.*

At ${x_{\mathrm{mom}}}=1$ and $V=1/2$ the remaining off-diagonal entry is approximately 0.037435. The stress tensor sees the trace over flavor, which is independent of $V$.

## 10  The vacuum also contributes

For this calculation choose a renormalization scheme with the net $\Box R_{\rm scalar}$ trace coefficient set to zero. Absorb the corresponding finite $R_{\rm scalar}^2$ choice consistently, leaving no separate $I_{ab}$ contribution in this convention. The Weyl tensor vanishes on this background. A finite Weyl-squared term has zero variation here. Minkowski vacuum energy is normalized to zero.

For one four-component massless Dirac field the Euler coefficient is $11/360$ in units of $(4\pi)^{-2}$ [G1]. Write ${A_{\mathrm{trace}}}=2(11/360)/(4\pi)^2$ for both fields. For our signature and expanding flat geometry,

$$
\begin{aligned}
E_{\rm Euler}&=R_{abcd}R^{abcd}-4R_{ab}R^{ab}+R_{\rm scalar}^2=24H^2(H^2+\dot H),\\
-\rho_{\rm anomaly}+3p_{\rm anomaly}&=-{A_{\mathrm{trace}}} E_{\rm Euler},\qquad H=\dot a/a .
\end{aligned}
$$

Dots from here through section 13 denote proper time derivatives. The remaining traceless state-dependent term has already been assigned to the radiation integral.

### Reconstructing the energy from the trace

Eliminate $p_{\rm anomaly}$ from $\dot\rho_{\rm anomaly}+3H(\rho_{\rm anomaly}+p_{\rm anomaly})=0$. The resulting equation is

$$
\dot\rho_{\rm anomaly}+4H\rho_{\rm anomaly}=24{A_{\mathrm{trace}}} H^3(H^2+\dot H).
$$

Its homogeneous solution is proportional to $a^{-4}$. Fix that integration constant by the conformal vacuum on $\mathbb R^3$ with no extra radiation. With ${\beta_{\rm vac}}=6{A_{\mathrm{trace}}}=11/(480\pi^2)$ the particular solution is

$$
\rho_{\rm anomaly}={\beta_{\rm vac}} H^4,\qquad
p_{\rm anomaly}=-{\beta_{\rm vac}} H^4-\tfrac43{\beta_{\rm vac}} H^2\dot H .
$$

Direct substitution gives both the trace and the conservation equation. Adding an arbitrary extra radiation constant at this step would change the prepared state. The anomaly does not follow from a loss of flavor coherence. It is present also at ${\gamma_{\mathrm{loss}}}=0$.

> **Renormalization matters.** In a scheme with a different physical higher-curvature coupling, higher derivatives can enter the cosmological equation. The algebraic constraint on the next page belongs to the specified net choice. Its two branches cannot be assumed universal.

## 11  Solving the coupled metric equation

Choose a length ${L_{\mathrm{clock}}}$ and write ${y_{\mathrm{time}}}=t/{L_{\mathrm{clock}}}$, ${h_{\mathrm{rate}}}={L_{\mathrm{clock}}}H$, $g_*=8\pi G/(3{L_{\mathrm{clock}}}^2)$ and ${\alpha_{\mathrm{trace}}}=g_*{\beta_{\rm vac}}$. A density has dimensionless weight $g_* {L_{\mathrm{clock}}}^4\rho$. Integrating the scalar equation gives $d{\tau_{\rm clock}}/d{y_{\mathrm{time}}}={s_{\mathrm{clock}}}/a^3$ with constant ${s_{\mathrm{clock}}}>0$. In particular the clock itself contributes ${s_{\mathrm{clock}}}^2/a^6$. Write

$$
{r_{\mathrm{rad}}}=g_*\,\frac{7\pi^2}{60}({L_{\mathrm{clock}}}{T_{\mathrm{warm}}})^4(1+2^{-4}),\qquad
{D_{\mathrm{source}}}(a)=\frac{{s_{\mathrm{clock}}}^2}{a^6}+\frac{{r_{\mathrm{rad}}}}{a^4}.
$$

The Einstein constraint is ${h_{\mathrm{rate}}}^2={D_{\mathrm{source}}}+{\alpha_{\mathrm{trace}}} {h_{\mathrm{rate}}}^4$. On the expanding branch continuous at ${\alpha_{\mathrm{trace}}}=0$ its stable solution and derivative are

$$
{h_{\mathrm{rate}}}=\sqrt{\frac{2{D_{\mathrm{source}}}}{1+\sqrt{1-4{\alpha_{\mathrm{trace}}} {D_{\mathrm{source}}}}}},\qquad
\frac{d{h_{\mathrm{rate}}}}{d{y_{\mathrm{time}}}}=-\frac{3{s_{\mathrm{clock}}}^2/a^6+2{r_{\mathrm{rad}}}/a^4}{1-2{\alpha_{\mathrm{trace}}} {h_{\mathrm{rate}}}^2}.
$$

Use $da/d{y_{\mathrm{time}}}=a{h_{\mathrm{rate}}}$ in taking the derivative. Inserting the pressure of section 10 reproduces the spatial Einstein equation. The other root has ${h_{\mathrm{rate}}}^2$ of order $1/{\alpha_{\mathrm{trace}}}$ as ${\alpha_{\mathrm{trace}}}\to0$. We exclude it by the low-curvature branch condition.

![The expansion rate falls with scale factor and the anomaly correction falls from 11.61 parts per million](figures/expansion.png)

*Figure 5. Example 15. Set ${s_{\mathrm{clock}}}=0.6$, ${r_{\mathrm{rad}}}=0.64$, $g_*=0.01$. On the right $h_{\rm classical}=\sqrt {D_{\mathrm{source}}}$ omits the anomaly. At $a=1$ the fractional increase is 11.610191 parts per million. At $a=2$ it is 0.529694 parts per million.*

**Existence in this family.** If $4{\alpha_{\mathrm{trace}}} {D_{\mathrm{source}}}(1)<1$, the discriminant stays positive for all $a\geq1$. The positive smooth right side gives a unique solution by quadrature ${y_{\mathrm{time}}}-{y_{\mathrm{time}}}_0=\int_1^a da_{\rm int}/(a_{\rm int} {h_{\mathrm{rate}}}(a_{\rm int}))$. The integral diverges as $a\to\infty$. This proves future evolution for every finite proper time. It supplies no continuation through a past branch merger.

## 12  How expansion preserves a fringe

The cumulative change of the scalar clock is a prediction. Set ${z_{\mathrm{inv}}}=1/a$ and use $d{\tau_{\rm clock}}/da={s_{\mathrm{clock}}}/(a^4{h_{\mathrm{rate}}})$. Changing variables gives

$$
\begin{aligned}
{u_{\mathrm{clock}}}({z_{\mathrm{inv}}};{r_{\mathrm{rad}}})&=\int_{z_{\rm inv}}^1\frac{{s_{\mathrm{clock}}}\,F_{\rm corr}({x_{\mathrm{inv}}};{r_{\mathrm{rad}}})}{\sqrt{{r_{\mathrm{rad}}}+{s_{\mathrm{clock}}}^2{x_{\mathrm{inv}}}^2}}\,d{x_{\mathrm{inv}}},\\
F_{\rm corr}({x_{\mathrm{inv}}};{r_{\mathrm{rad}}})&=\sqrt{\frac{1+\sqrt{1-4{\alpha_{\mathrm{trace}}} {x_{\mathrm{inv}}}^4({r_{\mathrm{rad}}}+{s_{\mathrm{clock}}}^2{x_{\mathrm{inv}}}^2)}}{2}},\qquad
V({z_{\mathrm{inv}}};{r_{\mathrm{rad}}})=e^{-{\gamma_{\mathrm{loss}}} {u_{\mathrm{clock}}}({z_{\mathrm{inv}}};{r_{\mathrm{rad}}})} .
\end{aligned}
$$

The integrand is finite at ${x_{\mathrm{inv}}}=0$ for ${r_{\mathrm{rad}}}>0$. Although proper time is unlimited, the field traverses only a finite scalar interval. For fixed ${s_{\mathrm{clock}}}$, increasing ${r_{\mathrm{rad}}}$ increases the denominator and decreases $F_{\rm corr}$ wherever the real branch exists. Thus ${u_{\mathrm{clock}}}$ decreases and $V$ increases strictly for ${z_{\mathrm{inv}}}<1$ and ${\gamma_{\mathrm{loss}}}>0$.

![At fixed expansion the strongest radiation leaves the largest remaining interference visibility](figures/visibility.png)

*Figure 6. Example 16. The horizontal coordinate increases from the starting slice to the infinite-future limit. The dotted, solid and dashed curves have ${r_{\mathrm{rad}}}=2.56,0.64,0.16$. All use ${s_{\mathrm{clock}}}=0.6$, $g_*=0.01$ and ${\gamma_{\mathrm{loss}}}=2$.*

### A numerical reading

For the middle curve at $a=2$ the scalar interval is 0.326421295 and the visibility is 0.520563922. As $a$ grows without bound, ${u_{\mathrm{clock}}}$ approaches 0.693145862 and $V$ approaches 0.250000659. These are visibilities normalized to each preparation's initial off-diagonal amplitude.

> **Feedback.** Changing the initial momentum distribution changes the field energy, which changes ${h_{\mathrm{rate}}}$ and hence the clock interval between fixed values of $a$. The interval changes the observed phase contrast. Varying ${\gamma_{\mathrm{loss}}}$ alone at fixed energy leaves ${h_{\mathrm{rate}}}$ unchanged. This asymmetry is testable within the model.

## 13  Analytic checks and limiting cases

### Suppressing the anomaly as a comparison

For ${\alpha_{\mathrm{trace}}}=0$ and ${r_{\mathrm{rad}}}>0$ the primitive is elementary. Write $\operatorname{arsinh}$ for the inverse hyperbolic sine. Then

$$
u_{\rm classical}({z_{\mathrm{inv}}};{r_{\mathrm{rad}}})=\operatorname{arsinh}({s_{\mathrm{clock}}}/\sqrt {r_{\mathrm{rad}}})
-\operatorname{arsinh}({s_{\mathrm{clock}}}{z_{\mathrm{inv}}}/\sqrt {r_{\mathrm{rad}}}).
$$

Because $F_{\rm corr}(1;{r_{\mathrm{rad}}})\leq F_{\rm corr}({x_{\mathrm{inv}}};{r_{\mathrm{rad}}})\leq1$, the exact result is bounded by

$$
F_{\rm corr}(1;{r_{\mathrm{rad}}})u_{\rm classical}\leq {u_{\mathrm{clock}}}\leq u_{\rm classical},\qquad
e^{-{\gamma_{\mathrm{loss}}} u_{\rm classical}}\leq V\leq e^{-{\gamma_{\mathrm{loss}}} F_{\rm corr}(1;{r_{\mathrm{rad}}})u_{\rm classical}}.
$$

For ${s_{\mathrm{clock}}}=0.6$ and ${r_{\mathrm{rad}}}=0.64$ the classical limit has ${s_{\mathrm{clock}}}/\sqrt {r_{\mathrm{rad}}}=3/4$, so $\operatorname{arsinh}(3/4)=\ln2$. The limiting visibility at ${\gamma_{\mathrm{loss}}}=2$ is exactly $1/4$ in this comparison. The small positive anomaly raises the limit by about $6.59\times10^{-7}$.

### Why even weak radiation matters

If ${r_{\mathrm{rad}}}=0$, the late integrand behaves as $1/{x_{\mathrm{inv}}}$ and the clock interval grows without bound. A formal test coherence would decay completely at positive ${\gamma_{\mathrm{loss}}}$. The zero-temperature state of the doublet itself then has no initial thermal fringe. One must avoid claiming a measurable fringe in that vacuum.

| Change | Consequence |
|---|---|
| ${\gamma_{\mathrm{loss}}}=0$ | Free quantum evolution with the same self-consistent stress. All normalized visibilities are one. |
| ${s_{\mathrm{clock}}}=0$ | No timelike scalar gradient in this family. The proposed clock ceases to define the evolution law. |
| $4{\alpha_{\mathrm{trace}}} {D_{\mathrm{source}}}=1$ | The two roots meet. With positive matter the formula for $d{h_{\mathrm{rate}}}/d{y_{\mathrm{time}}}$ diverges. No bounce has been demonstrated. |
| ${\gamma_{\mathrm{loss}}}<0$ | Already the smaller one-particle eigenvalue becomes negative for positive ${u_{\mathrm{clock}}}$. Exclude this case. |

At late times the *absolute* density of particles also dilutes. A nonzero normalized contrast does not guarantee a high count rate or an operating detector in the infinite future.

## 14  What holds without spatial symmetry?

**Conditional lifting statement.** Fix a clock domain as in section 02 and a renormalization prescription as in section 07. Suppose a smooth metric, a scalar and an ordinary free doublet state solve the semiclassical equation with regular Hadamard data. Then for every ${\gamma_{\mathrm{loss}}}\geq0$ the same metric and scalar, with the state family defined by section 05, solve the modified equations on that domain.

**Proof.** On the given metric the free isomorphisms commute with the flavor rotations. Compose the free propagation and the channel from the initial slice. The resulting state family obeys the composition law on every pair of later slices. Complete positivity preserves the state condition. Section 07 identifies its renormalized stress point by point with the ordinary one. Both metric and clock equations remain satisfied.

Conversely, from any solution of the modified initial-value prescription, propagate its initial data freely on its metric. The unchanged source gives an ordinary semiclassical solution. This argument uses forward propagation. It avoids applying an inverse dissipative map to arbitrary final data. Thus with fixed initial data on such a domain the construction transfers existence and uniqueness whenever the baseline problem has them.

### What must still be supplied?

Initial spatial metric, extrinsic curvature, scalar value and normal derivative, spin structure and a suitable quantum state must satisfy the normal and mixed Einstein constraints. Higher-curvature terms may require further data. The added channel leaves those constraints and their conservation identities unchanged. The metric has genuine degrees of freedom even at fixed total energy.

The Cauchy problem for renormalized stress involves state dependence and potentially nonlocal and higher derivative terms. Special existence results for other fields and cosmologies [G2] cannot supply general existence here. The expanding family of sections 09–13 gives an explicit solution in this theory.

> This is the extent of the general 3+1 claim. The field equation and channel can be stated without cosmological symmetry and the lifting proof needs none. A universal existence, stability or singularity-resolution theorem for arbitrary data has not been obtained.

## 15  Causality, measurements and limits

### A shared fluctuation is a physical assumption

Two separated laboratories receive the same rotation angle for a common clock interval. This is a long-range correlation. On a fixed background the dual map preserves the support of each local polynomial because every rotation acts internally. In two separated mode laboratories its channel is an average of product unitaries $U_L({\xi_{\rm phase}})\otimes U_R({\xi_{\rm phase}})$.

A trace-preserving local operation on the left before that channel cannot change the reduced state on the right. For each angle trace over the left packet first, leaving $U_R({\xi_{\rm phase}}){\rho_{\rm state}}_R U_R({\xi_{\rm phase}})^\dagger$, then integrate. This proves a restricted no-signaling statement. Shared randomness can still create classical correlations at large separations. Such a law need not satisfy cluster independence [Q3].

### What a detector would have to do

An observable invariant under the rotation cannot see the change. Sections 04 and 06 assume phase references with a specified response distinct from that of the doublet. A universal charge superselection rule would forbid the requisite comparisons. No such rule is imposed. An external analyzer, ordinary laboratory phase noise and a fundamental dephasing postulate can be observationally degenerate.

The model assigns probabilities to final measurements. It uses the unconditioned state for the gravitational source. Inserting a selective collapse into a spacelike slice and instantly replacing the metric source by that branch has no justification here. A gravitating measuring apparatus would need a locally conserved stress and a causal dynamics of its own.

### A limitation of mean gravity

For a prescribed metric the channel is linear. Solving the metric from the input state generally makes the combined map nonlinear. The previous reduced-state calculation therefore does not prove causality for arbitrary controlled interventions with dynamical gravity. Large stress fluctuations or macroscopic superpositions of incompatible mass distributions can also invalidate mean-field predictions [G3].

> A credible further test would vary the radiation while keeping the prepared flavor contrast calibrated, compare one-particle and both pair visibilities, and independently check the expansion. A failure of the shared-phase ratios would reject this channel under those controls, even if the metric fit remained excellent.

## 16  How the calculations were tested

Six directories contain six independent implementations each. All use the same units and initial values. Each numerical row has two integer keys followed by five real fields. The numerical reference uses 60 decimal digits. It deliberately takes a different route through several calculations [P2].

| Example | Sample choice | Additional check |
|---|---|---|
| 11. Particle | ${u_{\mathrm{clock}}}=k/20$, 41 rows | Direct projector expectation and density eigenvalues |
| 12. Pair | ${u_{\mathrm{clock}}}=k/32$, 33 rows | Four annihilators on 16 occupation states, all CAR pairs and partial transpose |
| 13. Energy | ${u_{\mathrm{clock}}}=k/16$, 25 rows | Matrix trace differentiated in clock time |
| 14. Radiation | ${x_{\mathrm{mom}}}=k/4$, 49 rows | Integrate the full Fermi spectrum to infinity and compare with the analytic moment |
| 15. Expansion | $a=1+k/8$, 33 rows | Solve the constraint by root finding and test the pressure and trace equations |
| 16. Visibility | ${z_{\mathrm{inv}}}=1-k/32$, 33 rows | Change integration variable and verify analytic upper and lower bounds |

For the last test, change the integration variable to $w_{\rm int}$, using the inverse hyperbolic sine.

$$
w_{\rm int}=\operatorname{arsinh}({s_{\mathrm{clock}}}{x_{\mathrm{inv}}}/\sqrt {r_{\mathrm{rad}}}),\qquad dw_{\rm int}=\frac{{s_{\mathrm{clock}}}\,d{x_{\mathrm{inv}}}}{\sqrt{{r_{\mathrm{rad}}}+{s_{\mathrm{clock}}}^2{x_{\mathrm{inv}}}^2}} .
$$

Only the correction $F_{\rm corr}$ remains under the integral. C uses paired Gauss nodes, Python and Rust use composite Simpson integration, and the three mathematics systems use their numerical integration routines.

### Results and limits

Python, Cargo Rust, C17 with CMake and Clang in Ubuntu on WSL2, WolframScript, Maple and MATLAB produced 1,284 rows and 6,420 checked values. The two Maple interfaces agreed byte for byte. The largest absolute discrepancy was approximately $7.01\times10^{-15}$ with a tolerance of $10^{-10}$. The dimensionless spatial Einstein and trace residuals in the high-precision test were below $10^{-50}$ at the 33 tested scale factors.

Agreement does not exclude an error in a shared postulate. The tables test specified observables, with no frequency cutoff in the analytic source integral. They do not simulate the Cauchy problem on an arbitrary metric. Example 13 is intentionally outside the symmetry assumptions.

## 17  Provenance of the quantum proposal

**Research note, 31 December 2026.** Prepared with OpenAI Codex in response to a request for a common 3+1 description of gravity, first quantization and second quantization. The proposed combination of a gravitating scalar clock, collective phase loss and a conserved semiclassical source is a hypothesis for investigation. This work has no independent peer review, observational calibration or claim of first discovery.

**[P1] Tagged dust study and earlier audits.** Previous repository revision. It used a free spinor probe on a geometry selected by classical matter laws. The new construction includes a quantum source, permits general gravitational data, changes the metric signature and replaces the dust by a scalar clock and the Dirac doublet.

**[P2] Computational record.** Program index, individual examples, results and instructions for reproducing this edition. The link follows the main branch. The accompanying archive fixes the exact sources by a content manifest.

### Dynamical maps

**[Q1] G. Lindblad.** *On the generators of quantum dynamical semigroups* (1976). Background for the bounded generator in section 03. The infinite-field construction uses an explicit average on the algebra.

**[Q2] D. A. Lidar, I. L. Chuang and K. B. Whaley.** *Decoherence Free Subspaces for Quantum Computation* (1998). Protection by a common action. Section 06 calculates the two-mode states and comparison rates directly.

**[Q3] J. Oppenheim and B. Reznik.** *Fundamental destruction of information and conservation laws* (2009). Background on conservation, long-range correlations and locality. Neither their dynamical construction nor its consequences are assumed here.

### Field algebra

**[D1] M. Benini and C. Dappiaggi.** *Models of free quantum field theories on curved backgrounds* (2015 preprint), sections 2 and 3.2. Cauchy propagation, Dirac fields and the CAR construction.

**[D2] J. Zahn.** *The renormalized locally covariant Dirac field* (2012 preprint). Conserved local Wick observables and finite renormalization freedom. The symmetric choice for the two fields is part of the present setup.

## 18  Sources for stress, curvature and feedback

**[D3] C. Dappiaggi, T.-P. Hack and N. Pinamonti.** *The extended algebra of observables for Dirac fields and the trace anomaly of their stress-energy tensor* (2009). Framework for spinor Hadamard states, composite observables and stress conservation.

**[D4] C. Gérard and T. Stoskopf.** *Hadamard property of the in and out states for Dirac fields on asymptotically static spacetimes* (2021 preprint), section 2. Conformal transformation of the spinor equation. We use the massless transformation only. The cosmology has no assumed static endpoints.

**[G1] P. van Nieuwenhuizen, S. Nojiri and S. D. Odintsov.** *Conformal anomaly for 2d and 4d dilaton coupled spinors* (1999), equation 44 and following discussion. We use the ordinary four-dimensional Dirac coefficients at constant dilaton with no external field. The scalar clock here has no dilaton coupling.

**[G2] P. Meda, N. Pinamonti and D. Siemssen.** *Existence and uniqueness of solutions of the semiclassical Einstein equation in cosmological models* (2020 preprint). Illustrates the role of nonlocality and higher derivatives in the massive scalar case. The proof of section 11 is independent.

**[G3] B. L. Hu and E. Verdaguer.** *Stochastic Gravity: A Primer with Applications* (2002 preprint). Stress fluctuations and the scope of mean-field gravity. We do not include an Einstein–Langevin noise kernel.

### An audit of the word “unified”

| Claim | Status in this work |
|---|---|
| One dynamics across particle numbers | Derived for the CAR channel and its compatible one-particle sector. |
| Conservation under the modified law | Proved for the invariant free doublet stress with the stated prescription. |
| Gravitational feedback | Solved for massless homogeneous radiation and the scalar clock. |
| Universal validity | Unknown. Interactions, measurement dynamics, strong stress fluctuations and metric quantization remain outside the result. |

The main opportunity for refutation is the combination of a protected and a rapidly decaying coherence with an identical one-particle rate. Agreement with one of those observables would still leave several alternative physical explanations.

[P1]: https://github.com/once-ere/gemini-nogo/tree/1f3465bb76d7b1b24c1b25b1d3037a7d7d9c18fe
[P2]: https://github.com/once-ere/gemini-nogo/blob/main/examples/CLOCK.md
[Q1]: https://link.springer.com/article/10.1007/BF01608499
[Q2]: https://arxiv.org/abs/quant-ph/9807004
[Q3]: https://arxiv.org/abs/0902.2361
[D1]: https://arxiv.org/abs/1505.04298
[D2]: https://arxiv.org/abs/1210.4031
[D3]: https://arxiv.org/abs/0904.0612
[D4]: https://arxiv.org/abs/2108.11955
[G1]: https://arxiv.org/abs/hep-th/9901119
[G2]: https://arxiv.org/abs/2007.14665
[G3]: https://arxiv.org/abs/gr-qc/0211090
