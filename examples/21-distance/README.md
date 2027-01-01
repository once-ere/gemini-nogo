# 21. How separation spoils a shared phase

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Determine when two quadrupoles can be treated as sharing the same tide.

![How separation spoils a shared phase](../../docs/tidal/figures/distance.png)

## Inputs and interpretation

Use parallel trace-free quadrupoles with axes in the first two directions. Separate them along the third axis. Sample $x=\omega d=k\pi/8$ for a narrow band with light speed one. The angular average of the transverse traceless projection weights direction cosine $\mu$ by $(1+6\mu^2+\mu^4)/8$.

Each [results table](results/) has 33 rows without a header. The first two fields are 21 and the zero-based index $k$. The next five fields in order are dimensionless separation, normalized field correlation, matching visibility, opposite visibility and smaller eigenvalue of the correlation matrix.

At row 0 the opposite pair retains all contrast. At row 8, half a wavelength, the correlation is about $-0.42961$. The matching pair now retains 0.45351 compared with 0.13781 for the opposite pair. A value near $-2\times10^{-16}$ in the final column at the origin is roundoff around zero.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_distance.m](code/matlab/tidal_distance.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/distance.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-distance
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-distance draw.tex
```

See [graduate sections 11](../../docs/tidal/tidal-technical.md), [student section 7](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
