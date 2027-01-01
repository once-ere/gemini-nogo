# 13 / C17 / Where does the energy balance fail?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/13-energy/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/13/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/13/c"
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
"$out/energy" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable energy then produces 25 data rows.

A successful comparison starts with

```text
PASS E13 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and mixing strengths zero and 0.25.

The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to it, so its mean energy falls without a compensating source.

Display the two cases explained below in Bash.

```bash
sed -n '1p;17p' "$out/c.csv"
```

The table has 25 rows without a header. Column 1 is 13, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
13,0,0,2,2.25,-0.5,0
13,16,1,2,2.033833820809153,-0.06766764161830635,0.2161661791908469
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 1 | Elapsed scalar clock reading. |
| 4 | Control | 2 | 2 | Mean energy without mixing. |
| 5 | Mixed energy | 2.25 | 2.03383382 | Mean energy including flavor mixing. |
| 6 | Rate | -0.5 | -0.0676676416 | Change of mixed energy per unit clock reading. |
| 7 | Deficit | 0 | 0.216166179 | Initial mixed energy minus current mixed energy. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mixed energy is about 2.03383. Subtract it from the initial 2.25 to recover a deficit of 0.21617. The nonzero deficit is the expected outcome of this deliberately incompatible model.

![Verified figure for example 13](../../../../docs/clock/figures/energy.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
