# 17 / C17 / What information remains after the wave returns?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/17-mode/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/17/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/17/c"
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
"$out/mode" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable mode then produces 33 data rows.

A successful comparison starts with

```text
PASS E17 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample oscillator time t=k pi/16.

Only one of the two equal pointer branches drives the mode. Its occupation contributes with weight one half. A phase difference survives the closed orbit.

Display the two cases explained below in Bash.

```bash
sed -n '17p;33p' "$out/c.csv"
```

The table has 33 rows without a header. Column 1 is 17, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
17,16,3.141592653589793,0.5,-0.5,0.6065306597126334,0.4288819424803534
17,32,6.283185307179586,7.498798913309288e-33,0,1,1
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3.14159265 | 6.28318531 | Oscillator phase in radians. |
| 4 | Occupation | 0.5 | 7.49879891e-33 | Mean number of field excitations across the two branches. |
| 5 | Interaction | -0.5 | 0 | Mean coupling energy in oscillator units. |
| 6 | Overlap | 0.60653066 | 1 | Magnitude of the overlap of the two possible field states. |
| 7 | Signal | 0.428881942 | 1 | Mean pointer reading along the negative Y direction. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mode carries 0.5 energy units and the interaction carries -0.5. At k=32 the field returns to vacuum while the pointer signal reaches one. A near-zero occupation at that row is expected.

![Verified figure for example 17](../../../../docs/tidal/figures/mode.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
