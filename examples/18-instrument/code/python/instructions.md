# 18 / Python / What does a sharper reading cost the source?

[Printable instructions](instructions.pdf) · [Source](main.py) · [Full expected CSV](../../results/python.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/18-instrument/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/18/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/18/python"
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
PASS E18 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Set source coupling to 1/4 and pointer coupling to k/128. The initial source probabilities are 0.8 and 0.2.

Weight the two likelihoods by the initial probabilities. Normalize the selected state by the chance of that reading. Ignoring the result instead averages both branches.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 18, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
18,16,0.125,0.7071067811865476,0.7121320343559643,0.9177418779992566,0.5656854249492379
18,32,0.25,1,0.8,1,0
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Coupling | 0.125 | 0.25 | Pointer coupling in oscillator units. |
| 4 | Strength | 0.707106781 | 1 | Difference between the two plus-reading likelihoods. |
| 5 | Plus chance | 0.712132034 | 0.8 | Probability that the record says plus. |
| 6 | Selected Z | 0.917741878 | 1 | Mean source Z given that the record says plus. |
| 7 | Average X | 0.565685425 | 0 | Mean source X with the record discarded. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 a plus reading has probability 0.71213 and leaves mean Z about 0.91774. At k=32 the readout is sharp. The unconditional X component vanishes. Divide X by 0.8 for the retained contrast fraction.

![Verified figure for example 18](../../../../docs/tidal/figures/instrument.png)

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

Example 18 also has reversal.py. With mpmath 1.3.0, run python reversal.py for the three return probabilities 0.68, 0.84 and 1.

[Matrix verification](reversal.py)
