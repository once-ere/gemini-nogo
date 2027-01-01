# Local build and verification record

**31 December 2026, local workstation date** · [Build instructions](../instructions.md) · [All programs in one PDF](../instructions.pdf) · [Reproduction steps](../tools/manuals/README.md)

This revision adds user-facing comments, run instructions and checks to the 23 numbered examples in the [preceding revision](https://github.com/once-ere/gemini-nogo/tree/09ca0039e3acb59b08e9783afbe0dfd97d61b8bb). OpenAI Codex prepared the revisions. The numerical algorithms, grids and original reference values were retained. The new local runs reproduced every recorded CSV after normalizing text line endings. All programs use the same model assumptions. Their agreement can reveal coding errors but cannot verify those physical assumptions experimentally.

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

The language folders contain commented sources and self-contained instructions. The [quick comparison](../tools/compare.py) checks a single fresh file against the distribution. The [manual audit](../tools/manuals/verify.py) checks the instructions and can check the local outputs with --fresh. Neither comparison substitutes for the independent scientific tests linked above.

The Python plot programs read the archived Python CSVs. The figure source was regenerated and each draw.tex was compiled locally with shell escape disabled. Existing vector art and the scientific books were preserved. The guides use those reviewed illustrations next to samples drawn from each language. A small value near zero in a raw table can retain a floating-point residual.

The combined PDF opens on a table of 138 clickable destinations. Each example has a 12-page edition with its six guides. Each language directory has a two-page PDF and a Markdown version, including commands to display and interpret two specific records. The first page uses one shell session throughout unless a change to Ubuntu or to a fresh Maple worksheet is indicated.
