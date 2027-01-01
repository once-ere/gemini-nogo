# A clock that slows with space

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

### Predictions, readings and records

**Reading a state.** A state can be written as a square array $\rho_{\rm state}$ with probabilities on the diagonal and interference information elsewhere. The trace $\operatorname{tr}$ adds the diagonal. A measurement uses a positive array $E_s$ for each possible reading $s$. Their sum is the identity $I$, which leaves a state vector unchanged. The Pauli matrices $X,Y,Z$ exchange the two entries, exchange them with quarter-turn phases, or reverse the second sign, respectively.

**Source, pointer and memory.** A source is the system being measured. A pointer is a second system whose readable value becomes correlated with it. A record is a physical memory state that can later be distinguished from other such states. A branch is a component of the joint state associated with a specified alternative.

**Born rule.** A label $s$ names a possible reading. A positive operator $E_s$ describes its test and the sum of all tests equals the identity. With state $\rho_{\rm state}$ the probability is $p_s=\operatorname{tr}(\rho_{\rm state}E_s)$. For a pure state in a measurement basis this is the squared magnitude of the corresponding amplitude. A trace adds the diagonal entries of a matrix.

**Instrument and conditioning.** A measurement instrument gives an unnormalized output state for each reading. Its trace is the probability. Divide by that probability when positive to predict what happens next among trials with that reading. Summing the unnormalized outputs predicts a trial when the result is ignored. A projective measurement uses mutually perpendicular projections.

**Outcome selection.** This phrase asks what accounts for a single recorded alternative in an individual trial when several have positive probability. Assigning probabilities and conditioning on a known result leave this question open. An 80 percent probability predicts a long-run fraction under independent repetition. It does not identify the next reading.

**Decoherence and collapse.** Losing access to phase information can suppress observable interference. This is decoherence. A collapse postulate goes further and randomly retains one component. Undoing the dynamics of every system that stored a copy could distinguish ideal reversible storage from an actual loss of components under the proposed rule.

**Scope of the theory.** Nonlinear means adding two solutions need not yield a solution. A universal nonlinear theory here would include gravity's own effects on geometry and its interactions with matter beyond weak waves and special symmetries. A fundamental derivation would obtain a law of records from underlying dynamics without assuming that same law.

### Clocks, interference and energy

**Physical time.** A scalar field gives a number at each event. Here ${\phi_{\rm clock}}$ obeys a wave equation. Its rescaled value ${\tau_{\rm clock}}$ labels spatial slices and $u_{\rm clock}$ is the elapsed reading between two slices. A usable clock increases along future motion. $\gamma_{\rm loss}$ is the rate of phase loss per unit reading. A zero rate removes the extra effect.

**Flavor and contrast.** $A$ and $B$ are internal states of equal mass. $q_{\rm flavor}=Z/2$ assigns charges $+1/2,-1/2$. A random phase rotation changes the relative angle of the two wave amplitudes. Dephasing reduces their average interference without changing their individual probabilities in this basis. The remaining contrast is $V=\exp(-\gamma_{\rm loss}u_{\rm clock})$.

**Detection.** At analyzer angle ${\delta_{\rm scan}}$ a positive reading has probability $P({\delta_{\rm scan}})=(1+V\cos{\delta_{\rm scan}})/2$. The highest and lowest values are $P_{\rm high}$ and $P_{\rm low}$. Purity is the sum of squared eigenvalues of the state. It ranges from one half to one for these two alternatives.

**Pairs.** A two-letter label gives the flavor in the left packet followed by that in the right. Matching compares AA with BB. Opposite compares AB with BA. The first pair differs in total charge by two, the second by zero. A shared rotation preserves interference in the second pair. Negativity, a measure of entanglement, sums the absolute negative eigenvalues after transposing only one member's matrix indices.

**Energy test.** $I$ leaves the components unchanged. The Pauli matrix $X$ exchanges them and $Z$ changes the second sign. $\epsilon_{\rm mix}$ is the energy coefficient of $X$ and $E_{\rm mean}$ is mean energy. If the extra phase law changes energy, the model needs a corresponding source or sink.

### Radiation and expansion

**Occupations.** $k_{\rm mom}$ is the magnitude of momentum in coordinates carried by expansion. $T_{\rm warm}$ is the warmer temperature scale in energy units. $x_{\rm mom}=k_{\rm mom}/T_{\rm warm}$. The mean occupations $n_+,n_-$ give probabilities of filling the warmer and cooler fermion modes. Their sum contributes energy and their difference contributes interference in the flavor basis.

**Expansion.** The scale factor $a$ is size relative to the initial size. $H=\dot a/a$ is fractional expansion per unit proper time. $L_{\rm clock}$ sets time and length units. $y_{\rm time}=t/L_{\rm clock}$ and $h_{\rm rate}=L_{\rm clock} H$ are numerical time and expansion rate. $z_{\rm inv}=1/a$ runs toward zero in the infinite future.

**Contributions.** $s_{\rm clock}$ sets the clock speed and $r_{\rm rad}$ measures radiation. The source $D_{\rm source}=s_{\rm clock}^2/a^6+r_{\rm rad}/a^4$ gives classical rate ${h_{\rm classical}}=\sqrt{D_{\rm source}}$. The clock speed per unit scaled time is $s_{\rm clock}/a^3$. The finite change in reading over endless proper time is the integral of this decreasing rate.

**Trace anomaly.** The trace is the signed combination of density and pressures obtained by contracting the stress tensor. The massless classical trace can vanish while a quantum curvature correction remains. The coefficient $\alpha_{\rm trace}$ multiplies the fourth power of the expansion rate in this model. Use the solution approaching the classical rate when the correction vanishes. One part per million is a relative change of $10^{-6}$.

**Limits.** ${u_{\rm classical}}$ is elapsed clock time without the correction. The factor $F_{\rm corr}$ modifies its integrand. On the visibility plot the arrow $\to$ leads from a radiation coefficient to the contrast approached at late times. The inverse hyperbolic sine $\operatorname{arsinh}(x_{\rm scalar})$ equals $\ln(x_{\rm scalar}+\sqrt{1+x_{\rm scalar}^2})$. The integral uses a dummy variable for intermediate inverse scale. Its name does not affect the answer.

<!-- End definitions -->

Imagine a detector with a dial. At one setting almost every particle clicks. Half a turn away hardly any do. You repeat the experiment after a long wait. The bright and dark parts of the pattern have faded toward gray.

**Where did the pattern go? Did the particles lose energy? Would gravity notice?**

In this book we try a new rule for what happens to quantum particles as time passes. We then use Einstein's equations to work out what happens to the universe containing those very particles. The surprise is that changing the expansion of space can help the pattern survive.

> **Our prediction in one example.** Even after unlimited time on an ordinary clock, about a quarter of the original contrast remains. Another kind of particle pair keeps all its contrast. These are predictions of a proposed model. They have never been measured in the experiment described here.

### A route through the puzzle

| Pages | What you can find out |
|---|---|
| 02–03 | How to measure a quantum pattern one click at a time |
| 04–05 | Why two particles can protect each other and how to spot a broken energy balance |
| 06–07 | How the energy in a quantum field changes the expansion of space |
| 08–09 | How a slowing clock saves part of a pattern |
| 10–12 | What could prove the idea wrong and how to check the work |

Our universe on paper has **three directions in space and one in time**. You may see this abbreviated as 3+1. We allow the distances between freely moving observers to change. We treat the shape of spacetime using classical gravity and the particles using quantum theory.

This combination is called *semiclassical gravity*. It gives us a precise question to test. A complete account of what happens when spacetime itself behaves like a quantum object remains open.

## 02  A particle with two possibilities

Give a particle two internal possibilities called A and B. Physicists call this kind of label a **flavor**. Both choices have the same mass. A quantum particle can be prepared in a combination of A and B. This is a superposition.

### The hand on an imaginary dial

Picture the two parts of the superposition as arrows on a dial. Their relative angle is the **phase**. When an instrument combines the parts, the phase controls how strongly they add or cancel. That is interference.

Suppose you prepare many particles in exactly the same way. Send them one by one through an analyzer. It has a dial of its own. For each setting count the fraction of particles that make the detector click. The fraction estimates a probability.

| Preparation | Best dial setting | Worst dial setting |
|---|---|---|
| Perfect contrast | 100 clicks per 100 on average | 0 per 100 |
| Half contrast | 75 per 100 | 25 per 100 |
| No contrast | 50 per 100 | 50 per 100 |

In this setup the difference between the largest and smallest probabilities is the **visibility** $V$. Writing 75 percent as 0.75 and 25 percent as 0.25 gives $V=0.50$.

### What we change in quantum theory

We propose that the phase wanders as a physical clock advances. On different runs the two arrows acquire different relative angles. Counting all the runs blurs the pattern. The chance of finding just A or just B remains one half in this experiment.

> In ordinary quantum mechanics, an unnoticed environment can already blur a pattern. We ask what would happen if the clock itself set a basic rate of phase loss. A faded pattern alone cannot tell the two explanations apart.

## 03  Predict the clicks

Let ${u_{\mathrm{clock}}}$ be the change on our special clock since preparation. The model uses an exponential rule. For the calculations we choose a rate of 2. The highest and lowest click probabilities then follow from

$$
V=e^{-2{u_{\mathrm{clock}}}},\qquad P_{\rm high}=\frac{1+V}{2},\qquad P_{\rm low}=\frac{1-V}{2}.
$$

Here $e$ is about 2.718. A calculator's exponential key will evaluate the first expression. Each extra half unit on this clock multiplies the remaining visibility by about 0.368. We keep the usual quantum rule for turning a state into measurement probabilities.

![A wavy probability line fits inside two narrowing limits that approach a half](figures/particle.png)

*Figure 1. Example 11. Turn the detector dial once per clock unit. The solid curve shows the chance of a click. The dashed curves give the highest and lowest probabilities available if you try all dial settings at that time.*

### Pause the dial at half a turn

At ${u_{\mathrm{clock}}}=0.5$ the visibility is $e^{-1}\approx0.368$. The dial is at the low setting. The probability of a click is

$$
P_{\rm low}\approx(1-0.368)/2=0.316 .
$$

In a thousand repetitions we expect about 316 clicks. A real count would fluctuate. Turning the analyzer to its best setting at the same time would give about 684 clicks per thousand.

> **First quantization** means we follow a particle with a specified set of quantum possibilities. Here we use a table called a density matrix. It keeps track of the chances for A and B and how much interference between them is still possible.

## 04  Two particles can keep a secret

**Second quantization** describes a quantum field with many possible places and wave patterns for particles to occupy. It can deal with different particle counts. The particles we use are fermions. Two identical fermions cannot occupy exactly the same one-particle state.

Choose two distinct wave patterns called left and right. Put one particle in each. The letters AB mean A on the left and B on the right. We prepare two experiments, each with a superposition of two possibilities.

**Opposite flavors, AB and BA.** A turns forward by half the random angle. B turns backward by the same amount. In either arrangement the two turns cancel. The relative phase between AB and BA survives.

**Matching flavors, AA and BB.** Both turns now add. AA turns one way and BB turns the other. Their relative angle wanders twice as far as a single particle's. The strength of this kind of random disturbance depends on the square of the angle multiplier. Twice the angle gives four times the decay rate.

![The contrast of opposite flavors stays at one while the contrast of matching flavors falls sharply](figures/pairs.png)

*Figure 2. Example 12. The top line stays at one. The lower solid curve is the matching pair. The dashed line shows what would happen if each particle got its own independent random turn.*

### A test with three answers

If the one-particle visibility is $1/2$, then the opposite pair keeps 1, the matching pair keeps $(1/2)^4=1/16$ and the independent comparison keeps $(1/2)^2=1/4$.

The key assumption is that the two particles experience the **same** phase disturbance. A measurement on only one particle cannot test that assumption.

## 05  Where did the energy go?

Einstein's theory needs a consistent account of energy and momentum in every small region. Energy can flow out of a region or change through work. A rule that makes energy disappear without explaining where it went would leave a gap in the equations.

Our two flavors have the same energy for the same motion. Changing their relative angle leaves that energy unchanged. The same is true of their contribution to momentum and pressure in the free-field model. This allows us to combine our new rule with the gravity equations.

### Deliberately break the rule

Imagine a device in which A and B can change into one another. We give this mixing a strength of one quarter. Now the energy depends on how well the two parts line up. Use the same phase loss as before. The energy in our test units becomes

$$
{E_{\mathrm{mean}}}=2+\frac{V}{4}.
$$

![The blue control holds steady while the energy with mixing drops from 2.25 toward 2](figures/energy.png)

*Figure 3. Example 13. The blue system has no mixing. The orange system starts at the dashed line and loses energy. Neither system has been given anywhere to put the lost energy.*

At first $V=1$, so the orange system starts at 2.25. When $V=1/2$, its energy is 2.125. We owe the rest of the theory an explanation for the missing 0.125.

> **What fails?** We cannot add this mixing device to the closed model and keep the same equations. A more complete theory would have to describe what receives the energy. Simply calling it heat would leave the problem unsolved.

## 06  Make the quantum field weigh in

In the earlier dust universe [P1] the quantum particle was a visitor. This time we let the energy in the quantum field help decide how space expands. The calculation uses particles with zero rest mass. They still carry energy and momentum.

Imagine sorting the particles by momentum. At each value there are two combinations of flavors. One combination has the sort of distribution you get at a higher temperature. We call it warmer. The other has half that temperature.

![The left graph shows the chance of finding a particle in a mode and the right graph shows the energy contribution](figures/radiation.png)

*Figure 4. Example 14. The left graph shows the probability of occupying each available state. On the right, the area under the curve gives the radiation contribution. The total includes the tail beyond 12. Both horizontal axes use the same momentum scale.*

### Why is there a hill on the right?

At very small momentum the chance of occupying any particular state is fairly high. But there are few states in each small momentum range, and an individual particle there carries little energy. The total contribution is small.

At very large momentum there are plenty of possible states, but almost all are empty. Somewhere in between, the contribution peaks. Our largest sampled contribution occurs near 3 on the horizontal axis.

Add the area under the right curve, including the unseen tail, and you obtain the radiation number ${r_{\mathrm{rad}}}$. The choice in this graph gives ${r_{\mathrm{rad}}}=0.64$.

> This field really has interference to lose. When the warmer and cooler combinations are populated differently, a phase-sensitive analyzer can see a contrast. Gravity in our model uses their combined energy. The total stays the same when we blur the relative phase at a fixed stage of expansion.

## 07  The speed of expansion

Put two marks on a ruler that stretches with the universe. Call their initial separation one unit in our calculation. When the separation is twice as big, the **scale factor** $a$ is 2. A small solid laboratory ruler can still keep its usual length.

The expansion rate measures how quickly a large distance grows compared with its current size. Einstein's equation relates this rate to the energy present. In our units the square of the rate, before a small quantum correction, is

$$
h_{\rm classical}^2=\frac{0.36}{a^6}+\frac{0.64}{a^4}.
$$

The first term comes from the special clock. The second comes from the quantum radiation. Both become smaller as space expands.

![Expansion slows as the scale factor grows and the small extra correction falls even faster](figures/expansion.png)

*Figure 5. Example 15. On the left is the corrected rate. The right graph magnifies the increase over the simple formula above. One part per million means an increase of one millionth of the original value.*

### Work it out at twice the size

At $a=1$ the two numbers sum to 1. At $a=2$ the clock contributes $0.36/64=0.005625$ and radiation contributes $0.64/16=0.04$. Taking the square root of their sum gives about 0.2136.

Even a quantum field with no ordinary particles can respond to curved space. One such effect is called the **trace anomaly**. It slightly raises the expansion rate in this calculation. At the start it adds about 11.61 parts per million. By $a=2$ it adds about 0.53 parts per million.

This effect is distinct from phase loss. Turning off our new phase rule would leave this small correction in place.

## 08  The clock that nearly stops

Imagine a number written at every place and time. Physicists call this a **scalar field**. For our expanding universe this number is the same everywhere at a given cosmic time. We use its steady increase to order events. Its change since the start is ${u_{\mathrm{clock}}}$.

Our special clock has its own energy and obeys its own equation. In our chosen units its rate compared with ordinary time is $0.6/a^3$. When space doubles in size, the clock runs eight times slower. When space grows fourfold, the clock runs 64 times slower.

### Why extra radiation helps

More radiation gives a higher expansion rate at the same size. The universe takes less ordinary time to reach the next size. During that shorter time the scalar clock advances less. A smaller clock change means less phase wandering.

![With more radiation each curve ends at a higher level of remaining contrast](figures/visibility.png)

*Figure 6. Example 16. The left end is the initial size. The middle is twice the initial size. The right end represents the limit of endless expansion. Dots there give the contrast remaining in that limit.*

| Radiation number | Visibility at double size | Limiting visibility |
|---|---|---|
| 0.16 | 36.67 percent | 9.17 percent |
| 0.64 | 52.06 percent | 25.00 percent |
| 2.56 | 69.73 percent | 48.03 percent |

> We compare the fraction of the original contrast left in each experiment. In a very large universe the particles are also spread far apart. A strong pattern can still take a long time to detect.

## 09  How can endless time add up to less than one?

Start with a strip of paper. Color half of it. Color half the remaining white part, then half of what remains again. Keep going. After four steps the colored fraction is

$$
\frac12+\frac14+\frac18+\frac1{16}=\frac{15}{16}.
$$

There is no final step, but the colored fraction approaches one. An endless series of changes can have a finite sum.

### Back to the clocks

The changes on the scalar clock become small enough to have a finite total. We checked this by adding the changes from the gravity equation. The paper exercise explains how a limit is possible. The actual clock does not have to slow by exactly half at each step.

With radiation number 0.64, our calculation gives the following readings.

| Scale factor | Clock change | Remaining visibility |
|---|---|---|
| 1 | 0 | 1 |
| 2 | 0.326421 | 0.520564 |
| 4 | 0.506727 | 0.362963 |
| Increasing forever | 0.693146 | 0.250001 |

### A calculator check

Leave out the tiny correction from the quantum vacuum for a moment. Now the last clock change is exactly $\ln 2$. The natural logarithm $\ln 2$ is the number you must put in the exponent to get $e^{\ln 2}=2$. The visibility formula then gives

$$
e^{-2\ln 2}=\frac{1}{2^2}=\frac14 .
$$

Keeping the small correction raises the result to approximately 0.250000659. That difference is far too small to see on the previous graph.

> A clock must continue to put events in order while we use it. This clock advances at every finite time in the calculation. In other universes a scalar field could turn around and cease to work as our clock.

## 10  Could this idea be wrong?

A useful scientific model should tell us what would count against it. Imagine a laboratory with a way to prepare the two flavors and a phase standard that does not wander along with them.

### Three tests to try

**Test the particle count.** Study one particle and then two. If we find one-particle visibility 0.5, our rule predicts visibility 1 for the opposite pair and 0.0625 for the matching pair. If both pairs instead give 0.25, independent disturbances explain the result better.

**Test the energy balance.** Hold the motion fixed. Check whether the energy in the two free flavors depends on their phase. If it does, the conservation argument in this model fails. Example 13 shows how a small extra interaction can cause trouble.

**Test the clock.** Compare the normalized contrast left after the same amount of expansion in universes with more and less radiation. Our calculation predicts more remaining contrast with more radiation when the clock starts at the same rate. This comparison is a mathematical experiment. We cannot turn a dial to change the radiation content of the real universe.

### Three reasons to stay cautious

Noise from an ordinary shared environment could give the same pair result. The reference used to measure a phase might itself be affected by the proposed law. Also, changing the field while recording a measurement could affect the gravity we are trying to predict.

There is another difficulty. Gravity in this model responds to average energy. Suppose a heavy object has two possible widely separated locations. The field predicted by averaging those possibilities can differ from what a detector in a single run sees. We have not solved that measurement problem.

> A successful calculation for a free quantum field in an expanding universe is a step toward a common model. It leaves the quantum behavior of spacetime and the gravity of the measuring apparatus unresolved.

## 11  A short laboratory notebook

You can check the next three answers with a calculator. For a larger investigation use the six programs in each experiment folder [P2]. They use different programming languages to compute the same quantities.

### A. Find the visibility

The best setting gives 820 clicks per thousand attempts. The worst gives 180. Estimate the visibility. Predict the matching-pair visibility if the single-particle value is exact.

**Answer.** The difference is $0.82-0.18=0.64$. Square it twice. You should get about 0.168. Independent noise would give about 0.410. In a real test the two click counts have statistical uncertainty.

### B. Locate a missing contribution

Take the orange system of page 05. How much energy is unaccounted for when $V=0.2$?

**Answer.** It starts at 2.25. The new energy is $2+0.2/4=2.05$. The difference is 0.20 in our test units. We would need to identify a process carrying away that energy.

### C. Read an unfamiliar horizontal axis

The graph on page 08 uses $1-1/a$ along the bottom so that endless expansion fits on the page. Which scale factor gives a horizontal position of 0.75? What contrast remains on the middle curve there?

**Answer.** Set $1/a=0.25$ and obtain $a=4$. The table on page 09 gives about 36.3 percent.

### What the computers checked

Python, Rust, C, Wolfram Language, Maple and MATLAB together produced 1,284 lines of results. We checked 6,420 numbers against calculations using 60 decimal digits. The biggest difference was smaller than one hundred-trillionth in our chosen units.

For the pair experiment we also checked the rules that keep two identical fermions from occupying the same state. For the universe calculation we checked the equation for pressure as well as the equation for expansion. A computer can tell us whether the numbers fit the equations. Observations would have to tell us whether the equations fit nature.

## 12  Where the ideas came from

**31 December 2026.** Prepared with OpenAI Codex as a companion to the graduate study. The new proposal ties a shared loss of phase to a physical clock that also contributes to gravity. The examples are calculations for an imagined universe. No observations were fitted, and this proposal has not had independent scientific review.

### Explore the project

**[P1] The earlier dust universe.** A first attempt to let matter determine the geometry. The quantum particle in that calculation contributed no energy to gravity.

**[P2] All six experiments.** Each folder contains an explanation, the graph, six programs and six result tables. To check page 04, look in example 12 at the line with index 8. The two pair values and the independent comparison are printed together.

**[P3] Can coherence gravitate?** The graduate companion gives the derivations and full scientific sources. Sections 03–08 explain quantum theory. Sections 09–13 solve the universe example. Sections 14–15 give the limits of the argument.

### Follow the science

**[Q1] G. Lindblad.** How quantum probabilities can evolve when information is lost. Lidar, Chuang and Whaley [Q2] study combinations that are protected from shared disturbances.

**[Q3] J. Oppenheim and B. Reznik.** Why it is difficult to combine loss of information with conservation and locality.

**[D1] M. Benini and C. Dappiaggi.** Quantum fields in curved spacetime. Zahn [D2] explains how to define conserved quantities for Dirac fields.

**[G1] P. van Nieuwenhuizen and colleagues.** The quantum correction used for the trace of the energy and pressure equations.

**[G3] B. L. Hu and E. Verdaguer.** Why fluctuations in matter can affect gravity even when its average is known.

> **The central question remains open.** We can make a consistent budget for this particular loss of phase. A theory of all matter and quantum spacetime would have to pass many more tests.

[P1]: https://github.com/once-ere/gemini-nogo/tree/1f3465bb76d7b1b24c1b25b1d3037a7d7d9c18fe
[P2]: https://github.com/once-ere/gemini-nogo/blob/main/examples/CLOCK.md
[P3]: https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/clock-technical.pdf
[Q1]: https://link.springer.com/article/10.1007/BF01608499
[Q2]: https://arxiv.org/abs/quant-ph/9807004
[Q3]: https://arxiv.org/abs/0902.2361
[D1]: https://arxiv.org/abs/1505.04298
[D2]: https://arxiv.org/abs/1210.4031
[G1]: https://arxiv.org/abs/hep-th/9901119
[G3]: https://arxiv.org/abs/gr-qc/0211090
