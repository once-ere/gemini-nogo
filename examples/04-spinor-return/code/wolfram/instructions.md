# 04 / WolframScript / How much of the spinor moves into its second component?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Components and modes.** A spinor is a wave with components mixed by spin rotations. The two entries here are amplitudes in a chosen pair of basis states. n labels a wave pattern. epsilon_spin is the gluing sign relating spinors at opposite representatives of one place. The signed spatial frequency is lambda_n = epsilon_spin (-1)^n (n + 3/2).

**Evolution.** mu_mass is mass times the scale factor. The Hamiltonian is the matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass) and both other entries equal lambda_n. Its positive energy E_n is the square root of lambda_n^2 + mu_mass^2.

**Return.** One circuit lasts pi in conformal time, the time light measures on the unit map. U_n propagates the coefficients of mode n. Its column labels U11 and U21 give the first and second final coefficients for input (1,0). With i^2 = -1 they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i lambda_n sin(pi E_n)/E_n.

**Transfer weight.** For real components x_real and x_imag of a complex amplitude x_real + i x_imag, squared magnitude is x_real^2 + x_imag^2. The two weights sum to one. The second weight depends on the choice of basis. It does not count newly created particles.

**Reading the program.** The local mass m or mu is mu_mass. The off-diagonal entry l, ell, lam or lambda is lambda_n. H or h is the two-component Hamiltonian and U or u its evolution over one circuit. In C, c and d are the real and imaginary parts of U11 and b is the imaginary part of U21.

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
Set-Location -LiteralPath ./examples/04-spinor-return/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/04/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/04/wolfram"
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

The console ends with 32 cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten.

A successful comparison starts with

```text
PASS E04 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to (0,+1), (0,-1), (2,+1) and (2,-1).

Evolve the first basis vector for pi conformal units. Squaring the magnitude of the lower amplitude gives the transfer weight.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 0,16
```

The table has 32 rows without a header. Column 1 is 4, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
4,0,1.5,0.,0.,1.,1.
4,16,2.5,0.,-0.8,-0.6,0.36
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
