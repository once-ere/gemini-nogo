# 11. One fermion and a phase scan

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Predict a detector fringe as the scalar clock advances.

![One fermion and a phase scan](../../docs/clock/figures/particle.png)

## Inputs and interpretation

Use $u=k/20$, rate $\gamma=2$ and analyzer angle $\delta=2\pi u$. In the transported packet basis the flavor populations start equal. Dephasing multiplies the off-diagonal terms by $V=e^{-2u}$.

Every [results table](results/) contains 41 rows without a header. The first two fields are the example number 11 and the zero-based row index. The five other fields in order are clock interval, visibility, click probability, purity and smaller eigenvalue.

At index 10 the dial is half a turn from its initial setting. The probability is $(1-e^{-1})/2$, about 0.31606. The dashed limits on the graph are $(1\pm V)/2$. They bound the entire scan.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [clock_particle.m](code/matlab/clock_particle.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/particle.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 2–4](../../docs/clock/clock-technical.md), [student sections 2–3](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
