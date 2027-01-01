# 18 / C17 / What does a sharper reading cost the source?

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

**Windows and Linux.** C17 is the 2017 revision of the C language. WSL2 runs a Linux kernel on Windows. Ubuntu is the Linux distribution used here. Bash is its command shell. pwd prints the current folder. PATH lists places to look for programs. A variable such as cc stores a name and $cc retrieves it. An executable file passes the -x test.

**Compiler and tests.** Clang translates C to machine instructions using LLVM compiler tools. LD_LIBRARY_PATH locates shared code. CMake reads CMakeLists.txt, takes sources from -S and creates build files under -B. A -D argument sets an option. Release enables optimization. CTest runs the registered test. The > sign writes output to a file. sed prints the requested lines, counting from one.

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/18-instrument/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/18/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/18/c"
llvm="$PWD/../../../../build/llvm/runtime/usr"
cc=clang
if [ -x "$llvm/lib/llvm-20/bin/clang" ]; then
  cc="$llvm/lib/llvm-20/bin/clang"
  export LD_LIBRARY_PATH="$llvm/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}"
fi
```

## 3. Build, test and run

Use a separate build tree so CMake leaves the sources untouched.

```bash
cmake -S . -B "$out" -DCMAKE_C_COMPILER="$cc" -DCMAKE_BUILD_TYPE=Release
cmake --build "$out"
ctest --test-dir "$out" --output-on-failure
"$out/instrument" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable instrument then produces 33 data rows.

A successful comparison starts with

```text
PASS E18 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Set source coupling to 1/4 and pointer coupling to k/128. The initial source probabilities are 0.8 and 0.2.

Weight the two likelihoods by the initial probabilities. Normalize the selected state by the chance of that reading. Ignoring the result instead averages both branches.

Display the two cases explained below in Bash.

```bash
sed -n '17p;33p' "$out/c.csv"
```

The table has 33 rows without a header. Column 1 is 18, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
18,16,0.125,0.7071067811865475,0.7121320343559643,0.9177418779992566,0.5656854249492381
18,32,0.25,1,0.8,1,4.898587196589413e-17
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Coupling | 0.125 | 0.25 | Pointer coupling in oscillator units. |
| 4 | Strength | 0.707106781 | 1 | Difference between the two plus-reading likelihoods. |
| 5 | Plus chance | 0.712132034 | 0.8 | Probability that the record says plus. |
| 6 | Selected Z | 0.917741878 | 1 | Mean source Z given that the record says plus. |
| 7 | Average X | 0.565685425 | 4.8985872e-17 | Mean source X with the record discarded. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 a plus reading has probability 0.71213 and leaves mean Z about 0.91774. At k=32 the readout is sharp. The unconditional X component vanishes. Divide X by 0.8 for the retained contrast fraction.

![Verified figure for example 18](../../../../docs/tidal/figures/instrument.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
