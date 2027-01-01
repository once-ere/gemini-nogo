# 16 / WolframScript / How much interference survives unlimited expansion?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/16-visibility/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/16/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/16/wolfram"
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

The console ends with 33 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E16 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Step through inverse scale z=1-k/32 with clock parameter 0.6. Repeat the integral for radiation strengths 0.16, 0.64 and 2.56.

Integrate from z to one so the infinite future becomes a regular endpoint at zero. Exponentiating minus twice the clock interval gives the remaining contrast.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 0,32
```

The table has 33 rows without a header. Column 1 is 16, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
16,0,1.,0.,1.,1.,1.
16,32,0.,0.6931458622163147,0.09167325100934322,0.2500006591726843,0.48025189474822144
```

| Column | Quantity | k = 0 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Inverse scale | 1 | 0 | Reciprocal of the scale factor, decreasing from one to zero. |
| 4 | Clock interval | 0 | 0.693145862 | Integrated scalar time for radiation strength 0.64. |
| 5 | Low radiation | 1 | 0.091673251 | Visibility with strength 0.16. |
| 6 | Central case | 1 | 0.250000659 | Visibility with strength 0.64. |
| 7 | High radiation | 1 | 0.480251895 | Visibility with strength 2.56. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 each visibility is one. At k=32 the central clock interval tends to 0.693146 and its contrast tends to 0.250001. This row represents the limit at infinite proper time.

![Verified figure for example 16](../../../../docs/clock/figures/visibility.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
