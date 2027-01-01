# 11 / Python / How does lost contrast affect a detector click?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Two alternatives.** A flavor is an internal label of a particle. Call the two possibilities A and B. A wave packet is a localized combination of waves. The basis moves with the packet to remove its common free evolution.

**Scalar clock.** A scalar assigns one real value to each spacetime event. Its change u_clock acts as elapsed time. gamma_loss is the loss rate per unit clock reading. Dephasing means loss of a stable relative wave angle, without changing the two flavor probabilities here.

**Analyzer.** The analyzer compares two waves at relative angle delta_scan = 2 pi u_clock. A click means a positive reading. V = exp(-gamma_loss u_clock) is the fringe visibility, the difference between maximum and minimum click probabilities divided by their sum. A click has probability (1 + V cos(delta_scan))/2.

**State and purity.** A density matrix stores probabilities on its diagonal and interference amplitudes elsewhere. Its eigenvalues are the probabilities in axes where the matrix is diagonal, here (1 + V)/2 and (1 - V)/2. Purity is their squared sum (1 + V^2)/2. A pure state has purity one.

**Reading the program.** The local t or tau is u_clock and v is V. A variable named px, p or fringe is the click probability at the current angle. The smaller eigenvalue (1 - V)/2 is called lambda in MATLAB. It equals the minimum probability over all analyzer angles.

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
Set-Location -LiteralPath ./examples/11-particle/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/11/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/11/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 41 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E11 | 41 rows | 205 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Scan the clock interval u_clock=k/20. The analyzer turns through angle 2 pi u_clock while the initial equal flavor weights stay fixed.

The off-diagonal coherence is multiplied by exp(-2 u_clock). Project onto the rotating analyzer to turn this contrast into a click probability.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,10
```

The table has 41 rows without a header. Column 1 is 11, the example ID. Column 2 is k, the zero-based sample number from 0 to 40. These two complete lines come from the recorded run.

```csv
11,0,0,1,1,1,0
11,10,0.5,0.3678794411714423,0.3160602794142788,0.5676676416183064,0.3160602794142788
```

| Column | Quantity | k = 0 | k = 10 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 0.5 | Elapsed scalar clock reading u_clock. |
| 4 | Visibility | 1 | 0.367879441 | Fraction of original interference contrast remaining. |
| 5 | Click chance | 1 | 0.316060279 | Probability of a positive analyzer reading. |
| 6 | Purity | 1 | 0.567667642 | Trace of the squared state, from one half to one. |
| 7 | Small eigenvalue | 0 | 0.316060279 | Smaller eigenvalue of the normalized two-state density matrix. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 a pure state clicks with certainty. At k=10 the analyzer has made half a turn. Its probability drops to 0.31606 while the visibility is still about 0.36788. The two columns measure different quantities.

![Verified figure for example 11](../../../../docs/clock/figures/particle.png)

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
