# 13 / C17 / Where does the energy balance fail?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Operators.** I leaves the two components unchanged. Pauli matrix X swaps them and Z reverses the sign of the second. q_flavor = Z/2 assigns the two phase charges. Applying a matrix to its eigenstate multiplies that state by a number. The initial positive X eigenstate is an equal sum of both components.

**Energy.** The Hamiltonian H_energy generates time evolution and represents energy. H_energy = 2 I is the control. Adding X/4 mixes the two flavors. The mean energy is the average predicted over repeated preparations.

**Phase loss.** u_clock is elapsed scalar time. gamma_loss is the dephasing rate. X polarization, the mean sign of an X reading, decays as V = exp(-gamma_loss u_clock). The density matrix stores the state. It commutes with the Hamiltonian here, meaning either order of multiplication gives the same result.

**Deficit.** The mixed mean energy is 2 + V/4. Its slope is -gamma_loss V/4 and the deficit is (1 - V)/4. Energy conservation would require another system to gain this amount. The unchanged clock supplies no such term.

**Reading the program.** The local t or tau is u_clock. H or h includes mixing and Q or z is q_flavor. In matrix calculations rho is the two-state density matrix. A variable off gives one off-diagonal entry, V/2. The deficit subtracts the current mixed energy from its initial value 2.25.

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
Set-Location -LiteralPath ./examples/13-energy/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/13/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/13/c"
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
"$out/energy" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable energy then produces 25 data rows.

A successful comparison starts with

```text
PASS E13 | 25 rows | 125 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Start in the positive X state at time zero. Use clock interval k/16, base energy 2 and mixing strengths zero and 0.25.

The dephasing rule removes X polarization. Only the mixed Hamiltonian assigns energy to it, so its mean energy falls without a compensating source.

Display the two cases explained below in Bash.

```bash
sed -n '1p;17p' "$out/c.csv"
```

The table has 25 rows without a header. Column 1 is 13, the example ID. Column 2 is k, the zero-based sample number from 0 to 24. These two complete lines come from the recorded run.

```csv
13,0,0,2,2.25,-0.5,0
13,16,1,2,2.033833820809153,-0.06766764161830635,0.2161661791908469
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Interval | 0 | 1 | Elapsed scalar clock reading. |
| 4 | Control | 2 | 2 | Mean energy without mixing. |
| 5 | Mixed energy | 2.25 | 2.03383382 | Mean energy including flavor mixing. |
| 6 | Rate | -0.5 | -0.0676676416 | Change of mixed energy per unit clock reading. |
| 7 | Deficit | 0 | 0.216166179 | Initial mixed energy minus current mixed energy. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mixed energy is about 2.03383. Subtract it from the initial 2.25 to recover a deficit of 0.21617. The nonzero deficit is the expected outcome of this deliberately incompatible model.

![Verified figure for example 13](../../../../docs/clock/figures/energy.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
