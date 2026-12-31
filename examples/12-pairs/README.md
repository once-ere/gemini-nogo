# 12. Two occupied modes and a protected coherence

Use two fermions to distinguish collective dephasing from independent disturbances.

![Two occupied modes and a protected coherence](../../docs/clock/figures/pairs.png)

## Inputs and interpretation

Use $u=k/32$ and rate $\gamma=2$. Order the occupied packets left then right. Superpose AA with BB for the matching pair and AB with BA for the opposite pair. A shared rotation acts on charges $1,0,0,-1$ in the ordered basis AA, AB, BA, BB.

Every [results table](results/) contains 33 rows without a header. The first two fields are the example number 12 and the zero-based row index. The five other fields in order are clock interval, matching visibility, opposite visibility, independent-noise visibility and matching-pair negativity.

At index 8 the visibility of the matching pair is $e^{-2}$, the opposite pair retains unit visibility and two independent phase disturbances give $e^{-1}$. Negativity uses the ordinary two-qubit encoding with one fermion per packet. The reference checker realizes the fermionic operators on all 16 occupations.

## Run this example alone

Start in this example's directory. Each implementation calculates only E12 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [clock_pairs.m](code/matlab/clock_pairs.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); clock_pairs"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/clock-pairs -DCMAKE_C_COMPILER=clang
cmake --build /tmp/clock-pairs
ctest --test-dir /tmp/clock-pairs --output-on-failure
/tmp/clock-pairs/pairs
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/pairs.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 5–6](../../docs/clock/clock-technical.md), [student sections 4](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
