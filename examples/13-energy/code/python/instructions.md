# 13 / Python / Where does the energy balance fail?

[Printable instructions](instructions.pdf) · [Source](main.py) · [Full expected CSV](../../results/python.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/13-energy/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/13/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/13/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 25 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E13 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and mixing strengths zero and 0.25.

The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to it, so its mean energy falls without a compensating source.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,16
```

The table has 25 rows without a header. Column 1 is 13, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
13,0,0,2,2.25,-0.5,0
13,16,1,2,2.033833820809153,-0.06766764161830635,0.2161661791908468
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 1 | Elapsed scalar clock reading. |
| 4 | Control | 2 | 2 | Mean energy without mixing. |
| 5 | Mixed energy | 2.25 | 2.03383382 | Mean energy including flavor mixing. |
| 6 | Rate | -0.5 | -0.0676676416 | Change of mixed energy per unit clock reading. |
| 7 | Deficit | 0 | 0.216166179 | Initial mixed energy minus current mixed energy. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mixed energy is about 2.03383. Subtract it from the initial 2.25 to recover a deficit of 0.21617. The nonzero deficit is the expected outcome of this deliberately incompatible model.

![Verified figure for example 13](../../../../docs/clock/figures/energy.png)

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
