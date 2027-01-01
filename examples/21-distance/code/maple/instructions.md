# 21 / Maple / Does separation reverse which pair is protected?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/21-distance/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/21/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/21/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/21-distance/code/maple"):
destination := "../../../../build/practice/21/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 33 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E21 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Use parallel quadrupoles separated along the third axis. Sample separation in phase units x=k pi/8 for one narrow band.

Average the direction-dependent cosine with the projected polarization weight. Normalize the result to one at zero distance before computing the two visibilities.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 21, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
21,0,0,1,0.0625,1,0
21,8,3.141592653589793,-0.4296110513015563,0.4535149776295657,0.1378124275557012,0.5703889486984437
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
