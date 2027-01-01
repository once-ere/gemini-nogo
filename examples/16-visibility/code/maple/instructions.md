# 16 / Maple / How much interference survives unlimited expansion?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/16-visibility/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/16/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/16/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/16-visibility/code/maple"):
destination := "../../../../build/practice/16/maple/maple.csv":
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
PASS E16 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Step through inverse scale z=1-k/32 with clock parameter 0.6. Repeat the integral for radiation strengths 0.16, 0.64 and 2.56.

Integrate from z to one so the infinite future becomes a regular endpoint at zero. Exponentiating minus twice the clock interval gives the remaining contrast.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 0,32
```

The table has 33 rows without a header. Column 1 is 16, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
16,0,1,0,1,1,1
16,32,0,0.6931458622163147,0.09167325100934322,0.2500006591726843,0.4802518947482214
```

| Column | Quantity | k = 0 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Inverse scale | 1 | 0 | Reciprocal of the scale factor, decreasing from one to zero. |
| 4 | Clock interval | 0 | 0.693145862 | Integrated scalar time for radiation strength 0.64. |
| 5 | Low radiation | 1 | 0.091673251 | Visibility with strength 0.16. |
| 6 | Central case | 1 | 0.250000659 | Visibility with strength 0.64. |
| 7 | High radiation | 1 | 0.480251895 | Visibility with strength 2.56. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 each visibility is one. At k=32 the central clock interval tends to 0.693146 and its contrast tends to 0.250001. This row represents the limit at infinite proper time.

![Verified figure for example 16](../../../../docs/clock/figures/visibility.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
