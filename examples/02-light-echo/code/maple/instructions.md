# 02 / Maple / Can a returning light pulse change color?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/02-light-echo/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/02/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/02/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/02-light-echo/code/maple"):
destination := "../../../../build/practice/02/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 31 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E02 | 31 rows | 155 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Use A=3, B=4 and phi=atan(3/4). Launch at (k+1) phi/16 and receive pi conformal time units later.

A ray returns to the same spatial point at a later event. The size ratio sets its redshift while the difference of integrated ages gives the delay.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 7,15
```

The table has 31 rows without a header. Column 1 is 2, the example ID. Column 2 is k, the zero-based sample number from 0 to 30. These two complete lines come from the recorded run.

```csv
2,7,-0.3217505543966422,1.41886116991581,4.58113883008419,2.228743535462329,18.91161094127452
2,15,0,3,3,0,19.42477796076938
```

| Column | Quantity | k = 7 | k = 15 | Meaning |
|---|---|---:|---:|---|
| 3 | Offset | -0.321750554 | 0 | Launch phase minus phi, in radians. |
| 4 | Launch size | 1.41886117 | 3 | Scale factor when light leaves the observer. |
| 5 | Return size | 4.58113883 | 3 | Scale factor when light reaches the observer again. |
| 6 | Redshift | 2.22874354 | 0 | Return size divided by launch size, minus one. |
| 7 | Delay | 18.9116109 | 19.424778 | Elapsed proper time on the observer's clock. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=7 the return size exceeds the launch size, stretching the wavelength. At k=15 both sizes equal 3. The color shift vanishes even though the observer waits about 19.4248 time units.

![Verified figure for example 02](../../../../docs/echo/figures/echo.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
