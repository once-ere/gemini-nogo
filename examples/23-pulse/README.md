# 23. An increasingly accurate continuum detector

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Tune a smooth pulse to read a source through an entire band of modes.

![An increasingly accurate continuum detector](../../docs/tidal/figures/pulse.png)

## Inputs and interpretation

Set $T=1/2+k/4$, use a common Gaussian control of width $T$ and take $J(\omega)=\omega^5e^{-\omega^2}$. Tune its peak so the bilinear phase is $\pi/4$. Both detectors share a response profile and the residual direct phase is set to zero.

Each [results table](results/) has 31 rows without a header. The first two fields are 23 and the zero-based index $k$. The next five fields in order are pulse width, calibrated amplitude, displacement exponent parameter d, probability of an incorrect label and mean radiated energy.

At row 30 the error is about $6.068\times10^{-5}$ and the energy about $2.501\times10^{-5}$ in model units. The graph has a logarithmic ordinate. A wider pulse can reduce both at fixed phase. The result assumes infinite Gaussian tails and perfect calibration. The verifier averages the complex conditional amplitudes at three widths.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_pulse.m](code/matlab/tidal_pulse.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates both [the vector drawing](figures/pulse.tikz) and [its LaTeX wrapper](figures/draw.tex).

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-pulse
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-pulse draw.tex
```

See [graduate sections 14–17](../../docs/tidal/tidal-technical.md), [student sections 9–10](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
