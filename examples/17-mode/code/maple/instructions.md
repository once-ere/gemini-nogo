# 17 / Maple / What information remains after the wave returns?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/17-mode/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/17/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep PowerShell open. It prints a currentdir line for your copy of the example.

```powershell
$out = "../../../../build/practice/17/maple"
New-Item -ItemType Directory -Force $out | Out-Null
'currentdir("{0}"):' -f $PWD.Path.Replace('\','/')
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

In Maple Input, paste the currentdir line printed by PowerShell first. Add both lines below to the same group and execute it.

```maple
destination := "../../../../build/practice/17/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 33 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E17 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample oscillator time t=k pi/16.

Only one of the two equal pointer branches drives the mode. Its occupation contributes with weight one half. A phase difference survives the closed orbit.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 17, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
17,16,3.141592653589793,0.5,-0.5,0.6065306597126334,0.4288819424803534
17,32,6.283185307179586,0,0,1,1
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3.14159265 | 6.28318531 | Oscillator phase in radians. |
| 4 | Occupation | 0.5 | 0 | Mean number of field excitations across the two branches. |
| 5 | Interaction | -0.5 | 0 | Mean coupling energy in oscillator units. |
| 6 | Overlap | 0.60653066 | 1 | Magnitude of the overlap of the two possible field states. |
| 7 | Signal | 0.428881942 | 1 | Mean pointer reading along the negative Y direction. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mode carries 0.5 energy units and the interaction carries -0.5. At k=32 the field returns to vacuum while the pointer signal reaches one. A near-zero occupation at that row is expected.

![Verified figure for example 17](../../../../docs/tidal/figures/mode.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
