# 09 / Python / Which points lie on the physical trapping boundary?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Labels and clock.** chi measures material angle from the center. A shell has composition u_dust = sin(chi)^2. L_dust fixes the central length and s_dust sets the mass profile. Dust time t is zero when all shells are at rest. The model keeps only -pi L_dust < t < pi L_dust.

**Crossing.** A marginal sphere has zero outward fractional area growth along future light rays and negative inward growth. The family of such spheres forms a tube. For the chosen parameters the formal crossing time is t_A = (1 + 2 u_dust)(pi - 2 chi + sin(2 chi)).

**Causal character.** X_rad is radial distance per unit angle at fixed time. X_A is its value at crossing. The slope t_A' is change in crossing time per unit angle. In units with light speed one, positive X_A^2 - (t_A')^2 means the tube is spacelike. Nearby points along it cannot signal each other locally.

**Physical interval.** Keep the contracting part with 0 < t_A < pi in the chosen units. The dashed continuation lies outside the model. Bisection locates a boundary by repeatedly halving an interval that brackets the crossing.

**Reading the program.** The argument x is chi and u is u_dust. The slope variable, also called dt or d, is the derivative of t_A with respect to chi. The value radial, X in C and a in Rust, is X_A. The last column subtracts the squared slope from X_A squared. The graph plots crossing time against angle.

### Reading the commands

**Files and commands.** A repository is the project and its history. The root is its top folder. A path gives a file's location. A slash separates folders, a dot means here and two dots mean the parent. A source file contains the instructions for a program. A build prepares a runnable program. A runtime executes it.

**Tables and tests.** CSV means comma-separated values. A headerless file starts with data. Column 1 identifies the example. Column 2 is k, its row number starting at zero. Together these keys identify one case. Columns 3 through 7 are numbers. The reference is the saved calculation. A comparison checks a separate new run.

**Precision.** The grid is the list of inputs. Finite numbers exclude infinity and undefined results. The absolute error is the magnitude of the difference. A tolerance is the largest accepted error. In a number, e-10 means multiply by 10^(-10). Rounding can leave a tiny nonzero residual where a formula gives zero.

**PowerShell.** A shell runs typed commands. Set-Location changes the current folder. A name starting with $ holds a value. $out is the practice folder and $PWD is the current location. A pipe sends results to another command. Quotes group text. New-Item creates a directory and Out-Null hides routine output. The ampersand runs a named program.

**Reading results.** Get-Content reads lines. Select-Object -Index picks lines by zero-based number. Python is the language used to compare files. PASS means the specified comparison succeeded. A PDF is a fixed-layout document. The example label E followed by digits is its number.

**Python and its tools.** CPython is the standard interpreter for Python code. The -m option runs a module, a named unit of code. py_compile translates source to bytecode, instructions for the interpreter. An assertion stops a failed check. The -O option can disable it. Set-Content writes plain text and ASCII specifies a basic character encoding.

**Figures.** TeX typesets formulas. LaTeX is a collection of TeX commands. TikZ draws from coordinates. pdfLaTeX produces a PDF. Disabling shell escape prevents the drawing from running external commands. Resolve-Path finds a full path. Push-Location saves the old folder and Pop-Location restores it. finally runs even after an error. mpmath computes with adjustable precision.

[Printable instructions](instructions.pdf) · [Source](main.py) · [Full expected CSV](../../results/python.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/09-trapping-tube/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/09/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/09/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 33 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E09 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Set L_dust=1 and s_dust=2. Sample material angles chi=k pi/64. Apply the open time window 0 < time < pi before interpreting the metric.

Differentiate the crossing time with respect to shell angle. Compare its squared slope with the squared radial scale to determine the causal character.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 26,28
```

The table has 33 rows without a header. Column 1 is 9, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
9,26,1.276272015520854,3.240953507208426,-9.099668777567622,13.1661447632782,90.54339606615888
9,28,1.374446785945534,2.267125062738331,-10.65693189249864,13.62126898311445,71.96877134900119
```

| Column | Quantity | k = 26 | k = 28 | Meaning |
|---|---|---:|---:|---|
| 3 | Angle | 1.27627202 | 1.37444679 | Material angle from center toward equator, in radians. |
| 4 | Time | 3.24095351 | 2.26712506 | Formal time when the outgoing expansion vanishes. |
| 5 | Slope | -9.09966878 | -10.6569319 | Derivative of crossing time with respect to angle. |
| 6 | Radial scale | 13.1661448 | 13.621269 | Proper radial length per angular step at the crossing. |
| 7 | Difference | 90.5433961 | 71.9687713 | Radial scale squared minus slope squared. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=26 the time exceeds pi, excluding the point. At k=28 the time is about 2.267 and the last column is positive. The physical boundary is spacelike there. Only k=27 through 31 are inside the window.

![Verified figure for example 09](../../../../docs/mach/figures/tube.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.

## Rebuild the figure

Optional with pdfLaTeX and TikZ. The plot reads the recorded Python table, recreates vector art in figures and writes draw.pdf in your practice directory.

[Drawing program](plot.py)

```powershell
python plot.py
$dest = (Resolve-Path $out).Path
Push-Location ../../figures
try { pdflatex -no-shell-escape "-output-directory=$dest" draw.tex }
finally { Pop-Location }
```
