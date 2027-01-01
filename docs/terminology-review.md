# How the five studies name physical quantities

## Definitions and notation

### Reading a formula

A **symbol** represents a stated quantity, operation or mathematical object. A **subscript** is the part of the name written below the main letter. In plain text an underscore introduces it. A state contains the information used to predict measurement probabilities. An **operator** is a rule acting on a state. For example, $H_{\rm energy}$ and H_energy both denote the energy operator that generates time evolution. A subscript that gives a component number selects an entry of a vector or matrix.

An **index** labels components or counts elements. In a tensor equation a repeated upper and lower coordinate index is summed over all its possible values. A tensor is a quantity with components that transform together when the coordinate system changes. A **bound variable** is a temporary name whose scope is a sum, integral or other explicitly delimited expression. Replacing that variable everywhere in its scope with an unused name leaves the value unchanged.

A **rate** is change divided by the time or parameter interval in the limit of a very short interval. A dot means a derivative with respect to proper time, the elapsed time on a moving clock. A **scale factor** $a$ converts distances measured on a fixed spatial map to physical distances. The expansion rate is $H=\dot a/a$. A **dimensionless** quantity is a ratio for which the units cancel. $\pi$ is the ratio of circle circumference to diameter. $\sin$ is the vertical coordinate at a given angle on a unit circle. $\exp$ raises the number approximately 2.71828 to the given power.

A **prime** on a function denotes its derivative with respect to the indicated variable. Dust is matter in free fall with negligible pressure. The coordinate $\chi$ measures angle from the center and labels a spherical layer of matter called a shell. The differential $d$ denotes an infinitesimal change. In the dust study $t_A$ denotes the time a shell would reach the trapping threshold. Its slope $t_A'=dt_A/d\chi$ measures the change of that time per unit shell angle $\chi$. A **reference input** is a second value for comparison. For example, $p$ and $p_{\rm ref}$ are two momenta. An **exponent** is the entire expression raised above a base. In $e^{x_{\rm scalar}}$ the real number $x_{\rm scalar}$ is the exponent and $e$ is the base of natural logarithms.

### Reading an experiment

**Dust** is pressureless matter moving in free fall. A **shell** is the matter on a spherical layer. Its label $\chi$ measures angle from the center in the chosen coordinates. The dimensionless fraction $u_{\rm dust}=\sin^2\chi$ records the share of one conserved type of matter. The model assumes this fraction is available to an observer. The dimensionless phase $\eta_{\rm shell}$ specifies the stage of the shell's motion. Its timing function is $H_{\rm shell}=\eta_{\rm shell}+\sin\eta_{\rm shell}$.

A **scalar clock** is a field that assigns one number to each event and increases along every future path in the region of interest. The elapsed reading $u_{\rm clock}$ is the difference of the final and initial rescaled readings. The **visibility** $V$ of an interference pattern is the difference of its maximum and minimum intensities divided by their sum, when that sum is positive. The **dephasing rate** $\gamma_{\rm loss}$ gives the rate of contrast loss in the single-particle example with $V=\exp(-\gamma_{\rm loss}u_{\rm clock})$.

A **source** is the system being measured. A **pointer** is a second system whose recorded sign gives information about the source. $m_{\rm read}$ is the probability of a positive pointer reading given a positive source sign minus that probability given a negative source sign. A **conditional mean** is the average for trials with a specified result. An **unconditional mean** includes all trials. **Projection** here keeps the component of a state for one recorded result.

### Reading the comparison tables

A **frame** is an ordered set of independent directions. The names E_frame and bar_E_frame denote an orthonormal spatial frame vector and its reference value before changing the length scale. Orthonormal means each vector has unit length and different vectors are perpendicular. P_transfer is a probability computed by squaring the magnitude of the second component of a normalized two-component state after one circuit. The name mathcal_D_record denotes a quantum operation that keeps entries of a state matrix within each recorded alternative and sets entries connecting different alternatives to zero.

A **line index** is a list of source locations. A **match** is a spelling or mathematical expression identified at a location. A **source path** lists the folders and file containing that location. **CSV** is a text table with columns separated by commas. A **revision** is a saved state of the project. Its short identifier in this review starts with the same characters as its full Git identifier.

### Reading the review

**I1** is the instruction to test whether matter determines the geometry of free fall in three space dimensions and one time dimension, to identify missing assumptions in five no-go arguments and to analyze attraction and trapped surfaces. A **trapped surface** here has two future light fronts that both initially shrink. A **Hamiltonian** is the operator generating time evolution. A **mode** is a single independent wave pattern. An **eigenvalue** is the number by which an operator multiplies a particular nonzero state or vector without changing its direction. A **coset** here consists of a group element and all the points reached from it by multiplying by a discrete set of translations on the specified side. A **projector** selects a component of a state and leaves it unchanged when applied again. A **graph** consists of vertices and connecting edges. A **trace anomaly** is a quantum contribution to the contraction of the stress tensor that is absent in the corresponding classical scale-invariant theory.

A **register** lists a written name and its meaning. A **residual** is the difference between two sides of an equation. Its absolute value measures the discrepancy without regard to sign. **Occupation** is the average particle count in a mode. **Normalization** fixes the overall multiplier so a sum or integral has its prescribed value. A **measurement effect** is a positive operator bounded by the identity whose average gives a measurement probability.

A **no-go theorem** excludes a proposed result when all its assumptions hold. A **counterexample** would satisfy those assumptions and contradict the conclusion. A **metric** gives distances and elapsed times. An **isometry** is a map preserving the metric. An **inertial frame** consists of freely falling, nonrotating axes. **Nonlinear** means a sum of two solutions need not solve the same equations.

**Markdown** is text with formatting instructions. **LaTeX** is the typesetting language used for the books. **PDF** means a fixed-layout document. A **ZIP archive** collects copies of files. A **checksum** is a derived value used to detect changes in data. A **program identifier** is a name local to source code. A **concordance** lists where expressions appear. The table below quotes earlier wording in the left column so it can be recognized during review.

### How to read the numerical checks

The row number $k$ starts at zero. In a results file the first two columns identify the example and the row. The next five numbers are the values to interpret. Printed decimals here are rounded. A zero within rounding error can appear as a small positive or negative number. The numerical values use each experiment's stated units. The speed of light and gravitational constant are set to one for the shell calculations.

**Complex quantities and matrices.** The upright $\mathrm{i}$ is the imaginary unit, with $\mathrm{i}^2=-1$. A complex number has a real part x_real and an imaginary part x_imag, the real coefficient multiplying this unit. The squared magnitude is the sum of the squares of these two real numbers. Italic letters $i,j$ on a matrix locate a row and column. A matrix is a rectangular array. A block is a smaller array selected by groups of rows and columns. A matrix is Hermitian if exchanging rows with columns and reversing all imaginary parts leaves it unchanged. A commutator subtracts the product in reverse order and an anticommutator adds it. The Pauli matrices $X,Y,Z$ act on a pair of amplitudes. The first swaps them. The second swaps them and multiplies the new first entry by $-\mathrm{i}$ and the second by $\mathrm{i}$. The third reverses the sign of the second entry. A spinor describes amplitudes that can change sign when the axes turn through one full revolution. U11 and U21 denote the first and second entries of the first column of the spinor return matrix.

**Geometry.** The name X_lab denotes a single component of displacement in a freely falling laboratory. Bold X_lab denotes the vector formed from all three components. The metric $g$ gives the squared spacetime interval. Its determinant $\det g$ is the signed volume multiplier of its component matrix. A volume integral in these coordinates uses $\sqrt{|\det g|}$, the nonnegative square root of its magnitude. A connection gives a rule for transporting vectors between nearby points. Its **torsion** measures the difference between the two orders of differentiation of the coordinate basis. In coordinates its components are the connection coefficients minus the coefficients with the two input labels exchanged. A **tide** measures relative acceleration per unit separation of nearby freely falling particles. Radial means along a line from the center and tangential means perpendicular to it. The **areal radius** $R$ gives a sphere of area $4\pi R^2$. A light front's expansion is the instantaneous fractional rate of change of that area with respect to the chosen parameter. A **formal crossing** is a solution of the equation for zero outward expansion. It represents an event in the chosen spacetime only if the solution belongs to its time interval.

**Fields and observations.** A fermion is a particle for which any one quantum state admits at most one particle. The operator $c_{\rm fermion}(f)$ removes a fermion in test state $f$. Its adjoint adds one. A second state $f_{\rm ref}$ can equal the first or differ from it. The inner product measures their complex overlap. It vanishes for orthogonal states. Taking the complex conjugate reverses the imaginary part. A rule is antilinear if it preserves addition and turns each scalar multiplier into its complex conjugate.

A grid direction has a Euclidean Clifford matrix gamma_grid. Each is Hermitian, its square is the identity and matrices in different directions anticommute, so their two products add to zero. The index 4 labels the auxiliary time direction. The name D_edge refers to a matrix block between the two indicated vertices of a graph. The **Wilson term** adds a scalar contribution to the fermion operator on a grid or graph. The **chiral defect** in the link test is the square root of the sum of the squared magnitudes of the entries of its anticommutator with the matrix distinguishing the two handed parts of a spinor.

The flavors A and B are two internal states of a particle. In the device study g_source and g_pointer measure how strongly the measured system and the indicator couple to an oscillator, a mode with equally spaced energy levels. A complex amplitude is a number whose squared magnitude gives the probability for a specified result in a normalized pure state. A **phase** is an angle that enters a complex amplitude through a factor of magnitude one. **Coherence** is the part of a state connecting two alternatives that can interfere. A **loss exponent** is the negative natural logarithm of retained visibility. A **cutoff** is the largest frequency included in an integral. A **correlation** measures the normalized common part of two responses. A **prior** probability applies before a reading is known.

**Reading the table of letters.** The signs on a quantity or the word below its letter are part of its name. The historical letters in the first column are quoted to explain a change. The following names specify the quantities used there.

* $H_{\rm slice}$ is one third of the sum of the three diagonal spatial bending components in unit axes. $u_{\rm grid}$ is a grid momentum angle and $u_{\rm bounce}$ measures time from minimum size in units fixed by the bounce model.
* $d_{\rm echo}$ is the emission angle measured from the central launch. $d_{\rm edge}$ is edge length and $d_{\rm sep}$ is the separation of the detectors. The noise parameter $d_{\rm noise}$ is half the final squared field displacement per unit squared force. The probability of a wrong sign is $(1-\exp(-4d_{\rm noise}))/2$.
* $U$ is the fluid velocity measured as the unit tangent to its trajectory. $U_{\rm evol}$ advances spinor data. For a wave pattern numbered $n$ starting at zero, $U_n$ is the matrix for that pattern.
* $x_{\rm mom}$ divides momentum by the warmer temperature expressed in energy units, with light speed one. $x_{\rm inv}$ is inverse size inside an integral. $x_{\rm time}$ is time times cutoff frequency and $x_{\rm sep}$ is angular frequency times separation with light speed one.
* $S$ gives the length profile of dust shells. $S_{\rm spin}$ gives the space of spinors at each point. $S_{\rm entropy}$ is entropy inferred while holding a core parameter fixed. An action assigns a number to a history of fields. $S_{\rm action}$ is the total action and $S_{\rm mat}$ its matter contribution. $C_{abcd}$ is the Weyl tensor, the part of curvature with all traces removed. Its four slots $a,b,c,d$ each run over one time and three space directions. Raising an index uses the inverse metric.

## Phrases that hid an assumption

| Wording under review | What the reader needs to know |
|---|---|
| “Outcome selection” | In a single trial with several possible readings, what physical law accounts for one definite record? For a source prepared with positive weight 0.8 and negative weight 0.2, a perfect sign measurement has those probabilities. Neither number specifies the next record. Conditioning already takes a record as given. |
| “Universal nonlinear theory” | The requested scope includes gravity's effect on its own dynamics and general interactions with matter. A result proved for small waves, spherical symmetry or one prescribed coupling leaves other cases open. |
| “Evades a theorem” | State the exact assumption that fails for the model. A missing assumption places the model outside that proof. A different theorem with different assumptions could still exclude it. |
| “Strong Mach principle” or “strong determination” | State what is held fixed. The proposed test asks whether prescribed matter data determine the geometry and inertial motion up to an isometry in a specified class of solutions. Prescribing the class is an extra assumption. Proving uniqueness there does not prove uniqueness among all solutions of gravity. |
| “Tagged dust” | The matter carries a conserved composition label. That is more information than a total mass. In particular, replacing the full distribution by its integral discards the variation between shells. |
| “Protected pair” | The two alternatives acquire the same random phase under a shared fluctuation. Their relative phase stays fixed under that process. Separate fluctuations can change it. |
| “Readout strength” | Use the probability difference defined above. For two positive-reading probabilities 0.9 and 0.1 the difference is 0.8. This number alone does not tell us how often each source sign was prepared. |
| “Reversal” | Undo the interaction and the copying operation, then test return to the initial state. Projecting the memory onto a definite sign changes this test. A return probability below one is compatible with several causes of lost contrast. |

## Letters that caused ambiguity

| Earlier letter | Meaning written out in the revised equations |
|---|---|
| H | $H$ measures fractional expansion. $H_{\rm energy}$ generates quantum evolution. $H_{\rm shell}$ gives a timing function. $H_{\rm slice}$ is one third of the trace of the spatial bending tensor, the sum of its diagonal components in a unit frame divided by three. |
| u | $u_{\rm dust}$ is a material fraction. $u_{\rm clock}$ is elapsed scalar time. $u_{\rm grid}$ is a momentum angle on a grid. $u_{\rm bounce}$ is time from minimum size multiplied by a fixed frequency. |
| d | $d_{\rm echo}$ is an offset in emission angle. $d_{\rm edge}$ is a grid edge length. $d_{\rm sep}$ measures separation of two devices. $d_{\rm noise}$ is the dimensionless quantity in the wrong-sign probability $(1-\exp(-4d_{\rm noise}))/2$. |
| U | In the returning-light study $U$ is the unit tangent to the fluid trajectory. $U_{\rm evol}$ advances the quantum spinor, a wave whose sign changes on rotation by one full turn. $U_n$ advances its pattern numbered $n$. |
| x | $x_{\rm mom}$ is momentum divided by a temperature in energy units. $x_{\rm inv}$ is the inverse scale used in an integral. $x_{\rm time}$ is time multiplied by an upper frequency scale. $x_{\rm sep}$ is distance times angular frequency in units with light speed one. |
| S | $S$ is the length profile of a dust shell. $S_{\rm spin}$ collects the allowed spatial spinors at each point. $S_{\rm entropy}$ is thermodynamic entropy in the horizon test. $S_{\rm action}$ and $S_{\rm mat}$ give the total and matter contributions to an action, a number assigned to a whole field history. |

The complete written expression matters. For instance, the curvature contraction $C_{abcd}C^{abcd}$ sums four component indices. Here the four-index letter denotes the Weyl tensor, the part of curvature remaining after all traces are removed. The indices each run over one time and three spatial directions. Substituting the name of a tidal acceleration for the second index would change the equation. A filename, a command flag and a local loop counter likewise have their own syntax.

## Corrections checked across studies

The second review started from revision 1e1d767. The [register of names](symbols.csv) includes plain-text spellings of mathematical names. A typeface prefix such as mathbf indicates bold mathematical type. A component index selects an entry of the object defined in the book. A local index in a sum does not name another physical quantity.

* In the twisted universe, a transpose exchanges rows and columns. The period is the time elapsed in a full circuit. The two operations had been confused in the transformation of a pair of one-forms, which are linear functions of a tangent vector.
* In the returning-light calculation the unit tangent follows the fluid. A separate operator advances a spinor. In the dust calculation the tangent to a light ray and the change in its cross-sectional area have distinct names.
* In the clock calculation the measurement effect is distinct from a mode energy. The analyzer rotates, so the probability of a positive reading depends on the analyzer angle even at fixed interference contrast.
* In example 14 the two populations have temperatures in the ratio two to one. The cooler population contributes one sixteenth as much integrated energy. The written radiation column previously omitted its normalization. The corrected integral over all momenta is 0.64. The six programs already included this factor.
* In the tidal calculation the source sign before measurement and the sign reported by the pointer have separate probabilities. Only an ideal sign measurement guarantees they agree for every preparation.

## I1 review of the equations and figures

The review after revision 882e7f0 compared the scientific expressions in the ten manuscripts with their local definitions, the shared list of names, the headings and meanings of the numerical columns, and the labels on the figures. A repeated expression was checked against the operation it performs in the calculation. For example, an operator acting on matter alone cannot depend on the spinor mass index simply because both names once ended in the letter m.

| Study | Meaning checked against the calculation | Correction |
|---|---|---|
| Twisted space | The Hamiltonian in the positive-energy projection depends on the mass. A vector inserted in the curvature tensor has no interference contrast. | The mass-dependent generator is H_Dirac. V_vector denotes a vector field. The integration variable s_path labels a point along a curve. |
| Light echo | The wavelength ratio is the scale at reception divided by the scale at emission. The projection onto a filled mode is an operator with eigenvalues zero and one. | The formula, manuals and plot explanations use a_return and a_launch for the scales. P_occupied denotes the projection. A momentum component keeps its momentum symbol. |
| Spherical dust | Identifying opposite points, connecting two vertices and taking a limit are distinct mathematical operations. A formal crossing can lie outside the common lifetime. | The text states the identification in words. The expression adj(i) lists vertices connected to vertex i. The symbol for asymptotic equivalence means the quotient tends to one. B_turn measures the offset between two turns and Delta_window measures the time left at the trial crossing. |
| Scalar clock | The two internal states of the particle must be distinguishable from the source of the quantum stress. | The first flavor is A. The energy density and pressure from the trace anomaly are rho_anomaly and p_anomaly. E_Euler is the combination of spacetime curvatures in the trace equation. Example 15 specifies the classical massless Dirac field for which the trace vanishes. |
| Tidal measurement | The separate energies act on different physical systems. A reference Hamiltonian can already include a coupling. | H_matter generates motion of matter alone. H_field gives the free wave energy. H_exchange transfers energy, H_copy transfers a reading to memory, and H_base is the chosen reference for the stability bound. |

Two corrections required reading the expressions in context. A prime distinguished two momenta in the scattering argument but indicated a derivative in the crossing calculation. The second momentum now carries the reference subscript. The same distinction applies to paired spinors, test states, mass parameters and force eigenvalues. The exponent in the definition of the exponential now includes the full subscripted variable. The earlier typesetting attached the subscript to the base. Both versions contained the same letters.

The register distinguishes a physical name from a position in a tensor, an integration variable and a programming identifier. For example, a programmer may use the same loop counter in two independent routines. In a printed equation, the same free physical symbol must refer to the same quantity. The register supplements the definitions at the beginning of each document.

## Review of the 626 entries in revision 3cc7ff1

The [comparison table](symbol-changes.csv) pairs each earlier definition with its current wording. The [current register](symbols.csv) contains 638 names. Six of the original entries changed spelling. Two other entries described the same operation. The result is 625 distinct names inherited from the earlier register and 13 newly recorded names. The duplicate concerned a quantum memory. Its operation removes matrix entries between different records and retains all entries within each record, including interference between states with the same record.

| Earlier spelling | Current spelling | Reason for the change |
|---|---|---|
| E_i | E_frame with component index i | A direction must remain distinguishable from an energy when its index becomes a number. |
| bar_E_i | bar_E_frame with component index i | The reference direction needs the same distinction before the spatial scale changes. |
| P_n | P_transfer with mode number n as its argument | Mode zero gives a probability. A translation generator with index zero gives the time component of momentum. |
| g_A | g_source | A and B identify particle flavors elsewhere. The source coefficient belongs to the measured system. |
| g_B | g_pointer | This coefficient sets how strongly the indicator couples to the oscillator. Its value is varied independently of the source coefficient. |
| gamma_4 | gamma_grid with direction index 4 | The fourth direction is the auxiliary time axis of the Euclidean calculation. The same family now includes the three spatial directions. |
| D_record | mathcal_D_record | Both entries described the same operation. The calligraphic typeface is now retained in the written name. |

### Decisions made by reading the calculations

| Where the distinction matters | How to tell the meanings apart |
|---|---|
| A frame and an energy level | A spatial frame is a set of unit vectors pointing along perpendicular axes. A frame vector differentiates a function along one of those axes. In the spectrum calculation its label now includes the word “frame.” The bar denotes the reference frame before rescaling. A mode energy is a number obtained by taking a positive square root. The distinction survives replacing a general index by 1. |
| A momentum and a transfer probability | A translation generator has one component for each spacetime direction. The transfer probability is the squared magnitude of one entry of a two by two evolution matrix. Its argument counts modes. With scaled mass two the lowest mode has energy five halves and transfers with probability nine twenty-fifths. |
| The sphere and the square of a length | A double-struck capital S with superscript two denotes the unit sphere. A plain capital S denotes the shell length profile. Squaring the profile in the denominator of the tidal acceleration produces inverse length squared in units with light speed one. A unit sphere cannot supply those dimensions. |
| A wave count and a mode number | On a loop, dividing the circumference by the number of complete waves gives the wavelength only for a positive count. The lowest spinor mode on the projective space has number zero and a nonzero frequency magnitude of three halves in conformal units. |
| Real numbers and spatial positions | The real argument of inverse hyperbolic sine has no preferred spatial direction. A coordinate in the metric labels a position on a constant-clock slice. A spatial vector in the plane-wave integral has three components. The integration variable is the entire vector. |
| Bending at a fixed density | The original expansion of the slice and the adjusted expansion after adding shear are distinct. The change of six times the squared expansion equals twice the squared shear amplitude. This cancels the extra contribution to the gravitational constraint at fixed density. |
| A record and a preparation | A true source sign labels the input. The observed sign labels a detector result. The two probabilities of opposite readings sum to one even for an imperfect measurement. A sign on an input population does not label the output. |
| Three uses of an integer | A lattice coordinate locates a group element. An angular momentum number labels a rotation representation. A row number identifies a numerical sample. For example, paired rows in the spin spectrum have the same mode number and opposite gluing signs. |

The other definition edits narrow the meaning of the horizontal coordinate column, the state vector, the oriented volume components and the squared path cost. The last is an infimum, the greatest lower bound over all allowed paths. Any smaller lower bound would satisfy an inequality without giving the proposed cost.

## Review of the 638 entries in revision 7a05f4e

The register still contains 638 names. In this pass g_A became g_source, g_B became g_pointer and gamma_4 became gamma_grid with direction index 4. Three more entries now specify the graph block, the component of displacement and the equivalent ways of writing torsion. The historical comparison preserves the wording from 3cc7ff1. The [previous register](https://github.com/once-ere/gemini-nogo/blob/7a05f4ee3a4d2f3e9689c18790437bc5c9b04f0b/docs/symbols.csv) records the starting point of this pass. The following checks require the surrounding physical argument.

| Manuscript and source lines | Decision and physical reason |
|---|---|
| [Twisted space](https://github.com/once-ere/gemini-nogo/blob/main/docs/technical.md?plain=1#L117), 109–117, 338–346 and 372–388 | Multiplying a group point on the left by every lattice element gives its right coset, the set of points identified with it. With the convention of dividing an antisymmetric difference by two, torsion is twice that antisymmetric part of the coordinate connection. The integration measure uses the determinant of the metric. The three spatial matrices have a product equal to the identity for the orientation chosen here. Substituting a spatial component index for the imaginary unit changes that calculation. |
| [Returning light](https://github.com/once-ere/gemini-nogo/blob/main/docs/echo/echo-technical.md?plain=1#L315), 315–323, 358–392 and 430 | The volume element contributes the cube of the scale factor. Rescaling each spinor by the scale factor to the power three halves compensates that factor in the squared norm. The grid formula uses four Euclidean matrices, with a separate momentum angle for each direction. The matrices for spacetime propagation obey the metric convention of the study. |
| [Spherical dust](https://github.com/once-ere/gemini-nogo/blob/main/docs/mach/mach-technical.md?plain=1#L223), 137, 223, 278–299 and 460–470 | Each derivative of the areal radius has a coordinate label. The contraction needs both copies of the radius. A freely falling accelerometer can read zero while two such instruments accelerate relative to each other. In the graph test the anticommutator acts on the indicated matrix block. The diagonal block is given separately. |
| [Scalar clock](https://github.com/once-ere/gemini-nogo/blob/main/docs/clock/clock-technical.md?plain=1#L287), 287–294, 347–363 and 450 | The two single-particle flavor charges are opposite halves. The decay law squares the difference of charges. The wave operator uses the spacetime metric. The integral for elapsed time has the final scale factor as its upper limit and a separate integration variable. |
| [Tidal measurement](https://github.com/once-ere/gemini-nogo/blob/main/docs/tidal/tidal-technical.md?plain=1#L192), 117, 192–201, 257–307, 359–373 and 614 | X_lab carries a single direction index. Bold X_lab supplies the whole position vector for the density and volume integral. The force has separate source and pointer coefficients. The exchange energy includes terms that simultaneously excite matter and the field, as well as the reverse process. Summing over the recorded sign discards interference between different records. |

### One numerical check per example

The rows below were read from each example's Python results table. Each comparison explains how to distinguish values that could be confused when reading the other five implementations. The complete numerical checks use every row in all six languages. The worked rows show what a column means. The numerical comparisons test whether the programs implement the same equations at the sampled inputs.

| Example | Row $k$ | Interpretation checked against the numbers |
|---|---:|---|
| 01 | 32 | At maximum size 8 the slope with respect to conformal time vanishes to rounding precision. The conformal time is about 2.2143 and the clock age is about 10.6429. The two time columns measure different quantities. |
| 02 | 15 | The two sizes both equal 3, so the wavelength ratio is one and the redshift vanishes. A light travel time of about 19.4248 is entirely compatible with that result. |
| 03 | 8 | Mode 4 with positive identification sign has spatial eigenvalue 5.5 and 30 independent states. The energy is about 5.85235 because its square contains an additional mass contribution of 4. |
| 04 | 16 | U11 has imaginary part −0.8 and negligible real part. U21 has imaginary part −0.6. The two squared magnitudes are 0.64 and 0.36. Only the second is the transfer probability. |
| 05 | 7 | Three momentum components equal $\pi$. The orientation is negative, the Wilson mass is 6 and its square contributes 36 even though the kinetic term is zero to rounding precision. |
| 06 | 8 | At fraction 0.5 the count weight is 4. Twice the enclosed mass is about 1.41421, exactly half the areal radius in this case. The separate radial scale is 8. |
| 07 | 8 | Radial acceleration per unit separation vanishes. Each of the two equal tangential terms is −0.03125. Their sum with the radial term is −0.0625, the negative of the scaled density. |
| 08 | 18 | The outward expansion is about 0.03567 and the inward one about −0.10557. The sphere is still untrapped. The negative inward value alone cannot establish trapping. |
| 09 | 16 | The radial scale is about 9.14159 and the time slope about 1.14159. The square of the radial scale minus the square of the slope is about 82.2655. The formal time 5.14159 exceeds the central collapse time $\pi$. |
| 10 | 16 | The edge length is about 1.21526. At zero Wilson coefficient its reciprocal is the link norm, about 0.82287. The chiral defect vanishes even though the link is nonzero. |
| 11 | 20 | At clock interval one, visibility is about 0.135335. The aligned click chance is half of one plus this number, about 0.567668. The minimum is about 0.432332. |
| 12 | 16 | Opposite flavors retain full contrast because their total charge is the same in either order. Matching flavors give 0.0183156, the square of the independent contrast 0.135335 to rounding precision. |
| 13 | 12 | The mixed energy 2.055783 plus the accumulated deficit 0.194217 gives 2.25. The instantaneous rate is negative. It is twice the signed difference between the control energy 2 and the mixed energy. |
| 14 | 24 | At dimensionless momentum 6 the warmer occupation is about 0.00247262 and the cooler one about 0.00000614. One fourth of their difference gives the coherence 0.00061662. The radiation column uses their sum. |
| 15 | 16 | At scale factor 3 the corrected rate 0.09162458 is slightly above the classical value 0.09162457. The negative entry −0.017284 measures the rate's time derivative. |
| 16 | 32 | Zero inverse size labels an infinite-size limit. The finite scalar interval 0.693146 gives about 0.25 central visibility even though the proper time diverges. |
| 17 | 8 | The occupation contributes 0.25 in oscillator energy units and the interaction contributes −0.25. Their cancellation allows a nonzero mean occupation with zero net energy change. |
| 18 | 16 | At pointer coupling 0.125, the plus probability is 0.712132. The mean source sign given that result is 0.917742. Averaging the other spin component over all readings gives 0.565685. |
| 19 | 20 | The exponent is about 0.70091 and its slope is negative. Visibility is about 0.49613 and is increasing because the exponent enters with a minus sign. |
| 20 | 12 | Multiplying the ground probability 0.29505 by 1.2 gives about 0.35406. The field energy 0.30850 and interaction energy 0.04556 add to this value. The alternative two-state probability is 0.30914. |
| 21 | 16 | The correlation 0.121839 gives a smaller response eigenvalue of 0.878161. The two contrasts, about 0.211147 and 0.296002, have product 0.0625. |
| 22 | 16 | At cutoff 4 the raw response is 186.1408 and the subtracted remainder is −1.325818. The positive numbers 20.37183 and 0.999984 are loss exponents for two ways of switching the interaction. |
| 23 | 15 | The noise parameter 0.00062943 gives an error probability of 0.00125728 through the exponential law. The energy 0.00095822 has a different interpretation. |
| 24 | 12 | The negative turn-time offset −0.249919 gives a collapsing shell with speed −0.0221043. The radial scale 1.99024 includes the variation of turn time between shells at a common observation time. |
| 25 | 14 | The trial time 3.464605 plus the remaining interval −0.323013 gives $\pi$ to rounding precision. The algebraic crossing lies outside this spacetime even though the radius there is positive. |

### What the next reading caught

In the [clock manuscript, lines 265–269](https://github.com/once-ere/gemini-nogo/blob/main/docs/clock/clock-technical.md?plain=1#L265) a formula used the scale factor's letter for a fermion removal operator and the metric's letter for the second test state. These choices passed a count comparison. Each delimiter was a single dollar sign on a line by itself, so the entire expression was skipped in both editions. Comparing the source lines outside the formula index revealed it. The revised display uses the operator and two test states already introduced in that book. It contributes four operator names, three occurrences of each test state and one identity, eleven matches in all.

To check the physical meaning, take the two test states equal with squared norm one. The anticommutator of removal and addition is then the identity. For orthogonal states it is zero. Two removal operators always anticommute. Multiplying the first test state by a complex number multiplies both sides of the first relation by its complex conjugate. This last check fixes which argument of the inner product is antilinear.

I compared the plots with the columns read by the drawing programs. Example 06 displays the derivative of rest mass with respect to shell angle multiplied by Newton's constant. Its horizontal axis uses composition fraction. Example 14 plots the radiation contribution per unit dimensionless momentum. Multiplying one height by the sample spacing of one quarter would approximate the contribution of one interval. The integral also includes an unplotted tail. Examples 13 and 15 now name the clock interval and spell out the units of the change in expansion rate. In example 17 the two components of the displacement trace a circle of radius one half. At half a period the mean occupation reaches one half. At the end of the period it returns to zero and the pointer signal reaches one. The legend identifies both curves. The two panels of example 22 show loss exponents, which can exceed one, on different scales.

### Reading the evidence

In the [line index](symbol-locations.csv), the source path starts at the repository root. The first line of a file is line 1. The matches column counts recognized appearances. Repeated numbers in the final column represent repeated appearances on a single line. For a sign pair, both branches are listed. A single occurrence of a compound expression can also include an independently named argument.

The contexts “equation” and “typeset equation” distinguish mathematical source from the LaTeX edition. They include figure labels. “Text match” and “program match” locate spelling matches to inspect. For example, the article “a” is common in English prose. It is a scale factor only in a calculation that assigns it that role. Local variable names also depend on the function. In the return-time example the two local Python variables for emission and reception are conformal times. The Rust calculation evaluates the two sizes directly. The wavelength ratio equals the size at reception divided by the size at emission. It also equals the ratio of infinitesimal proper-time intervals between adjacent arrivals and adjacent emissions. Dividing the two absolute conformal times would give a different answer.

The manual review worked from the register, the mathematical expressions and surrounding definitions in the ten books, the figures, and the calculations and output columns for all 25 examples. The repeated definitions in program headers, generated guides and drawing sheets were compared with their common source by software. The current comparison finds 7,742 mathematical matches across the ten books including embedded figures. A second check compares the entire content and sequence of 3,916 inline formulas, display lines and figure labels, including expressions that have no registered names.

The [formula comparison](formula-pairs.csv) pairs the Markdown line with the LaTeX line for each of those expressions. For a figure, the source column names the drawing file and the source line points to its label. The last two columns pair each recognized name with its first appearance in that book's introduction. The 3,916 rows include 2,015 opening entries, 1,741 body entries and 160 mathematical labels from figures. The names are sorted and repetitions are preserved. The expression column retains the mathematical order. The introductory line is a place to inspect the definition. It does not establish that the definition is complete.

Of the 638 names, 634 appear in the book formulas or labels. The four spellings U11, U21, x_real and x_imag occur in written instructions. They denote the two entries in the first column of the return matrix and the real and imaginary components of a complex number, respectively.

The counts describe the locator's coverage. The manual reading focused on meaning in the scientific sources and calculations. It did not separately certify every matching word in the repository. A match can be a bound index or an ordinary word. The locator can also miss an unfamiliar way to typeset a symbol. Numerical tables without headings are checked by their column definitions. A rendered page, a raster image and a file inside a release archive are derived copies. They are checked through rendering, extraction or comparison with the source as appropriate. They have not each received a separate manual reading of every printed character. The two historical inputs retain the notation of their original authors.

## Evidence and limits

The review uses the project's equations, numerical examples, source records and build instructions. The baseline is repository revision 73c1c5e. The two original input documents are retained as received. Rewriting an input would obscure what the earlier authors actually said.

The check in tools/manuals/audit_terms.py reads each tracked or newly added file that Git includes. It lists line and page counts, locates descriptive mathematical subscripts in the books, checks the placement of definitions, and compares the contents of each archive with the working files. It reads the text available in PDFs. It checks the file signature of each raster image, which is a rectangular array of pixels. Images of equations require separate visual review.

From the repository root, run the following commands with Python 3. They check introductory notation, test known symbol collisions, compare the line index to the current source, display the transfer probability in context, compare the numerical columns in all six implementations and inspect the publication with the pdftotext utility. To update both tables after edits, replace the check option on the third and fourth commands with `--write` and review the resulting differences.

~~~text
python tools/manuals/symbol_audit.py
python tools/manuals/test_occurrences.py
python tools/manuals/occurrences.py --check
python tools/manuals/formula_pairs.py --check
python tools/manuals/occurrences.py P_transfer --equations
python tools/manuals/identities.py
python tools/manuals/audit_terms.py
~~~

The 4,578 rows from 25 examples and six languages passed the comparisons. The largest absolute residual was approximately 0.000000000000142, below the limit of 0.0000000001. These tests can detect a missing symbol, a changed equation or a numerical discrepancy within their coverage. They cannot prove that every use in prose, diagrams and code has the intended scientific interpretation.
