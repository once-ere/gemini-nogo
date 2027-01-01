# E4. Spinor evolution over one circuit

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Compare how massless and massive spinor modes evolve over the time taken by a returning light ray.

![Graph of spinor evolution over one circuit](../../docs/echo/figures/transfer.png)

## Inputs and results

Each group has n = 0 to 7. The four groups use (mass parameter, gluing sign) equal to (0, +1), (0, −1), (2, +1) and (2, −1). Start with the vector (1, 0) and evolve for π conformal units.

Each headerless [results table](results/) contains 32 rows. The first two columns are the example number 4 and the zero-based case index. The remaining columns, in order, are positive energy, real part of U11, imaginary part of U11, imaginary part of U21, squared magnitude of U21.

The off-diagonal element is purely imaginary. For the massless field every transfer weight is 1. At index 16, U11 = −0.8i and U21 = −0.6i. The transfer weight is 0.36. This basis-dependent calculation tests evolution, and gives no particle production rate.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [echo_transfer.m](code/matlab/echo_transfer.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 9](../../docs/echo/echo-technical.md) and [student pages 6](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
