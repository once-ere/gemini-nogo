# 14 / Python / Which part of the distribution sources expansion?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Fermions.** A fermion mode is a single available wave state, occupied zero or one times. Its mean occupation is the probability of finding it filled. Flavor labels A and B distinguish two internal states of equal mass.

**Momentum scale.** x_mom is momentum divided by the warmer temperature expressed in energy units. k is the row number. n_plus = 1/(exp(x_mom) + 1) and n_minus = 1/(exp(2 x_mom) + 1) are thermal occupations of the sum and difference of the flavors at temperatures in the ratio two to one.

**Radiation source.** The radiation column is 0.64 times 120 x_mom^3 (n_plus + n_minus) divided by [7 pi^4 (1 + 1/16)]. Its integral over all nonnegative momenta is the dimensionless radiation coefficient r_rad = 0.64. The cooler contribution has weight (1/2)^4 = 1/16. The integral includes the tail beyond the last row.

**Coherence.** An off-diagonal entry of a density matrix gives an interference amplitude between different states. Visibility V measures the remaining contrast. Here V = 1/2 and coherence is V (n_plus - n_minus)/2. The energy depends on the sum, so it cannot determine this difference.

**Reading the program.** A local x is x_mom. The variables p and m, also called plus and minus, are n_plus and n_minus. The constant norm or normFD is the integral of their sum weighted by the cube of x. It includes both temperatures.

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
Set-Location -LiteralPath ./examples/14-radiation/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/14/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/14/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 49 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E14 | 49 rows | 245 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Sample dimensionless momentum x_mom=k/4. Compare two fermion populations whose temperatures differ by a factor of two.

The energy density uses the sum of occupations weighted by momentum cubed. Coherence uses their difference, so the two observables need separate columns.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,4
```

The table has 49 rows without a header. Column 1 is 14, the example ID. Column 2 is k, the zero-based sample number from 0 to 48. These two complete lines come from the recorded run.

```csv
14,0,0,0.5,0.5,0,0
14,4,1,0.2689414213699951,0.1192029220221175,0.04114603696251429,0.03743462483696939
```

| Column | Quantity | k = 0 | k = 4 | Meaning |
|---|---|---:|---:|---|
| 3 | Momentum | 0 | 1 | Momentum divided by the warmer temperature scale. |
| 4 | Warmer | 0.5 | 0.268941421 | Occupation of the warmer fermion mode. |
| 5 | Cooler | 0.5 | 0.119202922 | Occupation at half the warmer temperature. |
| 6 | Radiation | 0 | 0.041146037 | Contribution per unit x_mom before integration. |
| 7 | Coherence | 0 | 0.0374346248 | Remaining off-diagonal element, one quarter of the difference. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 both occupations equal one half but the radiation weight vanishes. At k=4 the momentum is one and the coherence is 0.037435. The sampled range ends at 12. The full radiation integral also includes its tail.

![Verified figure for example 14](../../../../docs/clock/figures/radiation.png)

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
