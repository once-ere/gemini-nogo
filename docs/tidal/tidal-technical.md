# Reading a quantum tide

**A 3+1 model of a source, a gravitational field and a measuring device.** A quantum system changes the gravitational field. A second quantum system responds to the change. When the field returns to its original state, can the second system retain a faithful record of the first? We construct such a measurement for one radiative mode, prove why exact return fails on a frequency band and derive a controlled alternative.

> **Principal result.** With a specified extended quadrupole coupling to a continuum of quantized tidal modes, a family of smooth pulses approaches a projective readout. In the chosen units the error falls as $2\pi/(3T^5)$ and the energy left in the field as $5\pi^{3/2}/(4T^6)$. Both estimates assume a calibrated coherent phase and a pulse of width $T$.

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
E_{ij}=R_{0i0j}=-\tfrac12\partial_t^2 h^{\rm TT}_{ij},\qquad
\ddot X^i=-E^i{}_jX^j .
$$

For a freely falling laboratory the leading term of the Fermi metric is $g_{00}=-1-E_{ij}X^iX^j+\cdots$. Expanding the massive particle action gives a tidal potential $mE_{ij}X^iX^j/2$. Summing over constituents about the center of mass gives

$$
H_{\rm tide}=\tfrac12 E_{ij}\mathcal Q^{ij},\qquad
\mathcal Q^{ij}=\int d^3X\,\rho_m(\mathbf X)
\left(X^i X^j-\delta^{ij}|\mathbf X|^2/3\right).
$$

Trace subtraction is harmless in the vacuum TT sector. Replace the mass quadrupole by its matrix elements in localized states. A finite spatial response smears the curvature. This approximation requires slow internal motion, weak fields and a justified multipole expansion over the active wavelengths [G4], [G5].

### The observable and its limits

The linearized Riemann tensor on flat space is invariant under $h_{ab}\mapsto h_{ab}+\partial_a\xi_b+\partial_b\xi_a$. Substitution cancels commuting third derivatives. A frame reading of this tensor has a concrete meaning. A bare metric component at a named coordinate point need not have that meaning in nonlinear gravity [G3].

**Physical assumption.** Direct static interactions, supports and pre-existing backgrounds must be included in a matched matter Hamiltonian or independently controlled. The numerical model isolates the radiative coupling and sets residual direct interactions to zero. An observed two-body phase would not, by itself, isolate radiation or even establish a quantum gravitational origin.

## 03  A Hamiltonian with a precise domain

For $\omega=|\mathbf k|$ use a one-graviton space of square-integrable amplitudes over $\mathbb R^3$ with two polarizations. Let $H_g=d\Gamma(\omega)$ on its bosonic Fock space and let $a(f)$ satisfy the usual bosonic commutation relations. In a finite matter and detector space put

$$
H=H_m\otimes I+I\otimes H_g+\sum_{j=1}^p F_j\otimes\varphi(f_j),
\qquad \varphi(f)=a(f)+a^\dagger(f).
$$

Here $H_m,F_j$ are arbitrary Hermitian matrices. No mutual commutation is assumed. Require both $f_j$ and $f_j/\sqrt{\omega}$ to be square integrable. Spatial profiles, polarization contractions, gravitational coupling and translation phases belong in $f_j$. The density $J(\nu)=\sum_\lambda\int d^3k\,|f_\lambda(\mathbf k)|^2\delta(\nu-\omega)$ fixes our spectral convention.

### Existence without a graviton count cutoff

For a vector $\Psi$ in the free energy domain, Cauchy–Schwarz in momentum with weights $\omega$ gives

$$
\|a(f)\Psi\|\leq\|f/\sqrt\omega\|\,\|H_g^{1/2}\Psi\|,\qquad
\|a^\dagger(f)\Psi\|^2=\|a(f)\Psi\|^2+\|f\|^2\|\Psi\|^2 .
$$

Tensor identities are suppressed. Using $\sqrt{x}\leq\epsilon x+1/(4\epsilon)$ shows infinitesimal operator boundedness relative to $H_g$. Kato–Rellich gives self-adjointness on $D(H_g)$. The corresponding quadratic form estimate, bounding the interaction by $\epsilon\langle H_g\rangle+C_\epsilon\|\Psi\|^2$, gives a lower bound. Compare the wider class in [Q1].

Thus the fixed Hamiltonian has unitary evolution, conserved total energy for finite-energy states and no assumption of a preferred number of gravitons. For time-dependent controls we use explicit propagators or piecewise constant products. Energy supplied by controls is counted separately. This proof concerns extended sources with finite response. It cannot justify removing the spatial form factor.

## 04  One particle, a field and a pointer

Let $A$ label the source and $B$ the pointer. Each has two levels, eigenstates of $Z$ with eigenvalues $\pm1$. These must differ in their tidal response. Degenerate internal flavors with identical stress in [P1] would give no such distinction. We use distinct quadrupole shapes and idealize their free energies as degenerate during readout.

### The fermionic realization

In first quantization an internal observable is a two by two Hermitian matrix $M$. In a localized pair of orthonormal fermion modes write

$$
\widehat M=\sum_{ij}M_{ij}c_i^\dagger c_j,\qquad
\widehat M c_k^\dagger|0\rangle=\sum_i M_{ik} c_i^\dagger|0\rangle .
$$

The identity follows from $\{c_j,c_k^\dagger\}=\delta_{jk}$. With two disjoint mode pairs and one fermion in each, the even bilinears commute across the pairs. Fix creation order $A$ before $B$. The sector realizes two distinguishable encoded qubits with Pauli matrices $X,Y,Z$. The full finite fermionic algebra also permits hopping, density interactions and parity-preserving pairing. Some terms take states out of this encoding.

### Select one normal mode

Take a single oscillator of angular frequency $\omega_0$ and absorb $\omega_0$ into the energy unit. Time now means $\omega_0 t_{\rm physical}$. During the pulse the dimensionless Hamiltonian and collective force are

$$
H=b^\dagger b+F(b+b^\dagger),\qquad
F=g_A Z_A+g_B Z_B,\qquad [b,b^\dagger]=1.
$$

Take real couplings, as for a standing mode. We subtract the zero-point energy. In a force eigensector $f$, completion of the square gives $H_f=(b^\dagger+f)(b+f)-f^2$. Hence the spectrum is bounded below. Conditional oscillator trajectories generate a relative phase by an established mechanism also used in trapped-ion control [Q2].

> This is an exact normal-mode model. Isolating a single gravitational mode in a real apparatus is a separate physical assumption. It does not describe communication between spacelike laboratories.

## 05  A record survives the return of the field

Let $D(\alpha)=\exp(\alpha b^\dagger-\bar\alpha b)$. Completing the square, rotating the displacement and using the Weyl product gives

$$
e^{-itH_f}=e^{if^2(t-\sin t)}D\!\left(f(e^{-it}-1)\right)e^{-it b^\dagger b}.
$$

At $2\pi$ both oscillator factors become identity on every number state. The remaining matter unitary, up to a scalar phase, is

$$
U_{AB}=e^{i\theta Z_AZ_B},\qquad \theta=4\pi g_Ag_B.
$$

For $g_A=g_B=1/4$ this gives $\theta=\pi/4$. Any initial field state returns after a period. The interaction has left a controlled phase on the matter.

![A closed orbit of the mode and the rising signal left on the pointer](figures/mode.png)

*Figure 1. Example 17. A source in $Z_A=+1$, pointer in $X_B=+1$ and field vacuum. Left, the displacement of the $f=1/2$ branch in the complex plane. Right, the dashed mean graviton count returns to zero as the solid pointer signal reaches one.*

The two pointer components experience forces $1/2$ and 0. The first has amplitude $\alpha=(e^{-it}-1)/2$. Averaging their occupation gives $n=|\alpha|^2/2=(1-\cos t)/4$. Interaction energy is $\operatorname{Re}\alpha/2=-n$. Their sum stays zero, including at half a period when $n=1/2$.

The overlap with vacuum is $V=e^{-n}$. In the $-Y_B$ readout the mean signal is $V\sin[(t-\sin t)/4]$. At $t=\pi$ it equals 0.428882. At return it equals one.

**Switching.** In this preparation the interaction expectation is zero at both boundaries, so sudden coupling changes cost zero mean work there. That statement does not bound fluctuations, preparation costs or the work of a realistic controller.

## 06  A measurement instrument for gravity

Prepare $B$ in $|+x\rangle$ and measure $-Y_B$ with labels $s=\pm1$ after one orbit. Project the joint state on the corresponding eigenvectors. The operator on $A$ for each result and its positive effect are

$$
K_s=\frac{1+is}{2}(\cos\theta\,I+s\sin\theta\,Z_A),\qquad
E_s=K_s^\dagger K_s=\tfrac12(I+s\,m Z_A),\quad m=\sin 2\theta .
$$

The effects sum to identity. For initial density $\rho$, $p_s=\operatorname{tr}(\rho E_s)$ and the conditional state is $K_s\rho K_s^\dagger/p_s$ when $p_s>0$. This gives a quantum instrument in the sense of indirect measurement theory [Q3]. At $\theta=\pi/4$ it is projective in $Z_A$ up to phases. A second ideal reading of that eigenstate repeats the answer.

![Increasing measurement strength decreases the remaining source coherence](figures/instrument.png)

*Figure 2. Example 18. Hold $g_A=1/4$ and vary $g_B$. The solid curve measures the readout strength. The dashed curve shows the ratio of final to initial coherence after discarding the record.*

Write $z=\langle Z_A\rangle$. For the plus result $p_+=(1+m z)/2$ and $z_+=(z+m)/(1+m z)$. Summing the two conditional maps multiplies off-diagonals by $\cos2\theta$. For $0\leq\theta\leq\pi/4$ the retained fraction $v$ satisfies $m^2+v^2=1$.

**Worked reading.** Start with real amplitudes $\sqrt{0.8},\sqrt{0.2}$, giving $z=0.6$ and $\langle X_A\rangle=0.8$. With $g_B=1/8$, the plus result has probability 0.712132. Its posterior polarization is 0.917742. Discarding the record leaves $\langle X_A\rangle=0.565685$. The conditional and unconditioned states answer different questions.

## 07  Accounts for records and interactions

### A record is another physical system

Couple the pointer after the pulse to a memory initially in $|0\rangle_R$. For the two orthogonal pointer states choose a controlled operation $|s\rangle_B|0\rangle_R\mapsto |s\rangle_B|r_s\rangle_R$. If the record states are orthogonal, a later reader can distinguish them perfectly. Overlap $\langle r_-|r_+\rangle$ multiplies the corresponding off-diagonal block of the reduced pointer.

For an ideal record use $H_{\rm copy}=\Omega P_-^B\otimes X_R$ for duration $\pi/(2\Omega)$, where $P_-^B$ selects the minus outcome. The extra phase on the flipped branch is known. Degenerate free memory and pointer energies allow a copy with zero change in their bare energy. Switching and resetting real memories require separate accounting. Copying distinguishable records does not clone an arbitrary superposition.

Tracing out the pointer and memory yields the nonselective channel of section 06. Conditioning on a recorded label yields its selective map. The closed unitary itself produces correlations among alternatives. It supplies neither a stochastic choice of a unique outcome nor a derivation of the Born rule.

### Why the previous quantum modification must change

Let a single state-independent channel $\mathcal C$ on a finite system conserve the mean of **every** Hermitian Hamiltonian for **every** input state without including a reservoir. Then

$$
\operatorname{tr}\!\left[H(\mathcal C(\rho)-\rho)\right]=0
\quad\hbox{for every Hermitian }H .
$$

Taking $H=\mathcal C(\rho)-\rho$ forces the squared Hilbert–Schmidt norm of the difference to vanish. Thus $\mathcal C$ is the identity. For a fixed generator $-\gamma[Q,[Q,\rho]]$ the extra power is $-\gamma\langle[Q,[Q,H]]\rangle$. In the charge basis this double commutator multiplies $H_{ij}$ by $(q_i-q_j)^2$.

> A universal, isolated dephasing rule cannot retain that conservation demand. With an explicit field, the reduced map can depend on the Hamiltonian and the matter can exchange energy. Only the closed time-independent total Hamiltonian has to conserve its expectation.

## 08  A continuum can restore contrast

For a fixed matter operator $F$ commuting with the free matter Hamiltonian, turn the linear force on at zero and off at time $t$. Start with the field vacuum. The difference between coherent displacements of branches $f,f'$ gives a visibility factor $\exp[-(f-f')^2\chi(t)]$ with

$$
\chi(t)=\int_0^\infty J(\omega)\frac{1-\cos\omega t}{\omega^2}\,d\omega .
$$

The power $\omega^5$ for a tidal spectrum comes from the three-dimensional mode measure, two time derivatives of the metric in each amplitude and vacuum normalization, as detailed in section 11. Choose an exponential spatial response in frequency units with $J(\omega)=(\ln2/6)\omega^5e^{-\omega}$. The factor sets the asymptotic contrast for a unit charge difference. With $x$ the time in inverse cutoff units,

$$
\chi(x)=\ln2\left[1-\operatorname{Re}(1-ix)^{-4}\right].
$$

![The tidal contrast drops past its limiting value and then recovers, unlike a constant decay rate](figures/memory.png)

*Figure 3. Example 19. A unit force difference gives the solid line. The dashed comparison $2^{-x}$ uses an independently chosen constant rate. The two models have different initial slopes and different long-time behavior.*

The result follows by integrating $\omega^3e^{-(1-ix)\omega}$. Near the origin $\chi=10\ln2\,x^2+O(x^4)$. At $x=0.8$ the visibility is 0.396125 and the derivative of $\chi$ is negative. Later the visibility approaches $1/2$. Partial recovery can occur with a positive spectral density [Q4].

**Implication.** Each fixed-time reduced map is completely positive. On intervals where contrast recovers, a dephasing map from the earlier reduced state alone would have to amplify coherence above its earlier factor. A system-only divisible dephasing semigroup cannot implement this evolution. The earlier exponential law would require a further approximation or a different reservoir.

## 09  Allowing transitions and energy exchange

The general Hamiltonian of section 03 permits noncommuting couplings. Consider one matter excitation exchanging energy with a single mode. In oscillator units,

$$
H=b^\dagger b+1.2\,|e\rangle\langle e|+0.2\,X(b+b^\dagger).
$$

Start in $|e,0\rangle$. The interaction flips the matter and changes the graviton count by one. The reachable chain is $|e,0\rangle,|g,1\rangle,|e,2\rangle,\ldots$. Its diagonal entries are $n+1.2$ at even $n$ and $n$ at odd $n$. Adjacent entries are $0.2\sqrt{n+1}$.

Discarding the counter-rotating terms leaves only the first two states for this input. The resulting rotating-wave prediction is $P_g^{\rm RW}=0.8\sin^2(t/\sqrt{20})$. Keeping them tests the error of that simplification.

![Transition probability in the full and reduced models, alongside field and interaction energies](figures/exchange.png)

*Figure 4. Example 20. Left, the solid full-chain prediction falls below the dashed two-state calculation. Right, the solid field energy and dashed interaction energy together replace the energy lost by the matter. The latter need not be positive in general.*

At $t=6$ the ground probability is 0.700220 versus 0.758720 in the rotating-wave comparison. The matter and oscillator exchange energy. Conservation of the full Hamiltonian gives

$$
1.2P_g=\langle b^\dagger b\rangle+\langle H_{\rm int}\rangle .
$$

Numerically $1.2(0.7002196704)=0.7273769240+0.1128866805$ to rounding. The detector can lose energy without violating the conservation law. Discarding interaction energy would create an artificial deficit.

This sector includes arbitrarily many virtual transitions. It is an explicit repair of the energy accounting problem in a model with exchange. It does not reproduce the precise exponential loss postulated in the previous edition.

## 10  How much of the infinite chain is enough?

A numerical comparison between two truncations can miss a common error. Here the oscillator vacuum permits an independent analytic state-norm estimate. Put $g=0.2$ and truncate to $n=0,\ldots,N-1$. Write $\psi_N$ for the solution embedded by zero extension in the full space.

### Majorizing paths

In the interaction picture of the diagonal part, the link from $j$ to $j+1$ has modulus $g\sqrt{j+1}$. Take absolute values in the ordered Dyson integrals and add all paths, including those above the cutoff. The time-simplex factor is $t^l/l!$ at order $l$. The nonnegative comparison matrix is $g(b+b^\dagger)$. Acting on vacuum, its exponential gives

$$
|\langle n|\psi_N(t)\rangle|\leq
\langle n|e^{gt(b+b^\dagger)}|0\rangle
=e^{(gt)^2/2}\frac{(gt)^n}{\sqrt{n!}} .
$$

The exponential on the right bounds the absolute amplitudes. The last identity follows by ordering the creation operator to the left. The comparison series on vacuum converges for every finite $t$.

### Only the top link can leak

Duhamel's formula propagates the defect with the exact unitary. Only the omitted link at $N-1$ contributes, giving

$$
\|\psi(t)-\psi_N(t)\|
\leq g\sqrt N\int_0^t |\langle N-1|\psi_N(s)\rangle|\,ds
\leq e^{(gt)^2/2}\frac{(gt)^N}{\sqrt{N!}} .
$$

For $N=32$ and $0\leq t\leq6$ this is at most $1.370\times10^{-15}$. Twice this value bounds the error in the expectation of an operator of norm at most one, including the ground projector.

> **Limits of the estimate.** It controls truncation for this preparation and time range. It does not count floating-point or integrator error. The number operator is unbounded. For that observable the verification separately compares chains of length 32 and 40 using 60-digit arithmetic and checks the conserved energy.

## 11  Spatial separation in three dimensions

For a direction $\mathbf n$ let $P=I-\mathbf n\mathbf n^T$. The TT projector sends a symmetric quadrupole $D$ to $PDP-P\operatorname{tr}(PD)/2$ [G4]. Take identical parallel quadrupoles $D=\operatorname{diag}(1,-1,0)/\sqrt2$ separated along the third axis. Write $\mu=n_z$ and azimuth $\varphi$. The squared projected norm and its azimuthal average are

$$
W=\mu^2+\tfrac14(1-\mu^2)^2\cos^2(2\varphi),\qquad
w(\mu)=\frac{1+6\mu^2+\mu^4}{8},\qquad
\int_0^1 w\,d\mu=\frac25 .
$$

In the plane-wave expansion $h$ carries a factor proportional to $\sqrt G/\sqrt\omega$. Each curvature amplitude adds $\omega^2$. The three-dimensional density of modes adds $\omega^2d\omega$. For an isotropic response the resulting tidal density is $C\omega^5$ times squared spatial response. We absorb constants and quadrupole magnitudes in $C$.

Let $d$ be the separation and set $x=\omega d$. For a narrow frequency band, the normalized correlation is $B(x)=(5/2)\int_0^1 w(\mu)\cos(x\mu)d\mu$. The two eigenvalues of the correlation matrix are $1\pm B$. Both are nonnegative by the integral bound.

![The cross correlation changes sign, reversing which pair is better protected](figures/distance.png)

*Figure 5. Example 21. At one-packet visibility $1/2$, matching and opposite charge differences give $V_\pm=2^{-2(1\pm B)}$. Solid purple indicates matching and dashed green indicates opposite. Both approach $1/4$ after angular decorrelation.*

At zero separation the opposite pair is protected. At $x=\pi$ the correlation is approximately $-0.42961$, so matching visibility is 0.45351 versus 0.13781 for the opposite pair. A common phase across every region of space is therefore an additional assumption. This calculation tests correlations, without treating them as a retarded signaling amplitude.

## 12  Removing a cutoff is a physical test

Consider a point quadrupole with trial spectrum $J=C\omega^5$ through frequency $\Lambda$. This is a diagnostic extrapolation of the multipole law. A real source ceases to be pointlike. The norms of section 03 diverge as the cutoff is lifted.

### A response with three local subtractions

At positive Euclidean frequency $z$ define the oscillator response by integrating the free kernel $2\omega/(\omega^2+z^2)$. Polynomial division gives

$$
\frac{K_\Lambda(z)}{2C}
=\int_0^\Lambda\frac{\omega^6}{\omega^2+z^2}\,d\omega
=\frac{\Lambda^5}{5}-\frac{z^2\Lambda^3}{3}+z^4\Lambda
-z^5\arctan(\Lambda/z).
$$

Subtracting the first three terms leaves a limit $-\pi z^5/2$ for $z>0$. Even extension gives $-\pi |z|^5/2$. Local coefficients at orders zero, two and four in frequency still require matching. In particular a finite contact coupling between overlapping detectors could change the phase used for readout.

### An independent test using the lost contrast

For a real externally chosen envelope $f(t)$ write $\widetilde f(\omega)=\int f(t)e^{i\omega t}dt$. The vacuum exponent for a unit difference of force eigenvalues is $\chi=\tfrac12\int J|\widetilde f|^2d\omega$. For a square pulse, take the duration to infinity at fixed cutoff. The cosine term averages away, leaving $C\Lambda^4/4$.

For a Gaussian $f(t)=e^{-t^2/(2\sigma^2)}$ the exponent becomes

$$
\chi_\sigma=\frac{\pi C}{\sigma^4}
\left[1-e^{-y^2}(1+y^2+y^4/2)\right],\qquad y=\Lambda\sigma .
$$

At fixed positive width this tends to a finite value. It diverges when the width subsequently tends to zero with fixed peak amplitude and unbounded bandwidth.

> The local phase subtractions do not subtract the positive displacement norm. Smooth control improves one observable without defining the unsmeared point Hamiltonian. These two tests have distinct physical content.

## 13  What prevents a fundamental claim?

![At increasing bandwidth the sudden pulse exponent diverges while the smooth expression saturates](figures/cutoff.png)

*Figure 6. Example 22. Set $C=1/\pi$, $\sigma=z=1$. Both plots show the exponent of visibility loss with separate vertical scales. At cutoff 8, sudden switching gives 325.9493 and the smooth limit is essentially 1.*

### A second obstruction beyond detector size

The gravitational effective action in four dimensions has the schematic form [G1]

$$
S=\int d^4x\sqrt{-g}\left[
\frac{2R}{\kappa^2}+c_1R^2+c_2 R_{ab}R^{ab}
+c_3\kappa^2 R_{ab}{}^{cd} R_{cd}{}^{ef} R_{ef}{}^{ab}+\cdots\right]+S_m,
\qquad \kappa^2=32\pi G .
$$

A pure Einstein graph with $L$ loops, $I$ internal graviton lines and $V$ two-derivative vertices has superficial degree $4L-2I+2V=2+2L$. Symmetries and on-shell identities can cancel allowed terms. The two-loop curvature-cubed counterterm is an actual issue, with subtleties concerning evanescent operators [G2]. Detector subtractions in section 12 do not address graviton loops.

The cubic curvature term starts at cubic order in perturbations about Minkowski space. Changing its finite coefficient leaves the free TT propagator unchanged while changing higher interactions. Consequently the free-mode and leading tidal data here cannot determine that coefficient. This provides a specific underdetermination argument even with perfect numerical accuracy.

**Consequence.** The regulated Hamiltonian gives quantum gravitational dynamics in its stated weak-field sector. It does not select a unique short-distance theory, solve the nonlinear gravitational constraints nonperturbatively or fix every Wilson coefficient. Power counting cannot exclude a deeper completion. It does identify what an extrapolation of this calculation would still have to supply.

## 14  Can all the field modes return?

Let $F=Z_A+Z_B$ and suppose both systems couple to the same spatial profile with common real control $f(t)$. Work in the interaction picture of the field. The interaction at two times has a commutator proportional to $F^2$, which commutes with the entire interaction. The ordered exponential therefore terminates at second order in its Magnus exponent.

### Exact channel for a pulse

Each branch of charge $q$ acquires a displacement proportional to $-iq\widetilde f(\omega)$ times the coupling and a phase $q^2\Phi$. In the vacuum, tracing out the field gives

$$
\begin{aligned}
\rho'_{qq'}&=e^{i(q^2-q'^2)\Phi-(q-q')^2 d}\rho_{qq'},\\
d&=\tfrac12\int_0^\infty J(\omega)|\widetilde f(\omega)|^2\,d\omega,\\
\Phi&=\int_0^\infty ds\int_{\mathbb R}dt\, f(t)f(t-s)
\int_0^\infty J(\omega)\sin(\omega s)\,d\omega .
\end{aligned}
$$

The coherent factor is the unitary $e^{i\Phi F^2}$. The remaining channel averages $e^{-i\xi F}$ for a real Gaussian of variance $2d$. It is trace preserving and completely positive. This explains a source of correlated phase loss without assuming the exponential clock law. The symbols $q,q'$ now denote eigenvalues of the full $F$.

### Impossibility of exact return on a band

Assume $J$ is positive almost everywhere on a nonempty open interval and $f$ is integrable and compactly supported. Vacuum return with no distinguishable branch displacements for at least two different charges requires $d=0$. Positivity makes $\widetilde f$ vanish almost everywhere on that band and continuity extends this to every point there. The Fourier transform of a compactly supported integrable function is entire by differentiation under the integral. The identity theorem then forces $\widetilde f=0$ everywhere and $f=0$ almost everywhere.

> Exact return after one period in section 05 relies on isolated frequencies. This obstruction concerns a common linear force, distinct charges and exact displacement closure. It leaves approximate instruments and other measurement mechanisms available.

## 15  A calibrated continuum readout

Use dimensionless time in inverse form-factor units. Take the smooth spectrum $J(\omega)=C\omega^5 e^{-\omega^2}$ with $C>0$ and pulse $f_T(t)=A_T e^{-t^2/(2T^2)}$ from the infinite past to the infinite future. Both detector profiles coincide in this idealization. We assume the finite direct $Z_AZ_B$ term has been set to zero by matching. This calibration is model dependent.

The pulse autocorrelation is $A_T^2\sqrt{\pi}T e^{-s^2/(4T^2)}$. Five differentiations of the half-line Gaussian cosine transform give

$$
\int_0^\infty \omega^5 e^{-\omega^2}\sin(\omega s)d\omega
=\tfrac{\sqrt\pi}{2} e^{-s^2/4}
\left(\tfrac{s^5}{32}-\tfrac{5s^3}{8}+\tfrac{15s}{8}\right).
$$

With $p=T^2/(1+T^2)$ and $P(p)=2p^3-5p^2+15p/4$, integration yields

$$
\Phi=\frac{\pi C A_T^2 T}{2} P(p),\qquad
d=\frac{\pi C A_T^2 T^2}{(1+T^2)^3},\qquad
A_T^2=\frac{1}{4CTP(p)} .
$$

The last equation chooses $\Phi=\pi/8$ since $P>0$ for $0<p\leq1$. As $F^2=2I+2Z_AZ_B$, the desired angle is $\theta=2\Phi=\pi/4$.

### The complete selective operation

For each noise angle define the diagonal entries of $K_s(\xi)$ for source $Z_A=z=\pm1$ by projection on the same pointer as in section 06,

$$
K_s(\xi;z)=\tfrac12 e^{-i\xi z}
\left(e^{i(\theta z-\xi)}+is\,e^{-i(\theta z-\xi)}\right).
$$

Integrate $K_s(\xi)\rho K_s^\dagger(\xi)$ against the Gaussian of variance $2d$. Its trace gives the outcome probability. Divide by that trace for the conditional state. The sum over both labels preserves trace at each angle. For an eigenstate the probability of the wrong label is $(1-e^{-4d})/2$. The prefactor $e^{-i\xi z}$ matters for disturbance even though it cancels in the probabilities.

## 16  Accuracy, disturbance and work

Put $\epsilon=(1-e^{-4d})/2$ and $c=(1-e^{-16d})/4$. At the calibrated angle, the integrated instrument has the exact entries

$$
(\mathcal I_s\rho)_{zz}=\frac{1+sz(1-2\epsilon)}2\,\rho_{zz},\qquad
(\mathcal I_s\rho)_{+-}=is c\,\rho_{+-}.
$$

For example, the plus off-diagonal multiplier before averaging is $-e^{-2i\xi}\sin(2\xi)/2$. Summing outcomes removes all off-diagonals. The selective maps approach the ideal projectors even on states entangled with a reference. Indeed for a positive block density the trace norm of its off-diagonal block is at most $\sqrt{p_+p_-}\leq1/2$ for source populations $p_\pm$. For each label the diagonal error has trace norm $\epsilon$ and the off-diagonal error at most $c$. The trace distance between the full labeled outputs is bounded by $\epsilon+c$.

![Readout error and outgoing radiation decrease together as pulse width grows](figures/pulse.png)

*Figure 7. Example 23. At $C=1$ the vertical scale is logarithmic. The two dimensionless numerical scales represent a probability and an energy in form-factor units. At $T=8$ the label error is about 0.00006068.*

For an initial $X_B=+1$ pointer uncorrelated with the source, $\langle F^2\rangle=2$. The final field energy is $2\int\omega J|\widetilde f_T|^2d\omega=15\sqrt{\pi}d/(4\sqrt{1+T^2})$. The free qubits are degenerate and the coupling vanishes asymptotically. Thus the mean work $\int\langle\partial_tH\rangle dt$ equals this radiation energy.

Since $P(1)=3/4$, $A_T^2\sim1/(3CT)$ and $d\sim\pi/(3T^5)$. This gives the error and energy laws of section 01. They omit the costs of preparing, storing and resetting a record. A small physical $C$ can demand a prohibitively long pulse for a bounded control.

## 17  How robust is the proposed measurement?

### Three failure modes

**A mistuned phase.** Leaving $\theta$ arbitrary gives eigenstate error $(1-e^{-4d}\sin 2\theta)/2$ for the chosen labels. If an unmodeled direct coupling adds $\delta$ to $\pi/4$, the limiting error can be $\sin^2\delta$ even as radiation disappears. The near-perfect answer requires phase calibration.

**Unequal spatial profiles.** Source and pointer can then drive different combinations of modes. Section 11 gives one explicit test of the covariance. A nonzero separation prevents using one shared scalar kernel without further justification. The coherent cross phase must also be recomputed from the response. No instantaneous remote gate is implied.

**Finite time and imperfect control.** A Gaussian has infinite tails. For fixed $T$ and the stated integrable $J$, truncation to $[-mT,mT]$ converges as $m\to\infty$. The Fourier error is bounded by the omitted $L^1$ norm of the envelope. In the phase integral $|\sin|\leq1$ bounds the change by $\|J\|_1$ times the omitted norm times the sum of full and truncated envelope norms. Uniform control for increasing $T$ requires increasing the truncation window accordingly.

### Why a phase alone is ambiguous

A direct $Z_AZ_B$ Hamiltonian could reproduce the coherent gate. Classical correlated phases could reproduce the dephasing. To attribute the combined readout to gravitons would require independently constraining alternative interactions, response profiles, environmental noise and the energy transferred. The numerical examples are consistency tests, with no claimed detection of a graviton.

### What is still a postulate?

The global state at a perfect readout can be $a|+,+,r_+\rangle+b|-,-,r_-\rangle$ in the source, pointer and record basis. Unitary dynamics preserves both amplitudes. Conditioning on a result and assigning its Born probability are operational rules. A claim that one particular outcome becomes uniquely real requires an additional interpretation or dynamics. We do not insert a branch-dependent classical metric jump into the quantum equations.

## 18  A larger class of stable interactions

A linear field coupling is restrictive. Here is an extension that allows arbitrarily high polynomial degree and noncommuting matter observables. The price is a stabilizing interaction. The pointer solution in sections 05 and 15 uses the linear limit.

### A construction by quadratic forms

Let $H_0$ be the Hamiltonian of section 03 with lower bound $b$. One can also start with a given lower-bounded self-adjoint matter Hamiltonian on a separable space and bounded $F_j$. The same estimates hold with $H_g$ dominated by the shifted free sum. They give the same form domain as that sum. This permits an interacting matter theory whenever such an input exists.

Take any symmetric energy polynomial $W$ in finitely many smeared creation and annihilation operators with bounded matter coefficients. Define it on finite particle vectors with arbitrary matter vectors. Include both orders related by adjunction. This dense domain makes $W$ closable by symmetry. Write $L=\overline W$. For a chosen inverse energy $\eta>0$ set

$$
\begin{aligned}
q_\eta[\psi]&=q_0[\psi]+\operatorname{Re}\langle\psi,L\psi\rangle+\eta\|L\psi\|^2,\\
D(q_\eta)&=D((H_0-b)^{1/2})\cap D(L),\\
q_\eta[\psi]&=q_0[\psi]+\eta\|(L+1/(2\eta))\psi\|^2-\|\psi\|^2/(4\eta).
\end{aligned}
$$

Here $q_0$ denotes the form of $H_0$. The intersection contains a dense span of finite particle vectors with bounded momentum support and matter in the free matter form domain. The shifted form norm is equivalent to the sum of the two graph norms. A Cauchy sequence has the same Hilbert space limit in both closed graphs. Thus the form is closed and bounded below by $b-1/(4\eta)$. The representation theorem [Q5] gives a unique associated self-adjoint Hamiltonian.

### What this permits

A cubic mode interaction can now exchange quanta between frequencies, stabilized by a term of degree six. More generally, each of a finite list of symmetric polynomials can be stabilized separately. Parity is conserved if all matter coefficients and the free dynamics preserve fermion parity. Gravitational self-interactions require additional symmetry tests.

> The stabilizer changes the physics. Its coefficient is a new input and the bound deteriorates as it tends to zero. This establishes stable dynamics for a broad specified class. It does not show that the polynomial is the Einstein vertex, that gravitational constraints close or that a local continuum limit exists.

## 19  A definite record as an extra dynamical law

The following alternative to pure unitary storage makes the cost of a single outcome precise. It shares the idea of stochastic reduction with [Q6] but acts on a specified memory in laboratory proper time. Neither the rate nor the preferred record observable follows from Einstein gravity.

### One explicit hypothesis

After the copy, isolate the memory for a holding time $\tau$. In the interaction picture let its orthogonal record projections $P_s$ sum to identity. At a Poisson event of constant rate $\lambda$, select a label with weight $\operatorname{tr}(P_s\rho)$ and replace the full state by $P_s\rho P_s/\operatorname{tr}(P_s\rho)$. The first event produces one actual record by postulate. Further events repeat it. There need be no event during a finite hold.

Writing $\mathcal D\rho=\sum_s P_s\rho P_s$ gives $\mathcal D^2=\mathcal D$. The ensemble law follows by separating zero events from one or more,

$$
\rho(\tau)=r\rho(0)+(1-r)\mathcal D\rho(0),\qquad r=e^{-\lambda\tau}.
$$

This channel is completely positive and trace preserving. A discarded event cannot change a separate spectator's reduced state because the projections act on the memory. When they commute with every spectral projection of the holding Hamiltonian, the ensemble energy distribution is unchanged. Individual conditional energies can differ. In the ideal degenerate vacuum protocol both alternatives have identical bare energy.

### A test using the same apparatus as example 18

Let $U$ include the ideal interaction and copy. Before anyone reads the memory, undo all known dynamics including $U$. For pure input $\psi$ the amplitude to recover it through projection $s$ is $\langle\psi|U^\dagger P_s U|\psi\rangle=p_s$. The return probability is therefore

$$
P_{\rm return}=r+(1-r)(p_+^2+p_-^2)
=1-2(1-r)p_+(1-p_+).
$$

For the sharp setting in example 18, $p_+=0.8$. Perfect reversal returns the input with certainty under the unitary hypothesis and with probability 0.68 after a certain event. Ordinary leakage into an uncontrolled memory can give the same deficit. The test requires control of every copy.

**Scope.** A stochastic law supplies definite records at events by assumption. It does not derive the Born weights, specify a universal activation mechanism or give a covariant collapse theory. It is a competing hypothesis for this apparatus.

## 20  Reproduction and numerical error

The seven independent folders [P2] each contain Python, C, Rust, Wolfram Language, Maple and MATLAB implementations. They emit two integer keys and five real values per row. The graphs use their own recorded Python samples. No program fits data to another language. Cases are indexed from zero.

| Example | Grid | Independent test |
|---|---|---|
| 17. Mode | $t=k\pi/16$, 33 | Integrate the rotating force and the ordered commutator. |
| 18. Instrument | $g_B=k/128$, 33 | Project complex pointer amplitudes and check completeness. |
| 19. Memory | $x=k/10$, 41 | Differentiate the exponent and integrate selected spectra. |
| 20. Exchange | $t=k/4$, 25 | Diagonalize 32 and 40 levels and exponentiate the two-level comparison. |
| 21. Separation | $x=k\pi/8$, 33 | Contract the TT projector and integrate over direction. |
| 22. Cutoff | $\Lambda=k/4$, 33 | Integrate the unsubtracted response and both exponents. |
| 23. Pulse | $T=1/2+k/4$, 31 | Integrate phase, noise and work. Check both selective maps at three widths. |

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
