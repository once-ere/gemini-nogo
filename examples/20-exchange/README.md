# 20. A noncommuting matter interaction

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Follow transitions from an excited source and track the interaction energy.

![A noncommuting matter interaction](../../docs/tidal/figures/exchange.png)

## Inputs and interpretation

Use $t=k/4$, unit oscillator frequency, gap 1.2 and coupling $0.2X(b+b^\dagger)$. Start in the excited state with no field quanta. In the reachable parity sector, keep oscillator numbers 0 through 31. Compare with the two states retained by the rotating-wave approximation.

Each [results table](results/) has 25 rows without a header. The first two fields are 20 and the zero-based index $k$. The next five fields in order are elapsed time, probability of the lower matter state, two-state prediction, mean field occupation and mean interaction energy.

At row 24 the first probability is 0.700220 and the two-state prediction is 0.758720. Multiply the first by 1.2 and compare with the sum of the last two columns. The graduate calculation bounds the state error due to the number cutoff by $1.370\times10^{-15}$ through this time. The verifier also diagonalizes a 40-state chain.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_exchange.m](code/matlab/tidal_exchange.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/exchange.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-exchange
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-exchange draw.tex
```

See [graduate sections 9–10](../../docs/tidal/tidal-technical.md), [student section 6](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
