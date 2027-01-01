# 07 / C17 / Can matter stretch radially while its volume shrinks?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/07-attraction/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/07/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/07/c"
llvm="$PWD/../../../../build/llvm/runtime/usr"
cc=clang
if [ -x "$llvm/lib/llvm-20/bin/clang" ]; then
  cc="$llvm/lib/llvm-20/bin/clang"
  export LD_LIBRARY_PATH="$llvm/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}"
fi
```

## 3. Build, test and run

Use a separate build tree so CMake leaves the sources untouched.

```bash
cmake -S . -B "$out" -DCMAKE_C_COMPILER="$cc" -DCMAKE_BUILD_TYPE=Release
cmake --build "$out"
ctest --test-dir "$out" --output-on-failure
"$out/tides" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable tides then produces 17 data rows.

A successful comparison starts with

```text
PASS E07 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response per unit separation.

The two angular directions have equal negative tides. Their sum with the radial tide must equal minus the scaled density.

Display the two cases explained below in Bash.

```bash
sed -n '9p;17p' "$out/c.csv"
```

The table has 17 rows without a header. Column 1 is 7, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
7,8,0.5,-0.03125,0,0.0625,0.005208333333333334
7,16,1,-0.01388888888888889,0.001984126984126984,0.02579365079365079,0.001343747375493407
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Fraction u | 0.5 | 1 | Dust tag fraction used to locate the shell. |
| 4 | Angular tide | -0.03125 | -0.0138888889 | Relative acceleration along either tangent direction. |
| 5 | Radial tide | 0 | 0.00198412698 | Relative acceleration along a radius. Positive means stretching. |
| 6 | Scaled density | 0.0625 | 0.0257936508 | Local density multiplied by 4 pi G. |
| 7 | Weyl square | 0.00520833333 | 0.00134374738 | Squared Weyl curvature in inverse fourth powers of L. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the radial tide crosses zero. At k=16 it is positive, about 0.001984. Adding twice the angular tide gives about -0.025794, so radial stretching coexists with net focusing.

![Verified figure for example 07](../../../../docs/mach/figures/tides.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
