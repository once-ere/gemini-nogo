# How the five studies name physical quantities

## Definitions and notation

### Reading a formula

A **symbol** represents a stated quantity, operation or mathematical object. A **subscript** is the part of the name written below the main letter. In plain text an underscore introduces it. For example, $H_{\rm energy}$ and H_energy both mean the operator that advances a quantum state in time. An **operator** is a rule acting on a state. A state contains the information used to predict measurement probabilities. A subscript that gives a component number selects an entry of a vector or matrix.

An **index** labels components or counts elements. In a tensor equation a repeated upper and lower coordinate index is summed over all its possible values. A tensor is a quantity with components that transform together when the coordinate system changes. A **bound variable** is a temporary name whose scope is a sum, integral or other explicitly delimited expression. Replacing that variable everywhere in its scope with an unused name leaves the value unchanged.

A **rate** is change divided by the time or parameter interval in the limit of a very short interval. A dot means a derivative with respect to proper time, the elapsed time on a moving clock. A **scale factor** $a$ converts distances measured on a fixed spatial map to physical distances. The expansion rate is $H=\dot a/a$. A **dimensionless** quantity is a ratio for which the units cancel. $\pi$ is the ratio of circle circumference to diameter. $\sin$ is the vertical coordinate at a given angle on a unit circle. $\exp$ raises the number approximately 2.71828 to the given power.

A **prime** on a function denotes its derivative with respect to the indicated variable. In the dust study $t_A$ denotes the time a shell would reach the trapping threshold. Its slope $t_A'=dt_A/d\chi$ measures the change of that time per unit shell angle $\chi$. A **reference input** is a second value for comparison. For example, $p$ and $p_{\rm ref}$ are two momenta. An **exponent** is the entire expression raised above a base. In $e^{x_{\rm scalar}}$ the real number $x_{\rm scalar}$ is the exponent and $e$ is the base of natural logarithms.

### Reading an experiment

**Dust** is pressureless matter moving in free fall. A **shell** is the matter on a spherical layer. Its label $\chi$ measures angle from the center in the chosen coordinates. The dimensionless fraction $u_{\rm dust}=\sin^2\chi$ records the share of one conserved type of matter. The model assumes this fraction is available to an observer. The dimensionless phase $\eta_{\rm shell}$ specifies the stage of the shell's motion. Its timing function is $H_{\rm shell}=\eta_{\rm shell}+\sin\eta_{\rm shell}$.

A **scalar clock** is a field that assigns one number to each event and increases along every future path in the region of interest. The elapsed reading $u_{\rm clock}$ is the difference of the final and initial rescaled readings. The **visibility** $V$ of an interference pattern is the difference of its maximum and minimum intensities divided by their sum, when that sum is positive. The **dephasing rate** $\gamma_{\rm loss}$ gives the rate of contrast loss in the single-particle example with $V=\exp(-\gamma_{\rm loss}u_{\rm clock})$.

A **source** is the system being measured. A **pointer** is a second system whose recorded sign gives information about the source. $m_{\rm read}$ is the probability of a positive pointer reading given a positive source sign minus that probability given a negative source sign. A **conditional mean** is the average for trials with a specified result. An **unconditional mean** includes all trials. **Projection** here keeps the component of a state for one recorded result.

### Reading the review

**I1** is the instruction to test whether matter determines the geometry of free fall in three space dimensions and one time dimension, to identify missing assumptions in five no-go arguments and to analyze attraction and trapped surfaces. A **trapped surface** here has two future light fronts that both initially shrink. A **Hamiltonian** is the operator generating time evolution. A **mode** is a single wave pattern. A **projector** selects a component of a state and leaves it unchanged when applied again. A **graph** consists of vertices and connecting edges. A **trace anomaly** is a quantum contribution to the contraction of the stress tensor that is absent in the corresponding classical scale-invariant theory.

A **register** lists a written name and its meaning. A **residual** is the difference between two sides of an equation. Its absolute value measures the discrepancy without regard to sign. A **mode** is one independent wave pattern. **Occupation** is the average particle count in a mode. **Normalization** fixes the overall multiplier so a sum or integral has its prescribed value. A **measurement effect** is a positive operator bounded by the identity whose average gives a measurement probability.

A **no-go theorem** excludes a proposed result when all its assumptions hold. A **counterexample** would satisfy those assumptions and contradict the conclusion. A **metric** gives distances and elapsed times. An **isometry** is a map preserving the metric. An **inertial frame** consists of freely falling, nonrotating axes. **Nonlinear** means a sum of two solutions need not solve the same equations.

**Markdown** is text with formatting instructions. **LaTeX** is the typesetting language used for the books. **PDF** means a fixed-layout document. A **ZIP archive** collects copies of files. A **checksum** is a derived value used to detect changes in data. A **program identifier** is a name local to source code. A **concordance** lists where expressions appear. The table below quotes earlier wording in the left column so it can be recognized during review.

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

The complete written expression matters. For instance, the curvature contraction $C_{abcd}C^{abcd}$ sums four component indices. Here $C$ is the Weyl tensor, the part of curvature remaining after all traces are removed. The indices each run over one time and three spatial directions. Substituting the name of a tidal acceleration for the index $b$ would change the equation. A filename, a command flag and a local loop counter likewise have their own syntax.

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

## Evidence and limits

The review uses the project's equations, numerical examples, source records and build instructions. The baseline is repository revision 73c1c5e. The two original input documents are retained as received. Rewriting an input would obscure what the earlier authors actually said.

The check in tools/manuals/audit_terms.py reads each tracked or newly added file that Git includes. It lists line and page counts, locates descriptive mathematical subscripts in the books, checks the placement of definitions, and compares the contents of each archive with the working files. It reads the text available in PDFs. It checks the file signature of each raster image, which is a rectangular array of pixels. Images of equations require separate visual review.

From the repository root, run the following commands with Python 3. The first checks introductory notation and selected equations, the second compares columns in all six implementations of each example, and the last inspects the entire publication with the pdftotext utility.

~~~text
python tools/manuals/symbol_audit.py
python tools/manuals/identities.py
python tools/manuals/audit_terms.py
~~~

The 4,578 rows from 25 examples and six languages passed the comparisons. The largest absolute residual was approximately 0.000000000000142, below the limit of 0.0000000001. These tests can detect a missing symbol, a changed equation or a numerical discrepancy within their coverage. They cannot prove that every use in prose, diagrams and code has the intended scientific interpretation.
