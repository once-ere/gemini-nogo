# E8. Both light fronts on a sphere

Launch two spherical light fronts in opposite directions. Record their instantaneous fractional rates of area change.

![Both light fronts on a sphere](../../docs/mach/figures/trapped.png)

## Inputs and results

Set $L=1$ and $s=2$. Use $\cos\chi=1/5$ and local phase $\eta=(k-13)\arcsin(1/5)/5$ for $k=0,\ldots,26$. The time is $t=2.92(\eta+\sin\eta)$, in the common regular interval. Outward means away from the center of this cap.

Each headerless [results table](results/) contains 27 rows. The first two columns are the example number 8 and the zero-based case index $k$. The other fields in order are phase $\eta$, dust time $t$, radius $R$, outward expansion and inward expansion.

Index 23 is exactly marginal in the analytic model. Its outward rate may round to a tiny number. At 24 both rates are negative. At 2 both are positive. Reversing time switches the signs and exchanges the rates.

## Run this example alone

Start in this example's directory. Each implementation calculates only E8 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [mach_trapped.m](code/matlab/mach_trapped.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); mach_trapped"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/mach-trapped -DCMAKE_C_COMPILER=clang
cmake --build /tmp/mach-trapped
ctest --test-dir /tmp/mach-trapped --output-on-failure
/tmp/mach-trapped/trapped
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 8](../../docs/mach/mach-technical.md) and [student pages 5](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
