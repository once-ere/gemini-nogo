# Local build and verification record

**31 December 2026, local workstation date** · [Build instructions](../instructions.md) · [All programs in one PDF](../instructions.pdf) · [Reproduction steps](../tools/manuals/README.md)

**All 138 programs passed in a fresh clone.** The [per-program record](clean-build.csv) lists each example, language, count of rows and numerical values, largest difference from the saved table, exact text comparison and file checksum. After converting Windows line endings to Unix line endings, all 138 outputs matched their corresponding saved tables exactly. Every one of the 276 sample records printed by the guides matched as well.

## What was tested

OpenAI Codex cloned [the published revision](https://github.com/once-ere/gemini-nogo/tree/e3ce6c00215c5430f69c05dc3cbb260f3bcb8940) from GitHub into a new Windows directory. The first run used the command blocks in the individual guides. Each language wrote a new file in `build/practice`. WSL2 ran the Bash steps in each C source directory. The 23 Maple groups ran in a new desktop worksheet, each with cleared symbols. The path printed by each corrected PowerShell setup was checked against the corresponding worksheet input. No prior calculation outputs were used as new results.

The second run used the four study drivers with a separate output directory per study. The 23 command-line Maple results, the study worksheet results and the practice worksheet results agreed byte for byte. The compiler came from cached Ubuntu Clang 20 packages extracted under the new clone's `build/llvm` directory. All CMake build trees were new. The Python packages for the manual audit were installed into the new checkout.

The guides had embedded the original Maple checkout path, and the PDF generator used absolute image paths to identify embedded graphics. The revised guides print the current folder in Maple syntax and the publisher identifies images by content. The [audit](../tools/manuals/README.md#check-the-individual-runs) can now check individual practice files directly. The model formulas, sample grids and archived numerical results are unchanged.

## Interpreting the two error measures

`max_abs_difference` in the CSV compares each new file with that language's archived results. It is zero in every row. The `sha256_lf` column identifies the exact output bytes after line-ending normalization. To reproduce it, replace each CRLF pair with LF before computing SHA-256. The largest errors in the table below instead compare program outputs with separate high-precision evaluations of the formulas. This numerical agreement tests the calculations. Experimental validation of the underlying physical assumptions is a separate question.

## Results from this computer

| Study | Programs | Rows across six languages | Numerical fields | Largest absolute error | Record |
|---|---:|---:|---:|---:|---|
| 01–05, projective space | 30 | 960 | 4,800 | 2.376e-14 | [Comparison](../examples/comparison.txt) |
| 06–10, tagged dust | 30 | 756 | 3,780 | 1.089e-13 | [Comparison](../examples/mach-comparison.txt) |
| 11–16, scalar clock | 36 | 1,284 | 6,420 | 7.010e-15 | [Comparison](../examples/clock-comparison.txt) |
| 17–23, quantum tides | 42 | 1,374 | 6,870 | 4.941e-13 | [Comparison](../examples/tidal-comparison.txt) |
| **Total** | **138** | **4,374** | **21,870** | **4.941e-13** | **Pass** |

Two integer keys precede five numerical fields. The independent mpmath calculations used 60 decimal digits of working precision. All 21,870 fields passed the absolute tolerance of 1e-10. The maximum arose in example 22. The extra desktop Maple comparison is outside these totals.

| Environment | Build or evaluation | Result |
|---|---|---|
| Windows CPython 3.14.5 | Bytecode compilation, main.py and plot.py in each Python folder | 23 tables, 23 figure builds. The additional reversal.py check in example 18 returned 0.68, 0.84 and 1. |
| Rust, Cargo 1.100.1 | Formatting check, locked offline tests and optimized release builds | 23 tests and 23 release executions passed. |
| Ubuntu 24.04 on WSL2 | CMake 3.28.3, Ubuntu Clang 20.1.2, C17 with warnings as errors | 23 CTest runs and 23 executable tables passed. |
| WolframScript | Windows Wolfram kernel 15.0.1 | 23 separately evaluated .wls files passed. |
| Maple 2025.1, build 1932578 | Desktop maplew.exe and separate cmaple.exe runs | All 23 pairs of raw files matched byte for byte. |
| MATLAB R2025b, 25.2.0.2998904 | Windows batch execution from the requested D drive installation | All 23 functions passed their checks and numerical comparisons. |

## How to interpret the checks

The [quick comparison](../tools/compare.py) checks one fresh file against the distribution. The [manual audit](../tools/manuals/verify.py) checks the instructions, individual guide results with `--practice` and study results with `--fresh`. The totals above count each example and language once.

The Python plot programs read the archived Python CSVs. The figure source was regenerated and each draw.tex was compiled locally with shell escape disabled. Existing vector art and the scientific books were preserved. The guides use those reviewed illustrations next to samples drawn from each language. A small value near zero in a raw table can retain a floating-point residual.

The combined PDF opens on a table of 138 clickable destinations. Each example has a 12-page edition with its six guides. Each language directory has a two-page PDF and a Markdown version, including commands to display and interpret two specific records. The first page uses one shell session throughout unless a change to Ubuntu or to a fresh Maple worksheet is indicated.
