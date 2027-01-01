# 02 / WolframScript / Can a returning light pulse change color?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Spatial identification.** On the unit three-sphere, opposite points q and -q represent the same physical place. They are two lifts, or representatives, of that place. Light travels half a great circle, angle pi, between them. Each ray returns at a later time.

**Time and size.** a is the scale converting map lengths to physical lengths. Conformal time eta counts light travel on the unit map. Proper time t is wristwatch time, with dt = a d(eta). A_dust and B_rad are lengths set by pressureless matter and radiation. The size is A_dust (1 - cos(eta)) + B_rad sin(eta).

**Emission phase.** phi_echo = atan(A_dust/B_rad) is the principal inverse tangent of the ratio. The offset d_echo equals the launch value of eta minus phi_echo. Add pi to launch time in conformal units to get return time.

**Redshift and delay.** a_launch is the size at emission and a_return is the size at reception. z_red = a_return/a_launch - 1 is the fractional change in wavelength. Positive means stretching. The delay is the integral of a over the light trip in conformal time. Its value alone need not fix the redshift.

**Reading the program.** The constants dustLength and radiationLength (DUST and RADIATION in Rust) are A_dust and B_rad. The size function takes conformal time. Python uses eta_e and eta_r for the two times. Rust uses a_launch and a_return for the sizes. Only the size ratio gives one plus the redshift.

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
Set-Location -LiteralPath ./examples/02-light-echo/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/02/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/02/wolfram"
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

The console ends with 31 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E02 | 31 rows | 155 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Use A_dust=3, B_rad=4 and phi_echo=atan(3/4). Launch at (k+1) phi_echo/16 and receive pi conformal time units later.

A ray returns to the same spatial point at a later event. The size ratio sets its redshift while the difference of integrated ages gives the delay.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 7,15
```

The table has 31 rows without a header. Column 1 is 2, the example ID. Column 2 is k, the zero-based sample number from 0 to 30. These two complete lines come from the recorded run.

```csv
2,7,-0.3217505543966422,1.4188611699158102,4.58113883008419,2.228743535462329,18.911610941274517
2,15,0.,3.,3.,0.,19.42477796076938
```

| Column | Quantity | k = 7 | k = 15 | Meaning |
|---|---|---:|---:|---|
| 3 | Offset | -0.321750554 | 0 | Launch phase minus phi_echo, in radians. |
| 4 | Launch size | 1.41886117 | 3 | Scale factor when light leaves the observer. |
| 5 | Return size | 4.58113883 | 3 | Scale factor when light reaches the observer again. |
| 6 | Redshift | 2.22874354 | 0 | Return size divided by launch size, minus one. |
| 7 | Delay | 18.9116109 | 19.424778 | Elapsed proper time on the observer's clock. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=7 the return size exceeds the launch size, stretching the wavelength. At k=15 both sizes equal 3. The color shift vanishes even though the observer waits about 19.4248 time units.

![Verified figure for example 02](../../../../docs/echo/figures/echo.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
