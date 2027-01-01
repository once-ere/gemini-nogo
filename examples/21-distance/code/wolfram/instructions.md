# 21 / WolframScript / Does separation reverse which pair is protected?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Geometry.** A quadrupole describes the directional part of the second moment of mass after removing its direction-independent part. Parallel devices have aligned axes. d_sep is separation and omega is angular frequency. With light speed one, x_sep = omega d_sep is the phase across that separation.

**Projection.** Retain the part perpendicular to the wave direction and subtract its average diagonal component in that plane. This is the transverse traceless projection. For direction cosine mu_dir relative to the separation axis its averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.

**Correlation.** B_corr is the weighted average of cos(x_sep mu_dir), divided by the same integral with cosine replaced by one. The two normalized collective responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is 1 - abs(B_corr), where abs means absolute value.

**Contrast.** Matching means the two changes have the same sign. Opposite means reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and 2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign of the correlation.

**Reading the program.** The local x or sep is x_sep. Integration runs over the direction cosine mu_dir, usually called u or mu. A local b is B_corr. The last result is the smaller response eigenvalue, whereas the two preceding results are visibilities.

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
Set-Location -LiteralPath ./examples/21-distance/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/21/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/21/wolfram"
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

The console ends with 33 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E21 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Use parallel quadrupoles separated along the third axis. Sample separation in phase units x_sep=k pi/8 for one narrow band.

Average the direction-dependent cosine with the projected polarization weight. Normalize the result to one at zero distance before computing the two visibilities.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 21, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
21,0,0.,1.,0.0625,1.,0.
21,8,3.141592653589793,-0.42961105130155636,0.4535149776295657,0.13781242755570125,0.5703889486984437
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Separation | 0 | 3.14159265 | Angular frequency times distance with light speed one. |
| 4 | Correlation | 1 | -0.429611051 | Normalized spatial correlation of the tides. |
| 5 | Matching | 0.0625 | 0.453514978 | Visibility for aligned changes of shape. |
| 6 | Opposite | 1 | 0.137812428 | Visibility for changes with opposite signs. |
| 7 | Small eigenvalue | 0 | 0.570388949 | One minus the absolute correlation, nonnegative in exact arithmetic. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the opposite pair keeps all contrast. At k=8 the devices are half a wavelength apart and the correlation is negative. Matching changes now keep more contrast. A tiny negative eigenvalue at zero distance is roundoff.

![Verified figure for example 21](../../../../docs/tidal/figures/distance.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
