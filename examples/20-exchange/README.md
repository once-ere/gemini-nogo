# 20. A noncommuting matter interaction

Follow transitions from an excited source and track the interaction energy.

![A noncommuting matter interaction](../../docs/tidal/figures/exchange.png)

## Inputs and interpretation

Use $t=k/4$, unit oscillator frequency, gap 1.2 and coupling $0.2X(b+b^\dagger)$. Start in the excited state with no field quanta. In the reachable parity sector, keep oscillator numbers 0 through 31. Compare with the two states retained by the rotating-wave approximation.

Each [results table](results/) has 25 rows without a header. The first two fields are 20 and the zero-based index $k$. The next five fields in order are elapsed time, probability of the lower matter state, two-state prediction, mean field occupation and mean interaction energy.

At row 24 the first probability is 0.700220 and the two-state prediction is 0.758720. Multiply the first by 1.2 and compare with the sum of the last two columns. The graduate calculation bounds the state error due to the number cutoff by $1.370\times10^{-15}$ through this time. The verifier also diagonalizes a 40-state chain.

## Run this example alone

Start in this example's directory. Each implementation calculates only E20 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [tidal_exchange.m](code/matlab/tidal_exchange.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); tidal_exchange"
```

In a new, clean Maple session use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/tidal-exchange -DCMAKE_C_COMPILER=clang
cmake --build /tmp/tidal-exchange
ctest --test-dir /tmp/tidal-exchange --output-on-failure
/tmp/tidal-exchange/exchange
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/exchange.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-exchange
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-exchange draw.tex
```

See [graduate sections 9–10](../../docs/tidal/tidal-technical.md), [student section 6](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
