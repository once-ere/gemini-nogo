# Source record and laboratory procedure

**31 December 2026** · [Graduate manuscript](clock-technical.md) · [High school manuscript](clock-guide.md) · [Program index](../../examples/CLOCK.md) · [Numerical report](../../examples/clock-comparison.txt) · [File manifest](manifest.json)

## Research question and status

The user requested one 3+1 description of Einstein gravity, first quantization and second quantization, emphasizing changes to quantum theory. OpenAI Codex prepared the proposal, derivations, expositions, code and plots for this repository. The [tagged dust edition](https://github.com/once-ere/gemini-nogo/tree/1f3465bb76d7b1b24c1b25b1d3037a7d7d9c18fe) used a free quantum probe. This study takes the next step of including the quantum field in the gravitational source. It allows dynamically independent gravitational data and does not impose the earlier strong Mach criterion.

The combination of an energetic scalar clock, a universal phase channel for a chosen doublet, an instantaneous invariant stress prescription and the expanding solution is proposed for investigation. This edition makes no priority claim. No laboratory or astronomical data were used. The calculations have not been independently peer reviewed. All six implementations were prepared in the same project, so shared conceptual errors remain possible.

**Scope.** The metric is classical. The changed quantum rule has a random-unitary representation and can also describe an open system. Its interpretation as fundamental information loss is a postulate. The free field source is insensitive to this phase loss. Changes in the quantum energy distribution do affect the metric and therefore the operational phase history. A general interacting quantum gravity theory, a model of a gravitating measurement apparatus and general existence for the semiclassical metric equations are outside the result.

## Mapping the claims to sources

The reference keys in both books have the same meaning. The graduate edition on pages 17–18 gives the bibliography. Links below identify the external results that informed the work.

| Ingredient | Evidence and decisions | Graduate sections |
|---|---|---|
| Scalar time and phase law | A chosen physical clock solves the classical wave equation. The variance per scalar interval and the choice of global vector flavor generator are proposed inputs. The [bounded semigroup framework](https://link.springer.com/article/10.1007/BF01608499) explains the master equation. Positivity follows directly from averaging rotations. | 02–04 |
| Dirac dynamics | [Benini and Dappiaggi](https://arxiv.org/abs/1505.04298) on free fields and Cauchy evolution. We lift the channel by internal automorphisms and check its one-particle restriction. [Lidar, Chuang and Whaley](https://arxiv.org/abs/quant-ph/9807004) give background on protected subspaces. | 03–06 |
| Stress and conservation | [Zahn](https://arxiv.org/abs/1210.4031) and [Dappiaggi, Hack and Pinamonti](https://arxiv.org/abs/0904.0612) on renormalization. The two fields receive identical subtractions. The invariance and negative control are derived in the text. | 07–08 |
| Radiation and trace | [Gérard and Stoskopf](https://arxiv.org/abs/2108.11955) give conformal transformation rules. [Van Nieuwenhuizen, Nojiri and Odintsov](https://arxiv.org/abs/hep-th/9901119), equation 44, supply the spinor anomaly coefficients. This calculation uses the ordinary free limit, doubles the Dirac coefficient and fixes the net curvature-derivative term. | 09–10 |
| Backreaction | The Friedmann branch, its derivative, the finite clock integral, bounds and monotonicity are derived for this model. The general lifting statement requires a pre-existing semiclassical solution. [Meda, Pinamonti and Siemssen](https://arxiv.org/abs/2007.14665) address a different field in cosmology. | 11–14 |
| Physical limits | [Oppenheim and Reznik](https://arxiv.org/abs/0902.2361) discuss locality and conservation in modified quantum dynamics. [Hu and Verdaguer](https://arxiv.org/abs/gr-qc/0211090) discuss fluctuations beyond mean gravity. Our local-operation test holds for the specified channel on a fixed background. | 14–15 |

## Computation on the development computer

The six tasks are independent. Each language program computes its own five fields for every row. None reads another program's numeric answers. Each plot consumes only its own verified Python CSV. The figures interpolate sample points or draw analytic bounds from those values. No random simulation or fitted curve is used.

| Environment | Recorded local execution |
|---|---|
| Windows CPython 3.14.5 | Standard-library numerical programs and drawing generators. The independent verifier uses mpmath 1.3.0. |
| Windows Cargo 1.100.1 | Six locked offline crates. Formatting, one invariant test per crate, release build and execution. No external Rust dependencies. |
| Ubuntu 24.04 on WSL2 | CMake 3.28.3, Clang 20.1.2, Linux x86-64. Six C17 projects, warnings as errors, six passing CTest runs. |
| WolframScript | Windows Wolfram kernel 15.0.1. Six files evaluated by the installed WolframScript executable. |
| Maple | 2025.1, build 1932578. Executed all six sources with cmaple.exe and again with the requested maplew.exe desktop worksheet. The original files from both interfaces agreed byte for byte before newline normalization. |
| MATLAB | R2025b, version 25.2.0.2998904. Six functions executed via the requested Windows installation in batch. |
| Publication | MiKTeX 26.5 and Poppler 26.11.0. Two passes for each book and six separate figure builds with shell escape disabled. Rendered every book page for visual review. |

### Check the archived tables

Run the following commands at the repository root or from a clean ZIP extraction using Python 3.10 or later. The package test additionally requires Poppler's pdfinfo on the search path.

```sh
python -m pip install -r tools/clock/requirements.txt
python tools/clock/check.py
python tools/clock/package.py --verify
```

The [60-digit calculation](../../tools/clock/check.py) tests the row identities and shapes, rejects nonfinite entries, and compares absolute errors against 1e-10. The 214 cases per implementation give 1,284 rows and 6,420 non-key numbers across six languages. The largest discrepancy in this run was 7.010e-15. The global threshold is intentionally looser to allow machine differences. The recorded per-language maxima refer to the supplied tables.

- **11 and 12.** Integrate three Gaussian moments directly. Diagonalize the one-particle density matrix. Construct four fermion annihilators on all 16 occupations, test signs and anticommutation, recover the charge differences, check positivity of the channel matrix and compute the partial-transpose spectrum.
- **13.** Differentiate the energy from a direct matrix trace. The negative control must lose energy at the predicted rate to pass.
- **14.** Integrate both distributions over the entire positive momentum axis. The plotted interval ends at 12, so summing just the displayed samples would miss the tail.
- **15.** Find the Einstein branch by root solving. Differentiate its energy and Hubble rate. Check the spatial equation and anomalous trace independently to residuals below 1e-50 at all 33 scales.
- **16.** Substitute the inverse hyperbolic sine variable to remove the leading clock weight, integrate with arbitrary precision and check the classical bounds and ordering in radiation. The endpoint is a mathematical limit.

### Repeat the native builds

The [Windows driver](../../tools/clock/run.py) records executable paths. It uses the requested installs under C:\Program Files for WolframScript and Maple, and D:\Program Files for MATLAB. It invokes the [C driver](../../tools/clock/build-c.sh) in Ubuntu-24.04. This computer has the earlier project-local Ubuntu Clang staging under the ignored build directory. A clean build can use a standard Ubuntu Clang installation on the path. The [earlier setup record](https://github.com/once-ere/gemini-nogo/blob/701cc6ab2fba1896380f711f2c9290f88cb4e5d1/docs/echo/PROVENANCE.md) includes details. Proprietary environments, licenses and compilers are external dependencies.

```powershell
python tools/clock/run.py python rust c wolfram maple matlab
python tools/clock/run.py worksheet
```

Execute the generated input group in the opened ClockExamples.mw worksheet. The worksheet loads the six Maple files individually into the evaluation session. The following collection step compares both Maple interfaces and all fresh tables before replacing published results.

```powershell
python tools/clock/check.py --collect
```

Each example also has standalone instructions in its own README. The two fields before the five numbers are the example ID and the zero-based case number. All tables omit headers to keep command-line output identical in structure.

### Rebuild the publications

```sh
python tools/clock/publish.py --pdf --figures
python tools/clock/package.py
python tools/clock/package.py --verify
```

The [publisher](../../tools/clock/publish.py) uses the shared [Markdown renderer](../../tools/edition.py). Drawing commands and the standalone figure wrapper come from each example's code/python/plot.py. The generated TikZ drawings are embedded in both books. The Markdown uses PNG versions. A standalone book needs pdfLaTeX, Latin Modern, AMS packages, TikZ and hyperref. PDF metadata can change when the books are recompiled.

The [packager](../../tools/clock/package.py) checks the page counts, manuscript keys, PDF link targets, package-local links and the complete inventory. It normalizes text line endings to LF before hashing. Binary files retain their exact bytes. The manifest excludes its own hash and the enclosing ZIP. Build outputs containing machine-specific paths, including the Maple worksheet, are regenerated locally.
