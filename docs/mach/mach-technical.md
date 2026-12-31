# Can dust determine spacetime?

**A 3+1 construction with a free quantum spinor.** Give an observer a census of matter, organized by a measurable composition fraction. With the laws below, that census fixes the topology, line element and freely falling frames up to gauge. Redistributing a fixed total mass among the layers can change a tidal compression into a stretch. The calculation also locates round surfaces on which even the outward flash of light loses area.

> **Scope of the result.** We obtain strong determination of inertial geometry in a proposed theory of tagged dust. Two selection laws restrict the solutions of Einstein's equations. Removing those laws destroys the proof. Five particular no-go arguments each lose a premise. Their conclusions remain open wherever they can still be formulated.

### What is being proposed?

The earlier projective cosmology [P1] fixed the shape of a homogeneous spatial slice. Here we retain its projective option and replace its homogeneous fluids with inhomogeneous dust. The new ingredient is a selection of closed Lemaître–Tolman solutions by conserved matter data. We claim no new classification of smooth manifolds or priority for the constituent geometries.

| Read | Question | Decisive calculation |
|---|---|---|
| 02–05 | What fixes inertia? | Integrate a count, recover two lengths and prove uniqueness. |
| 06–09 | Is gravity attractive? | Diagonalize relative acceleration and track both null expansions. |
| 10–14 | Which proofs fail? | Identify the actual symmetry group and compute a chiral defect. |
| 15–17 | Can this be checked? | Reproduce five tests and trace assumptions to their sources. |

**Conventions.** Signature $(+---)$, $c=\hbar=1$, $G$ explicit, $\Lambda=0$. Proper time and mass multiplied by $G$ have dimensions of length. Dots and primes mean partial derivatives in $t$ and $\chi$ respectively. A round orbit has area $4\pi R^2$. Its areal radius $R$ can differ substantially from proper distance to the center.

## 02  A census without a measuring rod

**Criterion.** Use the strong test of the original audit. For fixed laws, every admissible set of material data must give exactly one inertial geometry up to diffeomorphism, without gravitational initial or boundary data. Empty matter must allow no nondegenerate universe. This concerns the connection and geodesics. Other Mach questions include dragging by independent currents [M1], [M2].

### What can an observer supply?

Two distinguishable types of equal rest mass move together. Their number currents are separately conserved. In the continuum limit $u$ is the local number fraction of type one. It labels spherical layers monotonically from 0 to 1 on a cap. Write $u=\sin^2\chi$ with $0\leq\chi\leq\pi/2$. This is a change of labels. No distance has been measured. Let $N$ be accumulated rest mass counted by particles on the cap. Supply $w(\chi)=G\,dN/d\chi$ and the following discrete matter information.

| Material record | Rule for occupied layers |
|---|---|
| One population | Each $0<u<1$ occurs once. The level $u=0$ is a single regular center. |
| Two populations | A polarity tag distinguishes two copies with identical counts. They meet smoothly at $u=1$. Each has its own center. One can use signed $\cos\chi$ on the double. |

**Global laws.** Require connected compact smooth orientable slices without boundary, ordinary interior orbits $S^2$ of a spherical action, no further sheets and a regular quadratic turn of $u$ at 1. With two caps the result is $S^3$. With one cap a regular seam pairs boundary points without fixed points. The only nonidentity map commuting with every rotation of the sphere is the antipodal map. Indeed, the stabilizer of a pole fixes just the two poles. Equivariance then fixes the map everywhere. The ball with this identification is $\mathbb{RP}^3$.

> The matter census chooses between two topologies under explicit global laws. The list of allowed orbit types and the rule against extra copies are substantive assumptions. A stress tensor observed in a small laboratory cannot provide this census.

## 03  From counts to the Einstein equations

Use hypersurface-orthogonal geodesic dust $U=\partial_t$, $T_{ab}=\rho U_a U_b$ and comoving proper time. The two additional laws are **binding by composition**, $2E=-u$, and **synchronous rest**, $\dot R(0,\chi)=0$ for every shell at a single dust time. The first fixes the Lemaître–Tolman energy function in a physically labeled coordinate. The second fixes the relative phases of all shells.

### Constraint and evolution

For the unit two-sphere line element $d\Omega^2$, the spherical dust equations [L1] on the open cap read

$$
\begin{aligned}
ds^2&=dt^2-X^2 d\chi^2-R^2d\Omega^2,\qquad X=R'/\sqrt{1+2E}=R'/\cos\chi,\\
\dot R^2&=2m/R-u,\qquad \ddot R=-m/R^2,\qquad \dot m=0,\\
m'&=4\pi G\rho R^2R',\qquad w=4\pi G\rho R^2 X .
\end{aligned}
$$

The mixed equation gives $\partial_t(R'/X)=0$. The last equality for $w$ follows by integrating density over a proper shell. Conservation gives $\partial_t(\rho X R^2)=0$ and $U(u)=0$, so each species is conserved. The invariant mass in length units satisfies $2m/R=1+g^{ab}\partial_aR\partial_bR$. A regular center imposes $m(0)=0$ in the radial variable.

$$
m(\chi)=\int_0^\chi w(x)\cos x\,dx,\qquad S(u)=\frac{m(\chi)}{\sin^3\chi},\qquad R_0=2S\sin\chi .
$$

**Admissibility test.** Require the recovered $S$ to extend smoothly to $[0,1]$ with $L=S(0)>0$ and $S_u=dS/du\geq0$. Equivalently $w=u(3S+2uS_u)$ for such an $S$. Then $X_0=2(S+2uS_u)$ and the initial extrinsic curvature vanishes. The acceleration equation applies at rest by the spatial Einstein equation. The squared constraint alone would allow spurious waiting solutions.

**Constraint check.** At rest let $d\ell=X_0\,d\chi$. Then $R_{0,\ell}=\cos\chi$. The scalar curvature of $d\ell^2+R_0^2d\Omega^2$ is $-4R_{0,\ell\ell}/R_0+2(1-R_{0,\ell}^2)/R_0^2$. Substitution gives $4\sin\chi/(X_0R_0)+2u/R_0^2=16\pi G\rho_0$, using $2m=uR_0$. The momentum constraint vanishes since the extrinsic curvature and comoving momentum density both vanish.

## 04  A regular spacetime on the common interval

Introduce the shell-dependent parameter $\eta$ by the strictly increasing function $H$. In this edition $\eta$ is generally not a global conformal time. Take

$$
F=1+\cos\eta,\quad H=\eta+\sin\eta,\quad t=S H,\quad
R=S\sin\chi\,F,\qquad -\pi<\eta<\pi .
$$

Since $dH/d\eta=F$, $\dot R=-\sin\chi\tan(\eta/2)$ and $\ddot R=-\sin\chi/(S F^2)$. These solve both radial equations even at $\eta=0$. Differentiation at fixed $t$ gives $\partial_u\eta=-S_u H/(S F)$, hence

$$
X=S F+2uS_u\left(F+H\tan(\eta/2)\right).
$$

**Regularity.** Both $F>0$ and $H\tan(\eta/2)\geq0$. Thus $X>0$ and distinct layers on a cap cannot cross. At a center, $R=\chi X(t,0)+O(\chi^3)$ with $X$ smooth and even. At the turn, $R'=m'=0$ together. The displayed formula for $X$ gives a finite positive limit, avoiding a fictitious shell singularity [L2]. Reflection across the turn and the free antipodal quotient preserve the metric and density. In particular

$$
4\pi G\rho=\frac{3S+2uS_u}{S^2 F^2 X}>0 .
$$

### Which spacetime is selected?

Use the largest open interval containing zero on which **every** dust worldline remains regular, $I=(-\pi L,\pi L)$. The model has $M=I\times\Sigma$ with the selected slice $\Sigma$. Each shell has formal lifespan $2\pi S$. At a center $4\pi G\rho=3/(L^2F^3)$ diverges at both ends of $I$. Outer regions may admit extensions. The common-interval rule is part of the theory.

On each closed subinterval of $I$ the spatial metric dominates a positive multiple of any fixed smooth reference metric on compact $\Sigma$. A future causal curve parameterized by $t$ therefore has bounded spatial speed there. An interior endpoint in time gives a spatial limit and a continuation. Every inextendible causal curve meets each slice exactly once, proving global hyperbolicity.

**A singularity test independent of trapping.** The center follows a timelike geodesic of finite proper duration $2\pi L$ with unbounded Ricci curvature. This suffices for timelike incompleteness. Compact Cauchy surfaces do not furnish the noncompactness hypothesis of the usual trapped-surface singularity argument.

## 05  The strong test and its price

**Proposition.** For every census satisfying sections 02–03 there exists precisely one solution of these laws up to diffeomorphism and origin of the dust clocks. Its Levi-Civita connection fixes parallel transport, inertial axes up to initial orientation, and unparametrized free fall. This is a statement about a complete restricted theory of classical sources.

**Proof.** The orbit rule fixes the spatial manifold. Section 03 determines $m$ by quadrature with no central mass constant. Composition then fixes $R_0$, $X_0$ and synchronous rest fixes their velocities. For each noncentral shell the smooth second-order radial equation is locally unique wherever $R>0$. Section 04 constructs that solution on the entire common interval. Limits fix the center and seam. The domain rule disallows arbitrary truncations. With $w=0$, regularity gives $m=0$. The equation $\dot R^2=-u$ forbids every layer with $u>0$. With no occupied layers there is no admissible slice. No nonsingular vacuum branch survives.

![Counts rise with composition, giving different areal and radial length functions](figures/matter.png)

*Figure 1. Example 06. For $S=L(1+s u)$, the count is $w=L u(3+5s u)$. Both panels use $u$ horizontally and lengths in units of $L$, with $s=2$. The solid right curve is $R_0$ and the dashed one is $X_0$.*

The integrated rest mass per cap is $GN_{\rm cap}=3\pi L(1+5s/4)/4$, whereas $m(\pi/2)=L(1+s)$. Rescaling counts by $a>0$ scales every length and lifetime by $a$ and density at corresponding phases by $a^{-2}$.

> **Cost.** The laws exclude rotation, gravitational radiation and free relative bang times. Einstein gravity alone permits varying the turnaround time with radius while keeping $m$ and $E$ fixed. Smooth small changes supported away from the ends give different local histories with the same counts. The additional laws carry real physical content.

## 06  What an accelerometer can measure

Dust is in free fall, $\nabla_U U=0$. A single ideal accelerometer reads zero. Neighboring freely falling clocks can nevertheless detect curvature. Use the orthonormal spatial triad $X^{-1}\partial_\chi$, $R^{-1}\partial_\theta$, $(R\sin\theta)^{-1}\partial_\phi$ away from coordinate singularities. It is parallel along $U$. The physical Jacobi lengths of infinitesimally separated comoving particles are proportional to $X,R,R$.

### Two attractions and one possible stretch

Define $K_i$ as relative acceleration per unit separation. A positive value accelerates the two particles apart. With $b=m/R^3>0$ the principal values are

$$
K_\perp=\frac{\ddot R}{R}=-b,\qquad
K_r=\frac{\ddot X}{X}=\frac{(-m/R^2)'}{R'}=2b-4\pi G\rho .
$$

The last ratio is evaluated by continuity at the turn. The trace is $-4\pi G\rho$, strictly negative. A radially stretching cloud can still focus. In terms of the mean density defined by gravitational mass, $\bar\rho=3m/(4\pi GR^3)$, radial stretching occurs exactly where $\rho<2\bar\rho/3$.

Let $h_r=\dot X/X$, $h_\perp=\dot R/R$ and $\Theta=h_r+2h_\perp$. Differentiating the logarithmic rates gives the irrotational Raychaudhuri identity directly,

$$
\dot\Theta=-\frac{\Theta^2}{3}-\frac{2}{3}(h_r-h_\perp)^2-4\pi G\rho .
$$

For a material volume $V\propto XR^2$, $\dot V/V=\Theta$. At rest $\ddot V/V=-4\pi G\rho$. Since $\Theta(0)=0$, the cloud shrinks for every $t>0$ in the model. A negative $\dot\Theta$ alone would not fix the sign of $\ddot V$ at later times.

**Light also focuses.** Einstein's equation gives $R_{ab}k^ak^b=8\pi G\rho(U\cdot k)^2>0$ for every nonzero null $k$. For affine radial rays the shear of a round front vanishes by symmetry. Its area expansion obeys $d\theta/d\lambda=-\theta^2/2-8\pi G\rho(U\cdot k)^2$ up to a caustic.

## 07  Changing the sign of a tide

At synchronous rest take $S=L(1+s u)$ with $s\geq0$. The length and density formulas give

$$
b_0=\frac{1}{8S^2},\qquad
\frac{4\pi G\rho_0}{b_0}=\frac{3+5s u}{1+3s u},\qquad
\frac{K_r}{b_0}=\frac{s u-1}{1+3s u}.
$$

At $s=0$ this is the homogeneous dust limit. All three rates of relative acceleration coincide. Holding $GN_{\rm cap}$ fixed while increasing $s$ from 0 to 2 rescales $L$ by $2/7$. It reverses the sign of the radial tide at each $u>1/2$ even though the total amount of rest mass stays the same.

![Radial tide rises through zero at composition one half, while the two angular tides stay negative](figures/tides.png)

*Figure 2. Example 07. Each acceleration per separation is divided by the local positive $b_0$. The dashed curve represents both tangential directions. The sampled model uses $s=2$.*

### A local invariant checks the interpretation

For $L=1$, $s=2$, $u=1$ the radial value is $1/504$, each angular value is $-1/72$ and $4\pi G\rho_0=13/504$. These are eigenvalues and a density in inverse length squared. The trace is $-13/504$. On the quotient the radial line at the seam has no preferred sign, but the corresponding eigenvalue is well defined.

Spherical reflection symmetry kills the magnetic Weyl tensor. Removing the isotropic Ricci part of the tidal matrix leaves trace-free eigenvalues proportional to $(2,-1,-1)$ with factor $(K_r-K_\perp)/3$ up to curvature sign. Taking eight times their squared sum gives

$$
C_{abcd}C^{abcd}=\frac{16}{3}(K_r-K_\perp)^2
=48\left(b-\frac{4\pi G\rho}{3}\right)^2 .
$$

The value changes from zero at the center to approximately $0.001344$ at the seam. A coordinate transformation of the homogeneous model cannot produce this signal.

## 08  Two light fronts decide trapping

Take a genuine round two-sphere with $0<\chi<\pi/2$. Choose the outward direction away from the selected center. Normalize the future null normals by $k_+\cdot k_-=2$. Their area expansions follow from $A=4\pi R^2$,

$$
k_\pm=\partial_t\pm X^{-1}\partial_\chi,\qquad
\theta_\pm=\frac{k_\pm A}{A}=\frac{2}{R}(\dot R\pm\cos\chi),\qquad
\theta_+\theta_-=\frac{4}{R^2}\left(\frac{2m}{R}-1\right).
$$

These normalizations need not be affine. Positive rescaling preserves the signs. When $R<2m$, both expansions are negative on collapse and positive on expansion. When $R>2m$, they have opposite signs [L3]. In particular inward acceleration can coexist with an outward front gaining area.

![Two expansions cross zero at opposite times and have the same sign at either end of the sample](figures/trapped.png)

*Figure 3. Example 08. Set $L=1$, $s=2$ and $\cos\chi=1/5$. Shading marks the past and future trapped ranges in the plot. Rates are inverse lengths. Their signs change at opposite times.*

| Dust time | Outward expansion | Inward expansion |
|---|---|---|
| 2.093655 | $+0.007395$ | $-0.137110$ |
| 2.320332 | $0$ at the exact root | $-0.145637$ |
| 2.545153 | $-0.007580$ | $-0.154480$ |

At the crossing $R=2m\simeq5.493128$ and $\dot R=-1/5$. The normal still travels locally at the speed of light. Area stops increasing because the geometry contracts. Time reflection sends $\theta_+(t)$ to $-\theta_-(-t)$.

> At $t=0$ the extrinsic curvature of the whole slice vanishes. The null expansions of any two-sided surface contained in it are opposite mean curvatures. Even a distorted surface in that slice cannot be strictly trapped.

## 09  A moving boundary of round spheres

For $L=1$, $s=2$ on collapse, $\theta_+=0$ gives $\eta_A=\pi-2\chi$. Put $f=\pi-2\chi+\sin 2\chi$. The marginal time and slope are

$$
t_A=(1+2u)f,\qquad t_A'=4\sin\chi\cos\chi\,f-4u(1+2u).
$$

The sign of $t_A'$ in the interior is that of $f-(1+2u)\tan\chi$, strictly decreasing from positive to negative. Since $t_A(0)=\pi$, $t_A(\pi/4)=\pi+2$ and $t_A(\pi/2)=0$, each $0<t<\pi$ has one marginal sphere per cap. Its larger-$\chi$ neighbors are future trapped.

![Only the descending part of the formal curve enters the spacetime, where it bounds a shaded wedge](figures/tube.png)

*Figure 4. Example 09. The upper horizontal line is the excluded time $\pi$. As time increases from 0 to $\pi$, the open physical branch moves from $\chi=\pi/2$ toward $\chi\simeq1.287075$.*

### Signature and orientation

On the tube $X_A=2u(1+6u)+4\sin\chi\cos\chi\, f$. Direct subtraction and addition give

$$
X_A-t_A'=2u(3+10u),\qquad
X_A+t_A'=8\sin\chi\cos\chi\, f+2u(2u-1).
$$

Both are positive since the branch has $u>1/2$. Thus $t_A'^2-X_A^2<0$ and the tube is spacelike. On it $\partial_t\theta_+=-2m/R^3<0$, $\theta_-<0$ and $k_-\theta_+=(1+t_A'/X_A)\partial_t\theta_+<0$. This is future outer in the indicated convention.

On $S^3$ the equator is itself a sphere, doubly marginal at rest. On $\mathbb{RP}^3$ it is a one-sided projective plane. The two normal directions interchange around a loop there. The center has zero area. Neither quotient endpoint counts as a two-sided sphere. This calculation does not locate an event horizon, classify all tilted surfaces or assume asymptotically flat infinity.

## 10  A quantum field on the recovered geometry

The spatial double can be written as unit quaternions $q=(\cos\chi,\sin\chi\,\mathbf n)$, with $\mathbf n\in S^2$ and $0\leq\chi\leq\pi$. The quotient uses $q\sim-q$. Left multiplication of an oriented imaginary quaternion basis by $q$ gives three independent vectors equivariant under the antipodal differential. They descend to the quotient. Orthonormalize in the smooth spatial metric and adjoin $U$. This constructs a global tetrad even where spherical coordinates fail.

**Spin convention.** Use the trivial spin lift relative to this oriented framing as a fixed field law. On the quotient the other lift twists around the noncontractible loop. Our selection is a convention for the probe. The classical uniqueness statement is independent of it. A tetrad rotation changes component expressions without changing the metric or free fall.

### Cauchy data and quantization

For a real constant mass $\mu\geq0$ use the spin connection of the recovered metric and gamma matrices satisfying $\{\gamma^a,\gamma^b\}=2g^{ab}I$. Write $\bar\psi=\psi^\dagger\gamma^{\hat 0}$ in the adapted frame. The equation and conserved inner product are

$$
(i\gamma^a\nabla_a-\mu)\psi=0,\qquad
(\psi,\phi)_t=\int_{\Sigma_t}\bar\psi\gamma^a U_a\phi\,dV_t .
$$

The adjoint equation gives $\nabla_a(\bar\psi\gamma^a\phi)=0$. The integrand for $\phi=\psi$ is $\psi^\dagger\psi$. Compact slices have no flux boundary. The well-posed Dirac evolution therefore extends to unitary maps between the completed Cauchy spaces. These are two-time maps in a varying geometry.

Take the canonical anticommutation relation algebra on the solution Hilbert space. With annihilation antilinear, $\{a(f),a(g)^*\}=(f,g)I$ and $\{a(f),a(g)\}=0$. The causal Dirac propagator gives the local field construction [G3]. Global hyperbolicity and spin permit Hadamard states [D1], whose short-distance singularities have the required local form.

> The field is a free probe. Choosing a state requires more information. No expectation value of its stress tensor enters the reconstruction. A self-consistent quantum source could change both the geometry and the strong Mach result.

## 11  Which global symmetries actually fail?

A local spin frame permits Lorentz rotations. A global isometry moving every event like a Minkowski boost would have to preserve the curvature of this solution. The following obstruction is intrinsic, so changing coordinates cannot remove it.

### A clock recovered from curvature

Einstein's equation gives $R^a{}_b=8\pi G\rho(U^aU_b-\delta^a{}_b/2)$. Since $\rho>0$, the unique future unit timelike eigenvector is $U$. Each time-orientation preserving isometry $\Phi$ preserves $U$ and its dual $dt$. Hence $t\circ\Phi=t+C$ by connectedness. A translation maps the bounded range $I$ onto itself only when $C=0$.

Thus connected global isometries preserve each slice. Commutation with $U$ makes the spatial map independent of $t$. At rest with $s=2$ the invariant density is strictly decreasing with $u$. Indeed,

$$
\frac{d}{du}\log\rho_0=
\frac{10}{3+10u}-\frac{6}{1+6u}-\frac{4}{1+2u}<0 .
$$

The first two terms already have a negative sum. An isometry fixes $u$, acts by a round-sphere isometry on each orbit and cannot rotate different layers independently without generating radial cross terms. The connected group is therefore $SO(3)$, on either spatial choice. Discrete symmetries include time reflection.

### A specific failure for boosts

Take radial events separated by a nonzero sufficiently small $\Delta\chi$ and by $\Delta t=X_0\Delta\chi/2$ with $X_0$ evaluated at the first event at rest. They are spacelike separated in a convex normal neighborhood. Every connected isometry keeps their nonzero dust-time difference. In Minkowski space a boost makes such a pair simultaneous.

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

For a Lorentz-covariant conserved current the charged massless bound concerns $|h|>1/2$. For a Lorentz-covariant conserved stress tensor carrying four-momentum the bound concerns $|h|>1$ [T3]. The proof compares matrix elements between massless one-particle states at different momenta and takes a forward limit.

**Explicit failure for both statements.** There is no commuting spacetime translation four-tuple $P_a$ with a Lorentz orbit of null momentum eigenstates. The comparison of $p$ and $p'$ by global boosts fails. Local conservation, including that of the Dirac current, remains meaningful. A massless spinor itself lies below both exclusions. This gives no example of a charged massless spin-three-halves particle or a composite graviton.

## 13  A regulator that fails a lattice premise

### 4. Nielsen–Ninomiya

The net-chirality obstruction [T4] and a free Euclidean formulation [T5] use specific hypotheses on a lattice operator. The latter asks for a smooth periodic momentum symbol, suitable continuum behavior, absence of unwanted zeros and ordinary anticommutation with $\gamma_5$. A manifold alone cannot choose the operator.

On the $t=0$ slice take a finite irregular graph of short geodesic edges. Use four-component Euclidean Clifford matrices, a unit tangent $n_{ij}$ at $i$ pointing to $j$, length $d_{ij}$ and spin parallel transport $U_{ij}$ from $j$ to $i$. In parallel frames $\gamma_5$ is constant and anticommutes with $\gamma(n)$. Take the following spatial blocks with a Wilson term,

$$
D_{ij}=\frac{(\gamma(n_{ij})-rI)U_{ij}}{2d_{ij}},\qquad
D_{ii}=\sum_{j\sim i}\frac{rI}{2d_{ij}} .
$$

Nonedges give zero. Reversing the tangent makes the kinetic part skew-adjoint in counting measure. The Wilson part is a covariant graph Laplacian with positive edge weights for $r>0$. A centered Euclidean time difference with $\gamma_4$ can be appended on an auxiliary time grid. It leaves the equal-time spatial blocks unchanged.

![The anticommutator norm is zero without the Wilson term and increases on short edges when it is present](figures/wilson.png)

*Figure 5. Example 10. A radial edge from the center has $d=\int_0^\chi X_0\,dx=8\chi-3\sin 2\chi$. Sixteen edge tests compare $r=1$ with $r=0$.*

On any edge $\{\gamma_5,D\}_{ij}=-r\gamma_5 U_{ij}/d_{ij}$. Its Frobenius norm is $2|r|/d_{ij}$ since the spin matrices are unitary. The first nonzero value is about $20.2742$. This explicitly breaks exact naive chirality. There is also no periodic four-momentum symbol on this irregular graph. We have proved neither convergence of this discretization nor absence of doublers.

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
| Nielsen–Ninomiya | Exact naive chirality for $r=1$ and periodic symbol | Spectrum and continuum limit |
| Haag comparison | Spatial translations, boosts and spectral argument | Unitary implementation in a chosen representation |

**Why a blanket exemption fails.** Even at finite volume the continuum Cauchy space has infinitely many orthogonal spinor modes, for instance smooth data supported in disjoint small balls. A finite-dimensional Hilbert space cannot represent all their CAR faithfully. Indeed $n$ modes generate the full $2^n$ by $2^n$ matrix algebra, so every nonzero unital representation needs dimension at least $2^n$ for every $n$. This obstruction uses none of the failed assumptions. Curved-spacetime spin and statistics results also exist under additional axioms [G7].

> A missing premise removes a particular implication as a proof tool. A counterexample would have to meet every premise and violate the conclusion.

## 15  How to reproduce or challenge the result

**Units and sampling.** All five programs in each language use $L=1$, $s=2$. The same open-cap calculations apply on either topology. Row indices start at zero. Each file gives the example number, the index and five real fields. The figure lines interpolate samples. Formulae for the physical endpoints take precedence over floating-point residue.

| Example | Sample rule | Independent check |
|---|---|---|
| 06. Census | $u=k/16$, 17 rows | Integrate $w\cos\chi$ and differentiate the radius. |
| 07. Tides | Same 17 fractions | Differentiate the acceleration and take the tidal trace. |
| 08. Light | $\eta=(k-13)\arcsin(1/5)/5$, 27 rows | Differentiate the parametric radius and verify compactness. |
| 09. Tube | $\chi=k\pi/64$, 33 rows | Differentiate $t_A$ and use the mass derivative on the tube. |
| 10. Spin | Two values of $r$ for $\chi=j\pi/64$, $j=1,\ldots,16$ | Integrate distance and form the full matrix anticommutator. |

**Evidence.** The 30 local programs use Python, Cargo Rust, Clang C17 under Ubuntu on WSL2, WolframScript, Maple and MATLAB. Both Maple interfaces gave identical bytes. A separate Python calculation with 60 decimal digits checked 756 rows and 3,780 scalar values. Maximum absolute discrepancy was below $1.09\times10^{-13}$ against a $10^{-10}$ tolerance. Example 09 includes the formal outside branch and endpoint limits for plotting. Only rows 27–31 lie on the open physical tube.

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
