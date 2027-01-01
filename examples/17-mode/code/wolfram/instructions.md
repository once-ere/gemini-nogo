# 17 / WolframScript / What information remains after the wave returns?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Mode and vacuum.** A mode is one independent wave pattern, modeled as an oscillator. Its vacuum is the lowest energy state with zero excitations. Occupation is the mean excitation count. One energy unit equals the energy of one excitation. t_mode is physical time times the mode's angular frequency.

**Source and pointer.** The source is the system being measured. The pointer stores the response. Each has two states. Pauli matrices X, Y and Z measure signs along three axes. X swaps the states, Z changes the second sign, and Y swaps the two amplitudes and multiplies the new first by -i and second by i, where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.

**Displacement.** A branch means one source and pointer sign combination. One branch drives the field while the other stays in vacuum. The complex displacement is a coordinate of the driven wave in the plane of two oscillator components. Its squared magnitude gives that branch's occupation.

**Reading.** The overlap is the magnitude of the inner product of the two possible field states. It equals one when they coincide. The signal is the mean negative Y reading of the pointer. A relative phase, or difference of wave angles, can survive a return to vacuum. Interaction energy is stored in the coupling between systems.

**Reading the program.** The local t is t_mode. A complex a or displacement is the oscillator shift in the positive pointer branch. The local n or number is the mean occupation over both branches, half the squared magnitude of this shift. The interaction energy is its negative in these units.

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
Set-Location -LiteralPath ./examples/17-mode/code/wolfram
```

The entry point is `main.wls`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/17/wolfram/wolfram.csv`. The reference stays unchanged.

## 1. Evaluate the script

WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.

```powershell
$out = "../../../../build/practice/17/wolfram"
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
PASS E17 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder.

## Expected output

Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample oscillator time t_mode=k pi/16.

Only one of the two equal pointer branches drives the mode. Its occupation contributes with weight one half. A phase difference survives the closed orbit.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/wolfram.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 17, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
17,16,3.141592653589793,0.5,-0.5,0.6065306597126334,0.4288819424803534
17,32,6.283185307179586,0.,0.,1.,1.
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3.14159265 | 6.28318531 | Oscillator phase in radians. |
| 4 | Occupation | 0.5 | 0 | Mean number of field excitations across the two branches. |
| 5 | Interaction | -0.5 | 0 | Mean coupling energy in oscillator units. |
| 6 | Overlap | 0.60653066 | 1 | Magnitude of the overlap of the two possible field states. |
| 7 | Signal | 0.428881942 | 1 | Mean pointer reading along the negative Y direction. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mode carries 0.5 energy units and the interaction carries -0.5. At k=32 the field returns to vacuum while the pointer signal reaches one. A near-zero occupation at that row is expected.

![Verified figure for example 17](../../../../docs/tidal/figures/mode.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
