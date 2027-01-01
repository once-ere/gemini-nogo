# 18 / Python / What does a sharper reading cost the source?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Source and pointer.** A source is a two-state system to be measured. A pointer is a second system whose final sign supplies a reading. Pauli matrix Z assigns +1 and -1 to the source alternatives. X swaps them. Mean Z is the plus probability minus the minus probability. Mean X probes interference.

**Strength.** g_source and g_pointer set source and pointer coupling to a wave mode. For g_source = 1/4 the measurement strength m_read = sin(2 pi g_pointer) is the difference in plus-reading probabilities for definite source signs. The likelihoods are (1 + m_read)/2 and (1 - m_read)/2.

**Conditioning.** With initial mean Z equal to 0.6, the chance of a plus reading is p_plus = (1 + 0.6 m_read)/2. Selected Z means the mean among runs with that reading, (0.6 + m_read)/(1 + 0.6 m_read). This calculation assumes that a reading has occurred. It does not explain why one particular result occurred.

**Disturbance and reversal.** Average X includes both results. Divide by its initial value 0.8 to obtain the retained contrast v_keep. A sharp reading distinguishes the signs perfectly. In the reversal test a sharp measurement has p_plus equal to the initial plus weight and r_keep is the probability of no random projection of the memory. A projection keeps only the recorded alternative.

**Reading the program.** The program uses pointerCoupling in Maple, MATLAB and Wolfram, and g_pointer elsewhere. The strength m_read is a difference between two conditional probabilities. In MATLAB the two terms pos and neg are joint probabilities. Their sum is p_plus. Maple computes that sum directly. The last output is 0.8 times v_keep.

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
Set-Location -LiteralPath ./examples/18-instrument/code/python
```

The entry point is `main.py`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/18/python/python.csv`. The reference stays unchanged.

## 1. Compile and run

Compilation checks syntax. Save the script's printed rows as plain text.

```powershell
$out = "../../../../build/practice/18/python"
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
PASS E18 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active.

## Expected output

Set source coupling to 1/4 and pointer coupling to k/128. The initial source probabilities are 0.8 and 0.2.

Weight the two likelihoods by the initial probabilities. Normalize the selected state by the chance of that reading. Ignoring the result instead averages both branches.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/python.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 18, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
18,16,0.125,0.7071067811865476,0.7121320343559643,0.9177418779992566,0.5656854249492379
18,32,0.25,1,0.8,1,0
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Coupling | 0.125 | 0.25 | Pointer coupling in oscillator units. |
| 4 | Strength | 0.707106781 | 1 | Difference between the two plus-reading likelihoods. |
| 5 | Plus chance | 0.712132034 | 0.8 | Probability that the record says plus. |
| 6 | Selected Z | 0.917741878 | 1 | Mean source Z given that the record says plus. |
| 7 | Average X | 0.565685425 | 0 | Mean source X with the record discarded. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 a plus reading has probability 0.71213 and leaves mean Z about 0.91774. At k=32 the readout is sharp. The unconditional X component vanishes. Divide X by 0.8 for the retained contrast fraction.

![Verified figure for example 18](../../../../docs/tidal/figures/instrument.png)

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

Example 18 also has reversal.py. With mpmath 1.3.0, run python reversal.py for the three return probabilities 0.68, 0.84 and 1.

[Matrix verification](reversal.py)
