# 22. Short-distance sensitivity

Compare short-distance sensitivity of the response and of the lost contrast.

![Short-distance sensitivity](../../docs/tidal/figures/cutoff.png)

## Inputs and interpretation

Let $\Lambda=k/4$ and extrapolate the point quadrupole to $J(\omega)=\omega^5/\pi$ below that cutoff. Set the positive Euclidean frequency and Gaussian width to one. For abrupt switching take the long-duration limit at fixed cutoff first.

Each [results table](results/) has 33 rows without a header. The first two fields are 22 and the zero-based index $k$. The next five fields in order are cutoff, raw response divided by twice the spectral coefficient, that response after three polynomial subtractions, abrupt loss exponent and smooth loss exponent.

At row 32 the second response is $-\arctan 8$. It approaches $-\pi/2$ as the cutoff rises. The sudden exponent exceeds 325 and the smooth exponent approaches one. The figure uses different vertical scales. The subtractions leave undetermined finite local terms.

## Run this example alone

Start in this example's directory. Each implementation calculates only E22 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [tidal_cutoff.m](code/matlab/tidal_cutoff.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); tidal_cutoff"
```

In a new, clean Maple session use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/tidal-cutoff -DCMAKE_C_COMPILER=clang
cmake --build /tmp/tidal-cutoff
ctest --test-dir /tmp/tidal-cutoff --output-on-failure
/tmp/tidal-cutoff/cutoff
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/cutoff.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-cutoff
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-cutoff draw.tex
```

See [graduate sections 12–13](../../docs/tidal/tidal-technical.md), [student section 8](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
