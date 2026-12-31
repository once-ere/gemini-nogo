# 13. A control that violates energy conservation

Check a deliberately incompatible change to the free Hamiltonian.

![A control that violates energy conservation](../../docs/clock/figures/energy.png)

## Inputs and interpretation

Use $u=k/16$ and $\gamma=2$. Start in the positive eigenstate of the Pauli matrix $X$. Compare $H=2I$ with $H=2I+X/4$ while keeping $q=Z/2$. Both evolutions have the same decaying polarization because the Hamiltonian commutes with the evolving density matrix.

Every [results table](results/) contains 25 rows without a header. The first two fields are the example number 13 and the zero-based row index. The five other fields in order are clock interval, control energy, energy with mixing, derivative of the latter and cumulative missing energy.

At index 16 the deficit is $(1-e^{-2})/4\simeq0.216166$. The unchanged clock cannot accept this energy. The example rules out this extension of the model without a further source. It is a finite-system diagnostic.

## Run this example alone

Start in this example's directory. Each implementation calculates only E13 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [clock_energy.m](code/matlab/clock_energy.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); clock_energy"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/clock-energy -DCMAKE_C_COMPILER=clang
cmake --build /tmp/clock-energy
ctest --test-dir /tmp/clock-energy --output-on-failure
/tmp/clock-energy/energy
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/energy.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 7–8](../../docs/clock/clock-technical.md), [student sections 5](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
