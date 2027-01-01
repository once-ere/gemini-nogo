# 20 / Python / Where does the energy released by the source go?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Matter and field.** The excited matter state lies 1.2 energy units above its ground state. A quantum is one excitation of the wave oscillator. Vacuum means zero quanta. t_mode measures time in inverse angular frequency units. A transition exchanges energy between matter, field and coupling.

**Interaction.** X swaps the two matter levels. b lowers oscillator occupation, and its adjoint b dagger raises it. The term 0.2 X (b + b dagger) links neighboring occupation numbers with opposite matter states. The interaction column is its mean energy.

**Truncation.** Parity here fixes the matter level from whether occupation is even or odd. The calculation keeps 32 states numbered 0 through 31. Diagonalizing a matrix means finding independent patterns with definite energy. Repeating with 40 states checks sensitivity to the cutoff.

**Rotating-wave approximation.** Keep only transitions that conserve the number of matter plus field excitations. Starting excited in vacuum leaves two states. The full model also allows both systems to gain or lose a quantum together. The ground-state probability times 1.2 must equal field plus interaction energy for this initial state.

**Reading the program.** The input t is t_mode. The position in the state vector counts oscillator quanta from zero. Odd occupation selects the matter ground state, so its probability pg or ground sums those weights. In MATLAB mix is the interaction matrix and H includes both free energies.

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
Set-Location -LiteralPath ./examples/20-exchange/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/20/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/20/python"
New-Item -ItemType Directory -Force $out | Out-Null
python -m py_compile main.py
python main.py | Set-Content -Encoding ascii "$out/python.csv"
```

## 2. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/python.csv "$out/python.csv"
```

The script prints 25 rows. Redirection sends them to python.csv, so a quiet console is normal.

A successful comparison starts with

```text
PASS E20 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time to k/4. Keep field occupations 0 through 31.

A transition flips the matter state and changes occupation by one. Odd occupations carry ground-state probability. Adjacent amplitudes determine interaction energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 12,24
```

The table has 25 rows without a header. Column 1 is 20, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
20,12,3,0.2950499623883833,0.3091379118762129,0.3085003153831095,0.04555963948295054
20,24,6,0.7002196704000094,0.7587204047089258,0.7273769239644892,0.1128866805155221
```

| Column | Quantity | k = 12 | k = 24 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3 | 6 | Elapsed time in inverse oscillator frequency units. |
| 4 | Ground chance | 0.295049962 | 0.70021967 | Probability of finding matter in its lower state. |
| 5 | Two-state result | 0.309137912 | 0.758720405 | Probability after the rotating-wave approximation. |
| 6 | Field energy | 0.308500315 | 0.727376924 | Mean occupation in units of one field quantum. |
| 7 | Interaction | 0.0455596395 | 0.112886681 | Mean energy stored in the coupling. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=24 the ground probability is about 0.70022. Multiplying by 1.2 gives 0.84026, equal to the last two fields added together. The two-state approximation overestimates the transition probability.

![Verified figure for example 20](../../../../docs/tidal/figures/exchange.png)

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
