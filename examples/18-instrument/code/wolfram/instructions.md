# 18 / WolframScript / What does a sharper reading cost the source?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/18-instrument/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/18/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/18/wolfram"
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
PASS E18 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Set source coupling to 1/4 and pointer coupling to k/128. The initial source probabilities are 0.8 and 0.2.

Weight the two likelihoods by the initial probabilities. Normalize the selected state by the chance of that reading. Ignoring the result instead averages both branches.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 18, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
18,16,0.125,0.7071067811865476,0.7121320343559643,0.9177418779992566,0.565685424949238
18,32,0.25,1.,0.8,1.,0.
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Coupling | 0.125 | 0.25 | Pointer coupling in oscillator units. |
| 4 | Strength | 0.707106781 | 1 | Difference between the two plus-reading likelihoods. |
| 5 | Plus chance | 0.712132034 | 0.8 | Probability that the record says plus. |
| 6 | Selected Z | 0.917741878 | 1 | Mean source Z given that the record says plus. |
| 7 | Average X | 0.565685425 | 0 | Mean source X with the record discarded. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 a plus reading has probability 0.71213 and leaves mean Z about 0.91774. At k=32 the readout is sharp. The unconditional X component vanishes. Divide X by 0.8 for the retained contrast fraction.

![Verified figure for example 18](../../../../docs/tidal/figures/instrument.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
