# 20 / Maple / Where does the energy released by the source go?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/20-exchange/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/20/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/20/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/20-exchange/code/maple"):
destination := "../../../../build/practice/20/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 25 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E20 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time to k/4. Keep field occupations 0 through 31.

A transition flips the matter state and changes occupation by one. Odd occupations carry ground-state probability. Adjacent amplitudes determine interaction energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 12,24
```

The table has 25 rows without a header. Column 1 is 20, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
20,12,3,0.2950499623883837,0.309137911876213,0.3085003153831098,0.04555963948295056
20,24,6,0.7002196704000089,0.7587204047089258,0.7273769239644887,0.1128866805155221
```

| Column | Quantity | k = 12 | k = 24 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3 | 6 | Elapsed time in inverse oscillator frequency units. |
| 4 | Ground chance | 0.295049962 | 0.70021967 | Probability of finding matter in its lower state. |
| 5 | Two-state result | 0.309137912 | 0.758720405 | Probability after the rotating-wave approximation. |
| 6 | Field energy | 0.308500315 | 0.727376924 | Mean occupation in units of one field quantum. |
| 7 | Interaction | 0.0455596395 | 0.112886681 | Mean energy stored in the coupling. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=24 the ground probability is about 0.70022. Multiplying by 1.2 gives 0.84026, equal to the last two fields added together. The two-state approximation overestimates the transition probability.

![Verified figure for example 20](../../../../docs/tidal/figures/exchange.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
