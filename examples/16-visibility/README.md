# 16. Residual visibility at late times

Test how much normalized interference survives in an expanding spacetime.

![Residual visibility at late times](../../docs/clock/figures/visibility.png)

## Inputs and interpretation

Use $z=1/a=1-k/32$. Hold the clock parameter $s=0.6$, rate $\gamma=2$ and $\alpha=11/(48000\pi^2)$ fixed. Integrate the scalar clock from $z$ to 1 using the formula on graduate page 12. Compare radiation values $0.16,0.64,2.56$.

Every [results table](results/) contains 33 rows without a header. The first two fields are the example number 16 and the zero-based row index. The five other fields in order are inverse scale factor, scalar interval at radiation 0.64 and the three visibilities in ascending radiation order.

The graph runs from $1-z=0$ to $1-z=1$. The last row is a limit at infinite proper time. For $r=0.64$ the interval tends to 0.693145862 and the visibility tends to 0.250000659. The checker integrates after a change of variable and tests the analytic bounds.

## Run this example alone

Start in this example's directory. Each implementation calculates only E16 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [clock_visibility.m](code/matlab/clock_visibility.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); clock_visibility"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/clock-visibility -DCMAKE_C_COMPILER=clang
cmake --build /tmp/clock-visibility
ctest --test-dir /tmp/clock-visibility --output-on-failure
/tmp/clock-visibility/visibility
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/visibility.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 12–13](../../docs/clock/clock-technical.md), [student sections 8–9](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
