# 16 / Python / How much interference survives unlimited expansion?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Scale and time.** a is size relative to the start. z_inv = 1/a is the inverse scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a physical field whose value labels time. Its reading changes more slowly per unit proper time as the universe expands.

**Expansion law.** s_clock controls the clock energy, r_rad gives radiation strength and alpha_trace weights the quantum correction to the stress tensor trace. The dimensionless expansion rate h_rate is the smaller positive solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.

**Elapsed clock reading.** u_clock is the integral of s_clock/(a^4 h_rate) from size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from the final inverse scale to one. For positive radiation the latter integrand tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can stay finite.

**Visibility.** V = exp(-gamma_loss u_clock) is the remaining fraction of interference contrast. gamma_loss is the rate of phase loss. The three columns use different radiation strengths. Infinite proper time is represented only by a limiting row.

**Reading the program.** The input z is z_inv and r is r_rad. The integration variable is inverse scale. In C, x and w store the numerical integration nodes and weights. A result called t or time is u_clock for r_rad = 0.64. It is a scalar reading, distinct from proper time.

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
Set-Location -LiteralPath ./examples/16-visibility/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/16/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/16/python"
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
PASS E16 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Step through inverse scale z_inv=1-k/32 with clock parameter 0.6. Repeat the integral for radiation strengths 0.16, 0.64 and 2.56.

Integrate from z_inv to one so the infinite future becomes a regular endpoint at zero. Exponentiating minus twice the clock interval gives the remaining contrast.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,32
```

The table has 33 rows without a header. Column 1 is 16, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
16,0,1,0,1,1,1
16,32,0,0.693145862216316,0.09167325100934376,0.2500006591726837,0.4802518947482213
```

| Column | Quantity | k = 0 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Inverse scale | 1 | 0 | Reciprocal of the scale factor, decreasing from one to zero. |
| 4 | Clock interval | 0 | 0.693145862 | Integrated scalar time for radiation strength 0.64. |
| 5 | Low radiation | 1 | 0.091673251 | Visibility with strength 0.16. |
| 6 | Central case | 1 | 0.250000659 | Visibility with strength 0.64. |
| 7 | High radiation | 1 | 0.480251895 | Visibility with strength 2.56. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 each visibility is one. At k=32 the central clock interval tends to 0.693146 and its contrast tends to 0.250001. This row represents the limit at infinite proper time.

![Verified figure for example 16](../../../../docs/clock/figures/visibility.png)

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
