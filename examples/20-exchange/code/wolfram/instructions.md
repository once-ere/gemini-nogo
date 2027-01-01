# 20 / WolframScript / Where does the energy released by the source go?

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/20-exchange/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/20/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/20/wolfram"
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

The console ends with 25 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E20 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time to k/4. Keep field occupations 0 through 31.

A transition flips the matter state and changes occupation by one. Odd occupations carry ground-state probability. Adjacent amplitudes determine interaction energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 12,24
```

The table has 25 rows without a header. Column 1 is 20, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
20,12,3.,0.29504996238838366,0.309137911876213,0.30850031538310985,0.04555963948295056
20,24,6.,0.700219670400009,0.7587204047089258,0.7273769239644886,0.11288668051552209
```

| Column | Quantity | k = 12 | k = 24 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3 | 6 | Elapsed time in inverse oscillator frequency units. |
| 4 | Ground chance | 0.295049962 | 0.70021967 | Probability of finding matter in its lower state. |
| 5 | Two-state result | 0.309137912 | 0.758720405 | Probability after the rotating-wave approximation. |
| 6 | Field energy | 0.308500315 | 0.727376924 | Mean occupation in units of one field quantum. |
| 7 | Interaction | 0.0455596395 | 0.112886681 | Mean energy stored in the coupling. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=24 the ground probability is about 0.70022. Multiplying by 1.2 gives 0.84026, equal to the last two fields added together. The two-state approximation overestimates the transition probability.

![Verified figure for example 20](../../../../docs/tidal/figures/exchange.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
