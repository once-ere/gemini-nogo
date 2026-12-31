# Research record and reproduction procedure

**31 December 2026** · [Graduate manuscript](tidal-technical.md) · [Student manuscript](tidal-guide.md) · [Examples](../../examples/TIDAL.md) · [Comparison](../../examples/tidal-comparison.txt) · [Manifest](manifest.json)

## Purpose and status

The request was to revisit fundamental quantum gravity, interactions and gravitational measurement after the [scalar clock edition at commit 7022a93](https://github.com/once-ere/gemini-nogo/tree/7022a93b203b4a69050ae248308a7f6f10a18298). OpenAI Codex prepared the derivations, proposed detector, extensions, texts, figures and implementations in this repository. The analysis is theoretical. There are no observational data, no independent peer review and no claim of discovery priority. All six implementations come from one project and can share modeling errors.

**Changes of assumptions.** The previous edition evolved a classical metric and imposed a constant dephasing rate in a material clock variable. It preserved stress for a special symmetry. Section 07 proves an obstruction to a fixed nonidentity channel preserving all Hamiltonian expectations on an isolated finite system. Here we use proper time in a local laboratory, quantize the weak propagating field, give the apparatus its own quadrupole, and obtain a reduced channel from joint dynamics. We use independent radiative initial data. These choices do not impose the earlier strong Mach postulate, continue the prior cosmological solution or establish exceptions to other no-go theorems.

**Where the conclusions apply.** Sections 02–17 treat the radiative sector with specified spatial and temporal response. The fixed Hamiltonians of section 03 need no upper bound on the number of gravitons. Section 18 adds a class of nonlinear interactions with stabilizers. Section 19 compares the unitary protocol with a separately postulated random event at a physical memory. The latter law assigns one result at an event. It does not explain its own rate, the Born weights or the choice of record observable. No universal, generally covariant law of reduction has been inferred. No gravitational measurement has been performed.

## Claim and source map

The graduate bibliography on pages 21–22 gives titles, authors and the citation keys used in both books. The external sources establish background and methods. All parameter values, plots, numerical tables and quantitative tests of this protocol are calculated in this project.

| Graduate sections | Basis in the literature | Work performed here |
|---|---|---|
| 02, 11 | [Perche, Ragula and Martín-Martínez](https://arxiv.org/abs/2210.14921) on the TT projector and curvature coupling. [Parikh, Wilczek and Zahariade](https://arxiv.org/abs/2010.08208) on quantum detectors. [Donnelly and Giddings](https://arxiv.org/abs/1607.01025) on gravitational observables. | Expand the local tidal potential, choose oriented quadrupoles, contract the projector and average over propagation direction. Exclude residual static forces by assumption. |
| 03, 18 | [Falconi](https://arxiv.org/abs/1405.6570) on Fock space operators and [Sebestyén and Tarcsay](https://arxiv.org/abs/2505.09588) on representation of forms. | Apply annihilation bounds and Kato–Rellich to regular profiles. Construct a lower-bounded closed form for a symmetric polynomial plus a positive stabilizer. Its coefficient is an extra input. |
| 04–07, 14–17 | [Wineland and colleagues](https://arxiv.org/abs/quant-ph/0212079) on geometric phases and [Ozawa](https://arxiv.org/abs/1505.01083) on indirect measurement. | Encode the fermion pair, derive the pointer and memory actions, prove the compact-pulse obstruction and evaluate the common Gaussian pulse. Compute conditional states, error, disturbance, work and asymptotic laws. |
| 08–10 | [Nacke and colleagues](https://arxiv.org/abs/2303.18213) on super-Ohmic dephasing. | Choose an exponential response to test recovery. Solve a distinct noncommuting Rabi interaction in its parity chain. Derive an analytic truncation bound and check the total energy. |
| 12–13 | [Donoghue](https://arxiv.org/abs/gr-qc/9405057) on gravitational effective field theory and [Bern and colleagues](https://arxiv.org/abs/1507.06118) on the two-loop problem. | Separate device bandwidth dependence from graviton loop effects. Exhibit the freedom to change a curvature-cubed term while preserving the leading free radiative dynamics. This shows why these data cannot determine a fundamental theory. |
| 19 | [Ghirardi, Rimini and Weber](https://doi.org/10.1103/PhysRevD.34.470) on dynamical reduction. | Propose projections on a specified memory during storage. Compare full reversal with and without an event. The projection scheme is distinct from spatial localization and can be imitated by loss of environmental control. |

## Recorded local builds

Each numbered example owns all six implementations and its plotting code. Each CSV has two integer keys followed by five numerical values. The six programs in each folder compute these numbers without reading another implementation's answers. Curves join computed samples. There are no fitted data or random seeds.

| Environment on the development computer | Execution |
|---|---|
| Windows CPython 3.14.5 | Seven standard-library numerical programs, seven plot generators and a separate 60-digit mpmath 1.3.0 comparison. |
| Windows Cargo 1.100.1 | Seven separate packages, each with Cargo.toml, Cargo.lock and src/main.rs. Formatting checks, locked offline tests and release builds followed by execution. |
| Ubuntu 24.04 on WSL2 | Seven C17 CMake projects. CMake 3.28.3 and Ubuntu Clang 20.1.2, warnings as errors, seven passing CTest runs and execution of the Linux binaries. |
| WolframScript | Seven .wls files run through the Windows WolframScript executable using kernel 15.0.1. |
| Maple 2025.1, build 1932578 | All seven .mpl files executed through cmaple.exe and again in the requested maplew.exe desktop worksheet. The two interfaces produced byte-identical files for each example before normalization. |
| MATLAB R2025b, 25.2.0.2998904 | Seven functions run in batch in the requested Windows installation. |
| MiKTeX 26.5 and Poppler 26.11.0 | pdfLaTeX with shell escape disabled. Compiled both volumes, rendered each page for visual inspection and checked the link targets and number of pages. |

During development a reserved identifier interrupted a Maple calculation. A MATLAB format omitted a column. Both were corrected, the affected environments were rerun and the published outputs were checked for complete dimensions and numerical agreement. A correlation axis was extended to include its negative minimum.

### Verify the supplied tables

Use Python 3.10 or newer from the repository root or from the extracted ZIP. The packaging check additionally requires Poppler's pdfinfo.

```sh
python -m pip install -r tools/tidal/requirements.txt
python tools/tidal/check.py
python tools/tidal/package.py --verify
```

The [checker](../../tools/tidal/check.py) recomputes 229 rows of five reference numbers and compares all six sets. It rejects nonfinite values, incorrect row keys, missing folders, shape mismatches and absolute errors above 1e-10. The [stored report](../../examples/tidal-comparison.txt) shows 1,374 rows and 6,870 real values, with maximum absolute difference 4.941e-13. These are absolute errors, including for entries close to zero. Sixty digits is the working precision of the reference. It is not the precision of the CSV files.

| Case | Independent verification |
|---|---|
| [17](../../examples/17-mode/) | Integrate the rotating force and the time-ordered commutator. Check field and interaction energies cancel throughout. |
| [18](../../examples/18-instrument/) | Project complex pointer amplitudes and verify completeness and disturbance. The [extra verification](../../examples/18-instrument/code/python/reversal.py) constructs the copy, record dephasing and inverse as eight-state matrices at 33 couplings and three event probabilities. |
| [19](../../examples/19-memory/) | Differentiate the angular form of the exponent and compare selected times with panel quadrature over the spectral density. |
| [20](../../examples/20-exchange/) | Solve by independent real symmetric diagonalization of 32 and 40 states. Verify norm and total energy to 1e-50 and agreement between truncations to 1e-23 at the sample points. Compare the two-state approximation to a matrix exponential. The analytic state-norm bound is independent of this comparison. |
| [21](../../examples/21-distance/) | Contract the transverse traceless projector in Cartesian components. Integrate its azimuthal average times the direction-dependent phase. Check positivity of the correlation matrix. |
| [22](../../examples/22-cutoff/) | Integrate the response before subtraction and integrate both pulse spectra, independently of the elementary antiderivatives. |
| [23](../../examples/23-pulse/) | Verify the sine transform, integrate the ordered time kernel, then integrate noise and energy over frequency. At widths 0.5, 2 and 8 directly average the complex projected amplitudes for both labels, including conditional off-diagonal entries. |

### Repeat all six implementations

The [Windows driver](../../tools/tidal/run.py) contains the executable paths. It uses WolframScript and Maple under C:\Program Files and MATLAB under D:\Program Files. Licenses, the third-party runtimes and a working Ubuntu-24.04 WSL2 distribution are external dependencies. The [Ubuntu driver](../../tools/tidal/build-c.sh) uses the project's staged Clang if present or an installed Clang. The [earlier setup notes](https://github.com/once-ere/gemini-nogo/blob/701cc6ab2fba1896380f711f2c9290f88cb4e5d1/docs/echo/PROVENANCE.md) describe the staging.

```powershell
python tools/tidal/run.py python rust c wolfram maple matlab
python tools/tidal/run.py worksheet
```

In Maple execute the single input group in the opened TidalExamples.mw worksheet. It reads each .mpl source separately and produces seven desktop tables under the local build directory. Only after successful execution, collect the fresh results with

```powershell
python tools/tidal/check.py --collect
```

Collection compares desktop and command-line Maple byte for byte and validates all languages before replacing the published CSVs and comparison report. Machine-specific absolute worksheet paths are generated locally and excluded from the distribution. Individual READMEs also give isolated commands.

### Regenerate the figures and books

```sh
python tools/tidal/publish.py --pdf --figures
python tools/tidal/package.py
python tools/tidal/package.py --verify
```

The [publisher](../../tools/tidal/publish.py) calls the [shared renderer](../../tools/edition.py). Each example's code/python/plot.py recreates its TikZ art and standalone wrapper. Both TeX books embed their complete drawings. The Markdown previews use Poppler PNG renders. Standalone builds require pdfLaTeX with Latin Modern, AMS packages, TikZ and hyperref. Each recompilation can change PDF metadata.

The [packager](../../tools/tidal/package.py) checks book synchronization, page counts, reference keys, PDF targets, relative links and archive members. The [manifest](manifest.json) records normalized LF text and exact binary hashes, excluding itself and the enclosing ZIP. The archive contains the material needed to run the checks without the earlier books. The absolute links to background literature and prior revisions require network access.
