# 12 / C17 / Which pair of fermions keeps its interference?

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/12-pairs/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/12/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/12/c"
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
"$out/pairs" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable pairs then produces 33 data rows.

A successful comparison starts with

```text
PASS E12 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one fermion in each of two packets.

A shared disturbance responds to the squared difference in total charge. Opposite arrangements have equal totals, while matching alternatives differ by two.

Display the two cases explained below in Bash.

```bash
sed -n '1p;9p' "$out/c.csv"
```

The table has 33 rows without a header. Column 1 is 12, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
12,0,0,1,1,1,0.5
12,8,0.25,0.1353352832366127,1,0.3678794411714423,0.06766764161830635
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 0.25 | Elapsed scalar clock reading. |
| 4 | Matching | 1 | 0.135335283 | Contrast between two positive and two negative charges. |
| 5 | Opposite | 1 | 1 | Contrast between opposite orderings of unlike charges. |
| 6 | Independent | 1 | 0.367879441 | Contrast if each packet feels separate phase noise. |
| 7 | Negativity | 0.5 | 0.0676676416 | Entanglement measure for the matching two-qubit state. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the matching pair retains about 0.13534. Opposite arrangements keep unit visibility. Independent disturbances leave 0.36788. The matching pair's negativity is half its remaining contrast.

![Verified figure for example 12](../../../../docs/clock/figures/pairs.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
