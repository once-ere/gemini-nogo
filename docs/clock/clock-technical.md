# Can coherence gravitate?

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

**Conventions.** We use $c=\hbar=1$, signature $(-+++)$ and $G_{ab}=R_{ab}-g_{ab}R/2$. This signature differs from the previous study. All numbers are model calculations. No parameter has been estimated from observations.

## 02  A physical standard of time

Let $M$ be an oriented, time-oriented, globally hyperbolic spin four-manifold. Introduce a real, minimally coupled, canonically normalized massless scalar $\phi$. On a region of interest assume its gradient is timelike and its increasing level sets are Cauchy surfaces. Set

$$
\tau=\sqrt{4\pi G/3}\,\phi,\qquad
\Box_g\phi=0,\qquad
T^\phi_{ab}=\nabla_a\phi\nabla_b\phi-\tfrac12g_{ab}\nabla_c\phi\nabla^c\phi .
$$

The numerical factor makes $\tau$ dimensionless and fixes its normalization by the scalar kinetic term. The unit future normal is $n_a=-\nabla_a\tau/\sqrt{-\nabla_c\tau\nabla^c\tau}$. In adapted coordinates the general line element is

$$
ds^2=-N^2d\tau^2+h_{ij}(dx^i+N^i d\tau)(dx^j+N^j d\tau).
$$

The lapse $N$ is positive and $h$ is positive definite. No spatial symmetry, preferred coordinate chart or static limit enters the quantum rule. The foliation is physical. A change of coordinates preserves the scalar readings. Arbitrarily replacing the scalar by another clock changes the model.

### The other dynamical variables

Take a doublet $\Psi=(\psi_A,\psi_B)$ of equal mass $m\geq0$ with identical minimal gravitational couplings. A flavor rotation sends the two components through opposite phases. Denote the corresponding one-particle generator by $q=\operatorname{diag}(1,-1)/2$. On the field algebra the rotation also acts on antiparticles with the opposite charges.

The proposed extra parameter is a dimensionless rate $\gamma\geq0$ per unit of $\tau$. For consecutive surfaces let $u=\tau_2-\tau_1\geq0$. A comoving detector observes a rate in its own proper time $\lambda$ of $\gamma\,d\tau/d\lambda$. This rule makes the clock an energetic source as well as a time standard.

> **Domain.** A massless scalar need not stay monotone in a general solution. If its gradient becomes null or a level stops being Cauchy, this model needs new initial or matching information. Global hyperbolicity by itself does not guarantee such a scalar.

## 03  First quantization with phase loss

Use gamma matrices with $\{\gamma^a,\gamma^b\}=-2g^{ab}I$ and Dirac equation $(i\gamma^a\nabla_a-m)\Psi=0$. In a frame adapted to $n$, $\bar\Psi=\Psi^\dagger\gamma^{\hat 0}$. The flux norm is

$$
\|\Psi\|^2_\Sigma=-\int_\Sigma n_a\bar\Psi\gamma^a\Psi\,dV_\Sigma .
$$

The integrand is $\Psi^\dagger\Psi$ in that frame. Conservation of the polarized current and well-posed Cauchy evolution [D1] give a unitary propagator $U_{21}$ between the completed data spaces. Use compactly supported smooth data first. Flavor degeneracy implies $U_{21}q=qU_{21}$ with the appropriate copies on the two slices.

### Modified quantum postulate

A normalized density operator $\rho$ evolves by ordinary propagation followed by a common random rotation. The Gaussian measure $\mu_u$ has mean zero and variance $2\gamma u$. At zero variance it is the point mass at zero. Define

$$
\begin{aligned}
\rho_2&=\mathcal D_u(U_{21}\rho_1U_{21}^\dagger),\\
\mathcal D_u(\rho)&=\int_{\mathbb R}e^{-i\xi q}\rho\,e^{i\xi q}\,d\mu_u(\xi),\\
(\mathcal D_u\rho)_{ij}&=e^{-\gamma u(q_i-q_j)^2}\rho_{ij}.
\end{aligned}
$$

The last equality follows by a Gaussian Fourier transform, including when the entries are operators on wave packets. This average is the state law. Individual random histories are one mathematical representation of it. The measurement rule remains $\Pr(E)=\operatorname{tr}(\rho E)$ for $0\leq E\leq I$.

Every integrand is a unitary channel even after adjoining an idle ancillary system. Averaging proves complete positivity and trace preservation. Gaussian variances add, so $\mathcal D_v\mathcal D_u=\mathcal D_{u+v}$. In the interaction picture,

$$
\frac{d\rho}{d\tau}=-\gamma[q,[q,\rho]]
=2\gamma\left(q\rho q-\tfrac12\{q^2,\rho\}\right).
$$

This is a bounded Lindblad generator [Q1]. Ordinary quantum evolution is recovered at $\gamma=0$. Continuing the dissipative law backwards can violate positivity.

## 04  A one-particle interference experiment

Prepare the same normalized packet in both flavors with internal state $(A+B)/\sqrt2$. Remove common propagation by transporting the analyzer. For its phase $\delta$, project onto $(A+e^{i\delta}B)/\sqrt2$. With $V=e^{-\gamma u}$ the state and signal are

$$
\rho_f=\tfrac12\begin{pmatrix}1&V\\V&1\end{pmatrix},\qquad
P(\delta)=\tfrac12(1+V\cos\delta),\qquad
\operatorname{tr}(\rho_f^2)=\tfrac12(1+V^2).
$$

The eigenvalues $(1\pm V)/2$ sum to one. Equal populations do not determine the visibility. Even after coherence has decayed, measuring $A$ or $B$ alone still gives equal probabilities.

![The probability oscillates within two envelopes closing toward one half](figures/particle.png)

*Figure 1. Example 11. The chosen analyzer follows $\delta=2\pi u$ with $\gamma=2$. Dashed limits are the largest and smallest outcomes possible at that clock reading when the phase is varied.*

### An exact link to a state preparation

At $u=1/2$ the packet has $V=e^{-1}$. The analyzer points toward the orthogonal initial combination and clicks with probability $(1-e^{-1})/2\simeq0.31606$. The purity is about 0.56767. A unitary rotation of the isolated packet could move the fringe but could not lower its purity.

The packet space of section 03 includes both frequency signs. A particle interpretation needs extra structure, for instance a fixed positive-frequency splitting transported from a chosen slice. The massless conformally flat case below supplies a natural comparison to Minkowski modes. On more general metrics the quantum field formulation carries the physics even when initial and final particle conventions disagree.

> **Measurement assumption.** The interference experiment requires a flavor-sensitive phase standard. We treat preparation and final analysis as ideal boundary operations. A detector made entirely of degrees of freedom co-rotating with this noise can lose sensitivity to it.

## 05  Second quantization of the same law

The canonical anticommutation relations (CAR) for antilinear annihilators are

$
\{a(f),a(g)^*\}=(f,g)I,\qquad \{a(f),a(g)\}=0.
$

The mode notation may use a Fock representation with a flavor-invariant polarization. More generally use the Cauchy CAR algebra and its free evolution isomorphisms [D1]. Flavor rotations define automorphisms $\alpha_\xi$ preserving support, the adjoint and the CAR.

### A channel on the algebra

In the interaction picture define the Heisenberg map and state update by

$$
\mathcal E_u(B)=\int\alpha_\xi(B)\,d\mu_u(\xi),\qquad
\omega_u(B)=\omega_0(\mathcal E_u B).
$$

This average is unital and completely positive by matrix positivity of every automorphism. It is defined first on finite field polynomials and extends by norm continuity to the CAR algebra. Free time transport commutes with $\alpha_\xi$, hence with the average. This construction requires no global trace or unitary implementation in a particular curved-spacetime vacuum.

In a particle and antiparticle basis with an invariant vacuum a formal charge on the finite-excitation domain is

$$
Q=\tfrac12(N_A-N_B-\bar N_A+\bar N_B).
$$

There $\alpha_\xi(B)=e^{i\xi Q}B e^{-i\xi Q}$. The density operator equivalent uses the opposite sign in the left exponential. An operator of charge difference $d$ acquires the factor $e^{-\gamma u d^2}$. We use the bounded averaged map even when $Q$ itself is unbounded or unavailable.

### Check the one-particle sector

Embed a packet as $Jf=a^\dagger(f)|0\rangle$. The CAR make $J$ isometric and $QJ=Jq$ on the particle doublet. In a transported polarization the field channel takes $J\rho J^\dagger$ to $J\mathcal D_u(\rho)J^\dagger$ after identifying the free data. The result follows inside the integral, before averaging. Counting a separate first-quantized source as well would double the energy.

**Product warning.** Generally $\mathcal E_u(B^*B)\ne\mathcal E_u(B)^*\mathcal E_u(B)$. Apply the map to the whole observable. Replacing each creation operator by its average and multiplying can destroy the CAR normalization.

## 06  Two fermions test the common phase

Use orthogonal wave packets $L,R$ with one fermion in each. Fix creation order $|ij\rangle=a^\dagger_{Li}a^\dagger_{Rj}|0\rangle$. Each mode carries a flavor qubit in this sector. In the order $AA,AB,BA,BB$ the charge eigenvalues are $1,0,0,-1$. Antisymmetry is already enforced by creation operators.

For normalized plus combinations $\Phi=(AA+BB)/\sqrt2$ and $\Psi=(AB+BA)/\sqrt2$, define visibility as twice the modulus of the initially populated off-diagonal entry. Then

$$
V_\Phi=e^{-4\gamma u}=V^4,\qquad V_\Psi=1,\qquad
V_{\rm independent}=e^{-2\gamma u}=V^2 .
$$

The last prediction uses independent rotations on the two packets, with the same one-particle variance. It applies to either pair. In the proposed theory the $AB,BA$ subspace has one common charge and every state in it is protected [Q2].

![Protected pair stays at one, matching pair falls fastest and independent noise lies between](figures/pairs.png)

*Figure 2. Example 12. At $u=1/4$ with $\gamma=2$, the protected, independent and matching-flavor visibilities are 1, 0.367879 and 0.135335 respectively.*

A second check uses the ordinary two-qubit partial transpose within the fixed local occupancy encoding. Its spectrum for $\Phi$ after the channel is $1/2,1/2,V_\Phi/2,-V_\Phi/2$. The negativity, the sum of absolute negative eigenvalues, equals $V_\Phi/2$. We make no basis-independent claim about partial transpose on arbitrary fermionic algebras.

> This comparison probes the correlation of the phases. A classical fluctuating field shared by both packets could reproduce these three numbers. The signal alone cannot establish a gravitational origin or a fundamental modification of quantum mechanics.

## 07  How the field sources geometry

Choose a Hadamard state $\omega_0$ for the degenerate free doublet. Fix a covariant point-splitting prescription for its renormalized stress tensor, preserving conservation and the vector flavor symmetry [D2], [D3]. Fix finite gravitational couplings once. The proposed metric equation is

$$
G_{ab}+\Lambda g_{ab}+b_1 I_{ab}+b_2 J_{ab}
=8\pi G\left(T^\phi_{ab}+\langle T^\Psi_{ab}\rangle_{\rm ren}\right).
$$

Here $I,J$ are the metric variations, divided by $\sqrt{-g}$, of the integrals of $R^2$ and $C_{abcd}C^{abcd}$ with volume measure. Variation is with respect to $g^{ab}$. The coefficients have units of length squared. These conserved local terms represent finite renormalization freedom. Count each coefficient only once across the two sides.

### Why the conservation law survives

At a fixed clock reading extend the evolved Cauchy state by the ordinary free Dirac equation for the purpose of defining a local Wick observable. Each rotated two-point function differs from the universal Hadamard singularity by a smooth bispinor. The singular term is proportional to the identity in flavor. Constant rotations followed by a finite-dimensional flavor average preserve that form. Higher correlators can cease to be quasifree.

The flavor trace of the point-split two-point function is unchanged identically, before coincidence and before the differential operator acts. The same holds for the subtraction and curvature terms. Thus for each point $x$,

$$
\langle T^\Psi_{ab}(x)\rangle_{\omega_{u(x)},\,\rm ren}
=\langle T^\Psi_{ab}(x)\rangle_{\omega_{\rm free},\,\rm ren}.
$$

The state on the right is the ordinary free continuation from the same initial data on the same metric. Equality as functions of $x$ removes even the derivative of the clock-dependent weight. Consequently $\nabla^a\langle T^\Psi_{ab}\rangle=0$. Also $\nabla^aT^\phi_{ab}=(\Box_g\phi)\nabla_b\phi=0$. The contracted Bianchi identity is satisfied.

> This prescription defines the source using instantaneous states. Differentiating noisy phase paths at two different times would define another observable and could introduce singular terms. We assume no such stochastic derivative in the stress tensor.

## 08  Where conservation fails

The symmetry hypothesis has observable consequences. Consider a two-level control with dimensionless generator $H_\epsilon=2I+\epsilon X$ and $q=Z/2$, using Pauli matrices. In this test the Hamiltonian and the energy observable coincide in clock units. Start with the positive $X$ eigenstate. The state stays diagonal in the $X$ basis, so its Hamiltonian commutator vanishes.

$$
\begin{aligned}
\dot\rho&=-i[H_\epsilon,\rho]-\gamma[q,[q,\rho]],\\
\langle H_\epsilon\rangle&=2+\epsilon e^{-\gamma u},\qquad
\frac{d\langle H_\epsilon\rangle}{du}=-\gamma\epsilon e^{-\gamma u}.
\end{aligned}
$$

Here the dot denotes a derivative in $u$. In general the extra power for constant $H$ is $-\gamma\langle[q,[q,H]]\rangle$. In finite dimensions it vanishes for every state at positive rate precisely when $[q,H]=0$, as seen in the $q$ basis.

![Energy stays fixed without mixing and drops below its initial value with a mixing term](figures/energy.png)

*Figure 3. Example 13. For $\epsilon=1/4$ and $\gamma=2$ the orange curve starts at 2.25. The dashed line marks that initial value. The blue control has $\epsilon=0$ and stays at 2.*

At $u=1$ the mixing case has lost $(1-e^{-2})/4\simeq0.216166$. Treating the loss as energy paid to another system would require its dynamics and local stress tensor. The free scalar already has a separately conserved stress and cannot absorb this deficit under its given equation.

**Scope of the control.** A finite-system calculation detects a failed energy balance. Conservation of a total Hamiltonian alone would be too weak for Einstein's equation. Section 07 uses invariance of the local stress tensor itself. It covers the symmetric free doublet and leaves generic flavor-changing interactions outside its proof.

## 09  Radiation from a coherent quantum state

Specialize to $ds^2=-dt^2+a(t)^2d\mathbf x^2$ on an interval times $\mathbb R^3$, with $a=1$ initially, $\Lambda=0$ and two massless Dirac species. The conformal transformation $d\eta=dt/a$, $\psi=a^{-3/2}\psi_{\rm flat}$ removes the spin connection term $3H/2$ [D4]. Use flat-space momentum $k$ in these conformal coordinates.

Prepare a homogeneous isotropic quasifree state in the flavor basis $(A\pm B)/\sqrt2$. Give particles and antiparticles of both spins comoving occupation functions $n_+=1/(e^x+1)$ and $n_-=1/(e^{2x}+1)$, with $x=k/T$. Here $T$ is a comoving energy scale. Exponential ultraviolet decay makes the difference from the conformal vacuum smooth.

The diagonal occupations in the $A,B$ basis are both $(n_++n_-)/2$. The off-diagonal entry is $(n_+-n_-)V/2$. The same field that loses phase coherence therefore has a nonzero source. The state-dependent part of its energy density is

$$
\rho_{\rm rad}=\frac{4}{2\pi^2 a^4}\int_0^\infty k^3(n_++n_-)\,dk
=\frac{7\pi^2 T^4}{60a^4}(1+2^{-4}).
$$

The factor four counts spin and antiparticles within each species. Expanding the Fermi factor in alternating exponentials gives $\int_0^\infty x^3/(e^x+1)\,dx=7\pi^4/120$. Isotropy gives $p_{\rm rad}=\rho_{\rm rad}/3$.

![Two occupation curves and the energy spectrum of their sum](figures/radiation.png)

*Figure 4. Example 14. Occupations fall monotonically, while the energy peaks at nonzero momentum because the integrand includes $x^3$. The right panel uses the dimensionless radiation normalization of section 11. The integral includes the tail beyond 12.*

At $x=1$ and $V=1/2$ the remaining off-diagonal entry is approximately 0.037435. The stress tensor sees the trace over flavor, which is independent of $V$.

## 10  The vacuum also contributes

For this calculation choose a renormalization scheme with the net $\Box R$ trace coefficient set to zero. Absorb the corresponding finite $R^2$ choice consistently, leaving no separate $I_{ab}$ contribution in this convention. The Weyl tensor vanishes on this background. A finite Weyl-squared term has zero variation here. Minkowski vacuum energy is normalized to zero.

For one four-component massless Dirac field the Euler coefficient is $11/360$ in units of $(4\pi)^{-2}$ [G1]. Write $A=2(11/360)/(4\pi)^2$ for both fields. For our signature and expanding flat geometry,

$$
\begin{aligned}
E_4&=R_{abcd}R^{abcd}-4R_{ab}R^{ab}+R^2=24H^2(H^2+\dot H),\\
-\rho_A+3p_A&=-A E_4,\qquad H=\dot a/a .
\end{aligned}
$$

Dots from here through section 13 denote proper time derivatives. The remaining traceless state-dependent term has already been assigned to the radiation integral.

### Reconstructing the energy from the trace

Eliminate $p_A$ from $\dot\rho_A+3H(\rho_A+p_A)=0$. The resulting equation is

$$
\dot\rho_A+4H\rho_A=24A H^3(H^2+\dot H).
$$

Its homogeneous solution is proportional to $a^{-4}$. Fix that integration constant by the conformal vacuum on $\mathbb R^3$ with no extra radiation. With $\beta=6A=11/(480\pi^2)$ the particular solution is

$$
\rho_A=\beta H^4,\qquad
p_A=-\beta H^4-\tfrac43\beta H^2\dot H .
$$

Direct substitution gives both the trace and the conservation equation. Adding an arbitrary extra radiation constant at this step would change the prepared state. The anomaly does not follow from a loss of flavor coherence. It is present also at $\gamma=0$.

> **Renormalization matters.** In a scheme with a different physical higher-curvature coupling, higher derivatives can enter the cosmological equation. The algebraic constraint on the next page belongs to the specified net choice. Its two branches cannot be assumed universal.

## 11  Solving the coupled metric equation

Choose a length $L$ and write $y=t/L$, $h=LH$, $g_*=8\pi G/(3L^2)$ and $\alpha=g_*\beta$. A density has dimensionless weight $g_* L^4\rho$. Integrating the scalar equation gives $d\tau/dy=s/a^3$ with constant $s>0$. In particular the clock itself contributes $s^2/a^6$. Write

$$
r=g_*\,\frac{7\pi^2}{60}(LT)^4(1+2^{-4}),\qquad
D(a)=\frac{s^2}{a^6}+\frac{r}{a^4}.
$$

The Einstein constraint is $h^2=D+\alpha h^4$. On the expanding branch continuous at $\alpha=0$ its stable solution and derivative are

$$
h=\sqrt{\frac{2D}{1+\sqrt{1-4\alpha D}}},\qquad
\frac{dh}{dy}=-\frac{3s^2/a^6+2r/a^4}{1-2\alpha h^2}.
$$

Use $da/dy=ah$ in taking the derivative. Inserting the pressure of section 10 reproduces the spatial Einstein equation. The other root has $h^2$ of order $1/\alpha$ as $\alpha\to0$. We exclude it by the low-curvature branch condition.

![The expansion rate falls with scale factor and the anomaly correction falls from 11.61 parts per million](figures/expansion.png)

*Figure 5. Example 15. Set $s=0.6$, $r=0.64$, $g_*=0.01$. On the right $h_0=\sqrt D$ omits the anomaly. At $a=1$ the fractional increase is 11.610191 parts per million. At $a=2$ it is 0.529694.*

**Existence in this family.** If $4\alpha D(1)<1$, the discriminant stays positive for all $a\geq1$. The positive smooth right side gives a unique solution by quadrature $y-y_0=\int_1^a db/(b h(b))$. The integral diverges as $a\to\infty$. This proves future evolution for every finite proper time. It supplies no continuation through a past branch merger.

## 12  How expansion preserves a fringe

The cumulative change of the scalar clock is a prediction. Set $z=1/a$ and use $d\tau/da=s/(a^4h)$. Changing variables gives

$$
\begin{aligned}
u(z;r)&=\int_z^1\frac{s\,F(x;r)}{\sqrt{r+s^2x^2}}\,dx,\\
F(x;r)&=\sqrt{\frac{1+\sqrt{1-4\alpha x^4(r+s^2x^2)}}{2}},\qquad
V(z;r)=e^{-\gamma u(z;r)} .
\end{aligned}
$$

The integrand is finite at $x=0$ for $r>0$. Although proper time is unlimited, the field traverses only a finite scalar interval. For fixed $s$, increasing $r$ increases the denominator and decreases $F$ wherever the real branch exists. Thus $u$ decreases and $V$ increases strictly for $z<1$ and $\gamma>0$.

![At fixed expansion the strongest radiation leaves the largest remaining interference visibility](figures/visibility.png)

*Figure 6. Example 16. The horizontal coordinate increases from the starting slice to the infinite-future limit. The dotted, solid and dashed curves have $r=2.56,0.64,0.16$. All use $s=0.6$, $g_*=0.01$ and $\gamma=2$.*

### A numerical reading

For the middle curve at $a=2$ the scalar interval is 0.326421295 and the visibility is 0.520563922. As $a$ grows without bound, $u$ approaches 0.693145862 and $V$ approaches 0.250000659. These are visibilities normalized to each preparation's initial off-diagonal amplitude.

> **Feedback.** Changing the initial momentum distribution changes the field energy, which changes $h$ and hence the clock interval between fixed values of $a$. The interval changes the observed phase contrast. Varying $\gamma$ alone at fixed energy leaves $h$ unchanged. This asymmetry is testable within the model.

## 13  Analytic checks and limiting cases

### Suppressing the anomaly as a comparison

For $\alpha=0$ and $r>0$ the primitive is elementary. Write $\operatorname{arsinh}$ for the inverse hyperbolic sine. Then

$$
u_0(z;r)=\operatorname{arsinh}(s/\sqrt r)
-\operatorname{arsinh}(sz/\sqrt r).
$$

Because $F(1;r)\leq F(x;r)\leq1$, the exact result is bounded by

$$
F(1;r)u_0\leq u\leq u_0,\qquad
e^{-\gamma u_0}\leq V\leq e^{-\gamma F(1;r)u_0}.
$$

For $s=0.6$ and $r=0.64$ the classical limit has $s/\sqrt r=3/4$, so $\operatorname{arsinh}(3/4)=\ln2$. The limiting visibility at $\gamma=2$ is exactly $1/4$ in this comparison. The small positive anomaly raises the limit by about $6.59\times10^{-7}$.

### Why even weak radiation matters

If $r=0$, the late integrand behaves as $1/x$ and the clock interval grows without bound. A formal test coherence would decay completely at positive $\gamma$. The zero-temperature state of the doublet itself then has no initial thermal fringe. One must avoid claiming a measurable fringe in that vacuum.

| Change | Consequence |
|---|---|
| $\gamma=0$ | Free quantum evolution with the same self-consistent stress. All normalized visibilities are one. |
| $s=0$ | No timelike scalar gradient in this family. The proposed clock ceases to define the evolution law. |
| $4\alpha D=1$ | The two roots meet. With positive matter the formula for $dh/dy$ diverges. No bounce has been demonstrated. |
| $\gamma<0$ | Already the smaller one-particle eigenvalue becomes negative for positive $u$. Exclude this case. |

At late times the *absolute* density of particles also dilutes. A nonzero normalized contrast does not guarantee a high count rate or an operating detector in the infinite future.

## 14  What holds without spatial symmetry?

**Conditional lifting statement.** Fix a clock domain as in section 02 and a renormalization prescription as in section 07. Suppose a smooth metric, a scalar and an ordinary free doublet state solve the semiclassical equation with regular Hadamard data. Then for every $\gamma\geq0$ the same metric and scalar, with the state family defined by section 05, solve the modified equations on that domain.

**Proof.** On the given metric the free isomorphisms commute with the flavor rotations. Compose the free propagation and the channel from the initial slice. The resulting state family obeys the composition law on every pair of later slices. Complete positivity preserves the state condition. Section 07 identifies its renormalized stress point by point with the ordinary one. Both metric and clock equations remain satisfied.

Conversely, from any solution of the modified initial-value prescription, propagate its initial data freely on its metric. The unchanged source gives an ordinary semiclassical solution. This argument uses forward propagation. It avoids applying an inverse dissipative map to arbitrary final data. Thus with fixed initial data on such a domain the construction transfers existence and uniqueness whenever the baseline problem has them.

### What must still be supplied?

Initial spatial metric, extrinsic curvature, scalar value and normal derivative, spin structure and a suitable quantum state must satisfy the normal and mixed Einstein constraints. Higher-curvature terms may require further data. The added channel leaves those constraints and their conservation identities unchanged. The metric has genuine degrees of freedom even at fixed total energy.

The Cauchy problem for renormalized stress involves state dependence and potentially nonlocal and higher derivative terms. Special existence results for other fields and cosmologies [G2] cannot supply general existence here. The expanding family of sections 09–13 gives an explicit solution in this theory.

> This is the extent of the general 3+1 claim. The field equation and channel can be stated without cosmological symmetry and the lifting proof needs none. A universal existence, stability or singularity-resolution theorem for arbitrary data has not been obtained.

## 15  Causality, measurements and limits

### A shared fluctuation is a physical assumption

Two separated laboratories receive the same rotation angle for a common clock interval. This is a long-range correlation. On a fixed background the dual map preserves the support of each local polynomial because every rotation acts internally. In two separated mode laboratories its channel is an average of product unitaries $U_L(\xi)\otimes U_R(\xi)$.

A trace-preserving local operation in $L$ before that channel cannot change the reduced state in $R$. For each angle trace over $L$ first, leaving $U_R(\xi)\rho_R U_R(\xi)^\dagger$, then integrate. This proves a restricted no-signaling statement. Shared randomness can still create classical correlations at large separations. Such a law need not satisfy cluster independence [Q3].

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
| 11. Particle | $u=k/20$, 41 rows | Direct projector expectation and density eigenvalues |
| 12. Pair | $u=k/32$, 33 rows | Four annihilators on 16 occupation states, all CAR pairs and partial transpose |
| 13. Energy | $u=k/16$, 25 rows | Matrix trace differentiated in clock time |
| 14. Radiation | $x=k/4$, 49 rows | Integrate the full Fermi spectrum to infinity and compare with the analytic moment |
| 15. Expansion | $a=1+k/8$, 33 rows | Solve the constraint by root finding and test the pressure and trace equations |
| 16. Visibility | $z=1-k/32$, 33 rows | Change integration variable and verify analytic upper and lower bounds |

The reference for the last test uses $w=\operatorname{arsinh}(sx/\sqrt r)$. Then $dw=s\,dx/\sqrt{r+s^2x^2}$ and only the correction $F$ remains under the integral. The independent C program uses paired Gauss nodes, Python and Rust use composite Simpson integration, and the three mathematics systems use their numerical integration routines.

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
