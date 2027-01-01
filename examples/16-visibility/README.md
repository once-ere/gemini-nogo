# 16. Residual visibility at late times

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Test how much normalized interference survives in an expanding spacetime.

![Residual visibility at late times](../../docs/clock/figures/visibility.png)

## Inputs and interpretation

Use $z=1/a=1-k/32$. Hold the clock parameter $s=0.6$, rate $\gamma=2$ and $\alpha=11/(48000\pi^2)$ fixed. Integrate the scalar clock from $z$ to 1 using the formula on graduate page 12. Compare radiation values $0.16,0.64,2.56$.

Every [results table](results/) contains 33 rows without a header. The first two fields are the example number 16 and the zero-based row index. The five other fields in order are inverse scale factor, scalar interval at radiation 0.64 and the three visibilities in ascending radiation order.

The graph runs from $1-z=0$ to $1-z=1$. The last row is a limit at infinite proper time. For $r=0.64$ the interval tends to 0.693145862 and the visibility tends to 0.250000659. The checker integrates after a change of variable and tests the analytic bounds.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [clock_visibility.m](code/matlab/clock_visibility.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/visibility.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 12–13](../../docs/clock/clock-technical.md), [student sections 8–9](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
