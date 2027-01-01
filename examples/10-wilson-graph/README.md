# E10. Wilson term on an actual radial edge

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Measure exactly which chiral symmetry is lost when a Wilson term is introduced on a geodesic link.

![Wilson term on an actual radial edge](../../docs/mach/figures/wilson.png)

## Inputs and results

Set $L=1$ and $s=2$. For each $j=1,\ldots,16$ take a radial edge from the center to $\chi=j\pi/64$ at rest. Alternate $r=0,1$. Its length is $d=8\chi-3\sin(2\chi)$. In a parallel frame the link is $D=(\gamma_n-rI)/(2d)$. The Frobenius norm is the square root of the sum of squared moduli of matrix entries.

Each headerless [results table](results/) contains 32 rows. The first two columns are the example number 10 and the zero-based case index $k$. The other fields in order are angle $\chi$, Wilson parameter $r$, proper length $d$, norm of the link and norm of its anticommutator with $\gamma_5$.

The norms are $\sqrt{1+r^2}/d$ and $2r/d$. For the first length the defect goes from zero to 20.27418. Each edge is a separate test, without a claim that this graph approximates a continuum spectrum. Exact chirality at zero Wilson coefficient alone says nothing about doubling.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [mach_wilson.m](code/matlab/mach_wilson.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 10 and 13](../../docs/mach/mach-technical.md) and [student pages 7–9](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
