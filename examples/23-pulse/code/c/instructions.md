# 23 / C17 / Can slower pulses reduce both errors and radiation?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/23-pulse/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/23/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/23/c"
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
"$out/pulse" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable pulse then produces 31 data rows.

A successful comparison starts with

```text
PASS E23 | 31 rows | 155 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit spectral strength and zero residual direct phase.

Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining field displacement sets both the readout error and radiated energy.

Display the two cases explained below in Bash.

```bash
sed -n '7p;31p' "$out/c.csv"
```

The table has 31 rows without a header. Column 1 is 23, the example ID. Column 2 is k, the zero-based sample number from 0 to 30. These two complete lines come from the recorded run.

```csv
23,6,2,0.3894855955310974,0.01525044977470773,0.02958922642822923,0.04533189291965144
23,30,8,0.203571782264305,3.034065376641613e-05,6.067762546070518e-05,2.501349976312048e-05
```

| Column | Quantity | k = 6 | k = 30 | Meaning |
|---|---|---:|---:|---|
| 3 | Width T | 2 | 8 | Pulse width in inverse form-factor frequency units. |
| 4 | Amplitude | 0.389485596 | 0.203571782 | Peak control strength needed for the target angle. |
| 5 | Noise d | 0.0152504498 | 3.03406538e-05 | Displacement parameter controlling coherence loss. |
| 6 | Error chance | 0.0295892264 | 6.06776255e-05 | Probability of the wrong label for a source eigenstate. |
| 7 | Energy | 0.0453318929 | 2.50134998e-05 | Mean radiated energy in form-factor units. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=6 the wrong-label chance is about 2.96 percent. At k=30 it is about 0.00607 percent, or 61 per million. This assumes perfect calibration and an ideal Gaussian with infinite tails.

![Verified figure for example 23](../../../../docs/tidal/figures/pulse.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
