# Dirac fields on a twisted universe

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

A theorem establishes $H\Rightarrow C$. Showing $\neg H$ leaves $C$ undecided by that theorem. A model with $\neg H$ and $\neg C$ could realize a new physical possibility outside its scope. A counterexample to the theorem itself would require $H$ and $\neg C$. Some conclusions here lose even their meaning when the relevant particles or observables are unavailable.

**Reading order.** Sections 02–06 construct the geometry and field. Sections 07–08 test Mach's principle. Sections 09–13 analyze the five theorems. Section 14 collects open questions. Sections 15–21 audit the distinct teleparallel model. Sections 21–24 give sources and provenance, 25–26 test alternative assumptions, and 27 records corrections. We use $\hbar=c_{\rm light}=1$ and signature $(+---)$.

**A second failure.** The saved answer defines distance using a single matter clock. On every connected time slice its proposed normalization vanishes, even with matter present. Its cosmological bounce is also excluded by its own constraint.

## 02  A mapping torus and its spin structure

Write $v=(x,y)$ and $\Omega(v,v')=xy'-yx'$. Take the simply connected real Heisenberg group and a lattice in symmetric coordinates,

$$
H=\mathbb R^2\times\mathbb R,\qquad
(v,z)(v',z')=(v+v',z+z'+\tfrac12\Omega(v,v')),\qquad
\Gamma=\mathbb Z^2\times\tfrac12\mathbb Z .
$$

For lattice vectors the cross term is half-integral. Inversion negates all three coordinates. Reducing the two horizontal coordinates and then the central coordinate gives a compact fundamental cell. Use the **left** quotient $\Sigma=\Gamma\backslash H$ so the left-invariant forms descend,

$$
\alpha=dx,\qquad \beta=dy,\qquad
\eta=dz+\tfrac12(y\,dx-x\,dy),\qquad d\eta=-\alpha\wedge\beta .
$$

The projection to $(x,y)\bmod 1$ makes $\Sigma$ a circle bundle over a two-torus. The central period is $1/2$. The normalized curvature $d(2\eta)$ has integral $-2$ over the oriented base. In particular the bundle is nontrivial. This lattice is a convenient explicit choice. The original response specified none.

### The twist has a neutral direction

$$
A=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad F(v,z)=(Av,z),\qquad
M_{\rm cyc}=(\mathbb R\times\Sigma)/\langle (t,p)\mapsto(t+T,Fp)\rangle .
$$

Here $T>0$. Since $\det A=1$, $F$ preserves $\Omega$ and the lattice. The induced diffeomorphism fixes the identity coset $p_0$. The eigenvalues on the base are $(3\pm\sqrt5)/2$, but the central eigenvalue is $1$. Gemini's suggested hyperbolicity holds on the base only. The real powers of this positive symmetric $A$ define an action on $H$. The semidirect product with $\mathbb R$, quotiented on the left by the corresponding lattice, realizes this mapping torus as a solvmanifold.

### Why spin works here

Put $\xi=(\alpha,\beta)^{\mathsf T}$ and $\xi_t=A^{-t/T}\xi$. Pullback under the deck map sends $\xi_{t+T}$ to $\xi_t$ and preserves $\eta$ and $dt$. These four forms trivialize the cotangent bundle. Thus $w_1=w_2=0$, and the time-oriented metric below has a spin lift. In general one must check that a fiber spin structure is preserved up to isomorphism and choose a lift for the gluing. Orientation alone checks only $w_1$.

**Why the distinction matters.** On $S^1\times S^2$, send $(s,p)$ to $(s,R_s p)$, where $s$ is an angle and $R_s$ rotates about the polar axis by $s$. This orientation-preserving diffeomorphism fixes the north-pole circle pointwise. Along it the derivative rotates its normal plane once. Its lift changes sign after one circuit, exchanging the two spin structures. Neither extends over that mapping torus. Our explicit frame avoids precisely this obstruction.

## 03  The causal obstruction and its repair

For positive lengths $a,b,c$, choose the following representative of Gemini's metric prescription. A square of a one-form denotes its symmetric tensor square.

$$
h_t=a^2(\xi_t^1)^2+b^2(\xi_t^2)^2+c^2\eta^2,\qquad
g_{\rm cyc}=dt^2-h_t .
$$

The coframe calculation ensures descent. Although $dt$ descends, $t$ has no single-valued real lift on the quotient. The path $s\mapsto [s,p_0]$ closes after $T$ and has tangent norm squared $+1$. Its elapsed proper time is $T$. An arbitrary twist need not fix a point, but changing the twist cannot make a compact boundaryless spacetime globally hyperbolic. Global hyperbolicity gives a splitting by a real Cauchy time, $M\simeq\mathbb R\times S$ [G1]. A compact $M$ cannot have such a splitting.

![A time circle returns to one event. A line retains distinct events at all elapsed periods.](figures/clocks.png)

*Figure 1. On the left the identity coset supplies a closed observer. On the right the deck transformation relates distinct events on the temporal cover.*

### Two useful versions with open time

**Faithful lift.** Drop the identification and keep $g=dt^2-h_t$ on $M=\mathbb R\times\Sigma$. The deck map remains a discrete isometry. The temporal loop and the spacetime monodromy as a topological identification disappear. Alternatively replace $t/T$ in the exponent by a smooth switch from 0 to 1, constant outside a finite interval. This gives static ends for comparing states [G4].

**Solvable reference model.** Set $h_t=h_0=h$. This ultrastatic product keeps the nontrivial spatial circle bundle and sacrifices the evolving twist. Its spectrum and ground state are accessible. Use this version below unless otherwise stated.

**Proof for both.** On every finite time slab, smoothness and compactness give $h_t\geq C h$ for some $C>0$. A future causal curve parametrized by $t$ has $h$-speed at most $C^{-1/2}$. A finite time endpoint would give a spatial limit and a causal extension. Thus each inextendible causal curve meets every slice exactly once. This proves the Cauchy property without assuming geodesic completeness.

**If one keeps the circle.** Let $U(T,0)$ evolve spinors on the faithful lift and let $\widehat F_p$ be the chosen spin gluing map. Descending data $f$ must satisfy $(U(T,0)f)(Fp)=\widehat F_p f(p)$. This is a global consistency condition on initial data. No argument has been given that arbitrary data satisfy it. Special consistent solutions would still leave the Cauchy obstruction intact.

## 04  From the Dirac equation to a quantum field

On the ultrastatic product choose the spin structure periodic in the global spatial frame. Write $e_a{}^\mu$ for an orthonormal tetrad, $\gamma^{ab}=[\gamma^a,\gamma^b]/2$ and $\{\gamma^a,\gamma^b\}=2\,\mathrm{diag}(1,-1,-1,-1)^{ab}I$. Define $\omega_{\mu ab}=g(e_a,\nabla_\mu e_b)$ with $\nabla$ Levi-Civita. Our free equation with $m>0$ is

$$
D_m\psi=\left[i\gamma^a e_a{}^\mu
\left(\partial_\mu+\tfrac14\omega_{\mu bc}\gamma^{bc}\right)-m\right]\psi=0 .
$$

**Cauchy dynamics.** The principal symbol squares to the metric quadratic form up to the Fourier sign convention. Composing with the opposite mass gives a wave operator up to sign and lower-order terms. Global hyperbolicity supplies the advanced and retarded Green operators and unique smooth evolution [G3]. For solutions the current $\bar\psi\gamma^\mu\phi$ has zero divergence. Stokes' theorem gives a positive, slice-independent inner product

$$
(\psi,\phi)_t=\int_{\Sigma_t}\bar\psi\gamma^\mu n_\mu\phi\,dV_h,\qquad
\bar\psi=\psi^\dagger\gamma^0 ,
$$

where $n$ is the future unit normal. In an adapted frame the integrand is $\psi^\dagger\phi$. The completed Cauchy space is $\mathcal K=L^2(\Sigma,S\oplus S)$ for the rank-two spatial spin bundle $S$.

### The algebra and one physical state

Use the complex canonical anticommutation relations (CAR), with $a(f)$ antilinear and the inner product linear in its second entry,

$$
\{a(f),a(g)^*\}=(f,g)I,\qquad \{a(f),a(g)\}=0 .
$$

The causal propagator associates spacetime smearings to solutions. Causal support gives anticommutation at spacelike separation and commutation of even observables there. For the spatial self-adjoint Dirac operator $D_\Sigma$, a choice of constant spin basis gives

$$
H_m=\begin{pmatrix}m&D_\Sigma\\D_\Sigma&-m\end{pmatrix},
\quad H_m^2=(D_\Sigma^2+m^2)I_2,\quad
P_m=\mathbf 1_{(0,\infty)}(H_m).
$$

The Sobolev domain is $H^1$ for $H_m$. Spectral splitting gives the ground state with $\langle a(f)a(g)^*\rangle=(f,P_mg)$, complementary filled projection $1-P_m$ and higher moments fixed by fermionic Wick expansion. This pure quasifree state is Hadamard, with the physical short-distance singularity [G4]. A general time-dependent lift needs its own choice of state. This construction establishes a free theory on a prescribed metric.

## 05  What the torsion term can do

There are three different structures in play. The map $F$ glues a manifold. Curvature measures the failure of parallel transport to return a vector unchanged around small loops. Torsion is the antisymmetric part of an affine connection in a coordinate basis. Fixing one of these structures does not fix the other two.

### Normalize the connection before varying it

For a metric-compatible connection write $\widetilde\nabla_\mu V^\lambda=\nabla_\mu V^\lambda+K^\lambda{}_{\mu\nu}V^\nu$ and $K_{\mu ab}=g(e_a,K_\mu e_b)=-K_{\mu ba}$. The component order in these two expressions differs because $\mu$ is the derivative slot. Then

$$
T^\lambda{}_{\mu\nu}=K^\lambda{}_{\mu\nu}-K^\lambda{}_{\nu\mu},\qquad
\widetilde\nabla^S_\mu=\partial_\mu+
\tfrac14(\omega_{\mu ab}+K_{\mu ab})\gamma^{ab}.
$$

The same spin representation acts on both connection pieces. With these definitions an extra factor $1/2$ on the contorsion in Gemini's equation is unwarranted. Changing conventions requires defining the rescaled tensor. A prescribed smooth totally antisymmetric torsion adds a zeroth-order term and leaves the characteristic cone unchanged. The trace-free case avoids an extra torsion-trace issue in integration by parts.

### When matter sources torsion

Take minimal Einstein–Cartan gravity, independent tetrad and metric-compatible connection, no torsion kinetic term and the real, symmetrized Dirac Lagrangian. Use $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$, $\mathrm{Ric}(Y,Z)=\mathrm{tr}(X\mapsto R(X,Y)Z)$ and $T_{\mu\nu}=2\,\delta S_{\rm mat}/(\sqrt{|g|}\,\delta g^{\mu\nu})$ in the metric formulation. With $\kappa=8\pi G$, the density divided by $\sqrt{|g|}$ reads

$$
-\frac{\widetilde R}{2\kappa}+
\frac i2\left(\bar\psi\gamma^\mu\widetilde\nabla^S_\mu\psi-
(\widetilde\nabla^S_\mu\bar\psi)\gamma^\mu\psi\right)-m\bar\psi\psi .
$$

After a divergence is removed the gravity term is quadratic in contorsion, while the spin coupling is linear. The Cartan equation is algebraic. For minimal Dirac matter its solution has $T_{abc}\propto\kappa\epsilon_{abcd}J_5^d$ with $J_5^d=\bar\psi\gamma^d\gamma^5\psi$ and $\gamma^5=i\gamma^0\gamma^1\gamma^2\gamma^3$. Eliminating torsion produces a contact term proportional to $\kappa J_5^aJ_{5a}$ [G5] [G6]. Only the tensor structure is used here.

> **Vacuum test.** Removing the spin source sets this torsion to zero. It leaves the gluing map intact and allows nondegenerate vacuum geometry. With a spin source the resulting cubic spinor equation is nonlinear. Quantizing that interaction and establishing mass generation are separate problems.

## 06  A spectrum that can be checked by hand

Let $\theta^1=a\alpha,\ \theta^2=b\beta,\ \theta^3=c\eta$ be the orthonormal spatial coframe, with dual $E_i$ and $q=c/(ab)>0$. The sole independent nonzero bracket is $[E_1,E_2]=qE_3$. The Koszul formula gives, with $\nabla_i=\nabla_{E_i}$,

$$
\begin{aligned}
\nabla_1 E_2&=-\nabla_2 E_1=(q/2)E_3,&
\nabla_1 E_3&=\nabla_3 E_1=-(q/2)E_2,\\
\nabla_2 E_3&=\nabla_3 E_2=(q/2)E_1,&
\nabla_i E_i&=0\quad\text{(no sum)} .
\end{aligned}
$$

Use $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$. For example $R(E_1,E_2)E_2=-(q^2/4+q^2/2)E_1$. The sectional curvatures in planes $12,13,23$ are $-3q^2/4,q^2/4,q^2/4$, hence $R_h=-q^2/2$. This anisotropy concerns spatial isometries. Local orthonormal frames still have Lorentz gauge freedom.

### An exact subsector

Choose spatial Clifford multiplication $C_j=i\sigma_j$ with Pauli matrices $\sigma_j$, so $C_1C_2C_3=I$. Write $\Gamma_{ijk}=h(\nabla_i E_j,E_k)$. In the periodic frame the Riemannian Dirac operator is

$$
D_\Sigma=\sum_i C_i E_i+
\tfrac14\sum_{ijk}\Gamma_{ijk}C_i C_j C_k
=\sum_i C_i E_i+\tfrac q4 I .
$$

Indeed the three derivative directions contribute $q,q,-q$ to the triple sum before multiplication by $1/4$. Reversing the Clifford convention reverses the overall sign of $D_\Sigma$. Compare the full spectrum with [G2], allowing for conventions.

A spinor independent of $z$ is periodic in $x,y$. On $e^{2\pi i(rx+sy)}v_0$ with $(r,s)\in\mathbb Z^2$ and constant two-spinor $v_0$, the spatial matrix and eigenvalues are

$$
\tfrac q4 I-2\pi\left(\tfrac ra\sigma_1+\tfrac sb\sigma_2\right),
\qquad \lambda_\pm=\tfrac q4\pm2\pi\sqrt{r^2/a^2+s^2/b^2}.
$$

The four-component energies are $\pm\sqrt{m^2+\lambda_\pm^2}$. For $a=b=L$, $c=8\pi L$, mode $(1,0)$ has $\lambda_-=0$. A massless test field then has a zero mode. The geometry alone guarantees no positive gap throughout this family. A finite-volume excitation energy and the coefficient $m$ of a local mass term are different observables.

### An exactly solvable torsion variant

Keep the metric fixed and add $\frac{u}{2}\epsilon_{ijk}E_k$ to $\nabla_i E_j$, summing over $k$, with constant real $u$ of inverse-length dimension and no time components. This gives a metric connection with spatial torsion $u\epsilon_{ijk}E_k$. Its spatial Dirac operator shifts by $(u/8)\sum\epsilon_{ijk}C_i C_j C_k=3uI/4$. Replace $D_\Sigma$ by $D_\Sigma+3uI/4$ in section 04. The shift is bounded and self-adjoint. The massive Hamiltonian still squares to a positive operator bounded below by $m^2$. This is externally prescribed torsion. The Cartan equation would require a matching spin source.

## 07  A vacuum counterexample on the same space

**Operational choice.** Mach's principle has several formulations [M1] [M2]. Test the strong version invoked in the proposal. Matter alone must select inertial geometry up to gauge, with no independent gravitational initial data and no nondegenerate empty universe. By contrast, a weaker question asks which components of an initial slice respond to a specified current after other data have been fixed.

For the prescribed metric in section 04, $\psi=0$ is a classical solution on exactly the same geometry. The quantum vacuum also differs conceptually from turning off a classical field. It may have nonzero renormalized stress energy. For dynamical gravity, the spin-free vacuum sector of the minimal theory in section 05 reduces to ordinary vacuum general relativity. Test that sector directly.

### The constraint equations

Set $\Lambda=0$. Use positive $h$ and define the sign of the momentum density $J$ by the second equation. For second fundamental form $K$ (distinct from the contorsion in section 05), $\tau=\mathrm{tr}_h K$, energy density $\rho$ and spatial derivative $D$, the constraints are

$$
R_h+\tau^2-|K|_h^2=16\pi G\rho,\qquad
D^j(K_{ij}-\tau h_{ij})=8\pi G J_i .
$$

Choose the nilmanifold metric of section 06 and $K=Hh$ with constant $H$. Then $J=0$, $\tau=3H$ and $|K|^2=3H^2$, giving

$$
16\pi G\rho=-q^2/2+6H^2 .
$$

**Empty data.** Take $H=\pm q/\sqrt{12}$. Both constraints hold with $\rho=J=0$. Choose vacuum, with no matter fields at all. The smooth vacuum development theorem gives a globally hyperbolic spacetime containing these data [M3] [M4]. Its spatial metric is nondegenerate. No claim of eternal regularity, ultrastatic evolution or descent to the time circle is needed.

**Positive matter data.** Take $H=q/2$. Now $\rho=q^2/(16\pi G)>0$, consistent for instance with initially comoving dust. Integrating gives $\int_\Sigma\rho\,dV_h=\rho\,abc/2>0$. The gravitational terms balance this energy. Compactness supplies no law requiring the matter contribution alone to integrate to zero.

### A separate test of the proposed metric

In the lifted metric of section 03, $\det A=1$ fixes the spatial volume form in time. Thus $\tau=\pm\partial_t\log\sqrt{\det h_t}=0$. The new horizontal coframe preserves the area form, so $R_{h_t}=-q^2/2$ as before. The torsion-free Einstein constraint would require $16\pi G\rho=-q^2/2-|K|^2<0$. The ultrastatic case has $K=0$. Both are useful prescribed backgrounds. Neither is a self-consistent nonnegative-density solution under these assumptions. The vacuum data above use a different evolution.

## 08  How much can a matter current determine?

The momentum constraint offers a precise replacement for a vague global inertia claim. On a closed slice with constant $\tau$, write the trace-free part of $K$ as a divergence-free tensor $\sigma$ plus a longitudinal part $LW$ [M3],

$$
K=\tfrac{\tau}{3}h+\sigma+LW,\quad
(LW)_{ij}=D_iW_j+D_jW_i-\tfrac23 h_{ij}D_kW^k,\quad
D^j(LW)_{ij}=8\pi G J_i .
$$

Here $\sigma$ is also trace-free. Integrating by parts for any smooth $X$ gives

$$
8\pi G\int_\Sigma X^iJ_i\,dV_h
=-\tfrac12\int_\Sigma (LX)^{ij}(LW)_{ij}\,dV_h .
$$

The source must be orthogonal to conformal Killing fields. This condition replaces an ill-defined sum of vectors from different tangent spaces. For general nonconstant $\tau$, testing the original momentum constraint against Killing fields still gives zero. There is no general componentwise zero-momentum law.

The elliptic self-adjoint operator $\mathrm{div}\,L$ has kernel $\ker L$ by this identity. On a closed manifold the Fredholm alternative gives $W$ modulo this kernel for compatible smooth $J$. Thus $LW$ is unique given $h$ and the source. Solving the other constraint remains necessary.

### An explicit current on the nilmanifold

Let $J=j\theta^1$ with constant $j$, take $W=wE_1$, $\sigma=0$ and $\tau=3H$. The connection in section 06 gives $(LW)_{23}=(LW)_{32}=-qw$, with all other entries zero. The divergence is $-q^2w\theta^1$. Consequently

$$
w=-\frac{8\pi G j}{q^2},\qquad
s=K_{23}=\frac{8\pi G j}{q},\qquad
16\pi G\rho=6H^2-\frac{q^2}{2}-2s^2 .
$$

For fixed $j$ and $q$ take $|H|$ large enough that $\rho>|j|$. These are admissible matter projections, for example for tilted dust with speed $|j|/\rho$ and rest density $\rho-j^2/\rho$. Changing $j$ at fixed $H$ changes the required density too. This is a constraint calculation with a specified source, independent of the free Dirac model.

### Same initial matter, different shear

Set $j=0$ and start with the positive dust data $H_0=q/2$ of section 07. Now add $\sigma=\mathrm{diag}(d,-d,0)$ in the orthonormal frame and choose $H_d^2=H_0^2+d^2/3$. The connection gives $\mathrm{div}\,\sigma=0$. Its squared norm $2d^2$ cancels the increase in $6H^2$. The same $h$, density and initial dust velocity admit different shear norms, an invariant distinction on the marked slice.

> **Limit.** The current fixes one part of the shear. Complete matter histories were never held fixed. A prediction for gyroscope precession would require evolution and a physical reference frame.

## 09  What scattering symmetries can establish

### 1. Coleman–Mandula

**Scope.** Consider the ordinary massive four-dimensional setting of [T1]. A connected unitary symmetry group contains a subgroup locally isomorphic to the Poincaré group. Symmetries preserve one-particle states, act by tensor products on multiparticle states and commute with the scattering operator. One needs positive-energy particle types with finite species count below each finite mass bound, weak analyticity of elastic amplitudes, genuine scattering for incident pairs away from exceptional energies, and regularity of the generator kernels as distributions. The conclusion is a local direct product of Poincaré and internal symmetries.

**Test.** The cyclic version has neither a Cauchy evolution nor the usual temporal asymptotic regions. The lifted models have Cauchy evolution. The ultrastatic model has time translations, but the spatial curvature from section 06 excludes the full group of Minkowski motions as spacetime isometries. Spatial momenta do not provide ordinary continuous mass shells. Also, the free theory lacks the required nontrivial scattering. An arbitrary abstract symmetry of a Hilbert space cannot fill these roles.

For an explicit surviving symmetry, let $U_\vartheta\psi=e^{i\vartheta}\psi$. Every spin lift $V_f$ of a spin-preserving spatial isometry commutes with this constant phase. Thus even with the missing hypotheses there is an elementary commuting example. A nontrivial mixture would require new conserved generators, their algebra and an action on physical observables.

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

The two restrictions in [T3] concern matrix elements of local operators between physical massless states in a Lorentz-invariant Minkowski theory. Let $\lambda$ now denote helicity. Use the usual normalization of momentum eigenstates and require the appropriate Lorentz-covariant matrix elements, conservation and a well-defined forward limit that reproduces the charge or momentum.

| Operator and charge | Restriction |
|---|---|
| Conserved four-current $J^\mu$ | A massless particle with helicity magnitude greater than $1/2$ cannot carry a nonzero charge of that current. |
| Conserved stress tensor $T^{\mu\nu}$ | A massless particle with helicity magnitude greater than $1$ cannot carry four-momentum generated by that tensor. |

### Why the thresholds differ

For distinct, noncollinear future null momenta, boost to the center-of-momentum frame where their spatial parts are opposite. Equal-helicity initial and final states have opposite angular momentum projections on their common axis. The matrix element must accommodate a projection change of $2|\lambda|$. A four-vector supplies projections at most one in magnitude and a rank-two tensor at most two. Covariance transports the resulting zero back. Taking the forward limit conflicts with a nonzero charge or momentum above the corresponding bound. This argument uses no interacting S-matrix.

### Apply the test to the repaired geometry

Local changes of orthonormal frame still act by Lorentz transformations. What is missing is the global family of flat-space momentum and helicity states and their transformation law that the argument uses. The massive field constructed here provides no massless high-spin candidate in the first place.

A local covariantly conserved matter tensor is perfectly possible. For a symmetric on-shell tensor $T$ with $\nabla_\mu T^{\mu\nu}=0$ and a Killing vector $X$ in the torsion-free model,

$$
\nabla_\mu(T^{\mu\nu}X_\nu)=T^{\mu\nu}\nabla_{(\mu}X_{\nu)}=0,\qquad
Q_X=\int_{\Sigma_t}n_\mu T^{\mu\nu}X_\nu\,dV_h .
$$

**Example.** The ultrastatic Killing field $\partial_t$ defines a conserved matter energy. This single charge falls short of a Poincaré four-vector of translation generators. Gemini's suggestion that only pseudotensors or zero-energy constraints remain conflates matter stress with the separate localization problem for gravitational energy. Any emergent flat-space limit must be checked again.

## 11  Doubling depends on a lattice operator

### 4. Nielsen–Ninomiya

The original result [T4] constrains the net chirality of Weyl species in a class of lattice models. For a precise test, take the free four-dimensional Euclidean translation-invariant Dirac formulation in section 2 of [T5]. With lattice spacing $\ell$, these four requirements cannot hold simultaneously.

**Locality and periodicity.** The momentum symbol $D(p)$ is analytic and periodic in every component with period $2\pi/\ell$.

**Continuum behavior.** Near zero, $D(p)=i\sum_\mu\gamma_\mu p_\mu+O(\ell |p|^2)$ with Euclidean Clifford matrices.

**Single zero.** The symbol is invertible away from zero modulo the periods.

**Naive chiral symmetry.** $\gamma_5D+D\gamma_5=0$ exactly.

### A diagnostic you can calculate

For the central difference, $D(p)=i\sum_\mu\gamma_\mu\sin(\ell p_\mu)/\ell$. Each component has two inequivalent zeros, so four dimensions give $2^4=16$ corners modulo periodicity. The derivative signs at a corner multiply to $(-1)^k$ if $k$ components equal $\pi/\ell$. There are eight of each orientation. This is a demonstration for that operator, independent of any proposed discretization of $\Sigma$.

![Periodic sine symbol with one rising and one falling zero per period](figures/doubling.png)

*Figure 2. Set u equal to momentum times lattice spacing. The two marked endpoints are identified. The slopes of the two inequivalent zeros have opposite signs.*

### What would resolve the claim?

The discrete subgroup $\Gamma$ identifies points of a smooth space. It supplies no numerical mesh, spinor hopping rule or ultraviolet cutoff. Noncommuting translations alone do not count chiral modes. Specify a family $D_\ell$, its spin transport, adjoint, locality, chiral relation and continuum spectrum. For a gauge theory check anomaly consistency too. A known change is the Ginsparg–Wilson relation $\{\gamma_5,D\}=\ell D\gamma_5D$ [T5]. Realizing such a regulator here would require further work.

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

Fix the ultrastatic metric, periodic spin frame and identity identification of the **equal-time** CAR algebra. Consider two positive masses $m\ne m'$. Section 04 gives pure quasifree polarizations $P_m,P_{m'}$. The projection case of the CAR equivalence criterion (Theorem 1 of [T9]) requires $P_m-P_{m'}$ to be Hilbert–Schmidt. For projections the square roots are the projections themselves. The complementary projections give the same test, and pure representations are irreducible.

### Reduce the question to two by two matrices

For each spatial eigenvector with eigenvalue $\lambda$, put $E_m=\sqrt{\lambda^2+m^2}$. The corresponding block of the positive projection and the squared Hilbert–Schmidt distance between blocks are

$$
\begin{aligned}
P_m(\lambda)&=\tfrac12\left[I+\frac{\lambda\sigma_1+m\sigma_3}{E_m}\right],\\
d_\lambda^2&=\mathrm{tr}\big[(P_m(\lambda)-P_{m'}(\lambda))^2\big]\\
&=1-\frac{\lambda^2+mm'}{E_m E_{m'}}
=\frac{(m-m')^2}{2\lambda^2}+O(|\lambda|^{-4}).
\end{aligned}
$$

This follows from $\mathrm{tr}(\sigma_i\sigma_j)=2\delta_{ij}$. A useful exact check is $(E_m E_{m'})^2-(\lambda^2+mm')^2=\lambda^2(m-m')^2$. Every summand is nonnegative.

### The center-independent modes already diverge

Take only the plus branch from section 06 and the integer pairs with $\max(|r|,|s|)=N\ge1$. The shell contains $(2N+1)^2-(2N-1)^2=8N$ orthogonal spatial modes. For fixed $a,b,c$, their positive eigenvalues grow between two positive multiples of $N$. Therefore, for some constant $C>0$ and sufficiently large $N_0$,

$$
\|P_m-P_{m'}\|_{\rm HS}^2
\ \ge\ \sum_{N=N_0}^{\infty}8N\,\frac{C}{N^2}
\ =\ \infty .
$$

> **Conclusion.** On this same compact spatial manifold the two Fock representations fail the equivalence test under the stated identification. This is an ultraviolet obstruction. Long wavelengths play no role.

Each vacuum is a state for its own mass and evolution. D'Antoni and Hollands [G8] prove local quasi-equivalence of quasifree Hadamard states for a fixed free Dirac field. We changed the mass and tested global intertwining under a specified identification of Cauchy data. This is stronger than abstract isomorphism of Hilbert spaces. The counterexample to finite-volume uniqueness is independent of Haag's theorem.

**Numerical check.** In common units take $a=b=c=1$, $m=1$ and $m'=2$. The plus-branch partial sums over shells 1 through 8, 32 and 128 are 0.1963030, 0.3024184 and 0.4116735. The shell bound proves divergence even though the growth is slow.

## 14  A research model with explicit limits

### Choose the model that answers the question

| Layer | Inputs and justified output |
|---|---|
| Geometry | The specified lattice, base twist and coframe give a compact spin mapping torus. A closed timelike observer excludes global hyperbolicity. |
| Free field | The cover restores a Cauchy problem. Its ultrastatic specialization gives a free Hadamard state and the explicit sector in section 06. |
| Gravity | The same spatial manifold carries separate vacuum and matter data. After fixing geometric inputs, the momentum constraint determines longitudinal shear. |
| Interactions | Einstein–Cartan elimination suggests a local effective interaction. No coupled quantum solution or dynamically generated fermion mass has been derived. |

### A quantitative experiment

For $a=b=L$ and $c=\chi L$, compare the two center-independent modes at $(1,0)$ on the ultrastatic product. Their energy magnitudes obey

$$
L^2 E_\pm^2=(mL)^2+(\chi/4\pm2\pi)^2,\qquad
L^2(E_+^2-E_-^2)=2\pi\chi .
$$

The common mass term cancels. The difference of squared frequencies is a direct diagnostic of the supplied geometry in this model. At $\chi=8\pi$ the lower energy equals $m$. Holding $m$ fixed and changing $\chi$ moves the levels without creating a new mass term. This prediction is internal to the model. No observation of cosmological topology is claimed.

### What a stronger theory would have to supply

**Inertia.** Choose a specific matter action and evolution, prescribe which gravitational data remain free, and compute relational observables. One example is the precession of a Fermi–Walker transported axis relative to identified matter worldlines. A uniqueness claim must exclude inequivalent geometries with identical specified matter data. A no-vacuum postulate would require new dynamics or restrictions justified independently.

**Particles and symmetries.** Define which observables count as particles, charges and collision amplitudes. A decompactification or local flat limit can restore assumptions lost in finite volume. Test that limit explicitly before inferring a new particle sector. Similarly, test the ultraviolet regulator separately from the cosmological topology.

**Reproducibility.** The accompanying Python check evaluates the Lie brackets, curvature, spin term, current example, shell counts, projections and lattice signs. It checks algebraic steps. The causal and infinite-sum conclusions rely on the proofs above.

## 15  The saved proposal and its missing space

**A second answer.** The 77-page Google AI Mode printout [P2] dated December 29, 2026 proposes a *Machian Teleparallel Non-Commutative Spinor Manifold*. Its summary is on pages 71–75. It uses a matter-defined coframe and a deformed product. The live answer studied in sections 02–14 used a mapping torus and Einstein–Cartan coupling. Here “printout” means [P2]. We cross-check its equations against the 48-page text export [P3].

### The coframe fails even in homogeneous matter

A compact globally hyperbolic spacetime without boundary is already excluded by section 03. Give the new construction the benefit of real time $\tau$ and connected compact spatial leaves. In adapted coordinates, the prescription on printout pages 16–18 uses

$$
\sigma(x,y)=\inf_\gamma\left(\int_0^1
|\rho(\gamma(s))\,d\tau(\dot\gamma(s))|\,ds\right)^2,\qquad
P_{\mu\nu'}=-\partial_\mu\partial_{\nu'}\sigma+
\alpha\,\partial_\mu\sigma\,\partial_{\nu'}\sigma ,
$$

where primed indices refer to $y$ and $\rho$ denotes a scalar condensate. For any two points on one leaf take a path in that leaf. The integrand vanishes. By nonnegativity $\sigma=0$ on the whole equal-time product of that leaf with itself. Its tangential derivatives there, including the mixed spatial derivatives, vanish wherever defined. Consequently

$$
P_{ij'}=0,\qquad
\mathcal N(x)=\int_{\Sigma_{\tau(x)}}d^3z\,\sqrt{|\det P_{ij'}(x,z)|}\,\rho(z)=0.
$$

The proposed kernel divides by $\mathcal N$. With constant $\rho_0$ any path monotone in time attains the lower bound $\rho_0^2(\tau_x-\tau_y)^2$. Even away from equal time, $P$ then has rank at most one. Replacing the normalization alone cannot yield a rank-four coframe from a purely temporal projector.

### What the vacuum limit actually says

At zero matter this prescription is undefined. Even an independently imposed $e^a{}_\mu=0$ destroys the inverse tetrad in the Dirac operator and the Lorentzian metric used to define causality. Such a point could be excluded from a theory's configuration space. It cannot serve as an ordinary solution of the displayed equations. The strong Mach claim therefore fails at the level of existence, before any uniqueness question.

## 16  Test the product, connection and variation

### A spatial bivector still needs the Jacobi identity

On printout pages 15–16 the coordinate commutator is proportional to a spin-dependent $\theta^{\mu\nu}$. Antisymmetry and $\theta^{\mu\nu}\partial_\nu\tau=0$ make it spatial. An associative deformation with first-order bracket $\theta$ requires the ordinary Poisson identity [S1],

$$
\theta^{i\ell}\partial_\ell\theta^{jk}
+\theta^{j\ell}\partial_\ell\theta^{ki}
+\theta^{k\ell}\partial_\ell\theta^{ij}=0 .
$$

This follows by expanding the Jacobi identity of the associative commutator. A general nonzero right side contradicts it. For example on a spatial chart take $\{x,y\}=1$, $\{y,z\}=-y$, $\{z,x\}=x$. The cyclic sum on $x,y,z$ is $-2$. This tests the proposed inference from spatiality. For the specific spin functional, Jacobi must be proved or imposed. A formal star product by itself supplies neither a normed $C^*$ completion nor a positive quantum state. A trace density $w$ with cyclic integration requires $\partial_i(w\theta^{ij})=0$ already at first order, by integration by parts.

### The displayed actions do not give the displayed equations

**Teleparallel connection.** A flat Lorentz connection admits local zero gauge. Global zero gauge requires trivial holonomy. Transforming the frame alone can affect the theory [S2]. Levi-Civita curvature can remain nonzero. In zero gauge put $e=\det(e^a{}_\mu)$ and use $T^\lambda{}_{\mu\nu}=e_a{}^\lambda(\partial_\mu e^a{}_\nu-\partial_\nu e^a{}_\mu)$. Differentiating the determinant and inverse gives

$$
\frac{\partial_\mu(e e_a{}^\mu)}{e}=e_a{}^\nu e_b{}^\mu(\partial_\nu e^b{}_\mu-\partial_\mu e^b{}_\nu)=-e_a{}^\nu T^\lambda{}_{\lambda\nu}=-T_a .
$$

On printout page 7, $i\gamma^a$ contracts the trace. With the torsion on page 6 and the trace order in [P3] on page 4, variation of the symmetrized commutative kinetic term gives $-i\gamma^a T_a/2$ in the operator. The opposite trace convention would reverse that sign.

**Kernel variation.** In the commutative limit with fixed $W^{-1}$, the gravity term on page 6 is proportional to $\int d^4x\,e(x)T(x)F(x)$, where $F(x)=\int d^4y\,W^{-1}(x,y)$. Its variation gives a weighted local Euler equation including derivatives of $F$. It cannot in general give the convolution of Euler equations on page 8. A field-dependent kernel requires its own variation.

**Retardation.** Varying $\frac12\int B(x)K(x,y)B(y)\,dx\,dy$ gives $(K+K^{\mathsf T})B/2$ for fixed measure and kernel. Retarding only one factor does not yield a purely retarded equation. A time step function alone also includes spacelike points. Choose an initial-value prescription and specify spatial versus spacetime integration.

## 17  Recalculate the claimed fermion dispersion

### First distinguish two types of mass

In the ordinary fixed-kernel limit of the bilinear interaction on printout pages 6–7, let $B=\bar\psi\psi$ and $K$ be symmetric. Varying $-\lambda\int B(x)K(x,y)B(y)\,dx\,dy$ produces $-2\lambda(KB)(x)\psi(x)$. On a constant background $B_0$, the linearization contains both

$$
-2\lambda(KB_0)\,\delta\psi(x)
\quad\text{and}\quad
-2\lambda(K\delta B)(x)\,\psi_0,\qquad
\delta B=\delta\bar\psi\,\psi_0+\bar\psi_0\,\delta\psi .
$$

Suppressing $\delta B$ leaves a constant mass for a normalized translation-invariant kernel. The replacement by a convolution on $\delta\psi$ itself on printed page 20 changes the interaction. If the coframe, measure, kernel or product depends on the fields, further variations are required.

### Grant the convolution as a new ansatz

For constant real spatial $\theta$ and Schwartz kernel $K$ on flat space, the Moyal plane-wave multiplier for momenta $k,p$ is $\exp(-ik_i\theta^{ij}p_j/2)$. Spatial integration pairs $k=-p$ with $p$, so the phase is unity. Equivalently, the shift in the Gaussian lies perpendicular to $p$. With the normalized Gaussian of width $\xi$ on page 21,

$$
\int d^3y\, K(x-y)\star_y e^{ip\cdot y}
=e^{ip\cdot x}e^{-\xi^2|p|^2/4}.
$$

There is no extra transverse damping factor in this integral. Constant spinors also commute with scalar plane waves. A polarized exchange self-energy would need an actual propagator and an exchange calculation.

### Grant an independent axial potential as well

Treat the stated momentum-space $M,\mu$ as real scalar functions. Multiplication of the printed equation by $\gamma^0$ gives $H=\boldsymbol\alpha\cdot p+\beta M+\mu\Sigma_3$, with $\Sigma_3=\gamma^0\gamma^3\gamma^5$. Its square has cross term $2\mu(p_z\gamma^5+M\beta\Sigma_3)$. The two matrices inside anticommute and square to $I$. Hence

$$
E_\pm^2=p_\perp^2+\left(\sqrt{p_z^2+M^2}\pm\mu\right)^2 .
$$

The angle-dependent mass factor on page 22 is erroneous. At rest the two squared energies are $(|M|\pm\mu)^2$. These branches describe a stipulated one-body operator. They do not establish a condensate calculation, chiral lattice spectrum or ultraviolet finiteness.

## 18  From a tensor operator to a graviton

### Recheck the five theorem claims for this version

**Scattering.** The table on printout page 73 promotes the Coleman–Mandula conclusion to an assumption. A coordinate commutator supplies no coproduct, conserved generators or scattering symmetry. Haag–Łopuszański–Sohnius starts with graded charges acting on scattering states. A nonlocal interaction alone does not test those assumptions. Correlations at spacelike separation need not imply a nonzero spacelike commutator.

**Massless states.** An asymmetric tetrad source is one candidate operator. Asymmetry alone cannot disprove Weinberg–Witten. Even a nonsymmetric rank-two operator has rotation weights of magnitude at most two. One must test whether an appropriate conserved covariant operator exists on physical states, including any admissible improvement. Violating a hypothesis still supplies no particle.

**Doubling and Haag.** Gaussian suppression of a continuum mass leaves the high-momentum kinetic symbol. It supplies no lattice dispersion or count of zeros. The saved summary omits Haag's theorem, distinct from the graded result. No unitary interaction-picture map is given. Sections 11–13 explain both obstacles.

### Test the proposed tensor mode

On printed pages 23–27 a transverse, traceless bilinear and a two-fermion wave packet select angular momentum. An exact collinear pair has no transverse orbital motion. A finite-width packet can carry orbital angular momentum, but a bound state needs an isolated pole with the correct residue or a solved bound-state equation. The binding energy canceling the transverse kinetic contribution was inserted without that calculation.

Assume for testing the two-helicity kernel on page 51, with $p=|\mathbf p|>0$, $c_g^2>0$ and a fixed direction. Then

$$
\Omega_\pm^2=c_g^2p^2\pm4\mu_{\rm eff}p,\qquad
\min_\pm\Omega_\pm^2<0\quad\text{for}\quad 0<p<4|\mu_{\rm eff}|/c_g^2 .
$$

A positive coefficient of $\omega^2$ checks the sign of this kinetic term only. Page 52 recognizes the unstable band. Excluding it requires the actual physical spectrum and a dimensionally consistent bound. For $c_g^2 p\gg4|\mu_{\rm eff}|$, the leading splitting $4\mu_{\rm eff}/c_g$ is frequency independent. Extrapolating it to all wavelengths, or to a cosmological phase without an evolution model, is unwarranted. Gauge constraints and other propagating sectors still require analysis.

## 19  Can the universe bounce in these equations?

### Audit the route to the cosmological equation

The usual local heat coefficients require an appropriate elliptic operator after Euclidean continuation [S3]. A field-dependent integral kernel and higher-derivative symbol require independent justification of that expansion. Even taking the printed coefficient of $sT$ to be $1/3$, the proper-time prefactor on pages 29–30 gives $\frac12(4\pi)^{-2}(1/3)\Lambda_{\rm UV}^2=\Lambda_{\rm UV}^2/(96\pi^2)$ for the leading term. The reported coefficient is twice this, absent another multiplicity. Additional bare and logarithmic terms prevent inferring a universal power of density.

For the diagonal flat FLRW coframe in zero gauge, torsion has only time-space legs. With spatial $\theta$, $\theta^{\mu\nu}\theta^{\rho\sigma}T^a{}_{\mu\rho}T_{a\nu\sigma}$ vanishes. This term cannot produce the quartic expansion-rate term claimed on printed page 34. A preferred spatial bivector also requires a check of isotropy or an averaging rule.

### Test the constraint on its own terms

Let $B=H_{\max}^2(a)>0$ be finite, $D=8\pi G_{\rm eff}\rho_{\rm tot}/3>0$ and $H=\dot a/a$. Printout page 35 gives $H^2(1-H^2/B)=D$, hence $H^2>D$ for any real solution. The purported equivalent $H^2=D/(1+\rho_{\rm tot}/\rho_{\rm crit})$ gives $H^2<D$ for positive densities. For the quartic set $x=H^2/B$, $y=D/B$. Then $x=(1\pm\sqrt{1-4y})/2$.

![A downward parabola with two intersections below the peak, one at the peak and none above](figures/bounce.png)

*Figure 3. Branches meet at a nonzero expansion-rate magnitude. A smooth bounce would require the origin.*

A smooth positive minimum needs $H=0$, hence $D=0$. At the discriminant endpoint $H^2=B/2$, so changing branches cannot continuously reverse the sign of $H$. Page 46 gives discriminant $1-(a_{\rm crit}/a)^{11}$. At $a_{\min}=2^{-2/11}a_{\rm crit}$ ([P3] page 29) it equals $-3$. Thus the claimed minimum is outside the real domain.

**Independent check.** Put $\delta=(a-a_{\min})/a_{\min}$. On page 47 the acceleration is proportional to $1-(1+\delta)^{-11}=11\delta+O(\delta^2)$. The extra constant in the printed expansion is spurious. Taken as an exact smooth second-order equation, this force with zero initial velocity at the minimum gives the constant solution by local uniqueness. Section 26 shows how the proposed curve can arise under a different law.

## 20  What survives of the black hole calculation?

The lapse on printout pages 55–65 is the static Hayward form [S4]. Test it as a metric ansatz with fixed $G>0$ and an independent squared length $b>0$,

$$
f(r)=1-\frac{2GM r^2}{r^3+2GM b}.
$$

This $b$ replaces $\beta_\theta\theta_0^2$ in the printout. If $\theta_0$ has units of area and $\beta_\theta$ is dimensionless as stated, that product has units of length to the fourth power. The replacement repairs the units of this metric only.

### Geometry that does follow

Near zero, $f=1-r^2/b+O(r^5)$ and the Kretschmann scalar tends to $24/b^2$. For the ingoing metric $ds^2=f\,dv^2-2\,dv\,dr-r^2d\Omega^2$, take future null normals $\partial_v+(f/2)\partial_r$ and $-\partial_r$. Their expansions are $f/r$ and $-2/r$. Thus $f<0$ makes the round spheres future trapped. The horizon relation and outer temperature with the usual static normalization are

$$
M(r)=\frac{r^3}{2G(r^2-b)},\qquad
T_H=\frac{r^2-3b}{4\pi r^3}.
$$

The minimum horizon mass is $3\sqrt{3b}/(4G)$ at $r=\sqrt{3b}$. Above it there are two horizons. These are properties of a specified metric. The equations of the saved model have yet to produce that metric.

### Three claims that require correction

**Thermodynamics.** Differentiation gives $M'=r^2(r^2-3b)/[2G(r^2-b)^2]$. Page 64 loses a factor $r^2/(r^2-b)$. Even imposing the work-free law at fixed $b$, one gets $dS/dr=2\pi r^5/[G(r^2-b)^2]$. Its leading logarithm in $S$ is $(2\pi b/G)\log(r^2/b)$, twice the stated coefficient. A physical first law must account for matter work and the actual action. No universal one-loop correction follows here.

**Stability.** A finite static curvature does not control the blueshift of dynamical perturbations [S5]. Making a fermion mass small at high momentum leaves the kinetic propagation. The required flux suppression and bounded backreaction remain unproved.

**Collapse.** On page 68, setting $\dot R=0$ requires $R^2/(R^3+2GMb)=R_0^2/(R_0^3+2GMb)$. For large $R_0$ the small root scales as $\sqrt{2GMb/R_0}$. The quoted growing cube root fails this test. In the marginally bound limit the equation has no finite positive turning point. Reaching a root would also require a real trajectory and valid junction conditions.

## 21  A controlled repair of the saved model

### Use three spatial labels as well as a clock

A single matter clock leaves a rank deficiency. One kinematic alternative on a patch uses four independent scalar readings $X^A$ whose Jacobian is nonsingular. Define $e^a=L^a{}_A(X)dX^A$ with $\det L\ne0$ and $g=\eta_{ab}e^a\otimes e^b$. The clock gradient must be timelike. On compact spatial sections global real coordinate labels cannot all be nonsingular. Use compatible charts, or a map into a material manifold with a global coframe.

For example, pull back the coframe of section 02 along a local diffeomorphism into $\mathbb R\times\Sigma$. With $e^0=dX^0$ and the static spatial coframe, the choice of zero spin connection gives zero curvature for that connection and $T^3=-q\,e^1\wedge e^2$. The same tetrad induces the curved Levi-Civita geometry of section 06. The Dirac coupling must specify which connection it uses. For the theory of section 04 use the Levi-Civita connection, equivalently the flat connection minus its contorsion.

For a formal spatial deformation on this product, the commuting vector fields $E_1,E_3$ give the Poisson bivector $\vartheta E_1\wedge E_3$ for constant $\vartheta$. The two commuting derivations define an associative formal product by exponentiating $\frac{i\vartheta}{2}(E_1\otimes E_3-E_3\otimes E_1)$ before multiplication. Keep this optional algebra separate from the proven free CAR construction. The target coframe and deformation scale are extra data. This repair provides no strong Machian uniqueness.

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

**[P1] Earlier report of the live response.** The linked report at revision 3af4c38 records the mapping-torus proposal. We have no preserved verbatim copy of that live answer. Attributions to it are secondary. The lattice, matrix $A$, equivariant metric, spin lift and explicit examples are choices in this audit. Results depending on them apply to this representative. The compactness obstruction of section 03 is more general.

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

Does the zero mode of section 06 survive a change of spin structure? Work on the ultrastatic product, with zero torsion and $a=b=L$, $c=8\pi L$. Keep the same left-invariant frame. Twist the periodic spin lift by a sign character of the lattice,

$$
\epsilon((m,n),k/2)=(-1)^m .
$$

This is a homomorphism since the first coordinate adds. The center acts trivially, so spinors independent of $z$ still exist. Their $x$ dependence must acquire a minus sign after one period. Hence $r$ in section 06 becomes $r+1/2$ for $r\in\mathbb Z$ [G2].

![Two cosine profiles over one period of the spatial coordinate, one returning to plus one and the other ending at minus one](figures/signs.png)

*Figure 4. Real parts of the horizontal factors with frequencies 1 and 1/2. The sign relates frame components at identified points.*

The minus branch vanishes precisely at $(2r+1)^2+4s^2=4$. The left side is $1$ modulo $4$, so the periodic zero mode has no replacement in this sector. For $s=0$ the nearest half-integer radius misses $1$ by $1/2$. For $|s|\ge1$ the smallest radius is $\sqrt{5}/2$, attained with $|s|=1$ and $|r+1/2|=1/2$. Thus

$$
\min_{z\text{-independent}}|\lambda|=\frac{2\pi}{L}\left(\frac{\sqrt{5}}{2}-1\right).
$$

**Scope.** This calculation leaves the other central modes open. Both choices use fermionic anticommutators. Moreover, $A(1,0)=(2,1)$ changes the character's sign on this generator, so this spin structure cannot descend through the original cyclic gluing. The product and the mapping torus have different compatibility conditions.

## 26  A positive control for the bounce test

A useful test should accept a solution when the physics permits one. As a separate example, take the effective spatially flat expansion law in equation (11) of [S6]. Hold $G$ constant and choose conserved radiation, $\dot\rho+4H\rho=0$. Write $\rho_b>0$ for the critical density, $a_b>0$ for the minimum scale factor and $D_b=8\pi G\rho_b/3$. The new law is

$$
H^2=\frac{8\pi G}{3}\rho\left(1-\frac{\rho}{\rho_b}\right),
\qquad \rho=\rho_b\left(\frac{a_b}{a}\right)^4 .
$$

Set $u=2\sqrt{D_b}(t-t_b)$. The following functions solve both equations.

$$
\frac{a}{a_b}=(1+u^2)^{1/4},\qquad
\frac{\rho}{\rho_b}=\frac{1}{1+u^2},\qquad
\frac{H}{\sqrt{D_b}}=\frac{u}{1+u^2}.
$$

![A smooth positive minimum of relative size and an expansion rate that crosses zero from below at the same instant](figures/turn.png)

*Figure 5. Both panels use dimensionless time $u$. The left shows $a/a_b$ and the right shows $H/\sqrt{D_b}$. The minimum and sign change coincide.*

Differentiate $\log a$ to recover $H$. Substitution gives $D_b u^2/(1+u^2)^2$ on both sides of the expansion law and $\dot H(t_b)=2D_b>0$. This verifies the crossing without dividing by $H$ at zero. At $u=\pm1$ the density is half its maximum and the two rates are opposite.

**Why the curve looks plausible.** The profile on [P2] page 75 equals this solution if $D_b=\omega_{\rm bounce}^2/2$ and $a_b=a_{\min}$. Yet even the printed series on [P3] page 29 differs. In $v=\omega_{\rm bounce}(t-t_b)$ the profile gives $(1+2v^2)^{1/4}=1+v^2/2-3v^4/8+O(v^6)$, whereas the printed quartic coefficient is $-11/24$. A plausible shape cannot resolve the incompatible equations.

> **What changed?** Here the source vanishes at a positive density. In section 19 the correction multiplies the squared rate while the source stays positive. The example isolates the necessary change in that argument. It gives no derivation from the teleparallel action or evidence that our universe bounced.

## 27  Corrections and replication

### Rechecking the earlier report

**The square root in section 15.** The earlier audit [P1] omitted the square root of the absolute spatial determinant in the integration weight. Compare [P2] page 18 and [P3] page 11. The corrected factor still vanishes because every entry of the spatial block vanishes. Taking the square root changes neither its rank nor the division by zero.

**The contracted trace in section 16.** The earlier audit incorrectly called the torsion trace uncontracted. The rendered equation on [P2] page 7 places it inside the parentheses multiplied by $i\gamma^a$. The torsion definition on page 6 and the trace order on [P3] page 4 fix the sign. Check it on $e^a{}_\mu=\mathrm{diag}(1,a,a,a)$ in zero gauge. With $H=\dot a/a$,

$$
T^i{}_{0j}=H\delta^i_j,\qquad T_0=T^\lambda{}_{\lambda0}=-3H,\qquad
e^{-1}\partial_\mu(e e_0{}^\mu)=3H .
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
