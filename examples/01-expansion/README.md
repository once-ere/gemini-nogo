# E1. Expansion and recollapse

Use the two conserved matter parameters to predict the expansion, maximum size and lifetime.

![Graph of expansion and recollapse](../../docs/echo/figures/history.png)

## Inputs and results

Take A = 3 and B = 4 in common length units. Divide the conformal interval into 64 equal steps and include the two limiting endpoints. These endpoints are excluded from the physical spacetime.

Each headerless [results table](results/) contains 65 rows. The first two columns are the example number 1 and the zero-based case index. The remaining columns, in order, are conformal time η, size a, derivative da/dη, proper age t, Friedmann residual.

At index 32, a = 8 and the derivative is zero. At index 64 the limiting age is approximately 21.2857846. A small residual tests the constraint, while the acceleration equation distinguishes a maximum from a minimum.

## Run this example alone

Start in this example's directory. Each implementation calculates only E1 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [echo_history.m](code/matlab/echo_history.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); echo_history"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/echo-history -DCMAKE_C_COMPILER=clang
cmake --build /tmp/echo-history
ctest --test-dir /tmp/echo-history --output-on-failure
/tmp/echo-history/history
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 3–5](../../docs/echo/echo-technical.md) and [student pages 2–3](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
