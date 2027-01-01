# 05 / Maple / Why does a lattice give extra zero modes?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Grid and momenta.** A lattice is a regular grid. Here four Euclidean directions have positive squared lengths. Momentum angles u_grid run around a circle in each direction. A binary digit of k selects 0 or pi. The count h_corner is the number of pi choices.

**Kinetic term.** A centered difference estimates a derivative from its two neighbors. On a wave it supplies a factor proportional to sin(u_grid). The table calls the sum of the four squared sines the kinetic norm. It is a squared length. It vanishes at all 16 corners.

**Zeros and doubling.** A zero mode is a nonzero wave on which the massless operator gives zero. Extra low-energy patterns near distinct zeros are called doublers. The orientation (-1)^h_corner is the sign of the product of the four slopes of sine. Its sign tells whether the number of reversed directions is odd or even.

**Wilson term.** W_Wilson is a momentum-dependent mass, the sum of 1 - cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid, D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with the sum multiplying the identity matrix. Dagger means transpose and complex conjugation. Only the origin keeps zero mass.

**Reading the program.** Each bit of k selects zero or pi for one u_grid. A local h counts the pi entries and w is W_Wilson. A variable called kin or kinetic is a sum of squared sines. The orientation uses the product of cosines, including their signs.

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
Set-Location -LiteralPath ./examples/05-lattice/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/05/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep PowerShell open. It prints a currentdir line for your copy of the example.

```powershell
$out = "../../../../build/practice/05/maple"
New-Item -ItemType Directory -Force $out | Out-Null
'currentdir("{0}"):' -f $PWD.Path.Replace('\','/')
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

In Maple Input, paste the currentdir line printed by PowerShell first. Add both lines below to the same group and execute it.

```maple
destination := "../../../../build/practice/05/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 16 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E05 | 16 rows | 80 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a flat Euclidean momentum direction.

The sine vanishes at both ends of each direction. The Wilson term adds two units of mass for each pi component, lifting every corner except the origin.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 0,15
```

The table has 16 rows without a header. Column 1 is 5, the example ID. Column 2 is k, the zero-based sample number from 0 to 15. These two complete lines come from the recorded run.

```csv
5,0,0,1,0,0,0
5,15,4,1,0,8,64
```

| Column | Quantity | k = 0 | k = 15 | Meaning |
|---|---|---:|---:|---|
| 3 | Corner count | 0 | 4 | Number of momentum components set to pi. |
| 4 | Orientation | 1 | 1 | Sign from the parity of h_corner, positive when h_corner is even. |
| 5 | Kinetic norm | 0 | 0 | Sum of squared sines before adding the Wilson term. |
| 6 | Wilson mass | 0 | 8 | Sum of one minus the cosine over four directions. |
| 7 | Squared norm | 0 | 64 | Kinetic column plus the square of the Wilson mass. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the last column vanishes. At k=15 the kinetic norm still rounds to zero but the Wilson mass is 8, so the final value is 64. Check all 16 rows to find exactly one surviving zero.

![Verified figure for example 05](../../../../docs/echo/figures/corners.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
