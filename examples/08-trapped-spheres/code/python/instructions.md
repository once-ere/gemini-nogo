# 08 / Python / When are both future light fronts shrinking?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Shell clock.** Dust is freely falling pressureless matter. Its composition fraction u_dust = sin(chi)^2 labels a shell at angle chi. L_dust sets the length unit and s_dust sets the profile. S = L_dust (1 + s_dust u_dust). asin gives the principal inverse sine.

**Areal radius.** eta_shell is the phase relative to maximum size. Dust clock time is t = S (eta_shell + sin(eta_shell)). A sphere of area 4 pi R^2 has R = S sin(chi) (1 + cos(eta_shell)). The shell speed is dR/dt = -sin(chi) tan(eta_shell/2).

**Null expansions.** Null means moving at light speed. Each expansion is fractional area change per unit advance of a light front, normalized to unit dust time at emission. theta_plus and theta_minus equal 2 (dR/dt plus or minus cos(chi))/R. Plus goes away from the center, minus toward it.

**Trapped or marginal.** A future trapped sphere has both expansions negative. If the outward one is zero and the inward one negative, the sphere is marginal. Tiny computed values near zero require a mathematical sign check. This local test alone does not locate a global event horizon.

**Reading the program.** The local angle eta, e or x is eta_shell. Its sine divided by one plus its cosine equals tan(eta_shell/2). The velocity v or vel is dR/dt. Add 0.2 to this velocity for the outward front and subtract it for the inward front before multiplying by 2/R.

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
Set-Location -LiteralPath ./examples/08-trapped-spheres/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/08/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/08/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 27 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E08 | 27 rows | 135 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

On the shell u_dust=0.96, use L_dust=1 and s_dust=2. The phase is (k-13) asin(0.2)/5, centered on the moment of rest.

The null expansions compare the shell speed with opposite light directions. Classify a future trapped sphere only when both rates are negative.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 23,24
```

The table has 27 rows without a header. Column 1 is 8, the example ID. Column 2 is k, the zero-based sample number from 0 to 26. These two complete lines come from the recorded run.

```csv
8,23,0.4027158415806616,2.320331865243833,5.493127717575844,1.01055635487309e-17,-0.1456365191437868
8,24,0.4429874257387277,2.545153364334035,5.445850098991587,-0.007579578816577024,-0.1544804272531024
```

| Column | Quantity | k = 23 | k = 24 | Meaning |
|---|---|---:|---:|---|
| 3 | Phase | 0.402715842 | 0.442987426 | Shell phase in radians, zero at maximum size. |
| 4 | Time | 2.32033187 | 2.54515336 | Proper dust time measured from that maximum. |
| 5 | Radius | 5.49312772 | 5.4458501 | Areal radius of the chosen sphere. |
| 6 | Outward rate | 1.01055635e-17 | -0.00757957882 | Fractional area change along the outgoing future light front. |
| 7 | Inward rate | -0.145636519 | -0.154480427 | Fractional area change along the ingoing future light front. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=23 the outward expansion is analytically zero and the inward one is negative. This is a marginal sphere. At k=24 both are negative. A sign on a rounding error at k=23 cannot establish trapping.

![Verified figure for example 08](../../../../docs/mach/figures/trapped.png)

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
