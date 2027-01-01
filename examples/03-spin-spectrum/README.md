# E3. Two spin structures

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Find which spatial spinor levels survive the antipodal identification and compare the two spin structures.

![Graph of two spin structures](../../docs/echo/figures/levels.png)

## Inputs and results

At each index n from 0 through 7 take the two choices of gluing sign, positive first. The mass parameter in conformal units is 2. The spinor frame and Clifford convention are fixed on graduate page 8.

Each headerless [results table](results/) contains 16 rows. The first two columns are the example number 3 and the zero-based case index. The remaining columns, in order, are mode index n, gluing sign ε, signed spatial eigenvalue λ, multiplicity, positive conformal energy.

The first two rows have eigenvalues +1.5 and −1.5, multiplicity 2 and energy 2.5. The sign changes the spatial operator, while the energy depends only on its squared eigenvalue. The verifier independently counts the angular momentum branches.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [echo_spectrum.m](code/matlab/echo_spectrum.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 8, 13](../../docs/echo/echo-technical.md) and [student pages 5](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
