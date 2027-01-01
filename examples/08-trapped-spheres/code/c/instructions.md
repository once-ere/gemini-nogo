# 08 / C17 / When are both future light fronts shrinking?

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

**Windows and Linux.** C17 is the 2017 revision of the C language. WSL2 runs a Linux kernel on Windows. Ubuntu is the Linux distribution used here. Bash is its command shell. pwd prints the current folder. PATH lists places to look for programs. A variable such as cc stores a name and $cc retrieves it. An executable file passes the -x test.

**Compiler and tests.** Clang translates C to machine instructions using LLVM compiler tools. LD_LIBRARY_PATH locates shared code. CMake reads CMakeLists.txt, takes sources from -S and creates build files under -B. A -D argument sets an option. Release enables optimization. CTest runs the registered test. The > sign writes output to a file. sed prints the requested lines, counting from one.

[Printable instructions](instructions.pdf) · [Source](main.c) · [Full expected CSV](../../results/c.csv) · [Example notes](../../README.md)

## Start here

Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/08-trapped-spheres/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/08/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/08/c"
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
"$out/trapped" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable trapped then produces 27 data rows.

A successful comparison starts with

```text
PASS E08 | 27 rows | 135 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

On the shell u_dust=0.96, use L_dust=1 and s_dust=2. The phase is (k-13) asin(0.2)/5, centered on the moment of rest.

The null expansions compare the shell speed with opposite light directions. Classify a future trapped sphere only when both rates are negative.

Display the two cases explained below in Bash.

```bash
sed -n '24p;25p' "$out/c.csv"
```

The table has 27 rows without a header. Column 1 is 8, the example ID. Column 2 is k, the zero-based sample number from 0 to 26. These two complete lines come from the recorded run.

```csv
8,23,0.4027158415806616,2.320331865243833,5.493127717575844,0,-0.1456365191437868
8,24,0.4429874257387277,2.545153364334035,5.445850098991587,-0.007579578816577034,-0.1544804272531024
```

| Column | Quantity | k = 23 | k = 24 | Meaning |
|---|---|---:|---:|---|
| 3 | Phase | 0.402715842 | 0.442987426 | Shell phase in radians, zero at maximum size. |
| 4 | Time | 2.32033187 | 2.54515336 | Proper dust time measured from that maximum. |
| 5 | Radius | 5.49312772 | 5.4458501 | Areal radius of the chosen sphere. |
| 6 | Outward rate | 0 | -0.00757957882 | Fractional area change along the outgoing future light front. |
| 7 | Inward rate | -0.145636519 | -0.154480427 | Fractional area change along the ingoing future light front. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=23 the outward expansion is analytically zero and the inward one is negative. This is a marginal sphere. At k=24 both are negative. A sign on a rounding error at k=23 cannot establish trapping.

![Verified figure for example 08](../../../../docs/mach/figures/trapped.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
