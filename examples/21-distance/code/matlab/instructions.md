# 21 / MATLAB / Does separation reverse which pair is protected?

[Printable instructions](instructions.pdf) · [Source](tidal_distance.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/21-distance/code/matlab
```

The entry point is `tidal_distance.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/21/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/21/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "tidal_distance('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 33 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E21 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find tidal_distance, check that PowerShell is in the folder holding tidal_distance.m. Omit the .m extension in the call.

## Expected output

Use parallel quadrupoles separated along the third axis. Sample separation in phase units x=k pi/8 for one narrow band.

Average the direction-dependent cosine with the projected polarization weight. Normalize the result to one at zero distance before computing the two visibilities.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 21, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
21,0,0,1,0.0625,1,0
21,8,3.141592653589793,-0.4296110513015562,0.4535149776295657,0.1378124275557013,0.5703889486984437
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Separation | 0 | 3.14159265 | Angular frequency times distance with light speed one. |
| 4 | Correlation | 1 | -0.429611051 | Normalized spatial correlation of the tides. |
| 5 | Matching | 0.0625 | 0.453514978 | Visibility for aligned changes of shape. |
| 6 | Opposite | 1 | 0.137812428 | Visibility for changes with opposite signs. |
| 7 | Small eigenvalue | 0 | 0.570388949 | One minus the absolute correlation, nonnegative in exact arithmetic. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the opposite pair keeps all contrast. At k=8 the devices are half a wavelength apart and the correlation is negative. Matching changes now keep more contrast. A tiny negative eigenvalue at zero distance is roundoff.

![Verified figure for example 21](../../../../docs/tidal/figures/distance.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
