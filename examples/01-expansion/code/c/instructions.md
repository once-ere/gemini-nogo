# 01 / C17 / When does the universe stop growing?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Dust and radiation.** Dust means freely falling matter with negligible pressure. Radiation has pressure equal to one third of its energy density. A_dust and B_rad are positive lengths fixed by the conserved amount of dust and radiation. B_rad squared is proportional to radiation density times the fourth power of size.

**Clocks and size.** a is the scale factor, the length of one unit on the spatial map. A comoving observer stays at fixed map coordinates. Proper time t is that observer's clock reading. Conformal time eta obeys dt = a d(eta) when light speed is one. A prime on a means derivative with respect to eta.

**Expansion and recollapse.** a = A_dust (1 - cos(eta)) + B_rad sin(eta). Positive slope means growth. The slope changes from positive to negative at maximum size. atan is inverse tangent on the interval from minus pi/2 to pi/2.

**Friedmann constraint.** The residual is a'^2 + a^2 - 2 A_dust a - B_rad^2. The gravity equation sets it to zero. A small computed value measures rounding error. The two a = 0 rows are limiting values, outside the spacetime.

**Reading the program.** The constants dustLength and radiationLength (DUST and RADIATION in Rust) are A_dust and B_rad. The angle phi equals atan(A_dust/B_rad). A size or age function takes conformal time eta. The age is proper time t. The slope is the derivative of a with respect to eta.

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
Set-Location -LiteralPath ./examples/01-expansion/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/01/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/01/c"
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
"$out/history" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable history then produces 65 data rows.

A successful comparison starts with

```text
PASS E01 | 65 rows | 325 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

A_dust=3 and B_rad=4 set the matter content. Divide the conformal lifetime pi + 2 atan(3/4) into 64 steps, including both limiting endpoints.

The scale factor converts conformal intervals to proper time. Its integral gives the age and its derivative changes sign at maximum size.

Display the two cases explained below in Bash.

```bash
sed -n '33p;65p' "$out/c.csv"
```

The table has 65 rows without a header. Column 1 is 1, the example ID. Column 2 is k, the zero-based sample number from 0 to 64. These two complete lines come from the recorded run.

```csv
1,32,2.214297435588181,8,8.881784197001252e-16,10.64289230676454,0
1,64,4.428594871176362,1.332267629550188e-15,-4.000000000000001,21.28578461352908,0
```

| Column | Quantity | k = 32 | k = 64 | Meaning |
|---|---|---:|---:|---|
| 3 | Conformal time | 2.21429744 | 4.42859487 | Angle along one expansion and collapse cycle, in radians. |
| 4 | Size | 8 | 1.33226763e-15 | Scale factor in the chosen length unit. |
| 5 | Slope | 8.8817842e-16 | -4 | Change in size per unit conformal time. |
| 6 | Age | 10.6428923 | 21.2857846 | Proper time accumulated by a comoving clock. |
| 7 | Residual | 0 | 0 | Slope squared plus size squared minus 6 times size minus 16. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=32 the size reaches 8 and the derivative vanishes. At k=64 the size tends to zero after 21.2858 proper time units. Both singular endpoints are limits. A tiny final residual tests the expansion constraint.

![Verified figure for example 01](../../../../docs/echo/figures/history.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
