# 13 / MATLAB / Where does the energy balance fail?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Operators.** I leaves the two components unchanged. Pauli matrix X swaps them and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase charges. Applying a matrix to its eigenstate multiplies that state by a number. The initial positive X eigenstate is an equal sum of both components.

**Energy.** The Hamiltonian H_energy generates time evolution and represents energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The mean energy is the average predicted over repeated preparations.

**Phase loss.** u_clock is elapsed scalar time. gamma_loss is the dephasing rate. X polarization, the mean sign of an X reading, decays as V = exp(-gamma_loss u_clock). The density matrix stores the state. It commutes with the Hamiltonian here, meaning either order of multiplication gives the same result.

**Deficit.** The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and the deficit is (1 - V)/4. Energy conservation would require another system to gain this amount. The unchanged clock supplies no such term.

**Reading the program.** The local t or tau is u_clock. H or h includes mixing and Q or z is q_flavor. In matrix calculations rho is the two-state density matrix. A variable off gives one off-diagonal entry, V/2. The deficit subtracts the current mixed energy from its initial value 2.25.

### Reading the commands

**Files and commands.** A repository is the project and its history. The root is its top folder. A path gives a file's location. A slash separates folders, a dot means here and two dots mean the parent. A source file contains the instructions for a program. A build prepares a runnable program. A runtime executes it.

**Tables and tests.** CSV means comma-separated values. A headerless file starts with data. Column 1 identifies the example. Column 2 is k, its row number starting at zero. Together these keys identify one case. Columns 3 through 7 are numbers. The reference is the saved calculation. A comparison checks a separate new run.

**Precision.** The grid is the list of inputs. Finite numbers exclude infinity and undefined results. The absolute error is the magnitude of the difference. A tolerance is the largest accepted error. In a number, e-10 means multiply by 10^(-10). Rounding can leave a tiny nonzero residual where a formula gives zero.

**PowerShell.** A shell runs typed commands. Set-Location changes the current folder. A name starting with $ holds a value. $out is the practice folder and $PWD is the current location. A pipe sends results to another command. Quotes group text. New-Item creates a directory and Out-Null hides routine output. The ampersand runs a named program.

**Reading results.** Get-Content reads lines. Select-Object -Index picks lines by zero-based number. Python is the language used to compare files. PASS means the specified comparison succeeded. A PDF is a fixed-layout document. The example label E followed by digits is its number.

**MATLAB.** MATLAB is a language and environment for numerical arrays. A function is a named calculation. Its filename stem is the name before .m. An argument is the value supplied in parentheses. Here it is the path of the new table. A license enables the installed software.

**Batch mode.** The -batch option runs the function without an interactive desktop and then exits. Single quotes mark the output filename inside the command. The function checks the shape, meaning the number of rows and columns, and rejects nonfinite entries. The outer double quotes let PowerShell substitute the practice folder.

[Printable instructions](instructions.pdf) · [Source](clock_energy.m) · [Full expected CSV](../../results/matlab.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/13-energy/code/matlab
```

The entry point is `clock_energy.m`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/13/matlab/matlab.csv`. The reference stays unchanged.

## 1. Run the MATLAB function

Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.

```powershell
$out = "../../../../build/practice/13/matlab"
New-Item -ItemType Directory -Force $out | Out-Null
$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
& $matlab -batch "clock_energy('$out/matlab.csv')"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/matlab.csv "$out/matlab.csv"
```

MATLAB reports 25 cases passed after checking the table shape and finite values. The function saves matlab.csv.

A successful comparison starts with

```text
PASS E13 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If MATLAB cannot find clock_energy, check that PowerShell is in the folder holding clock_energy.m. Omit the .m extension in the call.

## Expected output

Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and mixing strengths zero and 0.25.

The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to it, so its mean energy falls without a compensating source.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/matlab.csv" | Select-Object -Index 0,16
```

The table has 25 rows without a header. Column 1 is 13, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
13,0,0,2,2.25,-0.5,0
13,16,1,2,2.033833820809153,-0.06766764161830635,0.2161661791908469
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 1 | Elapsed scalar clock reading. |
| 4 | Control | 2 | 2 | Mean energy without mixing. |
| 5 | Mixed energy | 2.25 | 2.03383382 | Mean energy including flavor mixing. |
| 6 | Rate | -0.5 | -0.0676676416 | Change of mixed energy per unit clock reading. |
| 7 | Deficit | 0 | 0.216166179 | Initial mixed energy minus current mixed energy. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mixed energy is about 2.03383. Subtract it from the initial 2.25 to recover a deficit of 0.21617. The nonzero deficit is the expected outcome of this deliberately incompatible model.

![Verified figure for example 13](../../../../docs/clock/figures/energy.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
