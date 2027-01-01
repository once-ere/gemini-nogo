# 01 / MATLAB / When does the universe stop growing?

[Printable instructions](instructions.pdf) · [Source](echo_history.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/01-expansion/code/matlab
```

The entry point is `echo_history.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/01/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/01/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "echo_history('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 65 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E01 | 65 rows | 325 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find echo_history, check that PowerShell is in the folder holding echo_history.m. Omit the .m extension in the call.

## Expected output

A=3 and B=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into 64 steps, including both limiting endpoints.

The scale factor converts conformal intervals to proper time. Its integral gives the age and its derivative changes sign at maximum size.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 32,64
```

The table has 65 rows without a header. Column 1 is 1, the example ID. Column 2 is k, the zero-based sample number from 0 to 64. These two complete lines come from the recorded run.

```csv
1,32,2.214297435588181,8,3.061616997868383e-16,10.64289230676454,0
1,64,4.428594871176362,1.332267629550188e-15,-4.000000000000001,21.28578461352908,0
```

| Column | Quantity | k = 32 | k = 64 | Meaning |
|---|---|---:|---:|---|
| 3 | Conformal time | 2.21429744 | 4.42859487 | Angle along one expansion and collapse cycle, in radians. |
| 4 | Size | 8 | 1.33226763e-15 | Scale factor in the chosen length unit. |
| 5 | Slope | 3.061617e-16 | -4 | Change in size per unit conformal time. |
| 6 | Age | 10.6428923 | 21.2857846 | Proper time accumulated by a comoving clock. |
| 7 | Residual | 0 | 0 | Slope squared plus size squared minus 6 times size minus 16. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=32 the size reaches 8 and the derivative vanishes. At k=64 the size tends to zero after 21.2858 proper time units. Both singular endpoints are limits. A tiny final residual tests the expansion constraint.

![Verified figure for example 01](../../../../docs/echo/figures/history.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
