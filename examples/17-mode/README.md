# 17. A tidal oscillator writes a signal

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Track the information left behind when one radiative mode completes a cycle.

![A tidal oscillator writes a signal](../../docs/tidal/figures/mode.png)

## Inputs and interpretation

Start with a positive source, a pointer polarized along $+X$ and vacuum. Both couplings equal $1/4$ in oscillator units. At $t=k\pi/16$ the two branches drive the field with forces $1/2$ and zero. Their displacements close together at $2\pi$.

Each [results table](results/) has 33 rows without a header. The first two fields are 17 and the zero-based index $k$. The next five fields in order are elapsed time, mean graviton number, interaction energy, vacuum overlap magnitude and mean pointer reading in the negative Y direction.

At row 16 the mean occupation is $1/2$, the interaction energy is $-1/2$ and the signal is 0.428882. At row 32 the field has returned and the signal is one. The circular path shows the complex displacement of just the driven branch.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_mode.m](code/matlab/tidal_mode.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/mode.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-mode
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-mode draw.tex
```

See [graduate sections 4–5](../../docs/tidal/tidal-technical.md), [student section 3](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
