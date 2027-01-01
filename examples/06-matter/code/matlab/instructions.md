# 06 / MATLAB / Can matter labels determine distances in this model?

[Printable instructions](instructions.pdf) · [Source](mach_matter.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/06-matter/code/matlab
```

The entry point is `mach_matter.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/06/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/06/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "mach_matter('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 17 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E06 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find mach_matter, check that PowerShell is in the folder holding mach_matter.m. Omit the .m extension in the call.

## Expected output

Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on the slice of maximum size.

The tag count fixes the mass profile. The radial scale measures distance per angular step and stays finite even where the areal radius stops increasing.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 8,16
```

The table has 17 rows without a header. Column 1 is 6, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
6,8,0.5,4,0.7071067811865476,2.82842712474619,8
6,16,1,13,3,6,14
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Fraction u | 0.5 | 1 | Share of the first dust tag, from center to equator. |
| 4 | Count w | 4 | 13 | Dimensionless tag profile u times (3+10u). |
| 5 | Mass m | 0.707106781 | 3 | Enclosed mass in the model's geometric units. |
| 6 | Radius | 2.82842712 | 6 | Radius inferred from sphere area at maximum size. |
| 7 | Radial scale | 8 | 14 | Proper length per unit material angle at maximum size. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the count is 4, the radius is about 2.828 and the radial scale is 8. At k=16 the scale reaches 14. Its finite limit avoids dividing two vanishing geometric factors at the equator.

![Verified figure for example 06](../../../../docs/mach/figures/matter.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
