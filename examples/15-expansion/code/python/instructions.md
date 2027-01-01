# 15 / Python / How large is the trace anomaly correction?

[Printable instructions](instructions.pdf) · [Source](main.py) · [Full expected CSV](../../results/python.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/15-expansion/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/15/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/15/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 33 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E15 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4. Set alpha=11/(48000 pi^2).

Choose the solution that approaches the classical rate when alpha tends to zero. The small relative correction is easier to read in parts per million.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 15, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
15,0,1,1.000011610190734,-2.360109603381819,1,11.61019073434914
15,8,2,0.2136002067757137,-0.0968752052568555,0.2136000936329383,0.5296944095205878
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Scale a | 1 | 2 | Size relative to the initial scale. |
| 4 | Rate H | 1.00001161 | 0.213600207 | Corrected dimensionless expansion rate. |
| 5 | Derivative | -2.3601096 | -0.0968752053 | Change of H per unit dimensionless proper time. |
| 6 | Classical rate | 1 | 0.213600094 | Expansion rate with the trace anomaly omitted. |
| 7 | Increase | 11.6101907 | 0.52969441 | Relative rate increase in parts per million. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the upward correction is about 11.6102 ppm. At k=8 the size doubles and the correction falls to 0.5297 ppm. The negative time derivative indicates that the expansion rate is falling.

![Verified figure for example 15](../../../../docs/clock/figures/expansion.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.

## Rebuild the figure

Optional with pdfLaTeX and TikZ. The plot reads the recorded Python table, recreates vector art in figures and writes draw.pdf in your practice directory.

[Drawing program](plot.py)

```powershell
python plot.py
$dest = (Resolve-Path $out).Path
Push-Location ../../figures
try { pdflatex -no-shell-escape "-output-directory=$dest" draw.tex }
finally { Pop-Location }
```
