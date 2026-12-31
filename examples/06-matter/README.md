# E6. Reconstruction from tagged dust

Find the maximum radius of each layer from the mass of its particles. This exercise uses a single cap of the spatial geometry.

![Reconstruction from tagged dust](../../docs/mach/figures/matter.png)

## Inputs and results

Set $L=1$ and $s=2$. Use $u=k/16$ for $k=0,\ldots,16$, with $S=1+2u$ and $u=\sin^2\chi$. The count per material angle is $w=u(3+10u)$. The gravitational mass in length units is the integral of $w\cos\chi$ over angle from the center.

Each headerless [results table](results/) contains 17 rows. The first two columns are the example number 6 and the zero-based case index $k$. The other fields in order are blue fraction $u$, count $w$, mass $m$, radius $R_0$ and radial scale $X_0$.

At index 8 the two length functions have values $2\sqrt{2}$ and 8. At index 16 the radial derivative of $R_0$ vanishes. The regular limiting scale is 14. The independent check uses the second derivative there.

## Run this example alone

Start in this example's directory. Each implementation calculates only E6 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [mach_matter.m](code/matlab/mach_matter.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); mach_matter"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/mach-matter -DCMAKE_C_COMPILER=clang
cmake --build /tmp/mach-matter
ctest --test-dir /tmp/mach-matter --output-on-failure
/tmp/mach-matter/matter
```

## Figures and derivation

Run `python code/python/plot.py` to rebuild [the vector drawing source](figures/) from the [Python table](results/python.csv). Run `pdflatex -no-shell-escape draw.tex` inside `figures` to see the drawing. The [publication script](../../tools/mach/publish.py) also produces the PNGs and embeds TikZ in both books.

See [graduate pages 2–5](../../docs/mach/mach-technical.md) and [student pages 2–3](../../docs/mach/mach-guide.md). The [validation report](../mach-comparison.txt) compares all six outputs to a separate reference calculation.
