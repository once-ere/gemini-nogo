# 10 / C17 / Does a Wilson link preserve ordinary chirality?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/10-wilson-graph/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/10/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/10/c"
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
"$out/wilson" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable wilson then produces 32 data rows.

A successful comparison starts with

```text
PASS E10 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and odd k turns it on.

Integrate the radial scale along the edge. The kinetic part anticommutes with the chirality matrix while the Wilson part contributes a defect of 2r/d.

Display the two cases explained below in Bash.

```bash
sed -n '1p;2p' "$out/c.csv"
```

The table has 32 rows without a header. Column 1 is 10, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
10,0,0.04908738521234052,0,0.09864766071004233,10.13708782146722,0
10,1,0.04908738521234052,1,0.09864766071004233,14.33600708008607,20.27417564293443
```

| Column | Quantity | k = 0 | k = 1 | Meaning |
|---|---|---:|---:|---|
| 3 | Angle x | 0.0490873852 | 0.0490873852 | Endpoint of the radial edge, in radians. |
| 4 | Coefficient r | 0 | 1 | Switch for the scalar Wilson contribution. |
| 5 | Distance d | 0.0986476607 | 0.0986476607 | Proper length along the edge in units of L. |
| 6 | Link norm | 10.1370878 | 14.3360071 | Frobenius norm of the matrix joining the endpoints. |
| 7 | Chiral defect | 0 | 20.2741756 | Frobenius norm of the anticommutator with gamma five. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 and k=1 the length is unchanged. The last column goes from zero to about 20.2742 when the Wilson coefficient becomes one. This tests one edge at a time and makes no claim about the entire spectrum.

![Verified figure for example 10](../../../../docs/mach/figures/wilson.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
