# 17. A tidal oscillator writes a signal

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Mode and vacuum.** A mode is one independent wave pattern, modeled as an oscillator. Its vacuum is the lowest energy state with zero excitations. Occupation is the mean excitation count. One energy unit equals the energy of one excitation. t_mode is physical time times the mode's angular frequency.

**Source and pointer.** The source is the system being measured. The pointer stores the response. Each has two states. Pauli matrices X, Y and Z measure signs along three axes. X swaps the states, Z changes the second sign, and Y swaps the two amplitudes and multiplies the new first by -i and second by i, where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.

**Displacement.** A branch means one source and pointer sign combination. One branch drives the field while the other stays in vacuum. The complex displacement is a coordinate of the driven wave in the plane of two oscillator components. Its squared magnitude gives that branch's occupation.

**Reading.** The overlap is the magnitude of the inner product of the two possible field states. It equals one when they coincide. The signal is the mean negative Y reading of the pointer. A relative phase, or difference of wave angles, can survive a return to vacuum. Interaction energy is stored in the coupling between systems.

**Reading the program.** The local t is t_mode. A complex a or displacement is the oscillator shift in the positive pointer branch. The local n or number is the mean occupation over both branches, half the squared magnitude of this shift. The interaction energy is its negative in these units.

### Files and commands

**Files and commands.** A repository is the project and its history. The root is its top folder. A path gives a file's location. A slash separates folders, a dot means here and two dots mean the parent. A source file contains the instructions for a program. A build prepares a runnable program. A runtime executes it.

**Tables and tests.** CSV means comma-separated values. A headerless file starts with data. Column 1 identifies the example. Column 2 is k, its row number starting at zero. Together these keys identify one case. Columns 3 through 7 are numbers. The reference is the saved calculation. A comparison checks a separate new run.

**Precision.** The grid is the list of inputs. Finite numbers exclude infinity and undefined results. The absolute error is the magnitude of the difference. A tolerance is the largest accepted error. In a number, e-10 means multiply by 10^(-10). Rounding can leave a tiny nonzero residual where a formula gives zero.

**PowerShell.** A shell runs typed commands. Set-Location changes the current folder. A name starting with $ holds a value. $out is the practice folder and $PWD is the current location. A pipe sends results to another command. Quotes group text. New-Item creates a directory and Out-Null hides routine output. The ampersand runs a named program.

**Reading results.** Get-Content reads lines. Select-Object -Index picks lines by zero-based number. Python is the language used to compare files. PASS means the specified comparison succeeded. A PDF is a fixed-layout document. The example label E followed by digits is its number.

### Python

**Python and its tools.** CPython is the standard interpreter for Python code. The -m option runs a module, a named unit of code. py_compile translates source to bytecode, instructions for the interpreter. An assertion stops a failed check. The -O option can disable it. Set-Content writes plain text and ASCII specifies a basic character encoding.

**Figures.** TeX typesets formulas. LaTeX is a collection of TeX commands. TikZ draws from coordinates. pdfLaTeX produces a PDF. Disabling shell escape prevents the drawing from running external commands. Resolve-Path finds a full path. Push-Location saves the old folder and Pop-Location restores it. finally runs even after an error. mpmath computes with adjustable precision.

### Rust

**Rust and Cargo.** Rust is a compiled programming language. Cargo manages a package of Rust code called a crate. The manifest Cargo.toml names the program and its dependencies. Cargo.lock records exact package versions. rustfmt checks layout with cargo fmt --check.

**Build options.** A test checks a stated property. The --locked option forbids changing the lock file and --offline avoids network access. A release build optimizes the compiled executable. The target directory holds generated files. CARGO_TARGET_DIR can override its location. Set-Content writes text and ASCII is a basic character encoding.

### C

**Windows and Linux.** C17 is the 2017 revision of the C language. WSL2 runs a Linux kernel on Windows. Ubuntu is the Linux distribution used here. Bash is its command shell. pwd prints the current folder. PATH lists places to look for programs. A variable such as cc stores a name and $cc retrieves it. An executable file passes the -x test.

**Compiler and tests.** Clang translates C to machine instructions using LLVM compiler tools. LD_LIBRARY_PATH locates shared code. CMake reads CMakeLists.txt, takes sources from -S and creates build files under -B. A -D argument sets an option. Release enables optimization. CTest runs the registered test. The > sign writes output to a file. sed prints the requested lines, counting from one.

### Wolfram

**Wolfram Language.** WolframScript is a command-line program. Its kernel evaluates formulas in the script named after -file. Global symbols are names assigned in that session. Starting a separate process isolates those names. A license enables the installed kernel.

**Locations and errors.** Resolve-Path gives the complete location of the source. Push-Location saves the current folder and changes to the output folder. Pop-Location restores it. A finally block runs even after failure. $LASTEXITCODE stores the last program's status. The -ne comparison means unequal, and throw stops on a reported error.

### Maple

**Maple.** The worksheet is the page where Maple accepts formulas. Its kernel evaluates them. Maple Input is the plain text command format. An execution group is a set of lines evaluated together. A name assigned earlier can change a symbolic calculation, so use a fresh worksheet.

**Directory and input.** PowerShell's -f inserts a value at {0}. Replace changes the path separators to forward slashes. currentdir sets Maple's folder. The := operator assigns a value to a name. destination names the file to be written. read evaluates the indicated source file. A final colon suppresses display of a command's ordinary result.

### MATLAB

**MATLAB.** MATLAB is a language and environment for numerical arrays. A function is a named calculation. Its filename stem is the name before .m. An argument is the value supplied in parentheses. Here it is the path of the new table. A license enables the installed software.

**Batch mode.** The -batch option runs the function without an interactive desktop and then exits. Single quotes mark the output filename inside the command. The function checks the shape, meaning the number of rows and columns, and rejects nonfinite entries. The outer double quotes let PowerShell substitute the practice folder.

## Main text

[Build and run](instructions.md) · [All six languages in one PDF](instructions.pdf)

Track the information left behind when one radiative mode completes a cycle.

![A tidal oscillator writes a signal](../../docs/tidal/figures/mode.png)

## Inputs and interpretation

Start with a positive source, a pointer polarized along $+X$ and vacuum. Both couplings equal $1/4$ in oscillator units. At ${t_{\mathrm{mode}}}=k\pi/16$ the two branches drive the field with forces $1/2$ and zero. Their displacements close together at $2\pi$.

Each [results table](results/) has 33 rows without a header. The first two fields are 17 and the zero-based index $k$. The next five fields in order are elapsed time, mean graviton number, interaction energy, vacuum overlap magnitude and mean pointer reading in the negative Y direction.

At row 16 the mean occupation is $1/2$, the interaction energy is $-1/2$ and the signal is 0.428882. At row 32 the field has returned and the signal is one. The circular path shows the complex displacement of just the driven branch.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_mode.m](code/matlab/tidal_mode.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates [the vector drawing](figures/mode.tikz). The existing [LaTeX file](figures/draw.tex) supplies the definitions and reads that drawing when you run the final command.

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-mode
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-mode draw.tex
```

See [graduate sections 4–5](../../docs/tidal/tidal-technical.md), [student section 3](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
