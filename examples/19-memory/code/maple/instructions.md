# 19 / Maple / Can an interference pattern partly return?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/19-memory/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/19/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/19/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/19-memory/code/maple"):
destination := "../../../../build/practice/19/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 41 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E19 | 41 rows | 205 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and normalize the late contrast to one half.

The field spectrum fixes a time-dependent loss exponent. A negative slope of this exponent lets the contrast rise even when the spectrum is positive.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 8,16
```

The table has 41 rows without a header. Column 1 is 19, the example ID. Column 2 is k, the zero-based sample number from 0 to 40. These two complete lines come from the recorded run.

```csv
19,8,0.8,0.9260248388417668,0.3961252464410399,-0.1851683816072159,0.5743491774985175
19,16,1.6,0.7268352613494087,0.4834365219418287,-0.1089733938850793,0.3298769776932236
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 0.8 | 1.6 | Elapsed time in inverse frequency units. |
| 4 | Exponent | 0.926024839 | 0.726835261 | Loss exponent chi for the continuum of modes. |
| 5 | Visibility | 0.396125246 | 0.483436522 | Contrast remaining, equal to exp(-chi). |
| 6 | Slope | -0.185168382 | -0.108973394 | Derivative of chi with respect to elapsed time. |
| 7 | Constant rate | 0.574349177 | 0.329876978 | Comparison contrast that halves in each time unit. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the field model retains 0.39613. At k=16 it retains 0.48344. The constant-rate comparison keeps falling. The sign in the slope column explains the recovery without requiring negative probabilities.

![Verified figure for example 19](../../../../docs/tidal/figures/memory.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
