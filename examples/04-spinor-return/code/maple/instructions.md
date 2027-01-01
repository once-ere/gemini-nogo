# 04 / Maple / How much of the spinor moves into its second component?

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/04-spinor-return/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/04/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep this PowerShell session open for the comparison.

```powershell
$out = "../../../../build/practice/04/maple"
New-Item -ItemType Directory -Force $out | Out-Null
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

Use Maple Input in a fresh worksheet. Adjust the checkout path if needed. Execute the group and wait for the kernel to finish.

```maple
currentdir("D:/Developer/github/gemini-nogo/examples/04-spinor-return/code/maple"):
destination := "../../../../build/practice/04/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 32 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E04 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to (0,+1), (0,-1), (2,+1) and (2,-1).

Evolve the first basis vector for pi conformal units. Squaring the magnitude of the lower amplitude gives the transfer weight.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 0,16
```

The table has 32 rows without a header. Column 1 is 4, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
4,0,1.5,0,0,1,1
4,16,2.5,0,-0.8,-0.6,0.36
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Energy | 1.5 | 2.5 | Positive eigenvalue of the two by two Hamiltonian. |
| 4 | Real U11 | 0 | 0 | Real part of the amplitude remaining in component one. |
| 5 | Imaginary U11 | 0 | -0.8 | Imaginary part of that same amplitude. |
| 6 | Imaginary U21 | 1 | -0.6 | Imaginary part of the lower amplitude. Its real part is zero. |
| 7 | Transfer | 1 | 0.36 | Squared magnitude of U21 after a single circuit. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the massless spinor transfers completely. At k=16 the amplitudes have magnitudes 0.8 and 0.6. Squaring and adding gives one. The second component carries 0.36 of the weight in this basis.

![Verified figure for example 04](../../../../docs/echo/figures/transfer.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
