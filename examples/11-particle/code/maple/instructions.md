# 11 / Maple / How does lost contrast affect a detector click?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/11-particle/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/11/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/11/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/11-particle/code/maple"):
destination := "../../../../build/practice/11/maple/maple.csv":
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
PASS E11 | 41 rows | 205 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Scan the clock interval u=k/20. The analyzer turns through angle 2 pi u while the initial equal flavor weights stay fixed.

The off-diagonal coherence is multiplied by exp(-2u). Project onto the rotating analyzer to turn this contrast into a click probability.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 0,10
```

The table has 41 rows without a header. Column 1 is 11, the example ID. Column 2 is k, the zero-based sample number from 0 to 40. These two complete lines come from the recorded run.

```csv
11,0,0,1,1,1,0
11,10,0.5,0.3678794411714423,0.3160602794142788,0.5676676416183063,0.3160602794142788
```

| Column | Quantity | k = 0 | k = 10 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 0.5 | Elapsed scalar clock reading u. |
| 4 | Visibility | 1 | 0.367879441 | Fraction of original interference contrast remaining. |
| 5 | Click chance | 1 | 0.316060279 | Probability of a positive analyzer reading. |
| 6 | Purity | 1 | 0.567667642 | Trace of the squared state, from one half to one. |
| 7 | Small eigenvalue | 0 | 0.316060279 | Smaller eigenvalue of the normalized two-state density matrix. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 a pure state clicks with certainty. At k=10 the analyzer has made half a turn. Its probability drops to 0.31606 while the visibility is still about 0.36788. The two columns measure different quantities.

![Verified figure for example 11](../../../../docs/clock/figures/particle.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
