# 14. A quantum source for the expansion

Build the radiation source and a phase-sensitive observable from the same field.

![A quantum source for the expansion](../../docs/clock/figures/radiation.png)

## Inputs and interpretation

Take $x=k/4$ as the dimensionless momentum sample, with integer row index $k$. Two combinations of equal-mass flavors have Fermi occupations $n_+=1/(e^x+1)$ and $n_-=1/(e^{2x}+1)$. Normalize the radiation spectrum to $r=0.64$ using the integral from zero to infinity. Evaluate the flavor coherence at $V=1/2$.

Every [results table](results/) contains 49 rows without a header. The first two fields are the example number 14 and the zero-based row index. The five other fields in order are dimensionless momentum, warmer occupation, cooler occupation, radiation per unit momentum variable and remaining off-diagonal element.

At index 4 the last field is about 0.037435. The spectral weight includes the factor $x^3$. The graph stops at 12. The source includes the tail, verified by a separate integral over the full half-line.

## Run this example alone

Start in this example's directory. Each implementation calculates only E14 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [clock_radiation.m](code/matlab/clock_radiation.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); clock_radiation"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/clock-radiation -DCMAKE_C_COMPILER=clang
cmake --build /tmp/clock-radiation
ctest --test-dir /tmp/clock-radiation --output-on-failure
/tmp/clock-radiation/radiation
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/radiation.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 9](../../docs/clock/clock-technical.md), [student sections 6](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
