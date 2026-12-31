# A light echo in projective space

**A 3+1-dimensional construction with matter-determined expansion and a quantized spinor.** Can matter fix the inertial geometry of a universe that supports a Dirac field while familiar particle-physics impossibility proofs lose their premises?

> **Answer.** Yes for a stated cosmological version of Mach's principle and the standard flat-space arguments specified below. The stronger universal demand fails. One of the five results is a question about a regulator, and an elementary impossibility proof still works on this very spacetime.

### The proposed model

Use three spatial dimensions of positive curvature. Identify antipodal points on each round three-sphere. Give the resulting projective space a scale determined by conserved dust and radiation data. Keep time open. Couple a test Dirac field to the fourth root of the radiation density. Then the rescaled spinor has an exactly time-independent Hamiltonian even as its physical mass changes.

![A great semicircle reaches the antipode. A null line joins two separate events on copies of the same observer.](figures/identification.png)

*Figure 1. Left, a lower-dimensional picture of the spatial double cover. Right, one circuit unrolled horizontally. The two edges denote the same comoving place. Time increases upwards. The light ray returns later.*

**Two predictions.** A family of returning rays determines both homogeneous matter parameters from a delay and a redshift derivative. For zero spinor mass every spatial mode has the same evolution matrix over one circuit in conformal time. A radiation-induced mass spoils this exact recurrence.

**Reading map.** Sections 02–05 construct and test the geometry. Sections 06–09 quantize the spinor and derive its spectrum. Sections 10–12 examine the five theorems. Sections 13–15 give numerical tests, sources and scope. Units have $\hbar=c=1$, signature $(+---)$ and $G>0$. The topology and the two-fluid solution are established ingredients. The proposal here is their combination with this mass law and paired echo tests. No priority claim is made.

## 02  A precise spacetime and a physical clock

Take the unit quaternions $S^3=SU(2)$ with their round metric of sectional curvature $+1$. The central subgroup $\{1,-1\}$ acts freely by isometries. The quotient and physical spacetime are

$$
\Sigma=S^3/\{\pm 1\}=\mathbb{RP}^3\simeq SO(3),\qquad
M=(0,\eta_f)\times\Sigma,\qquad
g=a^2(\eta)(d\eta^2-h).
$$

Here $h$ is the induced unit round metric. The quotient is smooth, orientable and compact. The double cover gives $V_0=\mathrm{Vol}_h(\Sigma)=\pi^2$. Its shortest noncontractible closed geodesic has length $\pi$. Indeed a lift must join $q$ to $-q$, and a great semicircle attains the distance. The derivative of the antipodal map matches its end tangent to its initial tangent. Each round geodesic closes this way.

### Time is a real coordinate

For $a>0$, the metric has one positive and three negative directions. Proper time on a comoving worldline obeys $dt=a\,d\eta$, with $u=\partial_t=a^{-1}\partial_\eta$ future unit. Constant-$\eta$ slices have spatial volume $V_0 a^3$. The gradient of $\eta$ is timelike. The coordinate exists globally even though its range is bounded.

Parametrize a future causal curve by $\eta$. Its $h$-speed is at most one. If its limiting time lay in the open interval, its spatial projection would be Cauchy and have a limit by completeness. Continuing vertically would extend the curve. Thus every inextendible causal curve meets each slice exactly once. This proves global hyperbolicity directly [G1]. There is no identification in time. The singular endpoints found below are excluded.

### Spin and transport

A left-invariant frame on $SU(2)$ descends and gives a global frame on $\Sigma$. Adding $u$ and scaling the spatial frame by $a^{-1}$ gives a time-oriented tetrad. The tangent bundle is trivial, so spin structures exist. Relative to this frame they differ by $\mathrm{Hom}(\pi_1\Sigma,\mathbb Z_2)=\mathbb Z_2$. We must specify a sign $\epsilon=\pm1$. The classical fluids cannot distinguish these two choices.

The physical connection is Levi-Civita. The bracket of an invariant frame need not vanish. Its nonzero bracket is compatible with zero torsion. No extra independent connection, torsion source, twisted time or nonlocal product enters the construction.

## 03  Let matter set the scale

**Theory sector.** Require round homogeneous and isotropic slices, a common comoving velocity, no cosmological constant and no sources other than separately conserved noninteracting pressureless dust and radiation. This is a restriction of general relativity. It excludes free gravitational waves before any matter measurements are made. The Dirac probe in section 06 is omitted from the source.

For a perfect fluid $T_{\alpha\beta}=(\rho+p)u_\alpha u_\beta-pg_{\alpha\beta}$, conservation gives $\dot\rho+3H(\rho+p)=0$, where $H=\dot a/a$ and a dot denotes a proper-time derivative. With $p_d=0$ and $p_r=\rho_r/3$ the two constants are

$$
M_d=V_0 a^3\rho_d,\qquad Q=V_0 a^4\rho_r,\qquad
A=\frac{4\pi G M_d}{3V_0},\qquad B^2=\frac{8\pi G Q}{3V_0}.
$$

Take $A,B>0$. Dust rest mass is $M_d$. The radiation's total energy is $Q/a$, so $Q$ is a conserved radiation parameter. Both $A$ and $B$ have dimensions of length. The curvature normalization fixes the meaning of $a$. Time $\eta$ is dimensionless. These integrated data contain information beyond local density measurements at an unspecified time.

### Einstein equations and the unique maximal history

With primes for conformal derivatives, the Friedmann and acceleration equations give

$$
H^2+\frac1{a^2}=\frac{8\pi G}{3}(\rho_d+\rho_r),\quad
(a')^2+a^2=2Aa+B^2,\quad
a''+a=A .
$$

The last relation follows also at a turning point from $a''=a(\dot a^2+a\ddot a)$ and $\ddot a/a=-4\pi G(\rho_d+2\rho_r)/3$. Dividing a differentiated constraint by $a'$ would lose precisely that point. Compare the two-fluid framework in [C1].

Every oscillator solution has center $A$ and amplitude $C=\sqrt{A^2+B^2}$ by the constraint. Translate the past zero to $\eta=0$. The expanding slope there is $B$. The unique positive arch and its comoving age are

$$
a=A(1-\cos\eta)+B\sin\eta,\qquad
t=A(\eta-\sin\eta)+B(1-\cos\eta).
$$

The zero is a limiting value of this explicit formula. No regular initial slice at zero size is assumed.

## 04  What is Machian here?

**Conditional result.** Fix the laws and topology of sections 02–03. For each positive pair $(M_d,Q)$ there is one maximal connected positive scale-factor history up to time origin and spatial isometry. It determines the metric and inertial connection up to diffeomorphism. The proof is the oscillator constraint in section 03. The term “Mach's principle” covers several inequivalent criteria [M1] [M2].

| Question | Result and reason |
|---|---|
| Can the sector be empty? | No. With both sources absent, $(a')^2+a^2=0$ permits no real positive scale factor. |
| Can the same sources select another expansion history? | Within the specified sector only by changing the time origin. Marking one instant by density alone leaves two branches. |
| Does matter determine topology or spin? | No. Projective topology, the spin sign and the restriction to round sections are additional inputs. |
| Does matter select all axes? | No. Isotropy leaves an arbitrary initial rotation. Inertial transport after that choice is determined. |

### A measurable meaning of inertia

The total fluid has $\rho+p>0$. Its future unit timelike eigenvector specifies $u$ uniquely. The flow is geodesic, hypersurface orthogonal and shear-free. In proper time, for any time-independent spatial frame $\bar E_i$ orthonormal for $h$, the Christoffel term is $\nabla_u\bar E_i=H\bar E_i$. Consequently $E_i=a^{-1}\bar E_i$ is parallel along the fluid worldlines. A freely carried gyroscope keeps its components relative to these axes. The relative acceleration of nearby comoving points separated by $\ell=a\,\delta\chi$ is

$$
\frac{\ddot\ell}{\ell}=-\frac{A}{a^3}-\frac{B^2}{a^4}.
$$

This is tidal focusing determined by matter. Homogeneity permits no independent rotating current here. It cannot test exact dragging by arbitrarily moving sources.

> **Boundary of the claim.** The postulate selecting the sector does substantial work. In unrestricted gravity free curvature data can remain. Even in this sector the radiation coupling and quantum state need a choice. The construction proves a restricted form of inertial determination, with no claim that all physics follows from matter alone.

## 05  E1 and E2. A return before recollapse ends

Write $\phi=\arctan(A/B)$, so $0<\phi<\pi/2$ and $a=A+C\sin(\eta-\phi)$. Then $\eta_f=\pi+2\phi$, the peak is at $\eta_*=\eta_f/2$ and $a_*=A+C$. There $\ddot a=-C/a_*^2<0$. This is a maximum. At the two ends the radiation density diverges, proper time is finite and the comoving geodesics are incomplete. The spatial slices have no boundary.

![The scale factor rises from zero to eight and then falls to zero, with excluded endpoints.](figures/history.png)

*Figure 2. E1 uses $A=3$, $B=4$, hence $C=5$. Proper time is the area under the curve. A zero of the expansion at positive density is possible here because curvature enters the constraint.*

### First returning null ray

Changing a metric conformally preserves unparametrized null geodesics. On the cylinder a null ray traverses a unit-speed great circle. Its first return to a comoving emitter occurs at $\eta_r=\eta_e+\pi$, provided $0<\eta_e<2\phi$. There is never time for a second circuit. For pure radiation $A=0$ the available interval is exactly $\pi$ and even the first circuit fails for any interior emission.

Put $d=\eta_e-\phi$. Since $t(\eta)=A\eta+B-a'(\eta)$, light emitted at size $a_e$ and received at $a_r$ satisfies

$$
a_e=A+C\sin d,\qquad a_r=A-C\sin d,\qquad
\Delta t=A\pi+2C\cos d,\qquad
1+z=\frac{a_r}{a_e}.
$$

Successive pulses have $d\eta_r=d\eta_e$, hence $dt_r/dt_e=a_r/a_e$. This proves the redshift formula for identical reference clocks. A detector whose own frequency varies with the spinor mass would need calibration. Section 06 uses this relation to infer the matter content.

## 06  Recovering matter and setting the mass

![Two scale factors cross at the same emission offset as the maximum of the travel time.](figures/echo.png)

*Figure 3. E2 samples 31 emission offsets $d$ for the same universe as E1. Both horizontal axes use $d$. The return changes from redshift to blueshift at the delay maximum. Outer ticks are rounded.*

### A two-parameter inverse problem

Suppose an observer knows the topology and recognizes the first return, with nearby pulses labeled by their emission proper times. The zero of $z$ occurs only at $d=0$. Measure the delay $L$ there and the negative slope $K=-dz/dt_e$ there. Since $dt_e/dd=a_e$,

$$
L=\pi A+2C,\quad K=2C/A^2,\qquad
A=\frac{2L}{\pi+\sqrt{\pi^2+4KL}},\quad C=KA^2/2,\quad B=\sqrt{C^2-A^2}.
$$

The positive root is unique. Require $C>A>0$. Data with $KA\le2$ fail this strictly two-fluid model. E2 gives $L=3\pi+10$, $K=10/9$ and recovers $(3,4)$. The measurement uses a family of pulses, since a single pulse supplies no derivative. It measures parameters conditional on the laws and the path identification. No claim about detecting cosmic topology in our sky is implied.

### A radiation-dependent test fermion

Introduce an external scalar mass with dimensionless coupling $y\ge0$,

$$
m(\eta)=y\,\rho_r^{1/4}=\mu/a,\qquad \mu=y(Q/V_0)^{1/4}.
$$

This is a phenomenological choice motivated by the radiation energy scale. It makes $am$ constant without a preferred coordinate in the mass prescription. It does not derive the electron mass or the value of $y$. For $\mu=2$ at the E1 peak the physical mass is $1/4$ in inverse length units. A varying external mass allows energy exchange. A self-consistent source would require the fluid response and a renormalized stress tensor.

## 07  An exact free Dirac quantum theory

Write $\bar g=d\eta^2-h$ and distinguish the Dirac operator of each metric by a subscript. Use gamma matrices satisfying $\{\gamma^a,\gamma^b\}=2\,\mathrm{diag}(1,-1,-1,-1)^{ab}I$. With spin frames identified by conformal rescaling, the four-dimensional transformation law [G4] gives

$$
(i\not{\nabla}_g-m)\psi
=a^{-5/2}(i\not{\nabla}_{\bar g}-\mu)\chi,\qquad
\chi=a^{3/2}\psi .
$$

The time derivative before rescaling contains $3a'/(2a)$. The factor $a^{3/2}$ removes it and preserves the positive Dirac norm since $dV_{a^2h}=a^3dV_h$. On the two copies of the rank-two spatial spin bundle $S_\epsilon$, in a constant choice of spin basis,

$$
i\partial_\eta\chi=H_\mu\chi,\quad
H_\mu=\begin{pmatrix}\mu&D_\epsilon\\D_\epsilon&-\mu\end{pmatrix},
\quad H_\mu^2=(D_\epsilon^2+\mu^2)I_2.
$$

The spatial operator is self-adjoint on $H^1$ by ellipticity on a closed spin manifold. The evolution $U(s)=\exp(-isH_\mu)$ is unitary on $\mathcal K=L^2(\Sigma,S_\epsilon\oplus S_\epsilon;dV_h)$. Its physical-time generator for rescaled data is $H_\mu/a$. The conformal energy $E$ labels a mode. Its proper-time phase rate is $E/a$.

### Algebra, state and causality

Use the complex CAR algebra on $\mathcal K$, with $b(f)$ antilinear and $(f,g)$ linear in $g$. Define the gauge-invariant quasifree state by

$$
\{b(f),b(g)^*\}=(f,g)I,\qquad \{b(f),b(g)\}=0,\qquad
\langle b(f)b(g)^*\rangle=(f,\mathbf1_{(0,\infty)}(H_\mu)g).
$$

The complementary covariance and Wick rule determine the other moments. Section 08 excludes zero modes. The projection gives a pure state. It is obtained by restriction from the static cylinder vacuum and conformal transport. The static Hadamard property and its preservation under this transformation apply on the open interval [G4]. No smooth extension through a singular end is used.

Green hyperbolicity and causal propagation [G3] give graded locality for the spacetime field and ordinary locality for even observables. Identifying spatial points creates additional null routes. It introduces no instantaneous interaction or closed timelike curve.

## 08  E3. Spectrum of the two spin structures

Work in the descended left frame. Let $X_i$ be left-invariant fields generated by $-i\sigma_i$ on $SU(2)$, where $\sigma_i$ are Pauli matrices. Then $[X_i,X_j]=2\epsilon_{ijk}X_k$ and $\nabla_{X_i}X_j=\epsilon_{ijk}X_k$ for the bi-invariant unit metric. With $c_i=i\sigma_i$, the oriented Clifford product $c_1c_2c_3=I$ gives

$$
D_\epsilon=\sum_i c_i X_i+\tfrac14\sum_{ijk}\epsilon_{ijk}c_ic_jc_k
=\sum_i i\sigma_i X_i+\tfrac32 I,\qquad f(-q)=\epsilon f(q).
$$

Here the three-index symbol is the alternating tensor. The scalar sign $\epsilon$ labels the gluing in this frame. Reversing Clifford conventions can reverse the spectral signs. Compare the general lens-space multiplicity problem in [C2].

### Count before taking the quotient

By the Peter–Weyl decomposition, matrix coefficients of spin $j=l/2$ for integer $l\ge0$ have a spectator multiplicity $l+1$. Differentiating right multiplication acts on the other factor by $-2iJ_i$. The differential term becomes $4\mathbf S\cdot\mathbf J$ with $\mathbf S=\boldsymbol\sigma/2$. On total spin $f=j\pm1/2$ it contributes $2[f(f+1)-j(j+1)-3/4]$.

| Branch | Eigenvalue and multiplicity on the cover |
|---|---|
| Upper, all $l$ | $l+3/2$ with multiplicity $(l+1)(l+2)$ |
| Lower, $l\ge1$ | $-(l+1/2)$ with multiplicity $(l+1)l$ |

The central element acts by $(-1)^l$. Keep only $(-1)^l=\epsilon$. For fixed magnitude $n+3/2$, the upper candidate has $l=n$ and the lower has $l=n+1$. Exactly one survives. The entire quotient spectrum is therefore

$$
\lambda_n=\epsilon(-1)^n(n+3/2),\qquad
d_n=(n+1)(n+2),\qquad n=0,1,\ldots .
$$

For each spatial eigenvector the four-component evolution has two energies $\pm E_n$, $E_n=\sqrt{\mu^2+\lambda_n^2}$. Both signs have multiplicity $d_n$. The spin choice changes the signed spatial operator. An energy measurement alone cannot tell the two choices apart.

## 09  E4. The spinor returns with a phase

Consider a conformal interval of length $\pi$ entirely inside the history. Let $\tau_i$ denote the Pauli matrices acting on the two copies of $S_\epsilon$. In the mode of index $n$,

$$
U_n(s)=\cos(E_ns)I-i\frac{\sin(E_ns)}{E_n}
(\lambda_n\tau_1+\mu\tau_3).
$$

The exact formula follows from $H_n^2=E_n^2I$. For $\mu=0$, $\cos(\pi E_n)=0$ and $\sin(\pi E_n)=(-1)^{n+1}$. The signs in section 08 cancel the alternation. Completeness gives an identity on the entire rescaled Cauchy space,

$$
U(\pi)=i\epsilon\tau_1,\qquad
\psi(\eta+\pi)=\left(\frac{a(\eta)}{a(\eta+\pi)}\right)^{3/2}
i\epsilon\tau_1\psi(\eta) .
$$

The equality uses comoving frame identification. The volume change cancels the real prefactor in the norm. There is no requirement that the data equal themselves after a spatial circuit. The two times are different.

![Massless components transfer with unit weight. Massive transfer weights vary with the index.](figures/transfer.png)

*Figure 4. Transfer from the first block to the second for two mass laws as a function of index $n$. The massless points all lie at one.*

### What the numbers measure

For initial column $(1,0)$, the squared second component is $P_n=\lambda_n^2\sin^2(\pi E_n)/E_n^2$. With $\mu=2$, $E_0=5/2$ and $P_0=9/25$. The next weight is approximately $0.213516$. The uniform exchange is lost. This is a basis-specific test of the propagator. It is independent of $\epsilon$ and does not measure pair production. In fact $U$ commutes with the positive-energy projection of section 07. A claim to observe the overall spin sign would need a specified interference experiment.

## 10  What happens to scattering symmetries?

**Logical test.** A theorem proves $H\Rightarrow C$. If this universe lacks a premise, that argument supplies no inference to $C$ for the model. It also supplies no inference to $\neg C$. One must identify the physical object an alleged exception would realize. There are five different questions.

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

Take dimensionless momentum $u_\nu$ modulo $2\pi$. The central-difference symbol $i\sum\gamma_\nu\sin u_\nu$ vanishes at all sixteen corners. With $h$ entries equal to $\pi$, orientation is $(-1)^h$. Adding a scalar Wilson term $W=\sum(1-\cos u_\nu)$ gives $D^\dagger D=(\sum\sin^2u_\nu+W^2)I$ and removes all zeros except the origin. It changes the chiral anticommutator to $2W\gamma_5$. No chiral lattice realization on the curved manifold has been established.

## 12  Interacting fields and a surviving no-go proof

### 5. Haag and the Hall–Wightman argument

Consider the representative scalar Minkowski version [T6] [T7]. Assume a unitary identifying sufficiently well-defined equal-time canonical data, irreducibility on the slice, Euclidean covariance and uniqueness of the invariant vacuum, with the relativistic spectrum, covariance and locality assumptions. Equal-time vacuum correlations then agree. Boosts and analytic continuation constrain the spacetime correlations. In the usual free comparison case one cannot obtain a genuinely interacting field through that exact identification.

In this universe there are Cauchy slices. What fails is the global boost argument that carries suitable spacelike configurations to equal times, together with the joint Minkowski translation spectrum it uses. The spinor construction supplies no interacting second theory. Its conformal field redefinition compares linear equations with related masses. It is no construction of the interaction picture.

**Compactness leaves infinitely many modes.** The list in section 08 is unbounded. Finite spatial volume cannot justify using uniqueness statements for a finite number of canonical degrees of freedom. The following argument needs no boost, no global time translation and no S-matrix.

### Proposition. No exact finite-dimensional representation

Suppose the unital CAR algebra of section 07 acted on a nonzero finite-dimensional Hilbert space of dimension $D$. Choose any $N$ orthonormal modes and set $b_j=b(f_j)$. The projections $p_j=b_j^* b_j$ commute. Simultaneous diagonalization decomposes the space into the $2^N$ possible occupation sectors.

The self-adjoint operator $b_j+b_j^*$ squares to the identity. It interchanges occupations zero and one for mode $j$ and commutes with every other occupation projection. It gives an isomorphism between any two sectors differing at that bit. Thus all sectors have the same positive dimension and $2^N$ divides $D$. Since $N$ is arbitrary, this is impossible.

> **Why the universal request fails.** This elementary no-go statement holds on the proposed spacetime itself and, more broadly, for continuum fields with arbitrarily many orthogonal CAR modes. It is independent of the five named theorems. A finite numerical cutoff can approximate a limited set of observables, at the cost of changing the algebra.

## 13  Numerical tests and their limits

![Signed eigenvalues alternate in sign for the two spin lifts at the first eight spectral magnitudes](figures/levels.png)

*Figure 6. The E3 spectrum. At every index, changing spin structure reverses the spatial eigenvalue. Squaring removes the sign. These are eight points from an infinite analytic spectrum.*

### Five independent experiments in six languages

All samples use the units of section 01. E1–E2 take $A=3$, $B=4$. In E3–E4 the massive case fixes $y$ so $\mu=2$. E5 uses lattice spacing one. Each row carries a case key and five numerical fields. In the project, open the folder for that example in [P2], then its code folder and the desired language.

| Test | Reproducible check |
|---|---|
| E1. History, 65 rows | The clock runs for $3(\pi+2\phi)+8=21.2857846$ units. The conformal constraint residual vanishes analytically. |
| E2. Echo, 31 rows | For $d=\pm\phi/2$, both delays are $18.911611$. The two redshifts are about $-0.690282$ and $2.228744$, respectively. |
| E3. Levels, 16 rows | The first two multiplicities are 2 and 6. The corresponding massive energies are $5/2$ and $\sqrt{41}/2$. |
| E4. Return, 32 rows | For $n=0$, $\epsilon=+1$, $\mu=2$ the first column is $(-4i/5,-3i/5)$ at one circuit. |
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
