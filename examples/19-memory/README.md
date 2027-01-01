# 19. Coherence can return

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Test a memoryless loss rule against an explicit spectrum of weak gravitational waves.

![Coherence can return](../../docs/tidal/figures/memory.png)

## Inputs and interpretation

Let $x=k/10$ in inverse cutoff units and take a force difference of one. Use $J(\omega)=(\ln 2/6)\omega^5 e^{-\omega}$. The comparison curve halves the contrast in each time unit.

Each [results table](results/) has 41 rows without a header. The first two fields are 19 and the zero-based index $k$. The next five fields in order are elapsed time, loss exponent, surviving visibility, derivative of the exponent and visibility under the constant rate law.

Compare rows 8 and 16. The visibility grows from 0.396125 to 0.483437. A negative derivative of the exponent explains the recovery. Positivity of the spectral weight still guarantees a nonnegative exponent.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_memory.m](code/matlab/tidal_memory.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/memory.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-memory
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-memory draw.tex
```

See [graduate sections 8](../../docs/tidal/tidal-technical.md), [student section 5](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
