# 09 / WolframScript / Which points lie on the physical trapping boundary?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/09-trapping-tube/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/09/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/09/wolfram"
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
PASS E09 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time < pi before interpreting the metric.

Differentiate the crossing time with respect to shell angle. Compare its squared slope with the squared radial scale to determine the causal character.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 26,28
```

The table has 33 rows without a header. Column 1 is 9, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
9,26,1.2762720155208536,3.2409535072084257,-9.099668777567619,13.166144763278194,90.54339606615883
9,28,1.3744467859455345,2.2671250627383306,-10.656931892498642,13.621268983114454,71.96877134900117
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
