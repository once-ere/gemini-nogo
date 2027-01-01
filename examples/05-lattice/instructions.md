# 05 / Why does a lattice give extra zero modes?

[All six guides in one PDF](instructions.pdf) · [Scientific notes](README.md)

Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a flat Euclidean momentum direction.

The sine vanishes at both ends of each direction. The Wilson term adds two units of mass for each pi component, lifting every corner except the origin.

## Choose a program

Each guide starts at the project root. If your terminal is already beside the program, skip the first change of directory. Run only the steps for your chosen language. Each one independently produces the same physical quantities.

**Python** · [Steps](code/python/instructions.md) · [Printable PDF](code/python/instructions.pdf) · [Source](code/python/main.py) · [Expected output](results/python.csv)

**Rust** · [Steps](code/rust/instructions.md) · [Printable PDF](code/rust/instructions.pdf) · [Source](code/rust/src/main.rs) · [Expected output](results/rust.csv)

**C17** · [Steps](code/c/instructions.md) · [Printable PDF](code/c/instructions.pdf) · [Source](code/c/main.c) · [Expected output](results/c.csv)

**WolframScript** · [Steps](code/wolfram/instructions.md) · [Printable PDF](code/wolfram/instructions.pdf) · [Source](code/wolfram/main.wls) · [Expected output](results/wolfram.csv)

**Maple** · [Steps](code/maple/instructions.md) · [Printable PDF](code/maple/instructions.pdf) · [Source](code/maple/main.mpl) · [Expected output](results/maple.csv)

**MATLAB** · [Steps](code/matlab/instructions.md) · [Printable PDF](code/matlab/instructions.pdf) · [Source](code/matlab/echo_corners.m) · [Expected output](results/matlab.csv)

## Result to check

At k=0 the last column vanishes. At k=15 the kinetic norm still rounds to zero but the Wilson mass is 8, so the final value is 64. Check all 16 rows to find exactly one surviving zero.

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.
