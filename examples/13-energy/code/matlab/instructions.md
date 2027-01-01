# 13 / MATLAB / Where does the energy balance fail?

[Printable instructions](instructions.pdf) · [Source](clock_energy.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/13-energy/code/matlab
```

The entry point is `clock_energy.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/13/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/13/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "clock_energy('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 25 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E13 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find clock_energy, check that PowerShell is in the folder holding clock_energy.m. Omit the .m extension in the call.

## Expected output

Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and mixing strengths zero and 0.25.

The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to it, so its mean energy falls without a compensating source.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 0,16
```

The table has 25 rows without a header. Column 1 is 13, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
13,0,0,2,2.25,-0.5,0
13,16,1,2,2.033833820809153,-0.06766764161830635,0.2161661791908469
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
