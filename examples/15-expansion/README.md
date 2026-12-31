# 15. Einstein evolution with the trace anomaly

Solve for the Hubble rate including the trace anomaly of two massless Dirac fields.

![Einstein evolution with the trace anomaly](../../docs/clock/figures/expansion.png)

## Inputs and interpretation

Take $a=1+k/8$, $s=0.6$, $r=0.64$ and $\alpha=11/(48000\pi^2)$. For $D=s^2/a^6+r/a^4$ select the small positive root of $h^2=D+\alpha h^4$. Measure the difference from $h_0=\sqrt{D}$ in parts per million.

Every [results table](results/) contains 33 rows without a header. The first two fields are the example number 15 and the zero-based row index. The five other fields in order are scale factor, dimensionless Hubble rate, derivative in dimensionless proper time, uncorrected rate and relative increase in ppm.

At index 0 the increase is about 11.610191 ppm. At index 8 it is about 0.529694 ppm. The programs use an algebraic solution or fixed-point iteration. Independent checks use root finding, differentiation, the trace and the spatial Einstein equation.

## Run this example alone

Start in this example's directory. Each implementation calculates only E15 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [clock_expansion.m](code/matlab/clock_expansion.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); clock_expansion"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/clock-expansion -DCMAKE_C_COMPILER=clang
cmake --build /tmp/clock-expansion
ctest --test-dir /tmp/clock-expansion --output-on-failure
/tmp/clock-expansion/expansion
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/expansion.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 10–11](../../docs/clock/clock-technical.md), [student sections 7](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
