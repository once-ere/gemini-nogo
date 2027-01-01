# 12 / Python / Which pair of fermions keeps its interference?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Two packets.** A fermion is a particle for which exchanging two identical particles reverses the wave amplitude's sign. Each of two localized packets holds one fermion. Its two possible internal labels A and B carry numerical charges +1/2 and -1/2 that control how phases rotate.

**Paired alternatives.** Write the left label first. Matching compares AA with BB, whose charges sum to +1 and -1. Opposite compares AB with BA, each of total charge zero. The plus sign between alternatives means coherent addition of amplitudes, each weighted by 1/sqrt(2) for a normalized equal pair.

**Contrast.** u_clock is elapsed scalar clock reading. gamma_loss sets the dephasing rate. One shared random phase multiplies interference by exp(-gamma_loss u_clock times the squared total charge difference). Independent phases instead add the two squared local differences. Visibility V is the remaining fraction of initial contrast.

**Negativity.** Each occupied packet acts as a qubit, a two-state system. Transpose the density matrix in just the right label. The sum of absolute values of its negative eigenvalues measures entanglement. For the matching state this equals half its visibility. Sixteen occupations count all empty or filled choices for four single-particle states.

**Reading the program.** The time t or tau is u_clock. An array q lists total charges of AA, AB, BA and BB in that order. The argument of the exponential depends on the square of a difference of entries. Read the last output as half the matching contrast.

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
Set-Location -LiteralPath ./examples/12-pairs/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/12/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/12/python"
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
PASS E12 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one fermion in each of two packets.

A shared disturbance responds to the squared difference in total charge. Opposite arrangements have equal totals, while matching alternatives differ by two.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 12, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
12,0,0,1,1,1,0.5
12,8,0.25,0.1353352832366127,1,0.3678794411714423,0.06766764161830635
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 0.25 | Elapsed scalar clock reading. |
| 4 | Matching | 1 | 0.135335283 | Contrast between two positive and two negative charges. |
| 5 | Opposite | 1 | 1 | Contrast between opposite orderings of unlike charges. |
| 6 | Independent | 1 | 0.367879441 | Contrast if each packet feels separate phase noise. |
| 7 | Negativity | 0.5 | 0.0676676416 | Entanglement measure for the matching two-qubit state. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the matching pair retains about 0.13534. Opposite arrangements keep unit visibility. Independent disturbances leave 0.36788. The matching pair's negativity is half its remaining contrast.

![Verified figure for example 12](../../../../docs/clock/figures/pairs.png)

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
