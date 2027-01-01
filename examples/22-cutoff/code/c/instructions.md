# 22 / C17 / What changes when we include faster waves?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Cutoff.** Lambda_cut is the maximum angular frequency included. A point quadrupole idealizes a directional mass moment with no spatial extent. Its coupling weight per frequency here is J_spec(omega) = omega^5/pi below the cutoff. The positive frequency argument of the response on the imaginary axis is set to one.

**Response.** Integrate omega^6/(1 + omega^2) from zero to Lambda_cut. The raw column uses this normalization. Subtract Lambda_cut^5/5 - Lambda_cut^3/3 + Lambda_cut. These local terms correspond to responses involving only the current value and derivatives of the applied force. The remaining value is -atan(Lambda_cut), the negative inverse tangent.

**Switching.** An abrupt rectangular force has sharp ends. A Gaussian at elapsed time t has the smooth bell shape exp(-t^2/2) in these units. For abrupt switching take the long-time limit before increasing the cutoff. The abrupt loss exponent is Lambda_cut^4/(4 pi).

**Visibility.** A loss exponent chi_loss leaves a fraction exp(-chi_loss) of the original interference. The smooth exponent tends to one, while the abrupt one grows as the fourth power of cutoff. Removing terms from the response does not remove this physical loss of contrast.

**Reading the program.** The input y is Lambda_cut in the chosen frequency units. The variable raw gives the response integral before subtraction. The result sub or rempart removes the three powers of the cutoff. The smooth result measures the loss exponent for Gaussian switching.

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
Set-Location -LiteralPath ./examples/22-cutoff/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/22/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/22/c"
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
"$out/cutoff" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable cutoff then produces 33 data rows.

A successful comparison starts with

```text
PASS E22 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Set cutoff Lambda_cut=k/4, spectral strength 1/pi, Gaussian width one and response frequency one. Take the long-duration limit for sudden switching.

The raw response includes powers five, three and one of the cutoff. Removing those terms isolates a finite remainder. Loss of visibility is a separate calculation.

Display the two cases explained below in Bash.

```bash
sed -n '17p;33p' "$out/c.csv"
```

The table has 33 rows without a header. Column 1 is 22, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
22,16,4,186.1408490029986,-1.325817663668033,20.3718327157626,0.9999836823996657
22,32,8,6389.486892001085,-1.446441332248135,325.9493234522017,1
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Cutoff | 4 | 8 | Maximum included frequency in model units. |
| 4 | Raw response | 186.140849 | 6389.48689 | Response before subtraction, divided by twice the spectral strength. |
| 5 | Remainder | -1.32581766 | -1.44644133 | Response after removing three local terms, equal to -atan(Lambda_cut). |
| 6 | Sudden loss | 20.3718327 | 325.949323 | Visibility exponent for abrupt switching. |
| 7 | Smooth loss | 0.999983682 | 1 | Visibility exponent for a Gaussian pulse. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

From k=16 to k=32 the cutoff doubles. The sudden exponent grows by a factor of 16 and the smooth exponent approaches one. An exponent of one means about 37 percent contrast remains.

![Verified figure for example 22](../../../../docs/tidal/figures/cutoff.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
