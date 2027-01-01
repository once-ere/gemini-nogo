# 06 / Maple / Can matter labels determine distances in this model?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Material labels.** Dust means freely falling matter with negligible pressure. A shell collects particles with the same composition. The blue fraction u_dust is the share carrying one of two conserved tags. The angle chi runs from the center to the equator, with u_dust = sin(chi)^2.

**Mass and distance.** Use light speed one. G is Newton's gravitational constant. L_dust is the central length and s_dust controls the density profile. S = L_dust (1 + s_dust u_dust). w_dust is G times the rest mass per unit chi. It equals L_dust u_dust (3 + 5 s_dust u_dust).

**Enclosed mass.** m_enc is gravitational mass expressed as a length. Integrate w_dust cos(chi) over chi from the center to obtain S sin(chi)^3. The cosine distinguishes this mass from the sum of rest masses.

**Geometry at rest.** A sphere of areal radius R has area 4 pi R^2. At maximum size R_0 = 2 S sin(chi). X_rad times a small change in chi gives proper radial distance. X_rad = 2 L_dust (1 + 3 s_dust u_dust) there, including its continuous limit at the equator.

**Reading the program.** The input u is u_dust. The expression 1 + 2 u is S, stored as scale, s, a or b. The variable mass or m is m_enc. The third numerical result is this enclosed mass. The fourth is R_0, twice S times the square root of u.

### Reading the commands

**Files and commands.** A repository is the project and its history. The root is its top folder. A path gives a file's location. A slash separates folders, a dot means here and two dots mean the parent. A source file contains the instructions for a program. A build prepares a runnable program. A runtime executes it.

**Tables and tests.** CSV means comma-separated values. A headerless file starts with data. Column 1 identifies the example. Column 2 is k, its row number starting at zero. Together these keys identify one case. Columns 3 through 7 are numbers. The reference is the saved calculation. A comparison checks a separate new run.

**Precision.** The grid is the list of inputs. Finite numbers exclude infinity and undefined results. The absolute error is the magnitude of the difference. A tolerance is the largest accepted error. In a number, e-10 means multiply by 10^(-10). Rounding can leave a tiny nonzero residual where a formula gives zero.

**PowerShell.** A shell runs typed commands. Set-Location changes the current folder. A name starting with $ holds a value. $out is the practice folder and $PWD is the current location. A pipe sends results to another command. Quotes group text. New-Item creates a directory and Out-Null hides routine output. The ampersand runs a named program.

**Reading results.** Get-Content reads lines. Select-Object -Index picks lines by zero-based number. Python is the language used to compare files. PASS means the specified comparison succeeded. A PDF is a fixed-layout document. The example label E followed by digits is its number.

**Maple.** The worksheet is the page where Maple accepts formulas. Its kernel evaluates them. Maple Input is the plain text command format. An execution group is a set of lines evaluated together. A name assigned earlier can change a symbolic calculation, so use a fresh worksheet.

**Directory and input.** PowerShell's -f inserts a value at {0}. Replace changes the path separators to forward slashes. currentdir sets Maple's folder. The := operator assigns a value to a name. destination names the file to be written. read evaluates the indicated source file. A final colon suppresses display of a command's ordinary result.

[Printable instructions](instructions.pdf) · [Source](main.mpl) · [Full expected CSV](../../results/maple.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/06-matter/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/06/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep PowerShell open. It prints a currentdir line for your copy of the example.

```powershell
$out = "../../../../build/practice/06/maple"
New-Item -ItemType Directory -Force $out | Out-Null
'currentdir("{0}"):' -f $PWD.Path.Replace('\','/')
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

In Maple Input, paste the currentdir line printed by PowerShell first. Add both lines below to the same group and execute it.

```maple
destination := "../../../../build/practice/06/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 17 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E06 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Sample the blue fraction u_dust=k/16. Use central length L_dust=1 and profile parameter s_dust=2 on the slice of maximum size.

The tag count fixes the mass profile. The radial scale measures distance per angular step and stays finite even where the areal radius stops increasing.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 8,16
```

The table has 17 rows without a header. Column 1 is 6, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
6,8,0.5,4,0.7071067811865475,2.82842712474619,8
6,16,1,13,3,6,14
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Tag fraction | 0.5 | 1 | Share of the first dust tag, from center to equator. |
| 4 | Mass profile | 4 | 13 | Dimensionless tag profile u_dust times (3+10 u_dust). |
| 5 | Enclosed mass | 0.707106781 | 3 | Enclosed mass in the model's geometric units. |
| 6 | Radius | 2.82842712 | 6 | Radius inferred from sphere area at maximum size. |
| 7 | Radial scale | 8 | 14 | Proper length per unit material angle at maximum size. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the count is 4, the radius is about 2.828 and the radial scale is 8. At k=16 the scale reaches 14. Its finite limit avoids dividing two vanishing geometric factors at the equator.

![Verified figure for example 06](../../../../docs/mach/figures/matter.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
