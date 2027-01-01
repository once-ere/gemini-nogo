# 20 / C17 / Where does the energy released by the source go?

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

**Windows and Linux.** C17 is the 2017 revision of the C language. WSL2 runs a Linux kernel on Windows. Ubuntu is the Linux distribution used here. Bash is its command shell. pwd prints the current folder. PATH lists places to look for programs. A variable such as cc stores a name and $cc retrieves it. An executable file passes the -x test.

**Compiler and tests.** Clang translates C to machine instructions using LLVM compiler tools. LD_LIBRARY_PATH locates shared code. CMake reads CMakeLists.txt, takes sources from -S and creates build files under -B. A -D argument sets an option. Release enables optimization. CTest runs the registered test. The > sign writes output to a file. sed prints the requested lines, counting from one.

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/20-exchange/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/20/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/20/c"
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
"$out/exchange" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable exchange then produces 25 data rows.

A successful comparison starts with

```text
PASS E20 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Start with excited matter and vacuum. Set the gap to 1.2, the coupling to 0.2 and time to k/4. Keep field occupations 0 through 31.

A transition flips the matter state and changes occupation by one. Odd occupations carry ground-state probability. Adjacent amplitudes determine interaction energy.

Display the two cases explained below in Bash.

```bash
sed -n '13p;25p' "$out/c.csv"
```

The table has 25 rows without a header. Column 1 is 20, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
20,12,3,0.2950499623883835,0.3091379118762129,0.3085003153831096,0.04555963948295054
20,24,6,0.7002196704000132,0.7587204047089258,0.7273769239644928,0.1128866805155228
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
