# 03 / Python / Which wave patterns survive the spatial identification?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Spinor and identification.** A spinor is a wave with components that transform together under rotations. A full rotation reverses its sign. Represent each place by two opposite points of a unit three-sphere. The gluing sign epsilon_spin tells how to identify the spinor values there in the chosen frame.

**Frame and sign convention.** Transport a basis by left multiplication on the sphere viewed as the group of unit quaternions. In this frame the spatial Dirac operator, the first derivative operator for spinors, acts on constant spinors as +3/2. Its derivative matrices are i times the three Pauli spin matrices, with i^2 = -1.

**Modes and spectrum.** n = floor(k/2) labels a wave pattern. floor rounds down. Even k uses epsilon_spin = +1, odd k uses -1. An eigenvalue is the factor multiplying a pattern under the operator. Here lambda_n = epsilon_spin (-1)^n (n + 3/2). Its multiplicity (n + 1)(n + 2) counts independent patterns with this value.

**Energy.** mu_mass is mass times the scale factor. Energy in conformal units is the positive square root of lambda_n^2 + mu_mass^2. Dividing by the scale factor gives the corresponding local energy. Squaring discards the sign.

**Reading the program.** A local l, ell, lam or lambda stores lambda_n. A sign s, eps or sgn denotes epsilon_spin. An odd row chooses its negative value. The constant 4 under the square root is mu_mass squared, with mu_mass equal to 2.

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
Set-Location -LiteralPath ./examples/03-spin-spectrum/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/03/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/03/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 16 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E03 | 16 rows | 80 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive gluing and the next uses negative gluing.

The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring that value removes the sign in the energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 0,1
```

The table has 16 rows without a header. Column 1 is 3, the example ID. Column 2 is k, the zero-based sample number from 0 to 15. These two complete lines come from the recorded run.

```csv
3,0,0,1,1.5,2,2.5
3,1,0,-1,-1.5,2,2.5
```

| Column | Quantity | k = 0 | k = 1 | Meaning |
|---|---|---:|---:|---|
| 3 | Mode n | 0 | 0 | Nonnegative level number on the covering sphere. |
| 4 | Gluing sign | 1 | -1 | Choice of how to identify spinors at antipodal points. |
| 5 | Eigenvalue | 1.5 | -1.5 | Signed spatial Dirac eigenvalue in conformal units. |
| 6 | Multiplicity | 2 | 2 | Number of independent states at this level. |
| 7 | Energy | 2.5 | 2.5 | Positive square root of eigenvalue squared plus mass squared, with mass 2. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 and k=1 the spatial eigenvalue changes from +1.5 to -1.5. Each has two states and positive energy 2.5. Measuring the energy alone cannot distinguish these two gluing choices.

![Verified figure for example 03](../../../../docs/echo/figures/levels.png)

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
