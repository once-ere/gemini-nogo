# 07 / WolframScript / Can matter stretch radially while its volume shrinks?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/07-attraction/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/07/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/07/wolfram"
New-Item -ItemType Directory -Force $out | Out-Null
$ws = "C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe"
$src = (Resolve-Path ./main.wls).Path
Push-Location $out
try {
  & $ws -file $src
  if ($LASTEXITCODE -ne 0) { throw "WolframScript failed" }
} finally { Pop-Location }
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/wolfram.csv "$out/wolfram.csv"
```

The console ends with 17 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E07 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response per unit separation.

The two angular directions have equal negative tides. Their sum with the radial tide must equal minus the scaled density.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 8,16
```

The table has 17 rows without a header. Column 1 is 7, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
7,8,0.5,-0.03125,0.,0.0625,0.005208333333333333
7,16,1.,-0.013888888888888888,0.001984126984126984,0.025793650793650792,0.0013437473754934072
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
