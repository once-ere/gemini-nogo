# 08 / MATLAB / When are both future light fronts shrinking?

[Printable instructions](instructions.pdf) · [Source](mach_trapped.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/08-trapped-spheres/code/matlab
```

The entry point is `mach_trapped.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/08/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/08/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "mach_trapped('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 27 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E08 | 27 rows | 135 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find mach_trapped, check that PowerShell is in the folder holding mach_trapped.m. Omit the .m extension in the call.

## Expected output

On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the moment of rest.

The null expansions compare the shell speed with opposite light directions. Classify a future trapped sphere only when both rates are negative.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 23,24
```

The table has 27 rows without a header. Column 1 is 8, the example ID. Column 2 is k, the zero-based sample number from 0 to 26. These two complete lines come from the recorded run.

```csv
8,23,0.4027158415806616,2.320331865243833,5.493127717575844,0,-0.1456365191437868
8,24,0.4429874257387277,2.545153364334035,5.445850098991587,-0.007579578816577034,-0.1544804272531024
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
