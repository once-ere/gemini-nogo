# E5. Lattice doubling and the Wilson term

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Test why a centered finite difference can produce extra fermion species and see what a Wilson term changes.

![Graph of lattice doubling and the wilson term](../../docs/echo/figures/corners.png)

## Inputs and results

This is a separate flat Euclidean regulator experiment. Take spacing one and Wilson coefficient one. Read each case index as four binary digits. A set bit puts that component of momentum at π, otherwise at zero.

Each headerless [results table](results/) contains 16 rows. The first two columns are the example number 5 and the zero-based case index. The remaining columns, in order, are number h of π components, orientation, squared naive kinetic norm, Wilson mass W, eigenvalue of D†D with Wilson term.

All 16 kinetic norms vanish up to rounding. Eight orientations have each sign. W = 2h, so only one corner has zero Wilson norm. This exercise does not supply a regulator on the curved manifold.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [echo_corners.m](code/matlab/echo_corners.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 11](../../docs/echo/echo-technical.md) and [student pages 8](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
