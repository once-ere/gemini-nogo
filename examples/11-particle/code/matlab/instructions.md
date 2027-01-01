# 11 / MATLAB / How does lost contrast affect a detector click?

[Printable instructions](instructions.pdf) · [Source](clock_particle.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/11-particle/code/matlab
```

The entry point is `clock_particle.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/11/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/11/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "clock_particle('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 41 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E11 | 41 rows | 205 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find clock_particle, check that PowerShell is in the folder holding clock_particle.m. Omit the .m extension in the call.

## Expected output

Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the initial equal flavor weights stay fixed.

The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating analyzer to turn this contrast into a click probability.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 0,10
```

The table has 41 rows without a header. Column 1 is 11, the example ID. Column 2 is k, the zero-based sample number from 0 to 40. These two complete lines come from the recorded run.

```csv
11,0,0,1,1,1,0
11,10,0.5,0.3678794411714423,0.3160602794142788,0.5676676416183063,0.3160602794142788
```

| Column | Quantity | k = 0 | k = 10 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 0.5 | Elapsed scalar clock reading u. |
| 4 | Visibility | 1 | 0.367879441 | Fraction of original interference contrast remaining. |
| 5 | Click chance | 1 | 0.316060279 | Probability of a positive analyzer reading. |
| 6 | Purity | 1 | 0.567667642 | Trace of the squared state, from one half to one. |
| 7 | Small eigenvalue | 0 | 0.316060279 | Smaller eigenvalue of the normalized two-state density matrix. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 a pure state clicks with certainty. At k=10 the analyzer has made half a turn. Its probability drops to 0.31606 while the visibility is still about 0.36788. The two columns measure different quantities.

![Verified figure for example 11](../../../../docs/clock/figures/particle.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
