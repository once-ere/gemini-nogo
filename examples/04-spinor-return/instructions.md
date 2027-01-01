# 04 / How much of the spinor moves into its second component?

[All six guides in one PDF](instructions.pdf) · [Scientific notes](README.md)

Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to (0,+1), (0,-1), (2,+1) and (2,-1).

Evolve the first basis vector for pi conformal units. Squaring the magnitude of the lower amplitude gives the transfer weight.

## Choose a program

Each guide starts at the project root. If your terminal is already beside the program, skip the first change of directory. Run only the steps for your chosen language. Each one independently produces the same physical quantities.

**Python** · [Steps](code/python/instructions.md) · [Printable PDF](code/python/instructions.pdf) · [Source](code/python/main.py) · [Expected output](results/python.csv)

**Rust** · [Steps](code/rust/instructions.md) · [Printable PDF](code/rust/instructions.pdf) · [Source](code/rust/src/main.rs) · [Expected output](results/rust.csv)

**C17** · [Steps](code/c/instructions.md) · [Printable PDF](code/c/instructions.pdf) · [Source](code/c/main.c) · [Expected output](results/c.csv)

**WolframScript** · [Steps](code/wolfram/instructions.md) · [Printable PDF](code/wolfram/instructions.pdf) · [Source](code/wolfram/main.wls) · [Expected output](results/wolfram.csv)

**Maple** · [Steps](code/maple/instructions.md) · [Printable PDF](code/maple/instructions.pdf) · [Source](code/maple/main.mpl) · [Expected output](results/maple.csv)

**MATLAB** · [Steps](code/matlab/instructions.md) · [Printable PDF](code/matlab/instructions.pdf) · [Source](code/matlab/echo_transfer.m) · [Expected output](results/matlab.csv)

## Result to check

At k=0 the massless spinor transfers completely. At k=16 the amplitudes have magnitudes 0.8 and 0.6. Squaring and adding gives one. The second component carries 0.36 of the weight in this basis.

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.
