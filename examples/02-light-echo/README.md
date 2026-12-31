# E2. The returning light pulse

Determine when a light ray can return to its emitter and how a pulse train measures both matter parameters.

![Graph of the returning light pulse](../../docs/echo/figures/echo.png)

## Inputs and results

Use A = 3, B = 4 and φ = arctan(3/4). Emit at (k + 1)φ/16 for k from 0 through 30. Receive π units of conformal time later. The emission offset d is the emission time minus φ.

Each headerless [results table](results/) contains 31 rows. The first two columns are the example number 2 and the zero-based case index. The remaining columns, in order, are offset d, sending size, return size, redshift z, elapsed proper time.

At index 15, both sizes are 3 and the delay reaches 3π + 10. Indices 7 and 23 give the same delay but different colors. The independent verifier numerically differentiates z and solves the inverse problem. It recovers A = 3 and B = 4.

## Run this example alone

Start in this example's directory. Each implementation calculates only E2 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [echo_echo.m](code/matlab/echo_echo.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); echo_echo"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/echo-echo -DCMAKE_C_COMPILER=clang
cmake --build /tmp/echo-echo
ctest --test-dir /tmp/echo-echo --output-on-failure
/tmp/echo-echo/echo
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawings, including the spatial identification diagram. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 5–6](../../docs/echo/echo-technical.md) and [student pages 4](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
