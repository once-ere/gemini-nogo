# E6. Reconstruction from tagged dust

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Find the maximum radius of each layer from the mass of its particles. This exercise uses a single cap of the spatial geometry.

![Reconstruction from tagged dust](../../docs/mach/figures/matter.png)

## Inputs and results

Set $L=1$ and $s=2$. Use $u=k/16$ for $k=0,\ldots,16$, with $S=1+2u$ and $u=\sin^2\chi$. The count per material angle is $w=u(3+10u)$. The gravitational mass in length units is the integral of $w\cos\chi$ over angle from the center.

Each headerless [results table](results/) contains 17 rows. The first two columns are the example number 6 and the zero-based case index $k$. The other fields in order are blue fraction $u$, count $w$, mass $m$, radius $R_0$ and radial scale $X_0$.

At index 8 the two length functions have values $2\sqrt{2}$ and 8. At index 16 the radial derivative of $R_0$ vanishes. The regular limiting scale is 14. The independent check uses the second derivative there.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [mach_matter.m](code/matlab/mach_matter.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 2–5](../../docs/mach/mach-technical.md) and [student pages 2–3](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
