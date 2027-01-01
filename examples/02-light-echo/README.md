# E2. The returning light pulse

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Determine when a light ray can return to its emitter and how a pulse train measures both matter parameters.

![Graph of the returning light pulse](../../docs/echo/figures/echo.png)

## Inputs and results

Use A = 3, B = 4 and φ = arctan(3/4). Emit at (k + 1)φ/16 for k from 0 through 30. Receive π units of conformal time later. The emission offset d is the emission time minus φ.

Each headerless [results table](results/) contains 31 rows. The first two columns are the example number 2 and the zero-based case index. The remaining columns, in order, are offset d, sending size, return size, redshift z, elapsed proper time.

At index 15, both sizes are 3 and the delay reaches 3π + 10. Indices 7 and 23 give the same delay but different colors. The independent verifier numerically differentiates z and solves the inverse problem. It recovers A = 3 and B = 4.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [echo_echo.m](code/matlab/echo_echo.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawings, including the spatial identification diagram. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 5–6](../../docs/echo/echo-technical.md) and [student pages 4](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
