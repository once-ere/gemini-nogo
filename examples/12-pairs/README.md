# 12. Two occupied modes and a protected coherence

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Use two fermions to distinguish collective dephasing from independent disturbances.

![Two occupied modes and a protected coherence](../../docs/clock/figures/pairs.png)

## Inputs and interpretation

Use $u=k/32$ and rate $\gamma=2$. Order the occupied packets left then right. Superpose AA with BB for the matching pair and AB with BA for the opposite pair. A shared rotation acts on charges $1,0,0,-1$ in the ordered basis AA, AB, BA, BB.

Every [results table](results/) contains 33 rows without a header. The first two fields are the example number 12 and the zero-based row index. The five other fields in order are clock interval, matching visibility, opposite visibility, independent-noise visibility and matching-pair negativity.

At index 8 the visibility of the matching pair is $e^{-2}$, the opposite pair retains unit visibility and two independent phase disturbances give $e^{-1}$. Negativity uses the ordinary two-qubit encoding with one fermion per packet. The reference checker realizes the fermionic operators on all 16 occupations.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [clock_pairs.m](code/matlab/clock_pairs.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/pairs.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 5–6](../../docs/clock/clock-technical.md), [student sections 4](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
