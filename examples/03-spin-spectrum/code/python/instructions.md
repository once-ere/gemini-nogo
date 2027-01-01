# 03 / Python / Which wave patterns survive the spatial identification?

[Printable instructions](instructions.pdf) · [Source](main.py) · [Full expected CSV](../../results/python.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/03-spin-spectrum/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/03/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/03/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 16 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E03 | 16 rows | 80 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive gluing and the next uses negative gluing.

The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring that value removes the sign in the energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,1
```

The table has 16 rows without a header. Column 1 is 3, the example ID. Column 2 is k, the zero-based sample number from 0 to 15. These two complete lines come from the recorded run.

```csv
3,0,0,1,1.5,2,2.5
3,1,0,-1,-1.5,2,2.5
```

| Column | Quantity | k = 0 | k = 1 | Meaning |
|---|---|---:|---:|---|
| 3 | Mode n | 0 | 0 | Nonnegative level number on the covering sphere. |
| 4 | Gluing sign | 1 | -1 | Choice of how to identify spinors at antipodal points. |
| 5 | Eigenvalue | 1.5 | -1.5 | Signed spatial Dirac eigenvalue in conformal units. |
| 6 | Multiplicity | 2 | 2 | Number of independent states at this level. |
| 7 | Energy | 2.5 | 2.5 | Positive square root of eigenvalue squared plus mass squared, with mass 2. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 and k=1 the spatial eigenvalue changes from +1.5 to -1.5. Each has two states and positive energy 2.5. Measuring the energy alone cannot distinguish these two gluing choices.

![Verified figure for example 03](../../../../docs/echo/figures/levels.png)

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
