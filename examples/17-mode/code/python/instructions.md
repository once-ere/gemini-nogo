# 17 / Python / What information remains after the wave returns?

[Printable instructions](instructions.pdf) · [Source](main.py) · [Full expected CSV](../../results/python.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/17-mode/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/17/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/17/python"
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
PASS E17 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample oscillator time t=k pi/16.

Only one of the two equal pointer branches drives the mode. Its occupation contributes with weight one half. A phase difference survives the closed orbit.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 17, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
17,16,3.141592653589793,0.5,-0.5,0.6065306597126334,0.4288819424803534
17,32,6.283185307179586,7.498798913309288e-33,0,1,1
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3.14159265 | 6.28318531 | Oscillator phase in radians. |
| 4 | Occupation | 0.5 | 7.49879891e-33 | Mean number of field excitations across the two branches. |
| 5 | Interaction | -0.5 | 0 | Mean coupling energy in oscillator units. |
| 6 | Overlap | 0.60653066 | 1 | Magnitude of the overlap of the two possible field states. |
| 7 | Signal | 0.428881942 | 1 | Mean pointer reading along the negative Y direction. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mode carries 0.5 energy units and the interaction carries -0.5. At k=32 the field returns to vacuum while the pointer signal reaches one. A near-zero occupation at that row is expected.

![Verified figure for example 17](../../../../docs/tidal/figures/mode.png)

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
