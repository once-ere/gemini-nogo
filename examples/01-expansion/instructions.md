# 01 / When does the universe stop growing?

[All six guides in one PDF](instructions.pdf) · [Scientific notes](README.md)

A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into 64 steps, including both limiting endpoints.

The scale factor converts conformal intervals to proper time. Its integral gives the age and its derivative changes sign at maximum size.

## Choose a program

Each guide starts at the project root. If your terminal is already beside the program, skip the first change of directory. Run only the steps for your chosen language. Each one independently produces the same physical quantities.

**Python** · [Steps](code/python/instructions.md) · [Printable PDF](code/python/instructions.pdf) · [Source](code/python/main.py) · [Expected output](results/python.csv)

**Rust** · [Steps](code/rust/instructions.md) · [Printable PDF](code/rust/instructions.pdf) · [Source](code/rust/src/main.rs) · [Expected output](results/rust.csv)

**C17** · [Steps](code/c/instructions.md) · [Printable PDF](code/c/instructions.pdf) · [Source](code/c/main.c) · [Expected output](results/c.csv)

**WolframScript** · [Steps](code/wolfram/instructions.md) · [Printable PDF](code/wolfram/instructions.pdf) · [Source](code/wolfram/main.wls) · [Expected output](results/wolfram.csv)

**Maple** · [Steps](code/maple/instructions.md) · [Printable PDF](code/maple/instructions.pdf) · [Source](code/maple/main.mpl) · [Expected output](results/maple.csv)

**MATLAB** · [Steps](code/matlab/instructions.md) · [Printable PDF](code/matlab/instructions.pdf) · [Source](code/matlab/echo_history.m) · [Expected output](results/matlab.csv)

## Result to check

At k=32 the size reaches 8 and the derivative vanishes. At k=64 the size tends to zero after 21.2858 proper time units. Both singular endpoints are limits. A tiny final residual tests the expansion constraint.

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.
