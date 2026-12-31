# A light echo in projective space

**Five examples for a 3+1-dimensional cosmology.** A light ray follows a closed spatial route and returns to its emitter at a later time. The same topology leaves an exact signature in the evolution of a massless quantum spinor.

| Reader | Illustrated PDF | Markdown | Standalone LaTeX |
|---|---|---|---|
| Physics and applied mathematics graduate students | [15 pages](../output/pdf/echo-technical.pdf) | [Graduate manuscript](../docs/echo/echo-technical.md) | [TeX](../docs/echo/echo-technical.tex) |
| High school students | [10 pages](../output/pdf/echo-guide.pdf) | [Student guide](../docs/echo/echo-guide.md) | [TeX](../docs/echo/echo-guide.tex) |

![A ray goes from a point to its antipode in the covering space and returns later to the original observer](../docs/echo/figures/identification.png)

The spatial manifold is real projective three-space. Dust and radiation fix the history of distances once the round, homogeneous sector, topology and gravity law are specified. A free Dirac field with a mass tied to the radiation scale can be quantized exactly as a probe. The construction does not fix the spin structure from matter or solve quantum backreaction. Four familiar flat-spacetime arguments lack their usual setting. Lattice doubling requires a separate regulator test. A counting proof rules out a universal exemption from impossibility results.

## Choose an example

Each example is a self-contained calculation. Its `code` directory contains the six language directories. Its `results` directory contains six CSVs, and its `figures` directory contains TeX and TikZ. The README inside each folder explains its parameters and columns.

| Folder | Experiment | Rows per language | Code | Results |
|---|---|---:|---|---|
| [01-expansion](01-expansion/) | Integrate the clock and check the cosmic maximum | 65 | [Source](01-expansion/code/) | [Tables](01-expansion/results/) |
| [02-light-echo](02-light-echo/) | Compare arrival colors and travel times | 31 | [Source](02-light-echo/code/) | [Tables](02-light-echo/results/) |
| [03-spin-spectrum](03-spin-spectrum/) | Project allowed wave patterns for both spin choices | 16 | [Source](03-spin-spectrum/code/) | [Tables](03-spin-spectrum/results/) |
| [04-spinor-return](04-spinor-return/) | Calculate a two-component propagator over a light circuit | 32 | [Source](04-spinor-return/code/) | [Tables](04-spinor-return/results/) |
| [05-lattice](05-lattice/) | Count the zeros of two flat Euclidean regulator symbols | 16 | [Source](05-lattice/code/) | [Tables](05-lattice/results/) |

For example, the light-pulse calculation has this layout.

```text
02-light-echo/
  README.md
  code/
    python/main.py, plot.py
    c/CMakeLists.txt, main.c
    rust/Cargo.toml, Cargo.lock, src/main.rs
    wolfram/main.wls
    maple/main.mpl
    matlab/echo_echo.m
  figures/
  results/
```

## Repeat the verification

The [provenance record](../docs/echo/PROVENANCE.md) distinguishes assumptions, proofs and finite tests. The [comparison table](comparison.txt) records maximum errors by example and language. From the root of the repository or extracted distribution, use Python 3.10 or newer with mpmath 1.3.0.

```sh
python tools/projective/check.py
python tools/projective/publish.py --check
```

The first command checks the directory layout and all 30 recorded tables against a separate calculation at 60 decimal digits. The second compares each generated LaTeX manuscript with its Markdown and drawing sources. These two commands need no licensed mathematics application.

## Rebuild on Windows

The [driver](../tools/projective/run.py) uses the requested local executable paths. Rust uses Cargo in each example's directory. C uses [CMake with upstream Clang on Ubuntu 24.04 under WSL2](../tools/projective/build-c.sh). The script also recognizes an unpacked Clang distribution as described in the provenance record.

```powershell
python tools/projective/run.py
```

Execute the single visible group in the generated Maple worksheet. It reads the five distinct Maple programs and writes one output per example. Wait for the kernel to finish. The next command compares each worksheet output byte for byte with the corresponding command-line run and only replaces recorded results after successful verification.

```powershell
python tools/projective/check.py --collect
python tools/projective/publish.py --pdf --figures
python tools/projective/package.py
```

To run just the native compilers, pass `rust c` to the driver. Other selectors are `python`, `wolfram`, `maple`, `matlab` and `worksheet`. Build the guides with pdfLaTeX, Latin Modern, AMS math and symbols, TikZ, array, hyperref and the Poppler utilities pdfinfo and pdftoppm. Each .tex manuscript also compiles independently in two passes.

The shared tools coordinate builds, compare outputs and typeset the publications. Each of the 30 programs contains the calculation for its own example and can be run separately.
