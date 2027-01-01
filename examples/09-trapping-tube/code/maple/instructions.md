# 09 / Maple / Which points lie on the physical trapping boundary?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/09-trapping-tube/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/09/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/09/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/09-trapping-tube/code/maple"):
destination := "../../../../build/practice/09/maple/maple.csv":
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
PASS E09 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time < pi before interpreting the metric.

Differentiate the crossing time with respect to shell angle. Compare its squared slope with the squared radial scale to determine the causal character.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 26,28
```

The table has 33 rows without a header. Column 1 is 9, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
9,26,1.276272015520854,3.240953507208426,-9.099668777567619,13.16614476327819,90.54339606615883
9,28,1.374446785945535,2.26712506273833,-10.65693189249864,13.62126898311445,71.96877134900118
```

| Column | Quantity | k = 26 | k = 28 | Meaning |
|---|---|---:|---:|---|
| 3 | Angle x | 1.27627202 | 1.37444679 | Material angle from center toward equator, in radians. |
| 4 | Time | 3.24095351 | 2.26712506 | Formal time when the outgoing expansion vanishes. |
| 5 | Slope | -9.09966878 | -10.6569319 | Derivative of crossing time with respect to angle. |
| 6 | Radial scale | 13.1661448 | 13.621269 | Proper radial length per angular step at the crossing. |
| 7 | Difference | 90.5433961 | 71.9687713 | Radial scale squared minus slope squared. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=26 the time exceeds pi, excluding the point. At k=28 the time is about 2.267 and the last column is positive. The physical boundary is spacelike there. Only k=27 through 31 are inside the window.

![Verified figure for example 09](../../../../docs/mach/figures/tube.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
