# E10. Wilson term on an actual radial edge

Measure exactly which chiral symmetry is lost when a Wilson term is introduced on a geodesic link.

![Wilson term on an actual radial edge](../../docs/mach/figures/wilson.png)

## Inputs and results

Set $L=1$ and $s=2$. For each $j=1,\ldots,16$ take a radial edge from the center to $\chi=j\pi/64$ at rest. Alternate $r=0,1$. Its length is $d=8\chi-3\sin(2\chi)$. In a parallel frame the link is $D=(\gamma_n-rI)/(2d)$. The Frobenius norm is the square root of the sum of squared moduli of matrix entries.

Each headerless [results table](results/) contains 32 rows. The first two columns are the example number 10 and the zero-based case index $k$. The other fields in order are angle $\chi$, Wilson parameter $r$, proper length $d$, norm of the link and norm of its anticommutator with $\gamma_5$.

The norms are $\sqrt{1+r^2}/d$ and $2r/d$. For the first length the defect goes from zero to 20.27418. Each edge is a separate test, without a claim that this graph approximates a continuum spectrum. Exact chirality at zero Wilson coefficient alone says nothing about doubling.

## Run this example alone

Start in this example's directory. Each implementation calculates only E10 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [mach_wilson.m](code/matlab/mach_wilson.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); mach_wilson"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/mach-wilson -DCMAKE_C_COMPILER=clang
cmake --build /tmp/mach-wilson
ctest --test-dir /tmp/mach-wilson --output-on-failure
/tmp/mach-wilson/wilson
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 10 and 13](../../docs/mach/mach-technical.md) and [student pages 7–9](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
