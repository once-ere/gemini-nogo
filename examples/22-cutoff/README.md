# 22. Short-distance sensitivity

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Compare short-distance sensitivity of the response and of the lost contrast.

![Short-distance sensitivity](../../docs/tidal/figures/cutoff.png)

## Inputs and interpretation

Let $\Lambda=k/4$ and extrapolate the point quadrupole to $J(\omega)=\omega^5/\pi$ below that cutoff. Set the positive Euclidean frequency and Gaussian width to one. For abrupt switching take the long-duration limit at fixed cutoff first.

Each [results table](results/) has 33 rows without a header. The first two fields are 22 and the zero-based index $k$. The next five fields in order are cutoff, raw response divided by twice the spectral coefficient, that response after three polynomial subtractions, abrupt loss exponent and smooth loss exponent.

At row 32 the second response is $-\arctan 8$. It approaches $-\pi/2$ as the cutoff rises. The sudden exponent exceeds 325 and the smooth exponent approaches one. The figure uses different vertical scales. The subtractions leave undetermined finite local terms.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_cutoff.m](code/matlab/tidal_cutoff.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/cutoff.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-cutoff
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-cutoff draw.tex
```

See [graduate sections 12–13](../../docs/tidal/tidal-technical.md), [student section 8](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
