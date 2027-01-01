# 01 / WolframScript / When does the universe stop growing?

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

**Wolfram Language.** WolframScript is a command-line program. Its kernel evaluates formulas in the script named after -file. Global symbols are names assigned in that session. Starting a separate process isolates those names. A license enables the installed kernel.

**Locations and errors.** Resolve-Path gives the complete location of the source. Push-Location saves the current folder and changes to the output folder. Pop-Location restores it. A finally block runs even after failure. $LASTEXITCODE stores the last program's status. The -ne comparison means unequal, and throw stops on a reported error.

[Printable instructions](instructions.pdf) · [Source](main.wls) · [Full expected CSV](../../results/wolfram.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/01-expansion/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/01/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/01/wolfram"
New-Item -ItemType Directory -Force $out | Out-Null
$ws = "C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe"
$src = (Resolve-Path ./main.wls).Path
Push-Location $out
try {
  & $ws -file $src
  if ($LASTEXITCODE -ne 0) { throw "WolframScript failed" }
} finally { Pop-Location }
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/wolfram.csv "$out/wolfram.csv"
```

The console ends with 65 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E01 | 65 rows | 325 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

A_dust=3 and B_rad=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into 64 steps, including both limiting endpoints.

The scale factor converts conformal intervals to proper time. Its integral gives the age and its derivative changes sign at maximum size.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 32,64
```

The table has 65 rows without a header. Column 1 is 1, the example ID. Column 2 is k, the zero-based sample number from 0 to 64. These two complete lines come from the recorded run.

```csv
1,32,2.214297435588181,8.,0.,10.642892306764542,0.
1,64,4.428594871176362,0.,-4.,21.285784613529085,0.
```

| Column | Quantity | k = 32 | k = 64 | Meaning |
|---|---|---:|---:|---|
| 3 | Conformal time | 2.21429744 | 4.42859487 | Angle along one expansion and collapse cycle, in radians. |
| 4 | Size | 8 | 0 | Scale factor in the chosen length unit. |
| 5 | Slope | 0 | -4 | Change in size per unit conformal time. |
| 6 | Age | 10.6428923 | 21.2857846 | Proper time accumulated by a comoving clock. |
| 7 | Residual | 0 | 0 | Slope squared plus size squared minus 6 times size minus 16. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=32 the size reaches 8 and the derivative vanishes. At k=64 the size tends to zero after 21.2858 proper time units. Both singular endpoints are limits. A tiny final residual tests the expansion constraint.

![Verified figure for example 01](../../../../docs/echo/figures/history.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
