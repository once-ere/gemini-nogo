# 01 / Maple / When does the universe stop growing?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Dust and radiation.** Dust means freely falling matter with negligible pressure. Radiation has pressure equal to one third of its energy density. A_dust and B_rad are positive lengths fixed by the conserved amount of dust and radiation. B_rad squared is proportional to radiation density times the fourth power of size.

**Clocks and size.** a is the scale factor, the length of one unit on the spatial map. A comoving observer stays at fixed map coordinates. Proper time t is that observer's clock reading. Conformal time eta obeys dt = a d(eta) when light speed is one. A prime on a means derivative with respect to eta.

**Expansion and recollapse.** a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive slope means growth. The slope changes from positive to negative at maximum size. atan is inverse tangent on the interval from minus pi/2 to pi/2.

**Friedmann constraint.** The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The gravity equation sets it to zero. A small computed value measures rounding error. The two a = 0 rows are limiting values, outside the spacetime.

**Reading the program.** The constants dustLength and radiationLength (DUST and RADIATION in Rust) are A_dust and B_rad. The angle phi equals atan(A_dust/B_rad). A size or age function takes conformal time eta. The age is proper time t. The slope is the derivative of a with respect to eta.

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
Set-Location -LiteralPath ./examples/01-expansion/code/maple
```

The entry point is `main.mpl`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/01/maple/maple.csv`. The reference stays unchanged.

## 1. Prepare a folder and launch Maple

Keep PowerShell open. It prints a currentdir line for your copy of the example.

```powershell
$out = "../../../../build/practice/01/maple"
New-Item -ItemType Directory -Force $out | Out-Null
'currentdir("{0}"):' -f $PWD.Path.Replace('\','/')
& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"
```

## 2. Run in a new worksheet

In Maple Input, paste the currentdir line printed by PowerShell first. Add both lines below to the same group and execute it.

```maple
destination := "../../../../build/practice/01/maple/maple.csv":
read "main.mpl":
```

## 3. Compare every row

Back in PowerShell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/maple.csv "$out/maple.csv"
```

The worksheet reports the Maple version and 65 cases. The last command closes maple.csv before printing the count.

A successful comparison starts with

```text
PASS E01 | 65 rows | 325 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation.

## Expected output

A_dust=3 and B_rad=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into 64 steps, including both limiting endpoints.

The scale factor converts conformal intervals to proper time. Its integral gives the age and its derivative changes sign at maximum size.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/maple.csv" | Select-Object -Index 32,64
```

The table has 65 rows without a header. Column 1 is 1, the example ID. Column 2 is k, the zero-based sample number from 0 to 64. These two complete lines come from the recorded run.

```csv
1,32,2.214297435588181,8,0,10.64289230676454,0
1,64,4.428594871176362,-1e-34,-4,21.28578461352909,-1e-33
```

| Column | Quantity | k = 32 | k = 64 | Meaning |
|---|---|---:|---:|---|
| 3 | Conformal time | 2.21429744 | 4.42859487 | Angle along one expansion and collapse cycle, in radians. |
| 4 | Size | 8 | -1e-34 | Scale factor in the chosen length unit. |
| 5 | Slope | 0 | -4 | Change in size per unit conformal time. |
| 6 | Age | 10.6428923 | 21.2857846 | Proper time accumulated by a comoving clock. |
| 7 | Residual | 0 | -1e-33 | Slope squared plus size squared minus 6 times size minus 16. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=32 the size reaches 8 and the derivative vanishes. At k=64 the size tends to zero after 21.2858 proper time units. Both singular endpoints are limits. A tiny final residual tests the expansion constraint.

![Verified figure for example 01](../../../../docs/echo/figures/history.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
