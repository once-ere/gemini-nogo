# 22 / WolframScript / What changes when we include faster waves?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/22-cutoff/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/22/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/22/wolfram"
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
PASS E22 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Set cutoff y=k/4, spectral strength 1/pi, Gaussian width one and response frequency one. Take the long-duration limit for sudden switching.

The raw response includes powers five, three and one of the cutoff. Removing those terms isolates a finite remainder. Loss of visibility is a separate calculation.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 22, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
22,16,4.,186.14084900299864,-1.3258176636680326,20.371832715762604,0.9999836823996657
22,32,8.,6389.486892001085,-1.446441332248135,325.94932345220167,1.
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Cutoff | 4 | 8 | Maximum included frequency in model units. |
| 4 | Raw response | 186.140849 | 6389.48689 | Response before subtraction, divided by twice the spectral strength. |
| 5 | Remainder | -1.32581766 | -1.44644133 | Response after removing three local terms, equal to -atan(y). |
| 6 | Sudden loss | 20.3718327 | 325.949323 | Visibility exponent for abrupt switching. |
| 7 | Smooth loss | 0.999983682 | 1 | Visibility exponent for a Gaussian pulse. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

From k=16 to k=32 the cutoff doubles. The sudden exponent grows by a factor of 16 and the smooth exponent approaches one. An exponent of one means about 37 percent contrast remains.

![Verified figure for example 22](../../../../docs/tidal/figures/cutoff.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
