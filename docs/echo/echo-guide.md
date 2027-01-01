# A flashlight that shines back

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

**Size and clocks.** A point on the unit three-sphere is $q$. Its opposite $-q$ represents the same place. The unit projective space has volume $V_0=\pi^2$. The arrow $\to$ in the table connects the size at emission to the size at reception. Conformal time $\eta$ measures how far light travels on that unit map. Wristwatch time satisfies $dt=a\,d\eta$. A prime as in $a'$ takes the derivative of the scale factor $a$ with respect to $\eta$. A dot differentiates with respect to $t$. The symbol $U$ in the fluid equations is the velocity of a comoving observer.

**Matter.** $\rho_d,\rho_r$ are matter and radiation energy densities. Their pressures are zero and $\rho_r/3$. $M_{\rm dust}$ is total dust mass. $Q_{\rm rad}$ is radiation energy times size. These conserved quantities fix $A_{\rm dust}=4\pi G M_{\rm dust}/(3V_0)$ and $B_{\rm rad}^2=8\pi G Q_{\rm rad}/(3V_0)$. Both length parameters are positive. $C_{\rm size}$ is the square root of their squared sum.

**Light echo.** An echo is light reaching the emitter again at a later event. $\phi_{\rm echo}$ is the inverse tangent of the dust length divided by the radiation length. $\eta_f$ ends the allowed interval and $\eta_*$ gives maximum size $a_*$. $\eta_e,\eta_r$ are the conformal times of emission and reception. $t_e,t_r$ are the corresponding proper times. $d_{\rm echo}$ measures the offset of emission from $\phi_{\rm echo}$.

**Measurements.** $a_{\rm launch}$ is the scale at emission and $a_{\rm return}$ the scale at reception. On $t,\eta$ the corresponding labels are $e,r$. $1+z_{\rm red}=a_{\rm return}/a_{\rm launch}$ compares the wavelengths, and $\Delta t$ measures the travel time. $L_{\rm delay}$ is the delay for zero redshift and $K_{\rm shift}$ is minus the redshift slope against emission time there. A negative redshift means a shorter returning wavelength. A limit at zero size is outside the model.

**Particle energy.** The mass law is a separate physical assumption. ${y_{\rm mass}}$ fixes its strength. $\mu_{\rm mass}=a m_{\rm fermion}$ is the particle mass $m_{\rm fermion}$ in conformal units. A wave with conformal energy $E_n$ has local energy $E_n/a$.

### Spin, return and lattice zeros

**Modes.** $n$ counts spatial levels from zero. The spatial Dirac eigenvalue $\lambda_n$ has magnitude $n+3/2$ with sign fixed by $\epsilon_{\rm spin}$ and whether $n$ is even or odd. $d_n=(n+1)(n+2)$ is the number of independent states with that eigenvalue. Energy $E_n$ is the positive square root of $\lambda_n^2+\mu_{\rm mass}^2$. Changing the gluing sign reverses the spatial eigenvalue and leaves the energy unchanged.

**Return.** $U_n$ advances the pair of amplitudes by the specified interval $s_{\rm interval}$ of conformal time. A circuit takes $\pi$. A lower component of magnitude $0.6$ gives weight $0.36$. $P_{\rm transfer}(n)$ is this squared magnitude for initial vector $(1,0)$. It depends on the basis. It does not count creation of particles.

**Grid.** The four angles $u_{\rm grid}$ label momenta in a flat grid comparison. At a corner each angle is zero or $\pi$. $h_{\rm corner}$ counts the latter choices. Each gives an extra sign reversal to the slope. ${W_{\rm Wilson}}$ is the Wilson mass, twice that count at a corner. It lifts extra zeros of $D_{\rm grid}$ by adding a momentum-dependent scalar to the operator.

**Why the grid is finite.** With $N_{\rm modes}$ independent fermion modes each can be empty or occupied. This gives $2^{N_{\rm modes}}$ configurations. Restricting to a finite set of modes is a separate choice from restricting the spatial volume.

<!-- End definitions -->

Imagine floating in space. You aim a flashlight straight ahead, send a quick flash and switch it off. Much later, a detector on your back records the flash. Nothing reflected it. How could light get back to you?

### The map makes the difference

On Earth, keep following the equator and you get home. Now imagine a different map. On this map, the point opposite you already counts as home. Every pair of opposite points represents a single place. The rule works for all directions, so there is no special doorway to find.

![Two opposite points represent the same place. A ray leaves it at one time and reaches it again later.](figures/identification.png)

*Figure 1. On the left, the two orange dots stand for one place. On the right, the edges are two copies of the same observer. Follow the sloping line up to the arrival event. The observer's clock has advanced.*

The drawing uses the surface of an ordinary ball to help you picture the rule. Our actual model has **three directions in space**. You can move forward, sideways and upward. It also has **one direction of time**. A clock can keep ticking forward even if light eventually returns to the place it left.

> **What we are testing.** Can the stuff in this universe determine how it grows? Could an electron-like quantum wave live here? Would changing the map let us escape every mathematical rule about impossible particles? Our answers are yes under specific assumptions, yes for a free field, and no.

The next five investigations use one model. The last investigation also tests a separate computer grid. Each has its own folder of programs. Page 10 shows where to find them.

## 02  E1. How big does the universe get?

Fill space evenly with two ingredients. The first is **dust**, the physicist's name for matter whose pressure is so small we can ignore it. The second is **radiation**, such as a bath of light. Both influence gravity.

When every distance doubles, the same amount of dust occupies eight times the volume. Its density drops to one eighth. Light also spreads out, and the expanding space stretches its wavelength. That extra change makes the energy density of the radiation drop to one sixteenth.

### Two numbers for the ingredients

Call the numbers describing dust and radiation ${A_{\mathrm{dust}}}$ and ${B_{\mathrm{rad}}}$. We have included gravity and some conversion factors in those numbers. In our example ${A_{\mathrm{dust}}}=3$ and ${B_{\mathrm{rad}}}=4$. In the units we chose, the greatest size is

$$
{A_{\mathrm{dust}}}+\sqrt{{A_{\mathrm{dust}}}^2+{B_{\mathrm{rad}}}^2}=3+\sqrt{9+16}=3+5=8.
$$

![The universe expands to a size of eight and contracts, with small open circles at the two ends.](figures/history.png)

*Figure 2. The vertical number sets the length scale of the whole map. A size of eight means distances are eight times those on the unit map. The dots at zero are excluded from the model.*

**Why the unusual clock?** One tick along this graph always lets light cover the same amount of the map. This is called conformal time. When the universe is larger, light has farther to travel to cover that same fraction. Our wristwatch then counts more time between ticks.

The graph stops at the two ends because the equations make the density grow without limit there. We have a description of the time between those extremes. It gives no instructions for crossing them.

## 03  Who sets the rules for coasting?

Try a thought experiment. Put a spinning gyroscope in a spacecraft. Rotate the spacecraft slowly around it. The wheel keeps pointing in almost the same direction while the walls move. What tells the wheel which way is steady?

**Mach's principle** is the idea that matter in the universe helps decide what it means to coast freely or to stay unturned. Physicists have proposed several ways of making that idea precise. [M1]

### Our version of the test

First set some rules for the experiment. Space uses the map on page 1. The mixture is uniform and looks the same in every direction. We leave out a possible extra source of cosmic expansion called the cosmological constant. We also leave out independent ripples of gravity.

Now specify how much dust and radiation the rules start with. Can we draw two different complete size curves while keeping those numbers fixed? Within these rules the answer is no. Once we agree where to put the start on our clock, the two numbers determine the curve.

| Change the experiment | What happens? |
|---|---|
| Increase the amount of dust | The greatest size increases. Check the formula on page 2. |
| Remove both ingredients | The only size the equation permits is zero. That cannot describe space with room for an observer. |
| Give only a photograph of the size | The same size can occur twice, once while growing and once while shrinking. |
| Change the rule for joining places | We have changed an assumption. The matter counts alone never selected that rule. |

### What about the gyroscope?

The freely coasting dust gives us a set of reference points. A small pattern of nearby dust particles grows and shrinks without turning. A freely carried gyroscope keeps its direction relative to the pattern in this model. No one direction is special.

> **A limited success.** The matter fixes the history of distances under our rules. We chose the uniformity, the shape of space and the laws of gravity. We have yet to explain why nature would choose them, or how a spinning cloud of matter would turn the wheel.

## 04  E2. Measure the universe with flashes

Send a series of short, labeled flashes. Use the same calibrated clock to record when each leaves and when it returns. For every flash, subtract the sending time from the return time. That gives its **delay**. Here light needs about 3.142 ticks of the map clock to get home. The entire graph on page 2 lasts about 4.429 ticks. A late flash runs out of time.

![The sending and receiving sizes cross when the delay curve reaches its peak.](figures/echo.png)

*Figure 3. Each point along either horizontal axis represents the time a flash leaves, measured relative to the special flash at zero. The left graph compares sizes. The right graph gives the delay on a wristwatch.*

### Which way does the color change?

Imagine sending pulses of a single color. A return when the universe is larger stretches the wavelength toward red. A return when it is smaller squeezes the wavelength toward blue. To find the ratio of the returning wavelength to the original one, divide the return size by the sending size.

| Flash | Sending size $\to$ return size | Wavelength ratio |
|---|---|---|
| Earlier | 1.419 $\to$ 4.581 | About 3.23 |
| Special | 3 $\to$ 3 | Exactly 1 |
| Later | 4.581 $\to$ 1.419 | About 0.310 |

The special flash has the longest delay, about 19.425 time units. Its color is unchanged even though the universe grew and shrank during the trip. The flash spans the largest part of the size curve.

**A detective trick.** Measure the longest delay. Also measure how quickly the color shift changes as you send flashes near that maximum. Together these measurements let you recover the numbers 3 and 4. Graduate page 6 shows the calculation. One flash alone cannot tell you the rate of change.

## 05  E3. Two ways a wave can fit

An electron is a tiny excitation of a quantum field. The **Dirac equation** describes the motion of an electron-like field with spin. Its wave has several components. Together they tell us about possible measurement outcomes.

Imagine drawing one of those components on the double map of page 1. Two labels describe one place. When we compare the components using our chosen directions on the map, there are two consistent joining rules. The component either keeps its sign at the opposite label or reverses it. Physicists call a global choice of this kind a **spin structure**. [C2]

![Two sets of dots lie opposite each other above and below zero for the first eight modes.](figures/levels.png)

*Figure 4. A mode is one allowed pattern. Each vertical pair shows how the same mode number gets opposite signed values under the two joining rules. The values in this graph are used to calculate energy.*

### Try the first mode

The first pair of numbers is $+1.5$ and $-1.5$. For this experiment the mass setting is 2. Square the number from the graph, add the square of the mass setting and take the square root.

$$
\sqrt{(+1.5)^2+2^2}=\sqrt{(-1.5)^2+2^2}=\sqrt{6.25}=2.5.
$$

The sign disappears in the energy calculation. An instrument that only reads this energy cannot identify the joining rule. In the next experiment we keep track of more of the wave.

**A point about units.** The number 2.5 belongs to the map clock. A wristwatch observer divides it by the size of the universe at that moment. At the largest size that gives $2.5/8=0.3125$.

## 06  E4. Does a wave come back unchanged?

A free field can travel without colliding with other particles. Our model leaves out the field's effect on the cosmic expansion. We let the mass of its excitations depend on the surrounding radiation. We picked a particular rule. When the size doubles, the mass halves. The resulting wave equation becomes especially simple when we use the map clock.

### A two-part test

For any one pattern on page 5, the equation groups the wave data into two parts. Begin with all the weight in the first part. Wait for the time it takes light to complete one circuit. What fraction of the weight now sits in the second part?

![The dots for a massless wave are all at one. The bar heights for the other wave vary with the pattern.](figures/transfer.png)

*Figure 5. Each dot or bar gives the fraction in the second part. The two parts are mathematical components of one field. They are not two species of particle.*

**With the mass setting at zero**, every pattern transfers completely. The equations show the same exchange even when many patterns are combined. The joining rule affects the wave's phase, which describes where it is in its cycle.

**With the mass setting at 2**, the first pattern transfers a fraction $9/25=0.36$. The remaining $16/25=0.64$ stays in the first part. The fractions sum to one. Different patterns now give different answers.

> **What returned?** The test compares two parts of a wave at different times. It does not show that a massive electron traveled at light speed, or that new particles suddenly appeared. The field also obeys the fermion rule that two identical electrons cannot occupy the same complete one-particle state.

## 07  Three rules about particles

A **no-go theorem** is a proof that something cannot happen under specified conditions. Imagine proving that two runners in separate lanes cannot bump into each other if neither leaves their lane. Remove the lane rule. A collision is now possible in principle. You still have to show where the runners actually meet.

### 1. Coleman and Mandula

A symmetry is a change that keeps the predictions of a law the same. Moving an experiment through space can be a symmetry. Another kind changes labels inside a particle theory. In a certain theory of collisions, Coleman and Mandula showed how severely the two kinds are restricted in the way they can fit together. [T1]

Their argument compares particles far before and far after collisions in a flat spacetime. Our universe lasts a finite amount of time, its space is curved and the field we solved is free. We cannot set up their full collision experiment. We also have no example of a surprising new mixture of symmetries.

### 2. Haag, Łopuszański and Sohnius

Particles called bosons can share a single state. Identical fermions cannot. A proposed symmetry called supersymmetry connects these two families. The second theorem spells out which possibilities can work in a particular collision theory. [T2]

Our calculation on page 6 swaps two parts of one wave. Both belong to the same fermion field. Finding an actual boson partner would take more physics. The usual collision assumptions are missing here too.

### 3. Weinberg and Witten

This theorem limits the kinds of charge or energy that certain massless particles with high spin can carry. It needs precise rules for comparing particles and their momentum as observers change their motion. It does not require a collision experiment. [T3]

A small laboratory in our curved space can still use the familiar local laws of relativity. The entire universe lacks the flat-space motions that the proof uses to compare distant descriptions. We also have not built a new massless particle of high spin.

## 08  E5. The grid can hide extra particles

### 4. Nielsen and Ninomiya

Suppose a computer stores a wave only at equally spaced points. To estimate the slope at one point, it might subtract the height on the left from the height on the right. Try that rule for two very different rows of numbers.

| Pattern | Values | Right minus left at the middle |
|---|---|---|
| Constant | 1, 1, 1, 1, 1 | $1-1=0$ |
| Alternating | $1,-1,1,-1,1$ | $-1-(-1)=0$ |

The alternating pattern changes as fast as the grid can record, but our slope rule misses it. In a simple grid version of a quantum field, the mistake can show up as extra copies of a particle. The fourth theorem explains why keeping a certain collection of useful rules together leads to a problem. [T4] [T5]

![Sixteen dots in five groups. The groups contain one, four, six, four and one dots.](figures/corners.png)

*Figure 6. Each of four grid directions can have a constant or alternating pattern. The horizontal number counts alternating directions. The two colors track opposite slope orientations in the mathematical test.*

There are $2\times2\times2\times2=16$ combinations. A change called the Wilson term gives the alternating patterns an extra cost. Only the all-constant corner keeps zero cost. The price is the loss of an exact symmetry of the original grid rule.

> **A separate experiment.** Here we tested a flat four-direction calculation used to study grids. Our universe itself is smooth. Its curved shape supplies no grid rule, so the shape alone cannot solve this problem.

## 09  A finite space with endless patterns

### 5. Haag

A free particle field is much easier to solve than one with collisions. Could an exact change of quantum description turn the free theory into a genuinely interacting one? Under the conditions of a famous flat-space argument, the answer is no. [T6] [T7]

We do have an exact way to change clocks and rescale the field on page 6. It gives us another way to solve a free equation. It never turns on collisions. The usual proof needs motions of flat spacetime that our whole universe lacks. We have found no shortcut to an interacting theory.

### One impossibility proof that still works here

Look back at the list of patterns on page 5. We drew eight, but the equation keeps giving new patterns. Higher numbers can describe finer detail. There is no last one.

Choose any three distinct fermion modes. Each can be empty or occupied. For three modes, the eight possible lists are

$$
000,\quad001,\quad010,\quad011,\quad100,\quad101,\quad110,\quad111 .
$$

Adding one more mode doubles the number of lists. Ten modes need 1,024 different lists. With ${N_{\mathrm{modes}}}$ modes we need $2^{N_{\mathrm{modes}}}$. The exact quantum rules let us switch each occupation while keeping the others fixed. That is why we must allow all the lists. The graduate edition proves the counting step on page 12.

Pick any fixed finite number of independent states. We can always choose enough modes to exceed it. A model with that fixed number of states can approximate part of this field, but it can never reproduce all of its exact rules.

> **The answer to the original puzzle.** We can make a universe where the five familiar arguments face different obstacles. We cannot turn off all impossibility proofs. We just proved a new restriction for this very universe using only counting and the fermion rules.

## 10  Check the work yourself

**[P2] The five example folders.** Open the folder with the number you want. Its code folder has a separate program in each of six languages. Its results folder contains the six tables. Each row starts with an example number and a counter beginning at zero.

| Investigation | A number to check |
|---|---|
| 01. Expansion | In row 32 the size is 8. |
| 02. Light echo | In row 15 both sizes are 3 and the color shift is zero up to rounding. |
| 03. Spin spectrum | Rows 0 and 1 change sign but have the same energy, 2.5. |
| 04. Spinor return | In row 16 the last number is 0.36. |
| 05. Lattice | Only row 0 has zero in the last column. |

The programs use Python, C, Rust, Wolfram Language, Maple and MATLAB. A separate check calculated the same quantities with 60 decimal digits of working precision. The largest difference was smaller than 0.000000000000024. That is evidence about the arithmetic. No telescope supplied these numbers.

### Where the ideas came from

**[P1] The earlier investigation.** A Google AI Mode answer suggested joining time into a loop. Another version tried to build a ruler with a clock. The linked review explains what went wrong and which source records survive. Here only the spatial map closes. Time continues forward.

**[C1] How do dust and radiation affect expansion?** Faraoni, Jose and Dussault discuss the equations behind page 2. The graduate edition derives our solution on page 3.

**[C2] Why do the signs matter?** Boldt and Lauret study the allowed wave patterns on spaces in the same family as ours.

**[G4] Why can we change the wave equation?** Gérard and Stoskopf explain the change of scale used in the graduate calculation. The choice to tie the mass to radiation is part of our model.

Prepared with OpenAI Codex on 31 December 2026. The figures are original calculations and diagrams. The companion graduate edition identifies the remaining research papers, including the five theorem sources. This proposal has yet to undergo peer review.

[G4]: https://arxiv.org/abs/2108.11955
[M1]: https://arxiv.org/abs/0803.4106
[T1]: https://courses.physics.ucsd.edu/2014/Fall/physics215a/project/susy-CM.pdf
[T2]: https://doi.org/10.1016/0550-3213(75)90279-5
[T3]: https://doi.org/10.1016/0370-2693(80)90212-9
[T4]: https://doi.org/10.1016/0550-3213(81)90361-8
[T5]: https://arxiv.org/abs/hep-lat/9802011
[T6]: https://cds.cern.ch/record/212242/files/p1.pdf
[T7]: https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-31-5.pdf
[C1]: https://arxiv.org/abs/2107.12488
[C2]: https://arxiv.org/abs/1412.2599
[P1]: https://github.com/once-ere/gemini-nogo/tree/3cbdf93c36b78ffdbd1dfdf84602face7bddf445
[P2]: https://github.com/once-ere/gemini-nogo/tree/main/examples
