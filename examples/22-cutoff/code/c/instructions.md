# 22 / C17 / What changes when we include faster waves?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/22-cutoff/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/22/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/22/c"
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
"$out/cutoff" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable cutoff then produces 33 data rows.

A successful comparison starts with

```text
PASS E22 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency one. Take the long-duration limit for sudden switching.

The raw response includes powers five, three and one of the cutoff. Removing those terms isolates a finite remainder. Loss of visibility is a separate calculation.

Display the two cases explained below in Bash.

```bash
sed -n '17p;33p' "$out/c.csv"
```

The table has 33 rows without a header. Column 1 is 22, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
22,16,4,186.1408490029986,-1.325817663668033,20.3718327157626,0.9999836823996657
22,32,8,6389.486892001085,-1.446441332248135,325.9493234522017,1
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Cutoff | 4 | 8 | Maximum included frequency in model units. |
| 4 | Raw response | 186.140849 | 6389.48689 | Response before subtraction, divided by twice the spectral strength. |
| 5 | Remainder | -1.32581766 | -1.44644133 | Response after removing three local terms, equal to -atan(y). |
| 6 | Sudden loss | 20.3718327 | 325.949323 | Visibility exponent for abrupt switching. |
| 7 | Smooth loss | 0.999983682 | 1 | Visibility exponent for a Gaussian pulse. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

From k=16 to k=32 the cutoff doubles. The sudden exponent grows by a factor of 16 and the smooth exponent approaches one. An exponent of one means about 37 percent contrast remains.

![Verified figure for example 22](../../../../docs/tidal/figures/cutoff.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
