# E1. Expansion and recollapse

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Use the two conserved matter parameters to predict the expansion, maximum size and lifetime.

![Graph of expansion and recollapse](../../docs/echo/figures/history.png)

## Inputs and results

Take A = 3 and B = 4 in common length units. Divide the conformal interval into 64 equal steps and include the two limiting endpoints. These endpoints are excluded from the physical spacetime.

Each headerless [results table](results/) contains 65 rows. The first two columns are the example number 1 and the zero-based case index. The remaining columns, in order, are conformal time η, size a, derivative da/dη, proper age t, Friedmann residual.

At index 32, a = 8 and the derivative is zero. At index 64 the limiting age is approximately 21.2857846. A small residual tests the constraint, while the acceleration equation distinguishes a maximum from a minimum.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [echo_history.m](code/matlab/echo_history.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 3–5](../../docs/echo/echo-technical.md) and [student pages 2–3](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
