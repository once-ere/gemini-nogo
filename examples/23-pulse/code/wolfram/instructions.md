# 23 / WolframScript / Can slower pulses reduce both errors and radiation?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/23-pulse/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/23/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/23/wolfram"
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

The console ends with 31 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E23 | 31 rows | 155 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit spectral strength and zero residual direct phase.

Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining field displacement sets both the readout error and radiated energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 6,30
```

The table has 31 rows without a header. Column 1 is 23, the example ID. Column 2 is k, the zero-based sample number from 0 to 30. These two complete lines come from the recorded run.

```csv
23,6,2.,0.3894855955310974,0.015250449774707735,0.02958922642822923,0.04533189291965145
23,30,8.,0.20357178226430506,0.000030340653766416143,0.0000606776254607052,0.000025013499763120498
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
