# 21 / C17 / Does separation reverse which pair is protected?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Geometry.** A quadrupole describes the directional part of the second moment of mass after removing its direction-independent part. Parallel devices have aligned axes. d_sep is separation and omega is angular frequency. With light speed one, x_sep = omega d_sep is the phase across that separation.

**Projection.** Retain the part perpendicular to the wave direction and subtract its average diagonal component in that plane. This is the transverse traceless projection. For direction cosine mu_dir relative to the separation axis its averaged weight is (1 + 6 mu_dir^2 + mu_dir^4)/8.

**Correlation.** B_corr is the weighted average of cos(x_sep mu_dir), divided by the same integral with cosine replaced by one. The two normalized collective responses have eigenvalues 1 + B_corr and 1 - B_corr. Their smaller value is 1 - abs(B_corr), where abs means absolute value.

**Contrast.** Matching means the two changes have the same sign. Opposite means reversed signs. Remaining interference fractions are 2^(-2(1 + B_corr)) and 2^(-2(1 - B_corr)), respectively. The one least affected depends on the sign of the correlation.

**Reading the program.** The local x or sep is x_sep. Integration runs over the direction cosine mu_dir, usually called u or mu. A local b is B_corr. The last result is the smaller response eigenvalue, whereas the two preceding results are visibilities.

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
Set-Location -LiteralPath ./examples/21-distance/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/21/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/21/c"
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
"$out/distance" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable distance then produces 33 data rows.

A successful comparison starts with

```text
PASS E21 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Use parallel quadrupoles separated along the third axis. Sample separation in phase units x_sep=k pi/8 for one narrow band.

Average the direction-dependent cosine with the projected polarization weight. Normalize the result to one at zero distance before computing the two visibilities.

Display the two cases explained below in Bash.

```bash
sed -n '1p;9p' "$out/c.csv"
```

The table has 33 rows without a header. Column 1 is 21, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
21,0,0,1,0.0625,1,0
21,8,3.141592653589793,-0.4296110513015564,0.4535149776295657,0.1378124275557013,0.5703889486984437
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Separation | 0 | 3.14159265 | Angular frequency times distance with light speed one. |
| 4 | Correlation | 1 | -0.429611051 | Normalized spatial correlation of the tides. |
| 5 | Matching | 0.0625 | 0.453514978 | Visibility for aligned changes of shape. |
| 6 | Opposite | 1 | 0.137812428 | Visibility for changes with opposite signs. |
| 7 | Small eigenvalue | 0 | 0.570388949 | One minus the absolute correlation, nonnegative in exact arithmetic. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the opposite pair keeps all contrast. At k=8 the devices are half a wavelength apart and the correlation is negative. Matching changes now keep more contrast. A tiny negative eigenvalue at zero distance is roundoff.

![Verified figure for example 21](../../../../docs/tidal/figures/distance.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
