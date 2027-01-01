# 24 / WolframScript / Can the same matter counts give different motions?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Dust and labels.** Dust means freely falling particles with negligible pressure. The composition fraction u_dust labels a layer. Its value is 1/2 at the test layer. Counted rest mass per angular step in gravitational units is w_dust = 3 u_dust. Set light speed and central length to one. Time and length then share a unit.

**Turn time.** A layer turns when it stops expanding. B_turn is the signed time of the outermost turn relative to the center. Each layer turns at t = B_turn u_dust, where t is proper time from the central turn. The angle eta_shell measures progress around the expansion and collapse cycle. Zero is the turn.

**Measured geometry.** R is the radius inferred from surface area 4 pi R^2. Its time derivative is positive on expansion. X_rad converts a small change in the material angle into a proper radial distance at a fixed time. A positive X_rad keeps neighboring layers ordered.

**I1 and the comparison.** I1 asks whether matter alone fixes free fall under fixed laws. Synchronous rest means all layers turn together. Only the middle row obeys that law. Other rows deliberately drop it while keeping the same particle counts and binding law.

**Reading the program.** The local phase is eta_shell and offset is B_turn. The shape factor is one plus the cosine of the phase. The speed is the time derivative of R. The last result, scale or radialScale, gives X_rad at fixed time, including the change of turn time across layers.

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
Set-Location -LiteralPath ./examples/24-turn-times/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/24/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/24/wolfram"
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

The console ends with 17 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E24 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Use k = 0 through 16 and eta_shell = (k - 8)/64. Test the layer u_dust = 1/2 at t = 0.

Set B_turn = -2 (eta_shell + sin(eta_shell)). Add B_turn tan(eta_shell/2) to 1 + cos(eta_shell) for X_rad. This derivative holds time fixed.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 0,16
```

The table has 17 rows without a header. Column 1 is 24, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
24,0,-0.125,0.4993494667704554,1.4086964799618795,0.0442518083769903,1.9609476247964184
24,16,0.125,-0.4993494667704554,1.4086964799618795,-0.0442518083769903,1.9609476247964184
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Phase | -0.125 | 0.125 | Signed angle eta_shell in radians. |
| 4 | Turn offset | 0.499349467 | -0.499349467 | B_turn in central time units. |
| 5 | Radius | 1.40869648 | 1.40869648 | R at the test layer. |
| 6 | Speed | 0.0442518084 | -0.0442518084 | Signed change of R per unit time. |
| 7 | Radial scale | 1.96094762 | 1.96094762 | X_rad at fixed time, positive in each test. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

Rows 0 and 16 have the same radius and opposite speeds. Row 8 has simultaneous rest. This tests why a common turn time is needed to recover the geometry from the counts.

![Verified figure for example 24](../../../../docs/mach/figures/turns.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
