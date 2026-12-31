# E7. Attraction and radial stretching

Measure the relative acceleration of three perpendicular pairs of falling particles at maximum expansion.

![Attraction and radial stretching](../../docs/mach/figures/tides.png)

## Inputs and results

Set $L=1$ and $s=2$. Take $u=k/16$. Each angular acceleration per separation is $-b$ with $b=1/[8(1+2u)^2]$. The radial acceleration per separation is $2b-4\pi G\rho$. The final column is a scalar made from the Weyl part of spacetime curvature.

Each headerless [results table](results/) contains 17 rows. The first two columns are the example number 7 and the zero-based case index $k$. The other fields in order are blue fraction $u$, tangential tide, radial tide, $4\pi G\rho$ and $C_{abcd}C^{abcd}$.

The radial tide vanishes at index 8 and turns positive afterward. At index 16 it is $1/504$, while both angular values equal $-7/504$. Sum the three rates to get $-13/504$. The plotted rates are divided by $b$.

## Run this example alone

Start in this example's directory. Each implementation calculates only E7 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [mach_tides.m](code/matlab/mach_tides.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); mach_tides"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/mach-tides -DCMAKE_C_COMPILER=clang
cmake --build /tmp/mach-tides
ctest --test-dir /tmp/mach-tides --output-on-failure
/tmp/mach-tides/tides
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 6–7](../../docs/mach/mach-technical.md) and [student pages 4](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
