# E8. Both light fronts on a sphere

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Launch two spherical light fronts in opposite directions. Record their instantaneous fractional rates of area change.

![Both light fronts on a sphere](../../docs/mach/figures/trapped.png)

## Inputs and results

Set $L=1$ and $s=2$. Use $\cos\chi=1/5$ and local phase $\eta=(k-13)\arcsin(1/5)/5$ for $k=0,\ldots,26$. The time is $t=2.92(\eta+\sin\eta)$, in the common regular interval. Outward means away from the center of this cap.

Each headerless [results table](results/) contains 27 rows. The first two columns are the example number 8 and the zero-based case index $k$. The other fields in order are phase $\eta$, dust time $t$, radius $R$, outward expansion and inward expansion.

Index 23 is exactly marginal in the analytic model. Its outward rate may round to a tiny number. At 24 both rates are negative. At 2 both are positive. Reversing time switches the signs and exchanges the rates.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [mach_trapped.m](code/matlab/mach_trapped.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 8](../../docs/mach/mach-technical.md) and [student pages 5](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
