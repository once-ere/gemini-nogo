# 14 / Maple / Which part of the distribution sources expansion?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/14-radiation/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/14/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/14/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/14-radiation/code/maple"):
destination := "../../../../build/practice/14/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 49 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E14 | 49 rows | 245 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Sample dimensionless momentum x=k/4. Compare two fermion populations whose temperatures differ by a factor of two.

The energy density uses the sum of occupations weighted by momentum cubed. Coherence uses their difference, so the two observables need separate columns.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 0,4
```

The table has 49 rows without a header. Column 1 is 14, the example ID. Column 2 is k, the zero-based sample number from 0 to 48. These two complete lines come from the recorded run.

```csv
14,0,0,0.5,0.5,0,0
14,4,1,0.2689414213699951,0.1192029220221176,0.04114603696251429,0.03743462483696939
```

| Column | Quantity | k = 0 | k = 4 | Meaning |
|---|---|---:|---:|---|
| 3 | Momentum | 0 | 1 | Momentum divided by the warmer temperature scale. |
| 4 | Warmer | 0.5 | 0.268941421 | Occupation of the warmer fermion mode. |
| 5 | Cooler | 0.5 | 0.119202922 | Occupation at half the warmer temperature. |
| 6 | Radiation | 0 | 0.041146037 | Contribution per unit x before integration. |
| 7 | Coherence | 0 | 0.0374346248 | Remaining off-diagonal element, one quarter of the difference. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 both occupations equal one half but the radiation weight vanishes. At k=4 the momentum is one and the coherence is 0.037435. The sampled range ends at 12. The full radiation integral also includes its tail.

![Verified figure for example 14](../../../../docs/clock/figures/radiation.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
