# 10 / WolframScript / Does a Wilson link preserve ordinary chirality?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/10-wilson-graph/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/10/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/10/wolfram"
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

The console ends with 32 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E10 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Pair rows at the same angle x=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and odd k turns it on.

Integrate the radial scale along the edge. The kinetic part anticommutes with the chirality matrix while the Wilson part contributes a defect of 2r/d.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 0,1
```

The table has 32 rows without a header. Column 1 is 10, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
10,0,0.04908738521234052,0.,0.09864766071004234,10.137087821467214,0.
10,1,0.04908738521234052,1.,0.09864766071004234,14.336007080086064,20.274175642934427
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
