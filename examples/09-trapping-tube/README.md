# E9. The moving boundary of the trapped spheres

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Find the point on every shell where the outward rate vanishes during contraction, and determine which part of that construction lies inside the model.

![The moving boundary of the trapped spheres](../../docs/mach/figures/tube.png)

## Inputs and results

Set $L=1$ and $s=2$. Use $\chi=k\pi/64$. The formal crossing time is $t_A=(1+2\sin^2\chi)(\pi-2\chi+\sin 2\chi)$. Keep only interior points with $0<t_A<\pi$. The first and last rows are limits. Bits of roundoff at the seam do not represent a physical sphere.

Each headerless [results table](results/) contains 33 rows. The first two columns are the example number 9 and the zero-based case index $k$. The other fields in order are material angle $\chi$, time $t_A$, slope $t_A'$, radial scale $X_A$ and $X_A^2-(t_A')^2$.

Only indices 27 through 31 sample the open physical tube. The last field is positive there, so its induced radial metric is negative in the chosen time-positive convention. The spacelike boundary separates the future trapped region on the larger-angle side. The graph uses bisection for the intersection with the time limit.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [mach_tube.m](code/matlab/mach_tube.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 8–9](../../docs/mach/mach-technical.md) and [student pages 6](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
