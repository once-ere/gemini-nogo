# 10 / C17 / Does a Wilson link preserve ordinary chirality?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Geodesic edge.** An edge joins two points along a locally straight spatial path. chi is its endpoint angle. With central length L_dust = 1 and density parameter s_dust = 2, integrating radial distance per angle gives d_edge = 8 chi - 3 sin(2 chi). j_edge = floor(k/2) + 1 counts distances. floor rounds down.

**Dirac matrix.** A spinor is a column of amplitudes transformed by rotations. In axes carried parallel along the edge, gamma_n is the four-component derivative matrix in its direction. I is the identity. The link between distinct sites D_edge = (gamma_n - r_W I)/(2 d_edge) couples the two endpoints. The Wilson coefficient r_W adds a scalar term.

**Chirality.** gamma_5 distinguishes the two handed parts of a spinor. Ordinary chiral symmetry requires gamma_5 D_edge + D_edge gamma_5 = 0. The left side is the anticommutator. It measures failure of this condition when nonzero.

**Matrix sizes.** The Frobenius norm is the square root of the sum of squared absolute entries. It gives sqrt(1 + r_W^2)/d_edge for the link and 2 abs(r_W)/d_edge for the anticommutator. sqrt means positive square root and abs means absolute value.

**Reading the program.** In this calculation the link is one off-diagonal block of the graph operator. A local x is chi, r is r_W and d is d_edge. The two choices of matrix ordering exchange which pair of components is adjacent. This leaves both sums of squared entries unchanged.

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
Set-Location -LiteralPath ./examples/10-wilson-graph/code/c
```

The entry point is `main.c`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/10/c/c.csv`. The reference stays unchanged.

[CMake build definition](CMakeLists.txt)

## 1. Enter Ubuntu

From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.

```powershell
wsl.exe -d Ubuntu-24.04 --cd "$PWD"
```

## 2. Choose Clang

Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.

```bash
out="../../../../build/practice/10/c"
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
"$out/wilson" > "$out/c.csv"
```

## 4. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```bash
python3 ../../../../tools/compare.py ../../results/c.csv "$out/c.csv"
```

CTest reports 1/1 passed. The Linux executable wilson then produces 32 data rows.

A successful comparison starts with

```text
PASS E10 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification.

## Expected output

Pair rows at the same angle chi=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and odd k turns it on.

Integrate the radial scale along the edge. The kinetic part anticommutes with the chirality matrix while the Wilson part contributes a defect of 2 r_W/d_edge.

Display the two cases explained below in Bash.

```bash
sed -n '1p;2p' "$out/c.csv"
```

The table has 32 rows without a header. Column 1 is 10, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
10,0,0.04908738521234052,0,0.09864766071004233,10.13708782146722,0
10,1,0.04908738521234052,1,0.09864766071004233,14.33600708008607,20.27417564293443
```

| Column | Quantity | k = 0 | k = 1 | Meaning |
|---|---|---:|---:|---|
| 3 | Angle | 0.0490873852 | 0.0490873852 | Endpoint of the radial edge, in radians. |
| 4 | Wilson factor | 0 | 1 | Switch for the scalar Wilson contribution. |
| 5 | Edge length | 0.0986476607 | 0.0986476607 | Proper length along the edge in units of L_dust. |
| 6 | Link norm | 10.1370878 | 14.3360071 | Frobenius norm of the matrix joining the endpoints. |
| 7 | Chiral defect | 0 | 20.2741756 | Frobenius norm of the anticommutator with gamma five. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 and k=1 the length is unchanged. The last column goes from zero to about 20.2742 when the Wilson coefficient becomes one. This tests one edge at a time and makes no claim about the entire spectrum.

![Verified figure for example 10](../../../../docs/mach/figures/wilson.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
