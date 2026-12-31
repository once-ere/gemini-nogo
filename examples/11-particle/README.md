# 11. One fermion and a phase scan

Predict a detector fringe as the scalar clock advances.

![One fermion and a phase scan](../../docs/clock/figures/particle.png)

## Inputs and interpretation

Use $u=k/20$, rate $\gamma=2$ and analyzer angle $\delta=2\pi u$. In the transported packet basis the flavor populations start equal. Dephasing multiplies the off-diagonal terms by $V=e^{-2u}$.

Every [results table](results/) contains 41 rows without a header. The first two fields are the example number 11 and the zero-based row index. The five other fields in order are clock interval, visibility, click probability, purity and smaller eigenvalue.

At index 10 the dial is half a turn from its initial setting. The probability is $(1-e^{-1})/2$, about 0.31606. The dashed limits on the graph are $(1\pm V)/2$. They bound the entire scan.

## Run this example alone

Start in this example's directory. Each implementation calculates only E11 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [clock_particle.m](code/matlab/clock_particle.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); clock_particle"
```

In a new Maple worksheet use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/clock-particle -DCMAKE_C_COMPILER=clang
cmake --build /tmp/clock-particle
ctest --test-dir /tmp/clock-particle --output-on-failure
/tmp/clock-particle/particle
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/particle.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
cd figures
pdflatex -no-shell-escape draw.tex
```

See [graduate sections 2–4](../../docs/clock/clock-technical.md), [student sections 2–3](../../docs/clock/clock-guide.md) and the [comparison record](../clock-comparison.txt).
