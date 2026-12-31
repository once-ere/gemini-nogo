# E4. Spinor evolution over one circuit

Compare how massless and massive spinor modes evolve over the time taken by a returning light ray.

![Graph of spinor evolution over one circuit](../../docs/echo/figures/transfer.png)

## Inputs and results

Each group has n = 0 to 7. The four groups use (mass parameter, gluing sign) equal to (0, +1), (0, −1), (2, +1) and (2, −1). Start with the vector (1, 0) and evolve for π conformal units.

Each headerless [results table](results/) contains 32 rows. The first two columns are the example number 4 and the zero-based case index. The remaining columns, in order, are positive energy, real part of U11, imaginary part of U11, imaginary part of U21, squared magnitude of U21.

The off-diagonal element is purely imaginary. For the massless field every transfer weight is 1. At index 16, U11 = −0.8i and U21 = −0.6i. The transfer weight is 0.36. This basis-dependent calculation tests evolution, and gives no particle production rate.

## Run this example alone

Start in this example's directory. Each implementation calculates only E4 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [echo_transfer.m](code/matlab/echo_transfer.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); echo_transfer"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/echo-transfer -DCMAKE_C_COMPILER=clang
cmake --build /tmp/echo-transfer
ctest --test-dir /tmp/echo-transfer --output-on-failure
/tmp/echo-transfer/transfer
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 9](../../docs/echo/echo-technical.md) and [student pages 6](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
