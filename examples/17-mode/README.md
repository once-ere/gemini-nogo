# 17. A tidal oscillator writes a signal

Track the information left behind when one radiative mode completes a cycle.

![A tidal oscillator writes a signal](../../docs/tidal/figures/mode.png)

## Inputs and interpretation

Start with a positive source, a pointer polarized along $+X$ and vacuum. Both couplings equal $1/4$ in oscillator units. At $t=k\pi/16$ the two branches drive the field with forces $1/2$ and zero. Their displacements close together at $2\pi$.

Each [results table](results/) has 33 rows without a header. The first two fields are 17 and the zero-based index $k$. The next five fields in order are elapsed time, mean graviton number, interaction energy, vacuum overlap magnitude and mean pointer reading in the negative Y direction.

At row 16 the mean occupation is $1/2$, the interaction energy is $-1/2$ and the signal is 0.428882. At row 32 the field has returned and the signal is one. The circular path shows the complex displacement of just the driven branch.

## Run this example alone

Start in this example's directory. Each implementation calculates only E17 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [tidal_mode.m](code/matlab/tidal_mode.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); tidal_mode"
```

In a new, clean Maple session use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/tidal-mode -DCMAKE_C_COMPILER=clang
cmake --build /tmp/tidal-mode
ctest --test-dir /tmp/tidal-mode --output-on-failure
/tmp/tidal-mode/mode
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/mode.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-mode
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-mode draw.tex
```

See [graduate sections 4–5](../../docs/tidal/tidal-technical.md), [student section 3](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
