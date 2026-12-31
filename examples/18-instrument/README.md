# 18. Reading and disturbing a source

Compare information gained, interference lost and the chance of undoing a record.

![Reading and disturbing a source](../../docs/tidal/figures/instrument.png)

## Inputs and interpretation

Use a real superposition with probabilities 0.8 and 0.2, source coupling $g_A=1/4$, pointer coupling $g_B=k/128$ and one cycle. The readout strength is $m=\sin(2\pi g_B)$.

Each [results table](results/) has 33 rows without a header. The first two fields are 18 and the zero-based index $k$. The next five fields in order are pointer coupling, strength, probability of a plus record, mean source Z conditioned on plus and mean source X after ignoring the answer.

At row 16 the plus reading has probability 0.712132. The conditional polarization is 0.917742. The unconditioned X component is 0.565685, down from 0.8. Divide this column by 0.8 to reproduce the retained fraction on the graph.

**Reversal check.** Let $p$ be the plus probability in column five of any language table. For probability $r$ of no projection during storage the full return probability is $1-2(1-r)p(1-p)$. At row 32 the probabilities for $r=0,1/2,1$ are 0.68, 0.84 and 1. The [independent matrix calculation](code/python/reversal.py) builds the full eight-dimensional unitary, copies the record, removes a specified fraction of the memory coherence and reverses the unitary. Run it with Python and mpmath to test all 99 combinations.

## Run this example alone

Start in this example's directory. Each implementation calculates only E18 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [tidal_instrument.m](code/matlab/tidal_instrument.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); tidal_instrument"
```

In a new, clean Maple session use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/tidal-instrument -DCMAKE_C_COMPILER=clang
cmake --build /tmp/tidal-instrument
ctest --test-dir /tmp/tidal-instrument --output-on-failure
/tmp/tidal-instrument/instrument
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/instrument.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-instrument
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-instrument draw.tex
```

See [graduate sections 6–7 and 19](../../docs/tidal/tidal-technical.md), [student sections 4 and 11–12](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
