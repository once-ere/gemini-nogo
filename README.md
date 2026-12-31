# Dirac fields on a twisted universe

An independent audit of two Google AI Mode answers to the same physics question. The live link proposed a *Machian Spin-Torsion Solvmanifold*. The saved 77-page printout proposed a *Machian Teleparallel Non-Commutative Spinor Manifold*. The two editions distinguish these proposals and use the same reference keys. Both can be read independently.

| Audience | PDF | Markdown | Self-contained LaTeX |
|---|---|---|---|
| Ph.D. students in physics and applied mathematics | [Graduate edition, 23 pages](output/pdf/technical.pdf) | [Read online](docs/technical.md) | [Source](docs/technical.tex) |
| High school students | [Illustrated guide, 12 pages](output/pdf/guide.pdf) | [Read online](docs/guide.md) | [Source](docs/guide.tex) |

**Main result.** An explicit realization has a spin structure and a closed timelike curve. Opening the time direction preserves the spatial topology and permits a free Dirac quantum field on a prescribed background. The geometry fails to enforce the proposal's strong version of Mach's principle. No counterexample to any of the five theorems follows. In particular, the question of lattice doubling requires a lattice operator.

**Saved proposal.** Its matter-clock distance vanishes within every connected time slice. The resulting normalization is zero. The printed expansion equation also rules out the proposed bounce with positive source. The graduate edition derives a corrected one-body dispersion law, tests the proposed graviton and black hole calculations, and gives a limited repair with explicit spatial reference fields.

## Reading map

| Question | Graduate pages | Student pages |
|---|---|---|
| Which parts of the geometry work? | 2–3 | 2 |
| How do spin, torsion and the free quantum field fit together? | 4–6 | 3 |
| Can the same matter data admit different geometry? | 7–8 | 4 |
| Which hypotheses do the five theorems need? | 9–12 | 5–7 |
| Does finite space force a unique quantum representation? | 13 | 7 |
| Which calculations or experiments can I repeat? | 14 | 8 |
| Does the saved proposal construct a metric from matter? | 15–16, 21 | 9 |
| What happens to the particle and gravity predictions? | 17–18, 20 | 11 |
| Is the proposed cosmic bounce possible? | 19 | 10 |
| Where are the research papers? | 21–23 | 12 |

## Scope and attribution

The live answer supplied a proposed manifold class and qualitative claims. The specific lattice, monodromy matrix, metric, spin convention and examples are explicit choices made for this audit. The additional audit targets the principal equations and predictions in the saved answer dated December 29, 2026, with page references to the 77-page Google printout. Its closing summary lists four theorems. We also address Haag's theorem from the live version. The names of the proposals carry no priority claim. The papers linked in each edition support the mathematical results used for the checks.

The static quantum field and the gravitational initial data answer different questions. The documents make no claim to have solved a coupled interacting quantum theory of matter and gravity.

## Reproduce the checks

From the workspace root, run `python tools/check_model.py` with Python and SymPy installed. The [verification script](tools/check_model.py) was tested with SymPy 1.14. It computes brackets, connection coefficients, curvature, Clifford terms, the gravitational constraints, lattice orientations and a projection-distance formula. It prints finite partial sums alongside the analytic divergence proof on graduate page 13. It also checks the spatial projector, Jacobi counterexample, axial Hamiltonian, bounce discriminant, horizon mass, temperature, entropy derivative and shell turning point. Finite computations alone cannot prove the causal or infinite-dimensional claims.

## Edit or rebuild

- The Markdown files are the editable manuscripts. Use a renderer that supports dollar-delimited math, tables and reference links. Keep [the figures](docs/figures/) next to the Markdown files.
- Each supplied TeX file contains its diagrams as TikZ code. Compile it twice with pdfLaTeX to regenerate that PDF independently. The required packages include Latin Modern, AMS math and symbols, array, TikZ and hyperref. Microtype is optional.
- To update both formats together, edit the Markdown and any [TikZ figures](tools/), then run `python tools/edition.py --pdf --figures`. This uses Python 3.10 or newer, pdfLaTeX and the Poppler commands `pdfinfo` and `pdftoppm`. The script writes temporary files under `tmp/pdfs/`, refreshes the TeX and figures under `docs/`, and writes both PDFs under `output/pdf/`.
- The converter supports the Markdown syntax used here. Each numbered second-level heading starts a new page. To generate LaTeX alone, run `python tools/edition.py`. Regeneration replaces local edits to the generated TeX.
