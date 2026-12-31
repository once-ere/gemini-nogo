# E9. The moving boundary of the trapped spheres

Find the point on every shell where the outward rate vanishes during contraction, and determine which part of that construction lies inside the model.

![The moving boundary of the trapped spheres](../../docs/mach/figures/tube.png)

## Inputs and results

Set $L=1$ and $s=2$. Use $\chi=k\pi/64$. The formal crossing time is $t_A=(1+2\sin^2\chi)(\pi-2\chi+\sin 2\chi)$. Keep only interior points with $0<t_A<\pi$. The first and last rows are limits. Bits of roundoff at the seam do not represent a physical sphere.

Each headerless [results table](results/) contains 33 rows. The first two columns are the example number 9 and the zero-based case index $k$. The other fields in order are material angle $\chi$, time $t_A$, slope $t_A'$, radial scale $X_A$ and $X_A^2-(t_A')^2$.

Only indices 27 through 31 sample the open physical tube. The last field is positive there, so its induced radial metric is negative in the chosen time-positive convention. The spacelike boundary separates the future trapped region on the larger-angle side. The graph uses bisection for the intersection with the time limit.

## Run this example alone

Start in this example's directory. Each implementation calculates only E9 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [mach_tube.m](code/matlab/mach_tube.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); mach_tube"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/mach-tube -DCMAKE_C_COMPILER=clang
cmake --build /tmp/mach-tube
ctest --test-dir /tmp/mach-tube --output-on-failure
/tmp/mach-tube/tube
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 8–9](../../docs/mach/mach-technical.md) and [student pages 6](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
