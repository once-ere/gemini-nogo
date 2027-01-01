# 07 / Maple / Can matter stretch radially while its volume shrinks?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Shell and scales.** A spherical layer of pressureless matter is labeled by blue fraction u_dust = sin(chi)^2, where chi is its angle from the center. S = L_dust (1 + s_dust u_dust) is a length. L_dust sets the central length. s_dust controls how the profile changes with composition.

**Tidal acceleration.** A tide is relative acceleration per unit separation of neighboring freely falling particles. Positive stretches, negative squeezes. At maximum size b_tide = 1/(8 S^2). Each of two tangential rates K_perp equals -b_tide. The radial rate K_r equals b_tide (s_dust u_dust - 1)/(1 + 3 s_dust u_dust).

**Focusing.** G is Newton's constant and rho is rest mass per proper volume. K_r + 2 K_perp = -4 pi G rho. At rest this is the volume acceleration divided by volume. The graph divides rates by b_tide, while the table gives the rates themselves.

**Weyl curvature.** This part of spacetime curvature describes unequal distortions beyond the local density contribution. In C_abcd C^abcd, C is the Weyl tensor. Raise all four indices with the inverse metric and sum each repeated index over four coordinates. This gives (16/3)(K_r - K_perp)^2, in inverse fourth powers of length.

**Reading the program.** The input u is u_dust. Python inv and MATLAB b are b_tide. In C the variable t is the negative of that scale, r is K_r and b is 4 pi G rho. In Rust the sample uses t for K_perp. The density column already includes 4 pi G.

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
Set-Location -LiteralPath ./examples/07-attraction/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/07/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep PowerShell open. It prints a currentdir line for your copy of the example.

```powershell
$out = "../../../../build/practice/07/maple"
New-Item -ItemType Directory -Force $out | Out-Null
'currentdir("{0}"):' -f $PWD.Path.Replace('\','/')
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

In Maple Input, paste the currentdir line printed by PowerShell first. Add both lines below to the same group and execute it.

```maple
destination := "../../../../build/practice/07/maple/maple.csv":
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
PASS E07 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Use the maximum-size slice with L_dust=1, s_dust=2 and blue fraction u_dust=k/16. Measure the response per unit separation.

The two angular directions have equal negative tides. Their sum with the radial tide must equal minus the scaled density.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 8,16
```

The table has 17 rows without a header. Column 1 is 7, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
7,8,0.5,-0.03125,0,0.0625,0.005208333333333333
7,16,1,-0.01388888888888889,0.001984126984126984,0.02579365079365079,0.001343747375493407
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Tag fraction | 0.5 | 1 | Dust tag fraction used to locate the shell. |
| 4 | Angular tide | -0.03125 | -0.0138888889 | Relative acceleration along either tangent direction. |
| 5 | Radial tide | 0 | 0.00198412698 | Relative acceleration along a radius. Positive means stretching. |
| 6 | Scaled density | 0.0625 | 0.0257936508 | Local density multiplied by 4 pi G. |
| 7 | Weyl square | 0.00520833333 | 0.00134374738 | Squared Weyl curvature in inverse fourth powers of L_dust. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the radial tide crosses zero. At k=16 it is positive, about 0.001984. Adding twice the angular tide gives about -0.025794, so radial stretching coexists with net focusing.

![Verified figure for example 07](../../../../docs/mach/figures/tides.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
