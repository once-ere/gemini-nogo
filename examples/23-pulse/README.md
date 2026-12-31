# 23. An increasingly accurate continuum detector

Tune a smooth pulse to read a source through an entire band of modes.

![An increasingly accurate continuum detector](../../docs/tidal/figures/pulse.png)

## Inputs and interpretation

Set $T=1/2+k/4$, use a common Gaussian control of width $T$ and take $J(\omega)=\omega^5e^{-\omega^2}$. Tune its peak so the bilinear phase is $\pi/4$. Both detectors share a response profile and the residual direct phase is set to zero.

Each [results table](results/) has 31 rows without a header. The first two fields are 23 and the zero-based index $k$. The next five fields in order are pulse width, calibrated amplitude, displacement exponent parameter d, probability of an incorrect label and mean radiated energy.

At row 30 the error is about $6.068\times10^{-5}$ and the energy about $2.501\times10^{-5}$ in model units. The graph has a logarithmic ordinate. A wider pulse can reduce both at fixed phase. The result assumes infinite Gaussian tails and perfect calibration. The verifier averages the complex conditional amplitudes at three widths.

## Run this example alone

Start in this example's directory. Each implementation calculates only E23 and needs no other example. Python, C and Rust print CSV to standard output. The three mathematics environments write their own CSV in the working directory. Use a separate working directory for scratch runs if you want to keep the example folder clean.

| Language | Entry point | Recorded run |
|---|---|---|
| Python | [main.py](code/python/main.py) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [CSV](results/maple.csv) |
| MATLAB | [tidal_pulse.m](code/matlab/tidal_pulse.m) | [CSV](results/matlab.csv) |

Run the following commands individually in a shell with the corresponding tools on the search path.

```sh
python code/python/main.py
cargo test --locked --offline --manifest-path code/rust/Cargo.toml
cargo run --release --locked --offline --manifest-path code/rust/Cargo.toml
wolframscript -file code/wolfram/main.wls
cmaple -q code/maple/main.mpl
matlab -batch "addpath('code/matlab'); tidal_pulse"
```

In a new, clean Maple session use `read "code/maple/main.mpl":` after setting the current directory to this example. For Ubuntu on WSL2 use the following commands with Clang on the search path.

```sh
cmake -S code/c -B /tmp/tidal-pulse -DCMAKE_C_COMPILER=clang
cmake --build /tmp/tidal-pulse
ctest --test-dir /tmp/tidal-pulse --output-on-failure
/tmp/tidal-pulse/pulse
```

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/pulse.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-pulse
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-pulse draw.tex
```

See [graduate sections 14–17](../../docs/tidal/tidal-technical.md), [student sections 9–10](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
