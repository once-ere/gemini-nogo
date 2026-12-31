# E5. Lattice doubling and the Wilson term

Test why a centered finite difference can produce extra fermion species and see what a Wilson term changes.

![Graph of lattice doubling and the wilson term](../../docs/echo/figures/corners.png)

## Inputs and results

This is a separate flat Euclidean regulator experiment. Take spacing one and Wilson coefficient one. Read each case index as four binary digits. A set bit puts that component of momentum at π, otherwise at zero.

Each headerless [results table](results/) contains 16 rows. The first two columns are the example number 5 and the zero-based case index. The remaining columns, in order, are number h of π components, orientation, squared naive kinetic norm, Wilson mass W, eigenvalue of D†D with Wilson term.

All 16 kinetic norms vanish up to rounding. Eight orientations have each sign. W = 2h, so only one corner has zero Wilson norm. This exercise does not supply a regulator on the curved manifold.

## Run this example alone

Start in this example's directory. Each implementation calculates only E5 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [echo_corners.m](code/matlab/echo_corners.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); echo_corners"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/echo-corners -DCMAKE_C_COMPILER=clang
cmake --build /tmp/echo-corners
ctest --test-dir /tmp/echo-corners --output-on-failure
/tmp/echo-corners/corners
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 11](../../docs/echo/echo-technical.md) and [student pages 8](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
