# Reading a quantum tide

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

**Continuum pulse.** $f_{\rm control}(t)$ is applied force and $\widetilde f_{\rm control}$ is its Fourier transform using positive exponential phase. $q_{\rm force}$ labels eigenvalues of the collective force. ${\Phi_{\rm pulse}}$ is its accumulated phase coefficient. ${\xi_{\rm noise}}$ is a random phase of variance $2d_{\rm noise}$ in the equivalent averaged description. $z_{\rm sign}$ is a definite input sign. $a_{\rm plus},a_{\rm minus}$ are the two complex input weights. $q_{\rm ref}$ labels a second eigenvalue of the same force operator. $C_{\rm spec}$ is spectral strength. $p_{\rm width}=T_{\rm pulse}^2/(1+T_{\rm pulse}^2)$ and $P_{\rm width}$ is the cubic calibration polynomial. $\rho_{\rm output}$ is the state after the force pulse. The integer $n_{\rm order}$ counts interaction insertions in the time-ordered expansion. Its factorial multiplies the integers up to that order, with $0!=1$.

**Error.** $\mathcal I_s$ is the output operation for record $s$. $\epsilon_{\rm error}$ is the wrong-sign chance and $c_{\rm phase}$ controls surviving off-diagonal amplitudes for each sign. $\delta_{\rm angle}$ measures deviation from the target phase. $m_{\rm window}$ counts pulse widths to a truncation boundary. The trace norm sums singular values. Trace distance is half the trace norm of a state difference.

**Projection model.** $P_s$ projects onto memory label $s$, $\lambda_{\rm jump}$ is the event rate, $\tau_{\rm hold}$ the storage duration and $\mathcal D_{\rm record}$ the operation summing over retained diagonal blocks. The no-event probability is $\exp(-\lambda_{\rm jump}\tau_{\rm hold})$. ${U_{\rm record}}$ describes interaction and copying. $P_{\rm return}$ gives the probability of recovering the prepared input after undoing ${U_{\rm record}}$.

### Limits and interaction terms

**Memory.** $x_{\rm time}$ is time multiplied by the cutoff frequency. $J_{\rm spec}$ here includes exponential suppression. A memoryless constant-rate comparison loses the same fraction in each equal interval. A negative derivative of the loss exponent in the field calculation permits renewed contrast. It does not imply negative probability.

**Transitions.** $|\mathrm{excited}\rangle,|\mathrm{ground}\rangle$ are upper and lower matter states. $P_g$ is the ground-state probability. $P_g^{\rm RW}$ is its rotating-wave approximation, which omits simultaneous excitation or de-excitation of both systems. $g_{\rm link}$ is the transition coupling. $N_{\rm cut}$ counts retained levels. $\psi_{\rm cut}$ is the truncated wave. ${n_{\rm level}}!$ is the product of positive integers through ${n_{\rm level}}$, with $0!=1$. The bound controls leakage at the upper edge.

**Angular average.** $\mathbf n$ is propagation direction. The spatial projector $P_{\rm plane}$ removes its longitudinal part. $D_{\rm shape}$ here specifies the shape of the quadrupole. $W_{\rm dir}$ is the resulting directional weight. $w$ averages it over azimuth $\phi_{\rm azimuth}$. The normalized collective eigenvalues $1\pm B_{\rm corr}$ determine which pair retains more contrast. $n_z$ is the component along the separation axis. $V_\pm$ gives the contrast for equal or opposite charge differences.

**Response.** $z_{\rm freq}$ is a positive imaginary-axis frequency parameter. $K_{\rm response}$ is the truncated response. ${\sigma_{\rm switch}}$ is the Gaussian switching width and $y_{\rm cut}=\Lambda_{\rm cut}{\sigma_{\rm switch}}$. Local subtraction removes powers of the cutoff multiplying terms depending only on fields and derivatives at the same point. It leaves finite coefficients to be fixed by physical conditions.

**Gravity action.** $x_{\rm event}$ is a spacetime event. $S_{\rm mat}$ is the matter action and $\kappa_{\rm gravity}^2=32\pi G$ in this normalization. $c_j$ weight higher curvature terms. $L_{\rm loop},I_{\rm lines},V_{\rm vertices}$ count independent momentum loops, internal propagators and interaction vertices of a connected graph.

**Stability.** $H_{\rm base}$ is the reference Hamiltonian, which can already include linear couplings. $q_0$ is its energy form with lower bound $b_{\rm bound}$. $L_{\rm closed}$ is the closure of the polynomial interaction $W_{\rm poly}$. $\eta_{\rm stable}$ weights its positive squared norm in the modified form. Completing the square bounds the resulting energy below. This adds a physical interaction.

### Further notation for the derivations

**Interaction and time.** $H_{\rm tide}$ is the tidal contribution to the Hamiltonian, half the contraction of curvature with the quadrupole. $t_{\rm physical}$ is elapsed physical time. Multiplying it by $\omega_0$ gives $t_{\rm mode}$. $\nu$ denotes a value of angular frequency at which a spectral density is evaluated. $\Psi_{\rm test}$ is a trial vector of the coupled system used to bound its energy. $H_{\rm exchange}$ is the term exchanging energy with the mode. $H_{\rm copy}$ generates the transfer of a pointer sign to memory.

**Phases and noise.** $\Phi_{\rm pulse}$ is the phase coefficient multiplying the squared force. $\xi_{\rm noise}$ is a random rotation angle with a normal distribution of mean zero and variance $2d_{\rm noise}$. The charge operator $Q$ has eigenvalues $q_i$ in its eigenbasis. The comparison rate $\gamma_{\rm loss}$ multiplies a double commutator that damps coherences between distinct charges. The product $Z_{\rm source} Z_{\rm pointer}$ applies a sign operator to each system.

**Action.** $S_{\rm action}$ is the full action whose stationary points give the classical equations. $S_{\rm mat}$ is its matter contribution. $R_{\rm scalar}$ contracts the Ricci tensor against the inverse metric. The coefficients $c_j$ of the curvature expansion are numbers. Fermion operators $c_{{\rm fermion},i}$ remove particles from mode $i$ and their adjoints insert particles.

**Limits and transforms.** $\arctan$ has values strictly between $-\pi/2$ and $\pi/2$. The intersection symbol $\cap$ requires membership in both sets. A tilde on the pulse denotes its Fourier transform, resolving the pulse into frequencies. The bar over a number takes its complex conjugate. A double dot indicates a second time derivative. A limit to infinity means increasing a bound without end.

### Force, probabilities and bounds

**Wave.** $h_{\rm wave}$ denotes the perturbation of the spacetime metric. $b(f)$ removes one bosonic quantum in a wave packet $f$ and its adjoint adds one. In a single mode the argument can be suppressed. $N_{\rm terms}$ counts the independent coupling terms. $\lambda_{\rm pol}$ labels one of the two wave polarizations. A delta function in frequency weights a mode at its own frequency. $M_{\rm obs}$ acts on one particle and its hat gives the sum over particles.

**Oscillator.** $n_{\rm level}$ is an individual occupation number. $\bar n$ is the mean over the two pointer histories. $v_{\rm mode}$ is a running time in the integral over oscillator evolution. $\psi_{\rm cut}$ is the truncated state embedded by setting all omitted components to zero. $H_{\rm exchange}$ includes both resonant and simultaneous changes of the two excitation numbers. The symbol RW denotes the approximation keeping only resonant exchange.

**Pointer.** $X_{\rm source}$ and $Z_{\rm source}$ act on the measured system. $X_{\rm pointer}$, $Y_{\rm pointer}$ and $Z_{\rm pointer}$ act on its readout device. $|r_s\rangle$ stores sign $s$ in memory. A ket is a state vector. Its subscript identifies the system carrying the state. $X_{\rm memory}$ interchanges its two states. $P_-^{\rm pointer}$ projects onto a negative pointer reading. The two probabilities $p_{{\rm in},\pm}$ are the populations of the input source signs. $p_s$ is the probability of the observed reading $s$. They agree for an ideal sign measurement. $\mathcal C$ denotes a general channel. $U_{\rm record}$ carries out the interaction and copy before the reversal.

**Pulse.** $f_{\rm pulse}$ is the Gaussian control. $s_{\rm lag}$ is the nonnegative difference between two interaction times. $\sigma_{\rm switch}$ is the smoothing time for the separate switching test. The symbol $q_{\rm stable}$ denotes the energy quadratic form with the stabilizing term included. Its domain consists of vectors in the two stated domains. The parameter in the positive term is $\eta_{\rm stable}$.

<!-- End definitions -->

**A 3+1 model of a source, a gravitational field and a measuring device.** A quantum system changes the gravitational field. A second quantum system responds to the change. When the field returns to its original state, can the second system retain a faithful record of the first? We construct such a measurement for one radiative mode, prove why exact return fails on a frequency band and derive a controlled alternative.

> **Principal result.** With a specified extended quadrupole coupling to a continuum of quantized tidal modes, a family of smooth pulses approaches a projective readout. In the chosen units the error falls as $2\pi/(3{T_{\mathrm{pulse}}}^5)$ and the energy left in the field as $5\pi^{3/2}/(4{T_{\mathrm{pulse}}}^6)$. Both estimates assume a calibrated coherent phase and a pulse of width ${T_{\mathrm{pulse}}}$.

### Three questions with different answers

| Question | Established here | Boundary of the argument |
|---|---|---|
| Can the gravitational mediator be quantum? | Two helicities of the weak Einstein field in three spatial dimensions, with calculable response | No completion of nonlinear quantum gravity at all energies |
| Can interactions change the matter state? | Energy exchange, bounded matter couplings and stabilized polynomial interactions | No theorem for unrestricted interacting continuum matter and gravity |
| Can the detector be dynamical? | Pointer, back action, energy, recording and a test of a proposed jump rule | The Born rule and the existence of a recorded outcome remain postulates |

The previous model [P1] prescribed a collective phase channel on a classical spacetime. Here the closed source, field and pointer evolve unitarily. Loss of coherence follows from ignoring field degrees of freedom. The previous exponential law becomes a testable alternative. Sections 02–07 derive the device. Sections 08–13 test its limits. Sections 14–16 construct the continuum measurement. Sections 17–22 test robustness, extend the dynamics and document the checks.

We use $\hbar=c=1$ and metric signature $(-+++)$. Numerical values are dimensionless unless units are displayed. The protocols are mathematical tests with no claim of laboratory feasibility.

## 02  From Einstein geometry to a quantum tide

Begin with a local laboratory on a timelike reference geodesic in a weakly perturbed, nearly flat region of a 3+1 spacetime. Use a parallel transported spatial triad and proper time $t$. Separate the propagating gravitational field from the fields determined by the linearized constraints. We abbreviate transverse traceless as TT. In this frame the electric tidal curvature is

$$
E_{ij}=R_{0i0j}=-\tfrac12\partial_t^2 {h_{\rm wave}}^{\rm TT}_{ij},\qquad
\ddot{X}_{\rm lab}^i=-E^i{}_jX_{\rm lab}^j .
$$

For a freely falling laboratory the leading term of the Fermi metric is $g_{00}=-1-E_{ij}X_{\rm lab}^iX_{\rm lab}^j+\cdots$. Expanding the massive particle action gives a tidal potential ${m_{\mathrm{body}}}E_{ij}X_{\rm lab}^iX_{\rm lab}^j/2$. Summing over constituents about the center of mass gives

$$
H_{\rm tide}=\tfrac12 E_{ij}\mathcal Q^{ij},\qquad
\mathcal Q^{ij}=\int d^3\mathbf X_{\rm lab}\,\rho_m(\mathbf X_{\rm lab})
\left(X_{\rm lab}^i X_{\rm lab}^j-\delta^{ij}|\mathbf X_{\rm lab}|^2/3\right).
$$

Trace subtraction is harmless in the vacuum TT sector. Replace the mass quadrupole by its matrix elements in localized states. A finite spatial response smears the curvature. This approximation requires slow internal motion, weak fields and a justified multipole expansion over the active wavelengths [G4], [G5].

### The observable and its limits

The linearized Riemann tensor on flat space is invariant under ${h_{\rm wave}}_{ab}\mapsto {h_{\rm wave}}_{ab}+\partial_a{\xi_{\rm gauge}}_b+\partial_b{\xi_{\rm gauge}}_a$. Substitution cancels commuting third derivatives. A frame reading of this tensor has a concrete meaning. A bare metric component at a named coordinate point need not have that meaning in nonlinear gravity [G3].

**Physical assumption.** Direct static interactions, supports and pre-existing backgrounds must be included in a matched matter Hamiltonian or independently controlled. The numerical model isolates the radiative coupling and sets residual direct interactions to zero. An observed two-body phase would not, by itself, isolate radiation or even establish a quantum gravitational origin.

## 03  A Hamiltonian with a precise domain

For $\omega=|\mathbf k|$ use a one-graviton space of square-integrable amplitudes over $\mathbb R^3$ with two polarizations. Let $H_{\rm field}=d\Gamma(\omega)$ on its bosonic Fock space and let $b(f)$ satisfy the usual bosonic commutation relations. In a finite matter and detector space put

$$
{H_{\mathrm{energy}}}=H_{\rm matter}\otimes I+I\otimes H_{\rm field}+\sum_{j=1}^{N_{\rm terms}} F_j\otimes\varphi(f_j),
\qquad \varphi(f)=b(f)+b^\dagger(f).
$$

Here $H_{\rm matter},F_j$ are arbitrary Hermitian matrices. No mutual commutation is assumed. Require both $f_j$ and $f_j/\sqrt{\omega}$ to be square integrable. Spatial profiles, polarization contractions, gravitational coupling and translation phases belong in $f_j$. The density ${J_{\mathrm{spec}}}(\nu)=\sum_{\lambda_{\rm pol}}\int d^3\mathbf k\,|f_{\lambda_{\rm pol}}(\mathbf k)|^2\delta_{\rm Dirac}(\nu-\omega)$ fixes our spectral convention.

### Existence without a graviton count cutoff

For a vector ${\Psi_{\rm test}}$ in the free energy domain, Cauchy–Schwarz in momentum with weights $\omega$ gives

$$
\|b(f){\Psi_{\rm test}}\|\leq\|f/\sqrt\omega\|\,\|H_{\rm field}^{1/2}{\Psi_{\rm test}}\|,\qquad
\|b^\dagger(f){\Psi_{\rm test}}\|^2=\|b(f){\Psi_{\rm test}}\|^2+\|f\|^2\|{\Psi_{\rm test}}\|^2 .
$$

Tensor identities are suppressed. Using $\sqrt{x_{\rm scalar}}\leq\epsilon x_{\rm scalar}+1/(4\epsilon)$ shows infinitesimal operator boundedness relative to $H_{\rm field}$. Kato–Rellich gives self-adjointness on $\operatorname{Dom}(H_{\rm field})$. The corresponding quadratic form estimate, bounding the interaction by $\epsilon\langle H_{\rm field}\rangle+C_\epsilon\|{\Psi_{\rm test}}\|^2$, gives a lower bound. Compare the wider class in [Q1].

Thus the fixed Hamiltonian has unitary evolution, conserved total energy for finite-energy states and no assumption of a preferred number of gravitons. For time-dependent controls we use explicit propagators or piecewise constant products. Energy supplied by controls is counted separately. This proof concerns extended sources with finite response. It cannot justify removing the spatial form factor.

## 04  One particle, a field and a pointer

Use a source and a pointer. Each has two levels, eigenstates of $Z$ with eigenvalues $\pm1$. These must differ in their tidal response. Degenerate internal flavors with identical stress in [P1] would give no such distinction. We use distinct quadrupole shapes and idealize their free energies as degenerate during readout.

### The fermionic realization

In first quantization an internal observable is a two by two Hermitian matrix ${M_{\rm obs}}$. In a localized pair of orthonormal fermion modes write

$$
\widehat{M}_{\rm obs}=\sum_{ij}{M_{\rm obs}}_{ij}c_{{\rm fermion},i}^\dagger c_{{\rm fermion},j},\qquad
\widehat{M}_{\rm obs} c_{{\rm fermion},k}^\dagger|0\rangle=\sum_i {M_{\rm obs}}_{ik} c_{{\rm fermion},i}^\dagger|0\rangle .
$$

The identity follows from $\{c_{{\rm fermion},j},c_{{\rm fermion},k}^\dagger\}=\delta_{jk}$. With two disjoint mode pairs and one fermion in each, the even bilinears commute across the pairs. Create the source particle before the pointer particle. The sector realizes two distinguishable encoded qubits with Pauli matrices $X,Y,Z$. The full finite fermionic algebra also permits hopping, density interactions and parity-preserving pairing. Some terms take states out of this encoding.

### Select one normal mode

Take a single oscillator of angular frequency $\omega_0$ and absorb $\omega_0$ into the energy unit. Time now means $\omega_0 {t_{\rm physical}}$. During the pulse the dimensionless Hamiltonian and collective force are

$$
{H_{\mathrm{energy}}}=b^\dagger b+F(b+b^\dagger),\qquad
F=g_{\rm source} Z_{\rm source}+g_{\rm pointer} Z_{\rm pointer},\qquad [b,b^\dagger]=1.
$$

Take real couplings, as for a standing mode. We subtract the zero-point energy. In a force eigensector ${q_{\rm force}}$, completion of the square gives ${H_{\mathrm{energy}}}_{q_{\rm force}}=(b^\dagger+{q_{\rm force}})(b+{q_{\rm force}})-{q_{\rm force}}^2$. Hence the spectrum is bounded below. Conditional oscillator trajectories generate a relative phase by an established mechanism also used in trapped-ion control [Q2].

> This is an exact normal-mode model. Isolating a single gravitational mode in a real apparatus is a separate physical assumption. It does not describe communication between spacelike laboratories.

## 05  A record survives the return of the field

Let $D_{\rm disp}({\alpha_{\rm disp}})=\exp({\alpha_{\rm disp}} b^\dagger-\bar{\alpha_{\rm disp}} b)$. Completing the square, rotating the displacement and using the Weyl product gives

$$
e^{-\mathrm{i}{t_{\mathrm{mode}}}{H_{\mathrm{energy}}}_{q_{\rm force}}}=e^{\mathrm{i}{q_{\rm force}}^2({t_{\mathrm{mode}}}-\sin {t_{\mathrm{mode}}})}D_{\rm disp}\!\left({q_{\rm force}}(e^{-\mathrm{i}{t_{\mathrm{mode}}}}-1)\right)e^{-\mathrm{i}{t_{\mathrm{mode}}} b^\dagger b}.
$$

At $2\pi$ both oscillator factors become identity on every number state. The remaining matter unitary, up to a scalar phase, is

$$
U_{\rm gate}=e^{\mathrm{i}\theta Z_{\rm source}Z_{\rm pointer}},\qquad \theta=4\pi g_{\rm source}\,g_{\rm pointer}.
$$

For $g_{\rm source}=g_{\rm pointer}=1/4$ this gives $\theta=\pi/4$. Any initial field state returns after a period. The interaction has left a controlled phase on the matter.

![A closed orbit of the mode and the rising signal left on the pointer](figures/mode.png)

*Figure 1. Example 17. A source in $Z_{\rm source}=+1$, pointer in $X_{\rm pointer}=+1$ and field vacuum. Left, the displacement of the ${q_{\rm force}}=1/2$ branch in the complex plane. Right, the dashed mean occupation, averaged over both branches, returns to zero as the solid pointer signal reaches one.*

The two pointer components experience forces $1/2$ and 0. The first has amplitude ${\alpha_{\rm disp}}=(e^{-\mathrm{i}{t_{\mathrm{mode}}}}-1)/2$. Averaging their occupation gives $\bar n=|{\alpha_{\rm disp}}|^2/2=(1-\cos {t_{\mathrm{mode}}})/4$. Interaction energy is $\operatorname{Re}{\alpha_{\rm disp}}/2=-\bar n$. Their sum stays zero, including at half a period when $\bar n=1/2$.

The overlap with vacuum is $V=e^{-\bar n}$. In the $-Y_{\rm pointer}$ readout the mean signal is $V\sin[({t_{\mathrm{mode}}}-\sin {t_{\mathrm{mode}}})/4]$. At ${t_{\mathrm{mode}}}=\pi$ it equals 0.428882. At return it equals one.

**Switching.** In this preparation the interaction expectation is zero at both boundaries, so sudden coupling changes cost zero mean work there. That statement does not bound fluctuations, preparation costs or the work of a realistic controller.

## 06  A measurement instrument for gravity

Prepare the pointer in the $+1$ eigenstate of $X_{\rm pointer}$ and measure $-Y_{\rm pointer}$ with labels $s=\pm1$ after one orbit. Project the joint state on the corresponding eigenvectors. The operator on the source for each result and its positive effect are

$$
K_s=\frac{1+\mathrm{i}s}{2}(\cos\theta\,I+s\sin\theta\,Z_{\rm source}),\qquad
E_s=K_s^\dagger K_s=\tfrac12(I+s\,{m_{\mathrm{read}}} Z_{\rm source}),\quad {m_{\mathrm{read}}}=\sin 2\theta .
$$

The effects sum to identity. For initial density ${\rho_{\rm state}}$, $p_s=\operatorname{tr}({\rho_{\rm state}} E_s)$ and the conditional state is $K_s{\rho_{\rm state}} K_s^\dagger/p_s$ when $p_s>0$. This gives a quantum instrument in the sense of indirect measurement theory [Q3]. At $\theta=\pi/4$ it is projective in $Z_{\rm source}$ up to phases. A second ideal reading of that eigenstate repeats the answer.

![Increasing measurement strength decreases the remaining source coherence](figures/instrument.png)

*Figure 2. Example 18. Hold $g_{\rm source}=1/4$ and vary $g_{\rm pointer}$. The solid curve measures the readout strength. The dashed curve shows the ratio of final to initial coherence after discarding the record.*

Write ${z_{\mathrm{mean}}}=\langle Z_{\rm source}\rangle$. For the plus result $p_+=(1+{m_{\mathrm{read}}} {z_{\mathrm{mean}}})/2$ and ${z_{\mathrm{mean}}}_+=({z_{\mathrm{mean}}}+{m_{\mathrm{read}}})/(1+{m_{\mathrm{read}}} {z_{\mathrm{mean}}})$. Summing the two conditional maps multiplies off-diagonals by $\cos2\theta$. For $0\leq\theta\leq\pi/4$ the retained fraction ${v_{\mathrm{keep}}}$ satisfies ${m_{\mathrm{read}}}^2+{v_{\mathrm{keep}}}^2=1$.

**Worked reading.** Start with real amplitudes $\sqrt{0.8},\sqrt{0.2}$, giving ${z_{\mathrm{mean}}}=0.6$ and $\langle X_{\rm source}\rangle=0.8$. With $g_{\rm pointer}=1/8$, the plus result has probability 0.712132. Its posterior polarization is 0.917742. Discarding the record leaves $\langle X_{\rm source}\rangle=0.565685$. The conditional and unconditioned states answer different questions.

## 07  Accounts for records and interactions

### A record is another physical system

Couple the pointer after the pulse to a memory initially in $|0\rangle_{\rm memory}$. For the two orthogonal pointer states choose a controlled operation $|s\rangle_{\rm pointer}|0\rangle_{\rm memory}\mapsto |s\rangle_{\rm pointer}|r_s\rangle_{\rm memory}$. If the record states are orthogonal, a later reader can distinguish them perfectly. Overlap $\langle r_-|r_+\rangle$ multiplies the corresponding off-diagonal block of the reduced pointer.

For an ideal record use $H_{\rm copy}=\Omega_{\rm copy} P_-^{\rm pointer}\otimes X_{\rm memory}$ for duration $\pi/(2\Omega_{\rm copy})$, where $P_-^{\rm pointer}$ selects the minus outcome. The extra phase on the flipped branch is known. Degenerate free memory and pointer energies allow a copy with zero change in their bare energy. Switching and resetting real memories require separate accounting. Copying distinguishable records does not clone an arbitrary superposition.

Tracing out the pointer and memory yields the nonselective channel of section 06. Conditioning on a recorded label yields its selective map. The closed unitary itself produces correlations among alternatives. It supplies neither a stochastic choice of a unique outcome nor a derivation of the Born rule.

### Why the previous quantum modification must change

Let a single state-independent channel $\mathcal C$ on a finite system conserve the mean of **every** Hermitian Hamiltonian for **every** input state without including a reservoir. Then

$$
\operatorname{tr}\!\left[{H_{\mathrm{energy}}}(\mathcal C({\rho_{\rm state}})-{\rho_{\rm state}})\right]=0
\quad\hbox{for every Hermitian }{H_{\mathrm{energy}}} .
$$

Taking ${H_{\mathrm{energy}}}=\mathcal C({\rho_{\rm state}})-{\rho_{\rm state}}$ forces the squared Hilbert–Schmidt norm of the difference to vanish. Thus $\mathcal C$ is the identity. For a fixed generator $-{\gamma_{\mathrm{loss}}}[Q,[Q,{\rho_{\rm state}}]]$ the extra power is $-{\gamma_{\mathrm{loss}}}\langle[Q,[Q,{H_{\mathrm{energy}}}]]\rangle$. In the charge basis this double commutator multiplies ${H_{\mathrm{energy}}}_{ij}$ by $(q_i-q_j)^2$.

> A universal, isolated dephasing rule cannot retain that conservation demand. With an explicit field, the reduced map can depend on the Hamiltonian and the matter can exchange energy. Only the closed time-independent total Hamiltonian has to conserve its expectation.

## 08  A continuum can restore contrast

For a fixed matter operator $F$ commuting with the free matter Hamiltonian, turn the linear force on at zero and off at time $t$. Start with the field vacuum. The difference between coherent displacements of branches ${q_{\rm force}},{q_{\rm ref}}$ gives a visibility factor $\exp[-({q_{\rm force}}-{q_{\rm ref}})^2{\chi_{\mathrm{loss}}}(t)]$ with

$$
{\chi_{\mathrm{loss}}}(t)=\int_0^\infty {J_{\mathrm{spec}}}(\omega)\frac{1-\cos\omega t}{\omega^2}\,d\omega .
$$

The power $\omega^5$ for a tidal spectrum comes from the three-dimensional mode measure, two time derivatives of the metric in each amplitude and vacuum normalization, as detailed in section 11. Choose an exponential spatial response in frequency units with ${J_{\mathrm{spec}}}(\omega)=(\ln2/6)\omega^5e^{-\omega}$. The factor sets the asymptotic contrast for a unit charge difference. With ${x_{\mathrm{time}}}$ the time in inverse cutoff units,

$$
{\chi_{\mathrm{loss}}}({x_{\mathrm{time}}})=\ln2\left[1-\operatorname{Re}(1-\mathrm{i}{x_{\mathrm{time}}})^{-4}\right].
$$

![The tidal contrast drops past its limiting value and then recovers, unlike a constant decay rate](figures/memory.png)

*Figure 3. Example 19. A unit force difference gives the solid line. The dashed comparison $2^{-{x_{\mathrm{time}}}}$ uses an independently chosen constant rate. The two models have different initial slopes and different long-time behavior.*

The result follows by integrating $\omega^3e^{-(1-\mathrm{i}{x_{\mathrm{time}}})\omega}$. Near the origin ${\chi_{\mathrm{loss}}}=10\ln2\,{x_{\mathrm{time}}}^2+O({x_{\mathrm{time}}}^4)$. At ${x_{\mathrm{time}}}=0.8$ the visibility is 0.396125 and the derivative of ${\chi_{\mathrm{loss}}}$ is negative. Later the visibility approaches $1/2$. Partial recovery can occur with a positive spectral density [Q4].

**Implication.** Each fixed-time reduced map is completely positive. On intervals where contrast recovers, a dephasing map from the earlier reduced state alone would have to amplify coherence above its earlier factor. A system-only divisible dephasing semigroup cannot implement this evolution. The earlier exponential law would require a further approximation or a different reservoir.

## 09  Allowing transitions and energy exchange

The general Hamiltonian of section 03 permits noncommuting couplings. Consider one matter excitation exchanging energy with a single mode. In oscillator units,

$$
{H_{\mathrm{energy}}}=b^\dagger b+1.2\,|\mathrm{excited}\rangle\langle\mathrm{excited}|+0.2\,X(b+b^\dagger).
$$

Start in $|\mathrm{excited},0\rangle$. The interaction flips the matter and changes the graviton count by one. The reachable chain is $|\mathrm{excited},0\rangle,|\mathrm{ground},1\rangle,|\mathrm{excited},2\rangle,\ldots$. Its diagonal entries are ${n_{\rm level}}+1.2$ at even ${n_{\rm level}}$ and ${n_{\rm level}}$ at odd ${n_{\rm level}}$. Adjacent entries are $0.2\sqrt{{n_{\rm level}}+1}$.

Discarding the counter-rotating terms leaves only the first two states for this input. The resulting rotating-wave prediction is $P_g^{\rm RW}=0.8\sin^2({t_{\mathrm{mode}}}/\sqrt{20})$. Keeping them tests the error of that simplification.

![Transition probability in the full and reduced models, alongside field and interaction energies](figures/exchange.png)

*Figure 4. Example 20. Left, the solid full-chain prediction falls below the dashed two-state calculation. Right, the solid field energy and dashed interaction energy together replace the energy lost by the matter. The interaction energy can have either sign in general.*

At ${t_{\mathrm{mode}}}=6$ the ground probability is 0.700220 versus 0.758720 in the rotating-wave comparison. The matter and oscillator exchange energy. Conservation of the full Hamiltonian gives

$$
1.2P_g=\langle b^\dagger b\rangle+\langle H_{\rm exchange}\rangle .
$$

Numerically $1.2(0.7002196704)=0.7273769240+0.1128866805$ to rounding. The detector can lose energy without violating the conservation law. Discarding interaction energy would create an artificial deficit.

This sector includes arbitrarily many virtual transitions. It is an explicit repair of the energy accounting problem in a model with exchange. It does not reproduce the precise exponential loss postulated in the previous edition.

## 10  How much of the infinite chain is enough?

A numerical comparison between two truncations can miss a common error. Here the oscillator vacuum permits an independent analytic state-norm estimate. Put ${g_{\mathrm{link}}}=0.2$ and truncate to $n_{\rm level}=0,\ldots,{N_{\mathrm{cut}}}-1$. Write $\psi_{\rm cut}$ for the solution embedded by zero extension in the full space.

### Majorizing paths

In the interaction picture of the diagonal part, the link from $n_{\rm level}$ to $n_{\rm level}+1$ has modulus ${g_{\mathrm{link}}}\sqrt{n_{\rm level}+1}$. Take absolute values in the ordered Dyson integrals and add all paths, including those above the cutoff. The time-simplex factor is ${t_{\mathrm{mode}}}^{n_{\rm order}}/{n_{\rm order}}!$ at order $n_{\rm order}$. The nonnegative comparison matrix is ${g_{\mathrm{link}}}(b+b^\dagger)$. Acting on vacuum, its exponential gives

$$
|\langle {n_{\rm level}}|\psi_{\rm cut}({t_{\mathrm{mode}}})\rangle|\leq
\langle {n_{\rm level}}|e^{{g_{\mathrm{link}}}{t_{\mathrm{mode}}}(b+b^\dagger)}|0\rangle
=e^{({g_{\mathrm{link}}}{t_{\mathrm{mode}}})^2/2}\frac{({g_{\mathrm{link}}}{t_{\mathrm{mode}}})^{n_{\rm level}}}{\sqrt{{n_{\rm level}}!}} .
$$

The exponential on the right bounds the absolute amplitudes. The last identity follows by ordering the creation operator to the left. The comparison series on vacuum converges for every finite ${t_{\mathrm{mode}}}$.

### Only the top link can leak

Duhamel's formula propagates the defect with the exact unitary. Only the omitted link at ${N_{\mathrm{cut}}}-1$ contributes, giving

$$
\|\psi({t_{\mathrm{mode}}})-\psi_{\rm cut}({t_{\mathrm{mode}}})\|
\leq {g_{\mathrm{link}}}\sqrt {N_{\mathrm{cut}}}\int_0^{t_{\mathrm{mode}}} |\langle {N_{\mathrm{cut}}}-1|\psi_{\rm cut}(v_{\rm mode})\rangle|\,dv_{\rm mode}
\leq e^{({g_{\mathrm{link}}}{t_{\mathrm{mode}}})^2/2}\frac{({g_{\mathrm{link}}}{t_{\mathrm{mode}}})^{N_{\mathrm{cut}}}}{\sqrt{{N_{\mathrm{cut}}}!}} .
$$

For ${N_{\mathrm{cut}}}=32$ and $0\leq {t_{\mathrm{mode}}}\leq6$ this is at most $1.370\times10^{-15}$. Twice this value bounds the error in the expectation of an operator of norm at most one, including the ground projector.

> **Limits of the estimate.** It controls truncation for this preparation and time range. It does not count floating-point or integrator error. The number operator is unbounded. For that observable the verification separately compares chains of length 32 and 40 using 60-digit arithmetic and checks the conserved energy.

## 11  Spatial separation in three dimensions

For a direction $\mathbf n$ let ${P_{\mathrm{plane}}}=I-\mathbf n\mathbf n^{\mathsf T}$. The TT projector sends a symmetric quadrupole ${D_{\mathrm{shape}}}$ to ${P_{\mathrm{plane}}}{D_{\mathrm{shape}}}{P_{\mathrm{plane}}}-{P_{\mathrm{plane}}}\operatorname{tr}({P_{\mathrm{plane}}}{D_{\mathrm{shape}}})/2$ [G4]. Take identical parallel quadrupoles ${D_{\mathrm{shape}}}=\operatorname{diag}(1,-1,0)/\sqrt2$ separated along the third axis. Write ${\mu_{\mathrm{dir}}}=n_z$ and azimuth $\phi_{\rm azimuth}$. The squared projected norm and its azimuthal average are

$$
{W_{\mathrm{dir}}}={\mu_{\mathrm{dir}}}^2+\tfrac14(1-{\mu_{\mathrm{dir}}}^2)^2\cos^2(2\phi_{\rm azimuth}),\qquad
w({\mu_{\mathrm{dir}}})=\frac{1+6{\mu_{\mathrm{dir}}}^2+{\mu_{\mathrm{dir}}}^4}{8},\qquad
\int_0^1 w\,d{\mu_{\mathrm{dir}}}=\frac25 .
$$

In the plane-wave expansion ${h_{\rm wave}}$ carries a factor proportional to $\sqrt G/\sqrt\omega$. Each curvature amplitude adds $\omega^2$. The three-dimensional density of modes adds $\omega^2d\omega$. For an isotropic response the resulting tidal density is ${C_{\mathrm{spec}}}\omega^5$ times squared spatial response. We absorb constants and quadrupole magnitudes in ${C_{\mathrm{spec}}}$.

Let ${d_{\mathrm{sep}}}$ be the separation and set ${x_{\mathrm{sep}}}=\omega {d_{\mathrm{sep}}}$. For a narrow frequency band, the normalized correlation is ${B_{\mathrm{corr}}}({x_{\mathrm{sep}}})=(5/2)\int_0^1 w({\mu_{\mathrm{dir}}})\cos({x_{\mathrm{sep}}}{\mu_{\mathrm{dir}}})d{\mu_{\mathrm{dir}}}$. The two eigenvalues of the correlation matrix are $1\pm {B_{\mathrm{corr}}}$. Both are nonnegative by the integral bound.

![The cross correlation changes sign, reversing which pair is better protected](figures/distance.png)

*Figure 5. Example 21. At one-packet visibility $1/2$, matching and opposite charge differences give $V_\pm=2^{-2(1\pm {B_{\mathrm{corr}}})}$. Solid purple indicates matching and dashed green indicates opposite. Both approach $1/4$ after angular decorrelation.*

At zero separation the opposite pair is protected. At ${x_{\mathrm{sep}}}=\pi$ the correlation is approximately $-0.42961$, so matching visibility is 0.45351 versus 0.13781 for the opposite pair. A common phase across every region of space is therefore an additional assumption. This calculation tests correlations, without treating them as a retarded signaling amplitude.

## 12  Removing a cutoff is a physical test

Consider a point quadrupole with trial spectrum ${J_{\mathrm{spec}}}={C_{\mathrm{spec}}}\omega^5$ through frequency ${\Lambda_{\mathrm{cut}}}$. This is a diagnostic extrapolation of the multipole law. A real source ceases to be pointlike. The norms of section 03 diverge as the cutoff is lifted.

### A response with three local subtractions

At positive Euclidean frequency ${z_{\mathrm{freq}}}$ define the oscillator response by integrating the free kernel $2\omega/(\omega^2+{z_{\mathrm{freq}}}^2)$. Polynomial division gives

$$
\frac{{K_{\mathrm{response}}}_{\Lambda_{\rm cut}}({z_{\mathrm{freq}}})}{2{C_{\mathrm{spec}}}}
=\int_0^{\Lambda_{\mathrm{cut}}}\frac{\omega^6}{\omega^2+{z_{\mathrm{freq}}}^2}\,d\omega
=\frac{{\Lambda_{\mathrm{cut}}}^5}{5}-\frac{{z_{\mathrm{freq}}}^2{\Lambda_{\mathrm{cut}}}^3}{3}+{z_{\mathrm{freq}}}^4{\Lambda_{\mathrm{cut}}}
-{z_{\mathrm{freq}}}^5\arctan({\Lambda_{\mathrm{cut}}}/{z_{\mathrm{freq}}}).
$$

Subtracting the first three terms leaves a limit $-\pi {z_{\mathrm{freq}}}^5/2$ for ${z_{\mathrm{freq}}}>0$. Even extension gives $-\pi |{z_{\mathrm{freq}}}|^5/2$. Local coefficients at orders zero, two and four in frequency still require matching. In particular a finite contact coupling between overlapping detectors could change the phase used for readout.

### An independent test using the lost contrast

For a real externally chosen envelope $f_{\rm control}(t)$ write $\widetilde f_{\rm control}(\omega)=\int f_{\rm control}(t)e^{\mathrm{i}\omega t}dt$. The vacuum exponent for a unit difference of force eigenvalues is ${\chi_{\mathrm{loss}}}=\tfrac12\int {J_{\mathrm{spec}}}|\widetilde f_{\rm control}|^2d\omega$. For a square pulse, take the duration to infinity at fixed cutoff. The cosine term averages away, leaving ${C_{\mathrm{spec}}}{\Lambda_{\mathrm{cut}}}^4/4$.

For a Gaussian $f_{\rm control}(t)=e^{-t^2/(2{\sigma_{\rm switch}}^2)}$ the exponent becomes

$$
{\chi_{\mathrm{loss}}}_{\sigma_{\rm switch}}=\frac{\pi {C_{\mathrm{spec}}}}{{\sigma_{\rm switch}}^4}
\left[1-e^{-{y_{\mathrm{cut}}}^2}(1+{y_{\mathrm{cut}}}^2+{y_{\mathrm{cut}}}^4/2)\right],\qquad {y_{\mathrm{cut}}}={\Lambda_{\mathrm{cut}}}{\sigma_{\rm switch}} .
$$

At fixed positive width this tends to a finite value. It diverges when the width subsequently tends to zero with fixed peak amplitude and unbounded bandwidth.

> The local phase subtractions do not subtract the positive displacement norm. Smooth control improves one observable without defining the unsmeared point Hamiltonian. These two tests have distinct physical content.

## 13  What prevents a fundamental claim?

![At increasing bandwidth the sudden pulse exponent diverges while the smooth expression saturates](figures/cutoff.png)

*Figure 6. Example 22. Set ${C_{\mathrm{spec}}}=1/\pi$, ${\sigma_{\rm switch}}={z_{\mathrm{freq}}}=1$. Both plots show the exponent of visibility loss with separate vertical scales. At cutoff 8, sudden switching gives 325.9493 and the smooth limit is essentially 1.*

### A second obstruction beyond detector size

The gravitational effective action in four dimensions has the schematic form [G1]

$$
S_{\rm action}=\int d^4x_{\rm event}\sqrt{-\det g}\left[
\frac{2R_{\rm scalar}}{{\kappa_{\rm gravity}}^2}+c_1R_{\rm scalar}^2+c_2 R_{ab}R^{ab}
+c_3{\kappa_{\rm gravity}}^2 R_{ab}{}^{cd} R_{cd}{}^{ef} R_{ef}{}^{ab}+\cdots\right]+S_{\rm mat},
\qquad {\kappa_{\rm gravity}}^2=32\pi G .
$$

A pure Einstein graph with ${L_{\mathrm{loop}}}$ loops, ${I_{\mathrm{lines}}}$ internal graviton lines and ${V_{\mathrm{vertices}}}$ two-derivative vertices has superficial degree $4{L_{\mathrm{loop}}}-2{I_{\mathrm{lines}}}+2{V_{\mathrm{vertices}}}=2+2{L_{\mathrm{loop}}}$. Symmetries and on-shell identities can cancel allowed terms. The two-loop curvature-cubed counterterm is an actual issue, with subtleties concerning evanescent operators [G2]. Detector subtractions in section 12 do not address graviton loops.

The cubic curvature term starts at cubic order in perturbations about Minkowski space. Changing its finite coefficient leaves the free TT propagator unchanged while changing higher interactions. Consequently the free-mode and leading tidal data here cannot determine that coefficient. This provides a specific underdetermination argument even with perfect numerical accuracy.

**Consequence.** The regulated Hamiltonian gives quantum gravitational dynamics in its stated weak-field sector. It does not select a unique short-distance theory, solve the nonlinear gravitational constraints nonperturbatively or fix every Wilson coefficient. Power counting cannot exclude a deeper completion. It does identify what an extrapolation of this calculation would still have to supply.

## 14  Can all the field modes return?

Let $F=Z_{\rm source}+Z_{\rm pointer}$ and suppose both systems couple to the same spatial profile with common real control $f_{\rm control}(t)$. Work in the interaction picture of the field. The interaction at two times has a commutator proportional to $F^2$, which commutes with the entire interaction. The ordered exponential therefore terminates at second order in its Magnus exponent.

### Exact channel for a pulse

Each branch of charge ${q_{\mathrm{force}}}$ acquires a displacement proportional to $-\mathrm{i}{q_{\mathrm{force}}}\widetilde f_{\rm control}(\omega)$ times the coupling and a phase ${q_{\mathrm{force}}}^2{\Phi_{\rm pulse}}$. In the vacuum, tracing out the field gives

$$
\begin{aligned}
{\rho_{\rm output}}_{q_{\rm force},{q_{\rm ref}}}&=e^{\mathrm{i}({q_{\mathrm{force}}}^2-{q_{\rm ref}}^2){\Phi_{\rm pulse}}-({q_{\mathrm{force}}}-{q_{\rm ref}})^2 {d_{\mathrm{noise}}}}{\rho_{\rm state}}_{q_{\rm force},{q_{\rm ref}}},\\
{d_{\mathrm{noise}}}&=\tfrac12\int_0^\infty {J_{\mathrm{spec}}}(\omega)|\widetilde f_{\rm control}(\omega)|^2\,d\omega,\\
{\Phi_{\rm pulse}}&=\int_0^\infty ds_{\rm lag}\int_{\mathbb R}dt\, f_{\rm control}(t)f_{\rm control}(t-{s_{\rm lag}})
\int_0^\infty {J_{\mathrm{spec}}}(\omega)\sin(\omega {s_{\rm lag}})\,d\omega .
\end{aligned}
$$

The coherent factor is the unitary $e^{\mathrm{i}{\Phi_{\rm pulse}} F^2}$. The remaining channel averages $e^{-\mathrm{i}{\xi_{\rm noise}} F}$ for a real Gaussian of variance $2{d_{\mathrm{noise}}}$. It is trace preserving and completely positive. This explains a source of correlated phase loss without assuming the exponential clock law. The symbols ${q_{\mathrm{force}}},{q_{\rm ref}}$ now denote eigenvalues of the full $F$.

### Impossibility of exact return on a band

Assume ${J_{\mathrm{spec}}}$ is positive almost everywhere on a nonempty open interval and $f_{\rm control}$ is integrable and compactly supported. Vacuum return with no distinguishable branch displacements for at least two different charges requires ${d_{\mathrm{noise}}}=0$. Positivity makes $\widetilde f_{\rm control}$ vanish almost everywhere on that band and continuity extends this to every point there. The Fourier transform of a compactly supported integrable function is entire by differentiation under the integral. The identity theorem then forces $\widetilde f_{\rm control}=0$ everywhere and $f_{\rm control}=0$ almost everywhere.

> Exact return after one period in section 05 relies on isolated frequencies. This obstruction concerns a common linear force, distinct charges and exact displacement closure. It leaves approximate instruments and other measurement mechanisms available.

## 15  A calibrated continuum readout

Use dimensionless time in inverse form-factor units. Take the smooth spectrum ${J_{\mathrm{spec}}}(\omega)={C_{\mathrm{spec}}}\omega^5 e^{-\omega^2}$ with ${C_{\mathrm{spec}}}>0$ and pulse $f_{\rm pulse}(t)=A_{\mathrm{pulse}} e^{-t^2/(2{T_{\mathrm{pulse}}}^2)}$ from the infinite past to the infinite future. Both detector profiles coincide in this idealization. We assume the finite direct $Z_{\rm source}Z_{\rm pointer}$ term has been set to zero by matching. This calibration is model dependent.

The pulse autocorrelation is $A_{\mathrm{pulse}}^2\sqrt{\pi}{T_{\mathrm{pulse}}} e^{-{s_{\rm lag}}^2/(4{T_{\mathrm{pulse}}}^2)}$. Five differentiations of the half-line Gaussian cosine transform give

$$
\int_0^\infty \omega^5 e^{-\omega^2}\sin(\omega {s_{\rm lag}})d\omega
=\tfrac{\sqrt\pi}{2} e^{-{s_{\rm lag}}^2/4}
\left(\tfrac{{s_{\rm lag}}^5}{32}-\tfrac{5{s_{\rm lag}}^3}{8}+\tfrac{15{s_{\rm lag}}}{8}\right).
$$

With ${p_{\mathrm{width}}}={T_{\mathrm{pulse}}}^2/(1+{T_{\mathrm{pulse}}}^2)$ and ${P_{\mathrm{width}}}({p_{\mathrm{width}}})=2{p_{\mathrm{width}}}^3-5{p_{\mathrm{width}}}^2+15{p_{\mathrm{width}}}/4$, integration yields

$$
{\Phi_{\rm pulse}}=\frac{\pi {C_{\mathrm{spec}}} A_{\mathrm{pulse}}^2 {T_{\mathrm{pulse}}}}{2} {P_{\mathrm{width}}}({p_{\mathrm{width}}}),\qquad
{d_{\mathrm{noise}}}=\frac{\pi {C_{\mathrm{spec}}} A_{\mathrm{pulse}}^2 {T_{\mathrm{pulse}}}^2}{(1+{T_{\mathrm{pulse}}}^2)^3},\qquad
A_{\mathrm{pulse}}^2=\frac{1}{4{C_{\mathrm{spec}}}{T_{\mathrm{pulse}}}{P_{\mathrm{width}}}({p_{\mathrm{width}}})} .
$$

The last equation chooses ${\Phi_{\rm pulse}}=\pi/8$ since ${P_{\mathrm{width}}}>0$ for $0<{p_{\mathrm{width}}}\leq1$. As $F^2=2I+2Z_{\rm source}Z_{\rm pointer}$, the desired angle is $\theta=2{\Phi_{\rm pulse}}=\pi/4$.

### The complete selective operation

For each noise angle define the diagonal entries of $K_s({\xi_{\rm noise}})$ for source $Z_{\rm source}={z_{\mathrm{sign}}}=\pm1$ by projection on the same pointer as in section 06,

$$
K_s({\xi_{\rm noise}};{z_{\mathrm{sign}}})=\tfrac12 e^{-\mathrm{i}{\xi_{\rm noise}} {z_{\mathrm{sign}}}}
\left(e^{\mathrm{i}(\theta {z_{\mathrm{sign}}}-{\xi_{\rm noise}})}+\mathrm{i}s\,e^{-\mathrm{i}(\theta {z_{\mathrm{sign}}}-{\xi_{\rm noise}})}\right).
$$

Integrate $K_s({\xi_{\rm noise}}){\rho_{\rm state}} K_s^\dagger({\xi_{\rm noise}})$ against the Gaussian of variance $2{d_{\mathrm{noise}}}$. Its trace gives the outcome probability. Divide by that trace for the conditional state. The sum over both labels preserves trace at each angle. For an eigenstate the probability of the wrong label is $(1-e^{-4{d_{\mathrm{noise}}}})/2$. The prefactor $e^{-\mathrm{i}{\xi_{\rm noise}} {z_{\mathrm{sign}}}}$ matters for disturbance even though it cancels in the probabilities.

## 16  Accuracy, disturbance and work

Put ${\epsilon_{\mathrm{error}}}=(1-e^{-4{d_{\mathrm{noise}}}})/2$ and ${c_{\mathrm{phase}}}=(1-e^{-16{d_{\mathrm{noise}}}})/4$. At the calibrated angle, the integrated instrument has the exact entries

$$
(\mathcal I_s{\rho_{\rm state}})_{z_{\rm sign}z_{\rm sign}}=\frac{1+s{z_{\mathrm{sign}}}(1-2{\epsilon_{\mathrm{error}}})}2\,{\rho_{\rm state}}_{z_{\rm sign}z_{\rm sign}},\qquad
(\mathcal I_s{\rho_{\rm state}})_{+-}=\mathrm{i}s {c_{\mathrm{phase}}}\,{\rho_{\rm state}}_{+-}.
$$

For example, the plus off-diagonal multiplier before averaging is $-e^{-2\mathrm{i}{\xi_{\rm noise}}}\sin(2{\xi_{\rm noise}})/2$. Summing outcomes removes all off-diagonals. The selective maps approach the ideal projectors even on states entangled with a reference. Indeed for a positive block density the trace norm of its off-diagonal block is at most $\sqrt{p_{{\rm in},+}p_{{\rm in},-}}\leq1/2$ for source populations $p_{{\rm in},\pm}$. For each label the diagonal error has trace norm ${\epsilon_{\mathrm{error}}}$ and the off-diagonal error at most ${c_{\mathrm{phase}}}$. The trace distance between the full labeled outputs is bounded by ${\epsilon_{\mathrm{error}}}+{c_{\mathrm{phase}}}$.

![Readout error and outgoing radiation decrease together as pulse width grows](figures/pulse.png)

*Figure 7. Example 23. At ${C_{\mathrm{spec}}}=1$ the vertical scale is logarithmic. The two dimensionless numerical scales represent a probability and an energy in form-factor units. At ${T_{\mathrm{pulse}}}=8$ the label error is about 0.00006068.*

For an initial $X_{\rm pointer}=+1$ pointer uncorrelated with the source, $\langle F^2\rangle=2$. The final field energy is $2\int\omega {J_{\mathrm{spec}}}|\widetilde f_{\rm pulse}|^2d\omega=15\sqrt{\pi}{d_{\mathrm{noise}}}/(4\sqrt{1+{T_{\mathrm{pulse}}}^2})$. The free qubits are degenerate and the coupling vanishes asymptotically. Thus the mean work $\int\langle\partial_t H_{\rm energy}\rangle dt$ equals this radiation energy.

Since ${P_{\mathrm{width}}}(1)=3/4$, $A_{\mathrm{pulse}}^2\sim1/(3{C_{\mathrm{spec}}}{T_{\mathrm{pulse}}})$ and ${d_{\mathrm{noise}}}\sim\pi/(3{T_{\mathrm{pulse}}}^5)$. This gives the error and energy laws of section 01. They omit the costs of preparing, storing and resetting a record. A small physical ${C_{\mathrm{spec}}}$ can demand a prohibitively long pulse for a bounded control.

## 17  How robust is the proposed measurement?

### Three failure modes

**A mistuned phase.** Leaving $\theta$ arbitrary gives eigenstate error $(1-e^{-4{d_{\mathrm{noise}}}}\sin 2\theta)/2$ for the chosen labels. If an unmodeled direct coupling adds ${\delta_{\mathrm{angle}}}$ to $\pi/4$, the limiting error can be $\sin^2{\delta_{\mathrm{angle}}}$ even as radiation disappears. The near-perfect answer requires phase calibration.

**Unequal spatial profiles.** Source and pointer can then drive different combinations of modes. Section 11 gives one explicit test of the covariance. A nonzero separation prevents using one shared scalar kernel without further justification. The coherent cross phase must also be recomputed from the response. No instantaneous remote gate is implied.

**Finite time and imperfect control.** A Gaussian has infinite tails. For fixed ${T_{\mathrm{pulse}}}$ and the stated integrable ${J_{\mathrm{spec}}}$, truncation to $[-{m_{\mathrm{window}}}{T_{\mathrm{pulse}}},{m_{\mathrm{window}}}{T_{\mathrm{pulse}}}]$ converges as ${m_{\mathrm{window}}}\to\infty$. The Fourier error is bounded by the omitted $L^1$ norm of the envelope. In the phase integral $|\sin|\leq1$ bounds the change by $\|{J_{\mathrm{spec}}}\|_1$ times the omitted norm times the sum of full and truncated envelope norms. Uniform control for increasing ${T_{\mathrm{pulse}}}$ requires increasing the truncation window accordingly.

### Why a phase alone is ambiguous

A direct $Z_{\rm source}Z_{\rm pointer}$ Hamiltonian could reproduce the coherent gate. Classical correlated phases could reproduce the dephasing. To attribute the combined readout to gravitons would require independently constraining alternative interactions, response profiles, environmental noise and the energy transferred. The numerical examples are consistency tests, with no claimed detection of a graviton.

### What is still a postulate?

The global state at a perfect readout can be $a_{\rm plus}|+,+,r_+\rangle+a_{\rm minus}|-,-,r_-\rangle$ in the source, pointer and record basis. Unitary dynamics preserves both amplitudes. Conditioning on a result and assigning its Born probability are operational rules. A claim that one particular outcome becomes uniquely real requires an additional interpretation or dynamics. We do not insert a branch-dependent classical metric jump into the quantum equations.

## 18  A larger class of stable interactions

A linear field coupling is restrictive. Here is an extension that allows arbitrarily high polynomial degree and noncommuting matter observables. The price is a stabilizing interaction. The pointer solution in sections 05 and 15 uses the linear limit.

### A construction by quadratic forms

Let $H_{\rm base}$ be the Hamiltonian of section 03 with lower bound ${b_{\mathrm{bound}}}$. One can also start with a given lower-bounded self-adjoint matter Hamiltonian on a separable space and bounded $F_j$. The same estimates hold with $H_{\rm field}$ dominated by the shifted free sum. They give the same form domain as that sum. This permits an interacting matter theory whenever such an input exists.

Take any symmetric energy polynomial ${W_{\mathrm{poly}}}$ in finitely many smeared creation and annihilation operators with bounded matter coefficients. Define it on finite particle vectors with arbitrary matter vectors. Include both orders related by adjunction. This dense domain makes ${W_{\mathrm{poly}}}$ closable by symmetry. Write ${L_{\mathrm{closed}}}=\overline {W_{\mathrm{poly}}}$. For a chosen inverse energy ${\eta_{\mathrm{stable}}}>0$ set

$$
\begin{aligned}
q_{\rm stable}[\psi]&=q_0[\psi]+\operatorname{Re}\langle\psi,{L_{\mathrm{closed}}}\psi\rangle+{\eta_{\mathrm{stable}}}\|{L_{\mathrm{closed}}}\psi\|^2,\\
\operatorname{Dom}(q_{\rm stable})&=\operatorname{Dom}((H_{\rm base}-{b_{\mathrm{bound}}})^{1/2})\cap \operatorname{Dom}({L_{\mathrm{closed}}}),\\
q_{\rm stable}[\psi]&=q_0[\psi]+{\eta_{\mathrm{stable}}}\|({L_{\mathrm{closed}}}+1/(2{\eta_{\mathrm{stable}}}))\psi\|^2-\|\psi\|^2/(4{\eta_{\mathrm{stable}}}).
\end{aligned}
$$

Here $q_0$ denotes the form of $H_{\rm base}$. The intersection contains a dense span of finite particle vectors with bounded momentum support and matter in the free matter form domain. The shifted form norm is equivalent to the sum of the two graph norms. A Cauchy sequence has the same Hilbert space limit in both closed graphs. Thus the form is closed and bounded below by ${b_{\mathrm{bound}}}-1/(4{\eta_{\mathrm{stable}}})$. The representation theorem [Q5] gives a unique associated self-adjoint Hamiltonian.

### What this permits

A cubic mode interaction can now exchange quanta between frequencies, stabilized by a term of degree six. More generally, each of a finite list of symmetric polynomials can be stabilized separately. Parity is conserved if all matter coefficients and the free dynamics preserve fermion parity. Gravitational self-interactions require additional symmetry tests.

> The stabilizer changes the physics. Its coefficient is a new input and the bound deteriorates as it tends to zero. This establishes stable dynamics for a broad specified class. It does not show that the polynomial is the Einstein vertex, that gravitational constraints close or that a local continuum limit exists.

## 19  A definite record as an extra dynamical law

The following alternative to pure unitary storage makes the cost of a single outcome precise. It shares the idea of stochastic reduction with [Q6] but acts on a specified memory in laboratory proper time. Neither the rate nor the preferred record observable follows from Einstein gravity.

### One explicit hypothesis

After the copy, isolate the memory for a holding time ${\tau_{\mathrm{hold}}}$. In the interaction picture let its orthogonal record projections $P_s$ sum to identity. At a Poisson event of constant rate ${\lambda_{\mathrm{jump}}}$, select a label with weight $\operatorname{tr}(P_s{\rho_{\rm state}})$ and replace the full state by $P_s{\rho_{\rm state}} P_s/\operatorname{tr}(P_s{\rho_{\rm state}})$. The first event produces one actual record by postulate. Further events repeat it. There need be no event during a finite hold.

Writing $\mathcal D_{\rm record}{\rho_{\rm state}}=\sum_s P_s{\rho_{\rm state}} P_s$ gives $\mathcal D_{\rm record}^2=\mathcal D_{\rm record}$. The ensemble law follows by separating zero events from one or more,

$$
{\rho_{\rm state}}({\tau_{\mathrm{hold}}})={r_{\mathrm{keep}}}{\rho_{\rm state}}(0)+(1-{r_{\mathrm{keep}}})\mathcal D_{\rm record}{\rho_{\rm state}}(0),\qquad {r_{\mathrm{keep}}}=e^{-{\lambda_{\mathrm{jump}}}{\tau_{\mathrm{hold}}}}.
$$

This channel is completely positive and trace preserving. A discarded event cannot change a separate spectator's reduced state because the projections act on the memory. When they commute with every spectral projection of the holding Hamiltonian, the ensemble energy distribution is unchanged. Individual conditional energies can differ. In the ideal degenerate vacuum protocol both alternatives have identical bare energy.

### A test using the same apparatus as example 18

Let ${U_{\rm record}}$ include the ideal interaction and copy. Before anyone reads the memory, undo all known dynamics including ${U_{\rm record}}$. For pure input $\psi$ the amplitude to recover it through projection $s$ is $\langle\psi|{U_{\rm record}}^\dagger P_s {U_{\rm record}}|\psi\rangle=p_s$. The return probability is therefore

$$
P_{\rm return}={r_{\mathrm{keep}}}+(1-{r_{\mathrm{keep}}})(p_+^2+p_-^2)
=1-2(1-{r_{\mathrm{keep}}})p_+(1-p_+).
$$

For the sharp setting in example 18, $p_+=0.8$. Perfect reversal returns the input with certainty under the unitary hypothesis and with probability 0.68 after a certain event. Ordinary leakage into an uncontrolled memory can give the same deficit. The test requires control of every copy.

**Scope.** A stochastic law supplies definite records at events by assumption. It does not derive the Born weights, specify a universal activation mechanism or give a covariant collapse theory. It is a competing hypothesis for this apparatus.

## 20  Reproduction and numerical error

The seven independent folders [P2] each contain Python, C, Rust, Wolfram Language, Maple and MATLAB implementations. They emit two integer keys and five real values per row. The graphs use their own recorded Python samples. No program fits data to another language. Cases are indexed from zero.

| Example | Grid | Independent test |
|---|---|---|
| 17. Mode | ${t_{\mathrm{mode}}}=k\pi/16$, 33 | Integrate the rotating force and the ordered commutator. |
| 18. Instrument | $g_{\rm pointer}=k/128$, 33 | Project complex pointer amplitudes and check completeness. |
| 19. Memory | ${x_{\mathrm{time}}}=k/10$, 41 | Differentiate the exponent and integrate selected spectra. |
| 20. Exchange | ${t_{\mathrm{mode}}}=k/4$, 25 | Diagonalize 32 and 40 levels and exponentiate the two-level comparison. |
| 21. Separation | ${x_{\mathrm{sep}}}=k\pi/8$, 33 | Contract the TT projector and integrate over direction. |
| 22. Cutoff | ${\Lambda_{\mathrm{cut}}}=k/4$, 33 | Integrate the unsubtracted response and both exponents. |
| 23. Pulse | ${T_{\mathrm{pulse}}}=1/2+k/4$, 31 | Integrate phase, noise and work. Check both selective maps at three widths. |

**Verification.** The 42 programs produced 1,374 rows with 6,870 checked numerical values. The largest absolute discrepancy was about $4.94\times10^{-13}$ at the cutoff calculation, below the absolute tolerance $10^{-10}$. The 60-digit reference is a separate calculation. We do not claim 60-digit accuracy for double-precision outputs. The two Maple interfaces agreed byte for byte. Differences near zero, including a covariance eigenvalue near $-2\times10^{-16}$, are roundoff.

For the noncommuting system, Python, C, Rust and Maple use short Taylor steps. Wolfram Language and MATLAB use matrix exponentials. The two high-precision chains agree within $10^{-23}$ at all sampled times. This observed difference and the rigorous norm bound of section 10 have distinct meanings.

**What a rerun can check.** The archive includes manuscripts, standalone LaTeX, vector graphics, raster previews, executable sources, numerical tables, comparison tools and a hash manifest. The comparison cannot test a real detector, the ultraviolet behavior of nonlinear gravity or the meaning of an individual outcome.

## 21  Sources for gravity and the detector

**Research record, 31 December 2026.** OpenAI Codex prepared the proposed combination, calculations, software and two expositions for this repository. The calculations have no independent peer review. No claim of priority or empirical verification is made. The analytic pulse protocol is a constructed example of the Hamiltonian in section 03.

**[P1] Previous study of a physical scalar clock.** Fixed repository revision. The earlier calculation preserved the local mean stress by a symmetry of an equal-mass doublet. The present choice changes the degrees of freedom, time standard and state dynamics. The earlier cosmological numbers are not predictions of this detector.

**[P2] Computational examples and source record.** Links on the main branch to individual program folders, derivations, verification and the provenance record for this edition. The downloadable archive fixes the inputs and results.

### Einstein gravity and effective theories

**[G1] J. F. Donoghue.** *General relativity as an effective field theory: The leading quantum corrections* (1994). Framework for low-energy quantum predictions in gravity. No numerical potential coefficient from that work is used here.

**[G2] Z. Bern and collaborators.** *Evanescent Effects Can Alter Ultraviolet Divergences in Quantum Gravity without Physical Consequences* (2015). Two-loop four-graviton calculation and curvature-cubed counterterm. The distinction between a regulator-dependent divergence and an observable is important.

**[G3] W. Donnelly and S. B. Giddings.** *Observables, gravitational dressing, and obstructions to locality and subsystems* (2016). Relational interpretation and limitations of matter subsystems in gravity.

### Linearized tidal measurements

**[G4] T. R. Perche, B. Ragula and E. Martín-Martínez.** *Harvesting entanglement from the gravitational vacuum* (2022 preprint), especially the polarization sum in equation 46, the TT curvature and the quadrupole interaction. Our protocol uses a different readout.

**[G5] M. Parikh, F. Wilczek and G. Zahariade.** *Signatures of the Quantization of Gravity at Gravitational Wave Detectors* (2020 preprint). A detector-based treatment of fluctuations of the quantized weak gravitational field.

## 22  Sources for dynamics and measurement

**[Q1] M. Falconi.** *Self-Adjointness criterion for operators in Fock spaces* (2014 preprint). Context for self-adjointness of particle and field Hamiltonians. Section 03 uses a direct relative bound for the simpler finite-matter, linear-coupling case.

**[Q2] D. J. Wineland and collaborators.** *Quantum information processing with trapped ions* (2002 preprint, revised 2003). Spin-dependent forces and geometric phase operations. The common oscillator mechanism predates the present gravitational interpretation.

**[Q3] M. Ozawa.** *Realization of Measurement and the Standard Quantum Limit* (2015 preprint). Indirect measurement models and the importance of the post-measurement state. We derive the specific two-outcome instrument by projection.

**[Q4] P. Nacke, F. Otterpohl, M. Thorwart and P. Nalbach.** *Dephasing and pseudo-coherent quantum dynamics in super-Ohmic environments* (2023). Related behavior for super-Ohmic dephasing. The tidal spectrum and all displayed numerical rates are evaluated here.

**[Q5] Z. Sebestyén and Z. Tarcsay.** *Basic representation theorems of forms* (2025 preprint). Closed nonnegative forms and their positive self-adjoint representatives. Section 18 first adds a scalar shift.

**[Q6] G. C. Ghirardi, A. Rimini and T. Weber.** *Unified dynamics for microscopic and macroscopic systems* (1986). Precedent for stochastic reduction. Our record projections differ from their spatial localization law.

### What would change the conclusions?

| Proposed extension | Evidence still needed |
|---|---|
| Nonlinear quantum gravity | A regulator-independent definition or matched ultraviolet theory, control of gravitational constraints and a demonstrated Einstein limit. |
| Interacting continuum matter | Renormalized composite couplings, physical state space and a stability and causality analysis beyond bounded matter operators. |
| An autonomous detector | Include switching, memory reset, support forces and their gravitational effects in the dynamics. Establish the control assumptions with measured parameters. |
| A unique physical outcome | Explain when and why the event law of section 19 applies, and distinguish its effects from ordinary uncontrolled decoherence. |

The detector signal and disturbance follow from one coupling. The event law and high-energy stabilizers are additional hypotheses with independent physical consequences.

[P1]: https://github.com/once-ere/gemini-nogo/tree/7022a93b203b4a69050ae248308a7f6f10a18298
[P2]: https://github.com/once-ere/gemini-nogo/blob/main/examples/TIDAL.md
[G1]: https://arxiv.org/abs/gr-qc/9405057
[G2]: https://arxiv.org/abs/1507.06118
[G3]: https://arxiv.org/abs/1607.01025
[G4]: https://arxiv.org/abs/2210.14921
[G5]: https://arxiv.org/abs/2010.08208
[Q1]: https://arxiv.org/abs/1405.6570
[Q2]: https://arxiv.org/abs/quant-ph/0212079
[Q3]: https://arxiv.org/abs/1505.01083
[Q4]: https://arxiv.org/abs/2303.18213
[Q5]: https://arxiv.org/abs/2505.09588
[Q6]: https://doi.org/10.1103/PhysRevD.34.470
