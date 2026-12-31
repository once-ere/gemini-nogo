# 19. Coherence can return

Test a memoryless loss rule against an explicit spectrum of weak gravitational waves.

![Coherence can return](../../docs/tidal/figures/memory.png)

## Inputs and interpretation

Let $x=k/10$ in inverse cutoff units and take a force difference of one. Use $J(\omega)=(\ln 2/6)\omega^5 e^{-\omega}$. The comparison curve halves the contrast in each time unit.

Each [results table](results/) has 41 rows without a header. The first two fields are 19 and the zero-based index $k$. The next five fields in order are elapsed time, loss exponent, surviving visibility, derivative of the exponent and visibility under the constant rate law.

Compare rows 8 and 16. The visibility grows from 0.396125 to 0.483437. A negative derivative of the exponent explains the recovery. Positivity of the spectral weight still guarantees a nonnegative exponent.

## Run this example alone

Start in this example's directory. Each implementation calculates only E19 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [tidal_memory.m](code/matlab/tidal_memory.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); tidal_memory"
```

In a new, clean Maple session use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/tidal-memory -DCMAKE_C_COMPILER=clang
cmake --build /tmp/tidal-memory
ctest --test-dir /tmp/tidal-memory --output-on-failure
/tmp/tidal-memory/memory
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/memory.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-memory
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-memory draw.tex
```

See [graduate sections 8](../../docs/tidal/tidal-technical.md), [student section 5](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
