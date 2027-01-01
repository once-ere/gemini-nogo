# 13. A control that violates energy conservation

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Check a deliberately incompatible change to the free Hamiltonian.

![A control that violates energy conservation](../../docs/clock/figures/energy.png)

## Inputs and interpretation

Use $u=k/16$ and $\gamma=2$. Start in the positive eigenstate of the Pauli matrix $X$. Compare $H=2I$ with $H=2I+X/4$ while keeping $q=Z/2$. Both evolutions have the same decaying polarization because the Hamiltonian commutes with the evolving density matrix.

Every [results table](results/) contains 25 rows without a header. The first two fields are the example number 13 and the zero-based row index. The five other fields in order are clock interval, control energy, energy with mixing, derivative of the latter and cumulative missing energy.

At index 16 the deficit is $(1-e^{-2})/4\simeq0.216166$. The unchanged clock cannot accept this energy. The example rules out this extension of the model without a further source. It is a finite-system diagnostic.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [clock_energy.m](code/matlab/clock_energy.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/energy.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 7–8](../../docs/clock/clock-technical.md), [student sections 5](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
