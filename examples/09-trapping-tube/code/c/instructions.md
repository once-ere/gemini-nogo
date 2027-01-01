# 09 / C17 / Which points lie on the physical trapping boundary?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/09-trapping-tube/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/09/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/09/c"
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
"$out/tube" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable tube then produces 33 data rows.

A successful comparison starts with

```text
PASS E09 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time < pi before interpreting the metric.

Differentiate the crossing time with respect to shell angle. Compare its squared slope with the squared radial scale to determine the causal character.

Display the two cases explained below in Bash.

```bash
sed -n '27p;29p' "$out/c.csv"
```

The table has 33 rows without a header. Column 1 is 9, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
9,26,1.276272015520854,3.240953507208426,-9.099668777567622,13.1661447632782,90.54339606615888
9,28,1.374446785945534,2.267125062738331,-10.65693189249864,13.62126898311445,71.96877134900114
```

| Column | Quantity | k = 26 | k = 28 | Meaning |
|---|---|---:|---:|---|
| 3 | Angle x | 1.27627202 | 1.37444679 | Material angle from center toward equator, in radians. |
| 4 | Time | 3.24095351 | 2.26712506 | Formal time when the outgoing expansion vanishes. |
| 5 | Slope | -9.09966878 | -10.6569319 | Derivative of crossing time with respect to angle. |
| 6 | Radial scale | 13.1661448 | 13.621269 | Proper radial length per angular step at the crossing. |
| 7 | Difference | 90.5433961 | 71.9687713 | Radial scale squared minus slope squared. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=26 the time exceeds pi, excluding the point. At k=28 the time is about 2.267 and the last column is positive. The physical boundary is spacelike there. Only k=27 through 31 are inside the window.

![Verified figure for example 09](../../../../docs/mach/figures/tube.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
