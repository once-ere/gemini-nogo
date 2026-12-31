# Can gravity trap light?

Imagine a hollow sphere of tiny lamps. At the same instant every lamp flashes twice, once toward the center and once away. A moment later you measure the area covered by each flash.

In flat, empty space the inner front shrinks and the outer one grows. In the universe we are about to build, there is a time when **both areas shrink**. Every nearby observer still measures the usual speed of light.

> **The puzzle.** Can we predict when this happens from a count of the matter in the universe, without drawing a map of distances first?

### The answer in this model

Yes, provided we add two rules about how the matter moves. We can then work out the distances, the paths of falling particles and the fate of the flashes. The extra rules are proposals. We have no evidence that our own universe obeys them.

| Pages | What to try |
|---|---|
| 02–03 | Build a map using particles with two colors of tag. |
| 04 | Predict what happens to a cloud of floating beads. |
| 05–06 | Decide when a sphere traps light and follow the boundary. |
| 07–09 | Add a quantum particle and check the assumptions in five famous proofs. |
| 10–11 | Check the arithmetic yourself and find the sources. |

This universe has the same number of directions as ours. You can move in three independent directions in space, and your clock measures one direction in time. Physicists call this **3+1 spacetime**.

**How to read the numbers.** We choose units so that light travels one unit of length in one unit of time in a tiny laboratory. Time zero is the instant when all the layers are at their largest. Negative times come before that instant. None of the numbers in this book are measurements of the sky.

## 02  A census before a map

Picture a crowd of particles that coast freely and exert no pressure. Physicists call such matter **dust**. Put a blue tag or a white tag on each particle. The tags weigh the same. Imagine so many particles that the proportion of blue ones changes smoothly from layer to layer.

At the center every tag is white. As you move through the spherical layers, the blue fraction $u$ increases. A layer with 37 blue tags out of every 100 has $u=0.37$. At the farthest layer all tags are blue. Observers send us two pieces of information about each layer, its blue fraction and how much dust it contains.

### How space closes up

One possible census finds two matching sets of layers, distinguished by an extra mark. Each set has a center. The two sets join at their all-blue layer. Think of the two hemispheres of Earth meeting at the equator, with one more spatial dimension here.

Another census finds only one set. Imagine a solid ball. At its boundary the two ends of each diameter stand for the very same place. A traveler crossing the boundary continues from the opposite point. There is no wall. This space is called **real projective three-space**.

### What would count as a strong Mach principle?

A freely floating compass needle can be disturbed by magnetism. Instead, imagine a spinning gyroscope that feels no torque. Which way does it keep pointing as it falls? We want all such inertial behavior to follow from the matter, once the laws are fixed [M1].

> **Our test.** The same complete census must always give the same geometry, allowing changes in the names of places and times. No extra map of gravity may be supplied. Removing all the matter must leave no empty universe allowed by the rules.

We assume those two ways of closing space are the only possibilities. A census can choose between them because of this restriction. A collection of particle counts from just one laboratory would be insufficient.

## 03  Two rules make the map possible

**Rule one ties gravity to a tag.** In the chosen units let $m$ measure the gravitational mass inside a layer. Let $R_0$ be its largest radius, measured by finding the area and using the sphere formula $A=4\pi R_0^2$. Require

$$
\frac{2m}{R_0}=u .
$$

The quantity on the left measures how much mass is packed into a given radius. We deliberately link it to the fraction of blue tags. The rule applies away from the center. The center follows by taking a limit.

**Rule two sets the clocks.** All layers stop expanding together. Gravity then makes each one contract. If different layers could choose different stopping times, the same census could give several histories.

![A rising count of matter determines a radius and a scale for distances between layers](figures/matter.png)

*Figure 1. Example 06. Both horizontal axes show the blue fraction. The left plot gives mass per step of an angle used to label the layers. On the right, the solid line gives radius and the dashed line converts a small angle step to distance.*

### Try the half-blue layer

To find $m$, weight each tiny contribution of rest mass, in gravity units, by $\sqrt{1-u}$ at its own layer and add from the center outward. The weight comes from Einstein's equations together with rule one. In this example the sum at $u=1/2$ is about $0.7071$. Divide twice that number by $0.5$ and you get $R_0\approx2.8284$.

The census fixes the mass sum, rule one fixes the radius and rule two fixes the starting motion. The equations then predict the history. With zero mass, rule one cannot give a positive radius for a layer containing blue tags. There is no separate empty solution.

## 04  A falling cloud changes shape

Carry a transparent box of beads into free fall. Release a bead at the center and others along three perpendicular axes. Start them at rest relative to one another at time zero. You feel weightless. Will the gaps between beads change?

Two axes run along a spherical layer. The third points across layers, along a radius. We measure how fast each gap starts to accelerate, divided by the original gap. These numbers are **tidal accelerations per unit distance**. Positive means a gap starts opening. Negative means it starts closing.

![The radial curve crosses zero halfway across the graph, while both sideways directions remain negative](figures/tides.png)

*Figure 2. Example 07. At each layer we divide by the strength of the sideways pull. Both sideways directions then score minus one. The radial direction changes sign at a blue fraction of one half.*

### Three numbers tell the story

Near the all-blue layer the three accelerations, in the same small units, are $+1$, $-7$ and $-7$. The radial gap grows. Both sideways gaps shrink. For the initial change in volume, add the three numbers,

$$
1-7-7=-13 .
$$

Why addition? A box's volume is length times width times height. If each side changes by a tiny fraction, the first change in their product adds those fractions. Products of two tiny changes matter less and less as the time step gets smaller.

> **Gravity still attracts.** All the spherical layers start to fall inward. An inner layer can accelerate inward faster than a neighboring outer one. The gap between them then opens even as both move toward the center.

## 05  The test with two flashes

Go back to the lamps. Choose the layer where 96 out of every 100 tags are blue. Send a fresh pair of flashes at each time on the graph. Measure the fractional change of each light front's area per unit time just as it leaves the lamps. Physicists call this rate the **expansion**.

![The outgoing rate crosses zero near time 2.32, when the incoming rate is already negative](figures/trapped.png)

*Figure 3. Example 08. The solid line follows outward flashes and the dashed line follows inward ones. The zero line separates growing areas above from shrinking areas below. The horizontal axis shows the launch time.*

| Launch time | Outward area | Inward area |
|---|---|---|
| 2.094 | Grows | Shrinks |
| About 2.32033 | Momentarily steady at the crossing | Shrinks |
| 2.545 | Shrinks | Shrinks |

### What changes at the crossing?

At the middle entry, the dust layer's radius falls at 0.2 length units per time unit. Going outward through the layers adds 0.2 to the rate of change of the light front's radius. The effects cancel. Afterward the contraction wins.

How can light add only 0.2? The radius inferred from area is a different measurement from distance traveled along a ray. Local clocks and rulers still give light speed one. On a globe, walking north at full speed near the equator barely changes the circumference of your line of latitude.

> Both future flash areas shrink in the right shaded region. The sphere is **future trapped**. In the left shaded region both grow toward the future. Reversing the clock makes both shrink, so that sphere is **past trapped**.

## 06  Where are all the trapped spheres?

The number 2.32033 belongs to one layer. A layer nearer the all-blue seam reaches the same condition earlier. To compare the layers, give each one an angle $\chi$ such that $u=\sin^2\chi$. The angle runs from zero at the center to $\pi/2$, a quarter turn, at the seam.

![A wedge above the descending curve contains trapped spheres before the central clock runs out](figures/tube.png)

*Figure 4. Example 09. Time runs upward. Read across a horizontal line to see which layers are trapped at a particular time. The solid sloping line marks the transition. The shaded side contains future trapped spheres.*

### Follow a line across the graph

Start on the left at time 2.5. Move right until you meet the solid curve. Here one area has stopped growing. Keep going and both areas shrink. However soon after zero you try this, there is a narrow band of trapped spheres close enough to the seam.

The central clock reaches a singularity at time $\pi$, about 3.14. The central density grows without bound. Our model ends where the first clocks run out. The dashed curve continues a formula beyond that limit. Counting those points as observations in the model would give a wrong answer.

**A moving boundary.** Two nearby events on the solid curve are too far apart for light to travel from one to the other in the available time. Physicists call this a spacelike boundary. Different layers reach the condition on their own schedules. No message travels along the boundary.

> A trapped sphere tells us what two flashes do immediately. A black-hole event horizon concerns where light can ultimately go. This closed universe has no distant, flat exterior where an observer waits for an escaping flash.

## 07  An electron as a visitor

Imagine an electron moving through this universe. We will ignore its electric interactions and its effect on gravity. This makes it a **probe**, a way of studying the geometry without changing the answer we just calculated.

The Dirac equation is a rule for how a particle with the electron's kind of spin behaves. A spinor is a group of numbers that carries information about that spin. Comparing spinors in different laboratories requires a rule for carrying directions from one laboratory to the next. The geometry gives us that rule locally.

### Two checks before using quantum theory

**Can we start at one time?** Choose a time and give the field values everywhere in space at that time. Every possible light or particle path that runs as far as it can in both time directions crosses that slice exactly once. So there is a place to give starting data. The dust clocks never loop back on themselves.

**Do directions fit together?** In the projective version, a trip through the seam can return you to the starting point. The rule for comparing spinors around that loop has a choice of sign. We fix one choice throughout the book. Changing this convention can affect the quantum probe. It leaves the falling dust unchanged.

These checks allow a free Dirac quantum field [G3], [D1]. Its rules include the Pauli exclusion principle. Two identical fermions cannot occupy the very same one-particle state.

### What else would we need?

The field can be prepared in many quantum states. The dust census does not choose one for us. If the field itself contributed appreciably to gravity, we would need a new calculation that lets the geometry and field affect each other.

> The strong Mach result concerns how the classical matter fixes free fall. We have made no prediction of every quantum measurement from a list of dust particles.

## 08  Four proofs that need more symmetry

A no-go theorem is a proof that a certain outcome is impossible under stated conditions. Imagine proving that a triangle's angles add to 180 degrees on flat paper. A triangle made from the equator and two lines of longitude can have three right angles. The flat-paper proof keeps its force where its assumptions hold.

In this model gravity picks out the motion of the dust. Its density changes with position and its clock has a finite range. We can rotate a layer around the center. We cannot slide the whole history forward in time or exchange the center with just any other point while keeping the same geometry.

### 1. Coleman and Mandula [T1]

This proof limits how the symmetries of spacetime and the internal properties of particles can combine in a collision theory. It needs the usual flat-spacetime symmetries of scattering. Our dust clock rules out the time shifts in that group. The free probe also supplies no interacting collisions.

### 2. Haag, Łopuszański and Sohnius [T2]

This proof allows special operations that can link two kinds of particles, bosons and fermions. Combining certain operations must give shifts in space and time. Our model has rotations around the center. It lacks the four independent shifts used by that algebra.

### 3. Weinberg and Witten [T3]

The two limits concern which massless particles can carry charge or energy and momentum. Their proof compares waves of nearly equal momentum using changes of moving frame called boosts. There are no matching global shifts and boosts to label and compare the waves that way. A tiny laboratory can still measure momentum.

### 5. Haag's interaction-picture argument [T6], [T7]

Could we exactly match an interacting field to a free one at one time? A familiar proof extends a comparison to other times by using boosts. Pick two flashes far enough apart that light cannot travel between them in the time allowed. If their dust clocks show different times, no symmetry here can make those readings equal. The step fails. We have yet to construct any interacting theory.

> The remaining theorem, number four in the research list, needs a different experiment. We must specify how to replace continuous space by a collection of points.

## 09  The lattice test uses a computer grid

### 4. Nielsen and Ninomiya [T4], [T5]

A computer can store field values at a set of points. A **link** connects two of the points. In some regular repeating grids a wave meant to describe one kind of particle appears in extra copies. This theorem explains why several desirable properties cannot all hold at once.

One property is a precise symmetry between parts of a spinor called left and right chirality. Our graph has irregularly spaced points and no repeating pattern of translations. We can also change the calculation on each link by adding a correction called a Wilson term.

![The uncorrected links give zero defect, and corrected links give a positive defect that decreases with length](figures/wilson.png)

*Figure 5. Example 10. Every length is tested twice. The bottom line shows exact agreement with the symmetry test when the correction is off. The upper curve shows how much it fails with the correction on.*

### Try the shortest link

The symmetry test combines two operations in both orders and adds the answers. Exact symmetry requires zero. To measure the size of a nonzero answer we square the entries of a real number table, add the squares and take a square root.

With the correction on, the score is $2/d$, where $d$ is the link length. Our shortest link has $d\approx0.09865$. Dividing gives about $20.27$. Doubling a link length would halve the score.

> Here we deliberately give up exact symmetry. The spacetime did not force this choice. We would need further work to say how many copies of each particle the entire grid describes.

## 10  Check three predictions yourself

### A. A layer with twice the mass

Suppose we double the amount of dust in every layer and keep all the fractions the same. What happens to the largest radius of the half-blue layer? Use $2m/R_0=u$. Then predict the new crossing time for the 96 percent blue layer.

**Check.** The weighted sum $m$ doubles. To keep the ratio constant we must double $R_0$ to about 5.657. All clock intervals stretch in the same proportion in this solution. The flash crossing moves from about 2.32033 to about 4.64066.

### B. Which way does the outer flash go?

For a particular launch, the outward rate is $-0.00758$ and the inward rate is $-0.15448$. Over a very short time of 0.01 units, estimate the percentage change in each area. Would you call the sphere trapped?

**Check.** Multiply each rate by 0.01 for the fractional change and then by 100 for percent. The areas drop by about 0.00758 percent and 0.15448 percent. Both signs are negative, so yes. This estimate becomes less reliable over longer intervals because the rates change.

### C. How strong is the conclusion?

Imagine someone keeps the same layers but lets the outer ones stop expanding later. Could the dust census still determine exactly one history by our argument?

**Check.** No. The second rule did essential work. There are now extra times to supply. This is why the result is a property of our proposed laws.

### The numerical record

We ran five examples in six programming languages [P2]. In all, 3,780 numbers were checked against a calculation using 60 decimal digits. The largest difference was about one ten-trillionth in the chosen units. You can compare the tables yourself.

> Agreement between programs checks the arithmetic. It cannot tell us whether dust in the real universe follows our two proposed rules. That would require evidence from observations.

## 11  Who did what and where to look

**31 December 2026.** Prepared with OpenAI Codex as a student companion to the technical study. A pair of Google AI Mode answers inspired the original question. This dust model, its two selection rules and the five classroom calculations were developed for the present study. No telescope data were used. The proposal has not had independent peer review.

### Follow the project

**[P1] The previous universe.** The earlier study used the same density everywhere at a given time and took the way space joins up as an input. It includes the review of the earlier proposals.

**[P2] All five experiments.** Open one folder to see its graph, six programs and six tables. Example 08 lets you check the two light fronts directly. Look at rows with indices 22, 23 and 24.

**[P3] Can dust determine spacetime?** The graduate companion gives the equations behind each page. Sections 02–05 explain the census. Sections 06–09 cover gravity. Sections 10–14 give the quantum and no-go arguments.

### Scientific sources

**[M1] Bičák, Katz and Lynden-Bell.** The meaning of Mach's principle depends on what information we are given.

**[L1] Krasiński and Hellaby.** Equations for a spherical universe filled with dust. Our rules choose particular solutions.

**[L3] Hayward.** How a sphere's area and gravitational mass tell us when both light fronts change in the same direction.

**[G3] Benini and Dappiaggi.** Quantum fields in curved spacetime. See also the existence argument by Murro and Volpe [D1].

**[T1] Coleman and Mandula.** Symmetries in scattering. Haag, Łopuszański and Sohnius [T2] examine a wider class of symmetry operations.

**[T3] Weinberg and Witten.** Two limits on massless particles.

**[T4] Nielsen and Ninomiya.** Extra particles on a lattice. Lüscher [T5] lists the precise grid conditions tested in the companion.

**[T6] Haag.** The problem of matching free and interacting quantum fields. Hall and Wightman [T7] explain the role of symmetry and analytic functions.

[G3]: https://arxiv.org/abs/1505.04298
[M1]: https://arxiv.org/abs/0803.4106
[T1]: https://courses.physics.ucsd.edu/2014/Fall/physics215a/project/susy-CM.pdf
[T2]: https://doi.org/10.1016/0550-3213(75)90279-5
[T3]: https://doi.org/10.1016/0370-2693(80)90212-9
[T4]: https://doi.org/10.1016/0550-3213(81)90361-8
[T5]: https://arxiv.org/abs/hep-lat/9802011
[T6]: https://cds.cern.ch/record/212242/files/p1.pdf
[T7]: https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-31-5.pdf
[P1]: https://github.com/once-ere/gemini-nogo/tree/701cc6ab2fba1896380f711f2c9290f88cb4e5d1
[P2]: https://github.com/once-ere/gemini-nogo/blob/main/examples/MACH.md
[L1]: https://arxiv.org/abs/gr-qc/0106096
[L3]: https://arxiv.org/abs/gr-qc/9408002
[D1]: https://arxiv.org/abs/2004.03300
[P3]: https://github.com/once-ere/gemini-nogo/blob/main/output/pdf/mach-technical.pdf
