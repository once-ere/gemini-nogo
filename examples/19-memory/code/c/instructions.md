# 19 / C17 / Can an interference pattern partly return?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/19-memory/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/19/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/19/c"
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
"$out/memory" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable memory then produces 41 data rows.

A successful comparison starts with

```text
PASS E19 | 41 rows | 205 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and normalize the late contrast to one half.

The field spectrum fixes a time-dependent loss exponent. A negative slope of this exponent lets the contrast rise even when the spectrum is positive.

Display the two cases explained below in Bash.

```bash
sed -n '9p;17p' "$out/c.csv"
```

The table has 41 rows without a header. Column 1 is 19, the example ID. Column 2 is k, the zero-based sample number from 0 to 40. These two complete lines come from the recorded run.

```csv
19,8,0.8,0.9260248388417667,0.3961252464410399,-0.185168381607216,0.5743491774985174
19,16,1.6,0.7268352613494087,0.4834365219418287,-0.1089733938850792,0.3298769776932235
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 0.8 | 1.6 | Elapsed time in inverse frequency units. |
| 4 | Exponent | 0.926024839 | 0.726835261 | Loss exponent chi for the continuum of modes. |
| 5 | Visibility | 0.396125246 | 0.483436522 | Contrast remaining, equal to exp(-chi). |
| 6 | Slope | -0.185168382 | -0.108973394 | Derivative of chi with respect to elapsed time. |
| 7 | Constant rate | 0.574349177 | 0.329876978 | Comparison contrast that halves in each time unit. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the field model retains 0.39613. At k=16 it retains 0.48344. The constant-rate comparison keeps falling. The sign in the slope column explains the recovery without requiring negative probabilities.

![Verified figure for example 19](../../../../docs/tidal/figures/memory.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
