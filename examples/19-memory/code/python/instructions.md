# 19 / Python / Can an interference pattern partly return?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Continuum and spectrum.** A continuum has a continuous range of angular frequencies omega. The spectral density J_spec weights the squared coupling per frequency interval. In cutoff units it is (ln(2)/6) omega^5 exp(-omega). The cutoff sets the scale above which the exponential suppresses faster modes.

**Loss exponent.** x_time is time times the cutoff frequency. For a difference of one between the two forces, chi_loss = ln(2) times [1 - Re((1 - i x_time)^(-4))]. Here i^2 = -1 and Re takes the real part of a complex number. ln is the natural logarithm.

**Visibility.** V = exp(-chi_loss) is interference contrast divided by its initial value. Its rate of change equals minus V times the slope of chi_loss. A negative slope raises contrast while a nonnegative exponent keeps contrast at most one.

**Memory.** Earlier forces affect later motion of the same field modes. Partial recovery of contrast can occur as their phases realign. The comparison model forgets a fixed fraction in each equal time step and gives 2^(-x_time).

**Reading the program.** The input t is x_time. Python chi and C a give chi_loss. The rate column is the derivative of chi_loss with respect to x_time. To get the slope of visibility multiply that column by minus the current visibility.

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
Set-Location -LiteralPath ./examples/19-memory/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/19/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/19/python"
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
PASS E19 | 41 rows | 205 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Use elapsed time x_time=k/10 in inverse cutoff units. Set the force difference to one and normalize the late contrast to one half.

The field spectrum fixes a time-dependent loss exponent. A negative slope of this exponent lets the contrast rise even when the spectrum is positive.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 8,16
```

The table has 41 rows without a header. Column 1 is 19, the example ID. Column 2 is k, the zero-based sample number from 0 to 40. These two complete lines come from the recorded run.

```csv
19,8,0.8,0.9260248388417667,0.3961252464410399,-0.1851683816072157,0.5743491774985174
19,16,1.6,0.7268352613494087,0.4834365219418287,-0.1089733938850793,0.3298769776932235
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 0.8 | 1.6 | Elapsed time in inverse frequency units. |
| 4 | Exponent | 0.926024839 | 0.726835261 | Loss exponent chi_loss for the continuum of modes. |
| 5 | Visibility | 0.396125246 | 0.483436522 | Contrast remaining, equal to exp(-chi_loss). |
| 6 | Slope | -0.185168382 | -0.108973394 | Derivative of chi_loss with respect to elapsed time. |
| 7 | Constant rate | 0.574349177 | 0.329876978 | Comparison contrast that halves in each time unit. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the field model retains 0.39613. At k=16 it retains 0.48344. The constant-rate comparison keeps falling. The sign in the slope column explains the recovery without requiring negative probabilities.

![Verified figure for example 19](../../../../docs/tidal/figures/memory.png)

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
