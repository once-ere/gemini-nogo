# 04 / Python / How much of the spinor moves into its second component?

[Printable instructions](instructions.pdf) · [Source](main.py) · [Full expected CSV](../../results/python.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/04-spinor-return/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/04/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/04/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 32 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E04 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to (0,+1), (0,-1), (2,+1) and (2,-1).

Evolve the first basis vector for pi conformal units. Squaring the magnitude of the lower amplitude gives the transfer weight.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,16
```

The table has 32 rows without a header. Column 1 is 4, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
4,0,1.5,-1.83697019872103e-16,-0,1,1
4,16,2.5,3.061616997868383e-16,-0.8,-0.6000000000000001,0.3600000000000001
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Energy | 1.5 | 2.5 | Positive eigenvalue of the two by two Hamiltonian. |
| 4 | Real U11 | -1.8369702e-16 | 3.061617e-16 | Real part of the amplitude remaining in component one. |
| 5 | Imaginary U11 | -0 | -0.8 | Imaginary part of that same amplitude. |
| 6 | Imaginary U21 | 1 | -0.6 | Imaginary part of the lower amplitude. Its real part is zero. |
| 7 | Transfer | 1 | 0.36 | Squared magnitude of U21 after a single circuit. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the massless spinor transfers completely. At k=16 the amplitudes have magnitudes 0.8 and 0.6. Squaring and adding gives one. The second component carries 0.36 of the weight in this basis.

![Verified figure for example 04](../../../../docs/echo/figures/transfer.png)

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
