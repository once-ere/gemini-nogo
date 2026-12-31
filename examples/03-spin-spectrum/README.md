# E3. Two spin structures

Find which spatial spinor levels survive the antipodal identification and compare the two spin structures.

![Graph of two spin structures](../../docs/echo/figures/levels.png)

## Inputs and results

At each index n from 0 through 7 take the two choices of gluing sign, positive first. The mass parameter in conformal units is 2. The spinor frame and Clifford convention are fixed on graduate page 8.

Each headerless [results table](results/) contains 16 rows. The first two columns are the example number 3 and the zero-based case index. The remaining columns, in order, are mode index n, gluing sign ε, signed spatial eigenvalue λ, multiplicity, positive conformal energy.

The first two rows have eigenvalues +1.5 and −1.5, multiplicity 2 and energy 2.5. The sign changes the spatial operator, while the energy depends only on its squared eigenvalue. The verifier independently counts the angular momentum branches.

## Run this example alone

Start in this example's directory. Each implementation calculates only E3 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [echo_spectrum.m](code/matlab/echo_spectrum.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); echo_spectrum"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/echo-spectrum -DCMAKE_C_COMPILER=clang
cmake --build /tmp/echo-spectrum
ctest --test-dir /tmp/echo-spectrum --output-on-failure
/tmp/echo-spectrum/spectrum
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/projective/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 8, 13](../../docs/echo/echo-technical.md) and [student pages 5](../../docs/echo/echo-guide.md). The [validation report](../comparison.txt) compares the six language outputs to a separate high-precision calculation.
