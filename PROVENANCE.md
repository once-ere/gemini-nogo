# Source record and verification notes

**Edition 2026-12-31.2** · 31 December 2026 · [Graduate manuscript](docs/technical.md) · [Student guide](docs/guide.md) · [File inventory and citation URLs](provenance/manifest.json)

The question was whether a spacetime could support a Dirac-like quantum field, realize Mach's principle and remove the assumptions behind five impossibility results in high-energy physics. The answer depends on the proposed equations, the meaning of inertia and the hypotheses of each theorem. This record distinguishes those inputs from the choices made in the analysis.

OpenAI Codex prepared the manuscripts, calculations, software and original diagrams for this project. This is an AI-assisted mathematical review without independent peer review or experimental validation. Here “independent” means that the calculations were derived afresh and checked against the supplied formulas and research literature. The two versions for different readers share the same analysis.

## 1. What survives of the two AI answers?

The baseline is [repository revision 3af4c38](https://github.com/once-ere/gemini-nogo/tree/3af4c38e2883e6d71155daffa98bf030c38e251f). The three links below point into that revision. It predates the corrections in this edition.

| Key | Record | What it can establish |
|---|---|---|
| [P1] | Earlier graduate report of the live Google AI Mode result, consulted on 31 December 2026 | Secondary record of the *Machian Spin-Torsion Solvmanifold*. The original live answer was read through the search link. No separate verbatim transcript was retained. A fresh search can produce a different response. |
| [P2] | Saved Google AI Mode printout, 77 PDF pages | Primary input for the *Machian Teleparallel Non-Commutative Spinor Manifold*. The displayed date is 29 December 2026. Its typeset formulas and page order identify the specific claims under review. Some page bottoms are covered by the search interface. |
| [P3] | Saved 48-page text export of the teleparallel response | A second rendering of the same answer, useful for inspecting formula source, obscured lines, index order and grouping. It gives no independent support for the physics. |

Pages below count from 1, including the first PDF page. File creation times are the PDF metadata values displayed in Pacific Standard Time. These dates describe the exports and do not establish when Google first generated the text.

| File | Creation time on 31 December 2026 | Bytes | Git blob at the baseline |
|---|---|---:|---|
| P2 | 13:17:25 PST | 6,613,652 | `f3fd2f71b998186cbbe1cf335e32f52c92fda9da` |
| P3 | 13:19:23 PST | 712,695 | `fcd0659793db97cec549daedeb6d2a3cda4a30fe` |

SHA-256 over the exact input bytes gives the following identifiers.

```text
80a968830552c9eec8be237be1ee1c6d05b98e0d141339b6927ff72b2946b6cf  P2
33916a6850dd8a027905084fbb8906244a22c34a94640460a85a5b386ca2aee9  P3
```

No hash of the live answer is available. The distribution links to the existing input records and omits the original PDFs, account information and session URLs from its contents.

## 2. Attribution and scope of the reconstruction

The mapping-torus proposal supplies an idea for a family of models. Without a verbatim record, the table limits its attributions to the account in [P1]. The precise examples in the present manuscripts are the review's choices. A numerical result for that representative does not settle the same question for every possible member of the family.

| Claim or ingredient | Choice or test made here | Graduate pages | Guide pages | Research keys |
|---|---|---|---|---|
| Heisenberg space with a time twist | Choose a half-integral center, left quotient, positive integral base automorphism and global moving frame. Exhibit a closed clock. The compactness obstruction is general. | 2–3 | 2 | G1 |
| Spinors and torsion | Open time, specify connection conventions and a positive mass. Construct the free CAR state on a static metric. Vary the spin sign separately. | 4–6, 25 | 3, 14 | G2–G6 |
| Inertial structure comes from matter | State a test of strong Machian determination. Exhibit empty initial data and two different shear norms for the same initial dust. Solve one part of the momentum constraint. | 7–8 | 4 | M1–M4 |
| Coleman–Mandula | Test scattering assumptions. Give a commuting phase example. | 9 | 5 | T1 |
| Haag–Łopuszański–Sohnius | Check graded generators and the scope of the scattering classification. Distinguish a curved-space statistics theorem. | 9 | 5 | T2, G7 |
| Weinberg–Witten | Separate the current and stress-tensor arguments. Check the status of physical helicity states and global charges. | 10, 18 | 6, 11 | T3 |
| Nielsen–Ninomiya | Distinguish a quotient by a lattice from a lattice Dirac operator. Count the central-difference zeros in an illustrative regulator. | 11, 18 | 6 | T4–T5 |
| Haag | Review the scalar proof, then test the separate finite-volume claim with two free Dirac masses on the same equal-time algebra. | 12–13, 18 | 7 | T6–T9, G8 |

**Strong Mach test.** We ask whether matter alone determines inertial geometry up to gauge, excluding independent gravitational data and a nondegenerate vacuum. The vacuum example applies to the spin-free gravitational sector with zero cosmological constant. The shear example fixes initial matter measurements. It leaves open formulations based on complete cosmic histories. A prescribed background, a gravitational initial-data set and a self-consistent coupled quantum solution are different levels of description.

## 3. Page concordance for the saved proposal

Follow a row from the two source locators to the audit. Where the documents differ in layout, P2 fixes the visual formula and P3 supplies a second reading. The principal claims are grouped by physical question. Page ranges locate the source discussion and do not imply that every subsidiary assertion there was checked.

| Subject | P2 | P3 | Check and result | Graduate | Guide |
|---|---:|---:|---|---:|---:|
| Setup, compactness and frame | 1–4 | 1–3 | Separate compact spacetime from compact spatial sections. Test on real time. | 3, 15 | 2, 9 |
| Action, trace and kernel | 6–9 | 4–6 | Differentiate the inverse frame and determinant. Vary a fixed kernel before addressing field dependence. | 16–17, 27 | 13 |
| Stress tensor and helicity | 10–14 | 6–9 | Asymmetry alone cannot establish a physical massless spin-two state. | 10, 18 | 6, 11 |
| Bivector and product | 15–16 | 9–10 | Spatiality leaves Jacobi unproved. Test an explicit counterexample and give a commuting pair that works formally. | 16, 21 | — |
| Relational distance and normalization | 16–18 | 10–11 | Every tangential path has zero cost. The spatial determinant and its square root vanish. | 15, 27 | 9, 13 |
| Mass, kernel shift and axial splitting | 19–22 | 12–14 | Check the integrated phase and square the assumed Hamiltonian. | 17 | 11 |
| Two-fermion tensor mode | 23–27 | 14–17 | Angular momentum selection supplies no binding energy or pole residue. | 18 | 11 |
| Heat coefficients | 29–30 | 18–19 | With the displayed multiplicities the coefficient is 1/96 in units of the squared cutoff divided by pi squared. | 19 | — |
| Homogeneous dynamics | 33–36 | 20–22 | Spatial bivector contraction vanishes for the stated time-space torsion. The two proposed rearrangements on P2 p. 35 give opposite inequalities for positive densities. | 19 | 10 |
| Wave propagation | 37–40 | 23–25 | Test the high-frequency splitting under the later assumed mode equation. A cosmological phase still requires evolution. | 18 | — |
| Expansion equation and bounce | 41–48 | 25–30 | The positive source excludes a smooth stop. P2 p. 46 gives the discriminant, P3 p. 29 gives the proposed minimum. Substitution yields −3. | 19 | 10 |
| Series and proposed profile | 47–48, 75 | 29–30, 47 | Check the spurious constant in the force expansion and the quartic coefficient of the proposed profile. Compare with a distinct radiation law from S6. | 19, 26 | 15 |
| Tensor stability | 49–52 | 31–32 | Find the low-momentum band with negative squared frequency, conditional on the allowed modes. | 18 | — |
| Trapped spheres and core | 53–57 | 33–35 | Introduce a squared length for dimensional consistency and check the Hayward geometry. | 20 | 11 |
| Dynamical stability | 58–61 | 36–38 | Static regularity leaves the flux and backreaction problem open. | 20 | 11 |
| Thermodynamics | 62–66 | 39–41 | Check the mass derivative on P2 p. 64 against P3 p. 39 and state the first-law assumption. | 20 | — |
| Shell motion | 67–70 | 42–44 | Solve the turning equation and test the large initial-radius limit. | 20 | — |
| Closing summary | 71–75 | 44–47 | P2 p. 73 lists four results. The separate Haag question comes from P1. | 18, 24 | 13 |

## 4. Correction record

1. **Spatial weight.** The earlier report [P1] dropped the square root of the absolute determinant in the normalization. P2 p. 18 and P3 p. 11 show the square root. Graduate pp. 15 and 27 restore it. The spatial block is identically zero, so the division by zero persists.
2. **Torsion trace.** The earlier report called an index free. P2 p. 7 shows the gamma matrix contracting the trace. P2 p. 6 specifies the torsion tensor. P3 p. 4 specifies the contraction order. Graduate pp. 16 and 27 derive the sign in those conventions and check it on a diagonal tetrad. Changing the trace convention would change the sign.
3. **Bounce comparison.** The additional tests on graduate pp. 19 and 26 locate a failure of the Taylor expansion and identify a different effective equation that admits the printed shape. Equation (11) in [Singh, Vandersloot and Vereshchagin](https://arxiv.org/pdf/gr-qc/0606032#page=3) supplies the comparison law. The radiation specialization, normalization and checks belong to this analysis. They do not derive that law from the saved proposal.

## 5. From references to figures and files

The [graduate bibliography](docs/technical.md) gives authors, titles, locators and the intended use of each research citation on pp. 21–23 and 27. G denotes geometry and fields, M gravitation and inertia, T theorem sources, S the saved-model tests, and P the proposal records. The [manifest](provenance/manifest.json) lists all 27 research URLs and three P links. Only cited entries appear in the student guide. PDF link checks compare embedded destinations with Markdown. Availability of external websites can change.

All figures are original TikZ constructions. They illustrate mathematical models and contain no observational data. Each named script directly specifies the geometry or functions plotted. The LaTeX files embed the drawing instructions. Markdown uses [PNG renderings](docs/figures/).

| Figure source | Quantity or construction | Graduate / guide figure |
|---|---|---|
| [clocks](tools/clocks.tikz) | Cyclic identification and distinct events on a cover | 1 / 1 |
| [doubling](tools/doubling.tikz) | Sine symbol on a momentum period | 2 / 2 |
| [modes](tools/modes.tikz) | One, two and five cycles on one length | — / 3 |
| [bounce](tools/bounce.tikz) | Quadratic constraint and two roots at 0.16 | 3 / 4 |
| [signs](tools/signs.tikz) | Real parts of one cycle and half a cycle on a unit interval | 4 / 5 |
| [turn](tools/turn.tikz) | Exact radiation solution and fractional expansion rate in dimensionless units | 5 / 6 |

## 6. Reproduction and limits of the checks

The build used Python 3.14.5, SymPy 1.14.0, MiKTeX 26.5 with pdfTeX 1.40.29, and Poppler 26.11.0 on Windows. For dependencies and rebuilding see the [README](README.md). Run from the project root.

```console
python tools/release.py
python tools/edition.py --check
python tools/check_model.py
```

- The first command checks the distributed files against the manifest and compares the ZIP if present. It checks each original when present and reports absent source records. This offline step uses only the Python standard library.
- The second compares the generated TeX source against the Markdown and TikZ inputs. The third reruns the symbolic identities and finite examples. Compare [actual console output](provenance/checks.txt) with your run. Do not disable Python assertions.
- The [calculation script](tools/check_model.py) checks finite algebra, limits and series. The shell sums illustrate the growth on p. 13. The proof uses a lower bound for infinitely many shells. Causal extension, existence of developments, quantization and the applicability of theorems require the arguments and cited hypotheses in the text.
- For a new build run `python tools/edition.py --pdf --figures` and then `python tools/release.py --build` in the full repository with both original inputs. The second command checks source hashes and page counts, compares TeX and citation targets, reruns the algebra, then regenerates the record and ZIP.
- PDF and PNG digests use exact bytes. Text digests use LF line endings after CRLF normalization. The manifest excludes itself and the outer ZIP to avoid circular values. File hashes allow comparison with this edition. They do not certify authorship or mathematical correctness. PDF metadata, font versions and renderer differences can change bytes on recompilation.

[P1]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/docs/technical.md
[P2]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/create%20a%20new%20spacetime%20manifold%20that%20supports%20a%20dirac-like%20quantum%20field%20theory%2C%20Mach%27s%20principle%2C%20but%20violates%20the%20hypotheses%20that%20support%20proofs%20of%20No-Go%20Theorems%20in%20High-Energy%20Physics%3B%20i.e.%2C%20proofs%20of%20No-Go%20Theorems%20in%20High-Energy%20Physics%20cannot%20b.pdf
[P3]: https://github.com/once-ere/gemini-nogo/blob/3af4c38e2883e6d71155daffa98bf030c38e251f/Gmail%20-%20gng.pdf
