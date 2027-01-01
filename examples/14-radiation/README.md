# 14. A quantum source for the expansion

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Build the radiation source and a phase-sensitive observable from the same field.

![A quantum source for the expansion](../../docs/clock/figures/radiation.png)

## Inputs and interpretation

Take $x=k/4$ as the dimensionless momentum sample, with integer row index $k$. Two combinations of equal-mass flavors have Fermi occupations $n_+=1/(e^x+1)$ and $n_-=1/(e^{2x}+1)$. Normalize the radiation spectrum to $r=0.64$ using the integral from zero to infinity. Evaluate the flavor coherence at $V=1/2$.

Every [results table](results/) contains 49 rows without a header. The first two fields are the example number 14 and the zero-based row index. The five other fields in order are dimensionless momentum, warmer occupation, cooler occupation, radiation per unit momentum variable and remaining off-diagonal element.

At index 4 the last field is about 0.037435. The spectral weight includes the factor $x^3$. The graph stops at 12. The source includes the tail, verified by a separate integral over the full half-line.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [clock_radiation.m](code/matlab/clock_radiation.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/radiation.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 9](../../docs/clock/clock-technical.md), [student sections 6](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
