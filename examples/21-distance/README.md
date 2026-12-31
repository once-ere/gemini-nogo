# 21. How separation spoils a shared phase

Determine when two quadrupoles can be treated as sharing the same tide.

![How separation spoils a shared phase](../../docs/tidal/figures/distance.png)

## Inputs and interpretation

Use parallel trace-free quadrupoles with axes in the first two directions. Separate them along the third axis. Sample $x=\omega d=k\pi/8$ for a narrow band with light speed one. The angular average of the transverse traceless projection weights direction cosine $\mu$ by $(1+6\mu^2+\mu^4)/8$.

Each [results table](results/) has 33 rows without a header. The first two fields are 21 and the zero-based index $k$. The next five fields in order are dimensionless separation, normalized field correlation, matching visibility, opposite visibility and smaller eigenvalue of the correlation matrix.

At row 0 the opposite pair retains all contrast. At row 8, half a wavelength, the correlation is about $-0.42961$. The matching pair now retains 0.45351 compared with 0.13781 for the opposite pair. A value near $-2\times10^{-16}$ in the final column at the origin is roundoff around zero.

## Run this example alone

Start in this example's directory. Each implementation calculates only E21 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [tidal_distance.m](code/matlab/tidal_distance.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); tidal_distance"
```

In a new, clean Maple session use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/tidal-distance -DCMAKE_C_COMPILER=clang
cmake --build /tmp/tidal-distance
ctest --test-dir /tmp/tidal-distance --output-on-failure
/tmp/tidal-distance/distance
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/distance.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-distance
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-distance draw.tex
```

See [graduate sections 11](../../docs/tidal/tidal-technical.md), [student section 7](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
