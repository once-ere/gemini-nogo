# 15. Einstein evolution with the trace anomaly

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Solve for the Hubble rate including the trace anomaly of two massless Dirac fields.

![Einstein evolution with the trace anomaly](../../docs/clock/figures/expansion.png)

## Inputs and interpretation

Take $a=1+k/8$, $s=0.6$, $r=0.64$ and $\alpha=11/(48000\pi^2)$. For $D=s^2/a^6+r/a^4$ select the small positive root of $h^2=D+\alpha h^4$. Measure the difference from $h_0=\sqrt{D}$ in parts per million.

Every [results table](results/) contains 33 rows without a header. The first two fields are the example number 15 and the zero-based row index. The five other fields in order are scale factor, dimensionless Hubble rate, derivative in dimensionless proper time, uncorrected rate and relative increase in ppm.

At index 0 the increase is about 11.610191 ppm. At index 8 it is about 0.529694 ppm. The programs use an algebraic solution or fixed-point iteration. Independent checks use root finding, differentiation, the trace and the spatial Einstein equation.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [clock_expansion.m](code/matlab/clock_expansion.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/expansion.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 10–11](../../docs/clock/clock-technical.md), [student sections 7](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
