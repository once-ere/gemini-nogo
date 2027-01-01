# 08 / WolframScript / When are both future light fronts shrinking?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/08-trapped-spheres/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/08/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/08/wolfram"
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

The console ends with 27 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E08 | 27 rows | 135 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the moment of rest.

The null expansions compare the shell speed with opposite light directions. Classify a future trapped sphere only when both rates are negative.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 23,24
```

The table has 27 rows without a header. Column 1 is 8, the example ID. Column 2 is k, the zero-based sample number from 0 to 26. These two complete lines come from the recorded run.

```csv
8,23,0.4027158415806616,2.3203318652438325,5.4931277175758435,0.,-0.14563651914378675
8,24,0.44298742573872774,2.545153364334035,5.4458500989915875,-0.00757957881657704,-0.15448042725310243
```

| Column | Quantity | k = 23 | k = 24 | Meaning |
|---|---|---:|---:|---|
| 3 | Phase | 0.402715842 | 0.442987426 | Shell phase in radians, zero at maximum size. |
| 4 | Time | 2.32033187 | 2.54515336 | Proper dust time measured from that maximum. |
| 5 | Radius | 5.49312772 | 5.4458501 | Areal radius of the chosen sphere. |
| 6 | Outward rate | 0 | -0.00757957882 | Fractional area change along the outgoing future light front. |
| 7 | Inward rate | -0.145636519 | -0.154480427 | Fractional area change along the ingoing future light front. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=23 the outward expansion is analytically zero and the inward one is negative. This is a marginal sphere. At k=24 both are negative. A sign on a rounding error at k=23 cannot establish trapping.

![Verified figure for example 08](../../../../docs/mach/figures/trapped.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
