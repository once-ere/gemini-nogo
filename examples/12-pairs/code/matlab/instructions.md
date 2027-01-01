# 12 / MATLAB / Which pair of fermions keeps its interference?

[Printable instructions](instructions.pdf) · [Source](clock_pairs.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/12-pairs/code/matlab
```

The entry point is `clock_pairs.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/12/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/12/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "clock_pairs('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 33 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E12 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find clock_pairs, check that PowerShell is in the folder holding clock_pairs.m. Omit the .m extension in the call.

## Expected output

Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one fermion in each of two packets.

A shared disturbance responds to the squared difference in total charge. Opposite arrangements have equal totals, while matching alternatives differ by two.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 12, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
12,0,0,1,1,1,0.5
12,8,0.25,0.1353352832366127,1,0.3678794411714423,0.06766764161830635
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 0.25 | Elapsed scalar clock reading. |
| 4 | Matching | 1 | 0.135335283 | Contrast between two positive and two negative charges. |
| 5 | Opposite | 1 | 1 | Contrast between opposite orderings of unlike charges. |
| 6 | Independent | 1 | 0.367879441 | Contrast if each packet feels separate phase noise. |
| 7 | Negativity | 0.5 | 0.0676676416 | Entanglement measure for the matching two-qubit state. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the matching pair retains about 0.13534. Opposite arrangements keep unit visibility. Independent disturbances leave 0.36788. The matching pair's negativity is half its remaining contrast.

![Verified figure for example 12](../../../../docs/clock/figures/pairs.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
