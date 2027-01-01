# E7. Attraction and radial stretching

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Measure the relative acceleration of three perpendicular pairs of falling particles at maximum expansion.

![Attraction and radial stretching](../../docs/mach/figures/tides.png)

## Inputs and results

Set $L=1$ and $s=2$. Take $u=k/16$. Each angular acceleration per separation is $-b$ with $b=1/[8(1+2u)^2]$. The radial acceleration per separation is $2b-4\pi G\rho$. The final column is a scalar made from the Weyl part of spacetime curvature.

Each headerless [results table](results/) contains 17 rows. The first two columns are the example number 7 and the zero-based case index $k$. The other fields in order are blue fraction $u$, tangential tide, radial tide, $4\pi G\rho$ and $C_{abcd}C^{abcd}$.

The radial tide vanishes at index 8 and turns positive afterward. At index 16 it is $1/504$, while both angular values equal $-7/504$. Sum the three rates to get $-13/504$. The plotted rates are divided by $b$.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [mach_tides.m](code/matlab/mach_tides.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 6–7](../../docs/mach/mach-technical.md) and [student pages 4](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
