# 22. Short-distance sensitivity

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Cutoff.** Lambda_cut is the maximum angular frequency included. A point quadrupole idealizes a directional mass moment with no spatial extent. Its coupling weight per frequency here is J_spec(omega) = omega^5/pi below the cutoff. The positive frequency argument of the response on the imaginary axis is set to one.

**Response.** Integrate omega^6/(1 + omega^2) from zero to Lambda_cut. The raw column uses this normalization. Subtract Lambda_cut^5/5 - Lambda_cut^3/3 + Lambda_cut. These local terms correspond to responses involving only the current value and derivatives of the applied force. The remaining value is -atan(Lambda_cut), the negative inverse tangent.

**Switching.** An abrupt rectangular force has sharp ends. A Gaussian at elapsed time t has the smooth bell shape exp(-t^2/2) in these units. For abrupt switching take the long-time limit before increasing the cutoff. The abrupt loss exponent is Lambda_cut^4/(4 pi).

**Visibility.** A loss exponent chi_loss leaves a fraction exp(-chi_loss) of the original interference. The smooth exponent tends to one, while the abrupt one grows as the fourth power of cutoff. Removing terms from the response does not remove this physical loss of contrast.

**Reading the program.** The input y is Lambda_cut in the chosen frequency units. The variable raw gives the response integral before subtraction. The result sub or rempart removes the three powers of the cutoff. The smooth result measures the loss exponent for Gaussian switching.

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

Compare short-distance sensitivity of the response and of the lost contrast.

![Short-distance sensitivity](../../docs/tidal/figures/cutoff.png)

## Inputs and interpretation

Let ${\Lambda_{\mathrm{cut}}}=k/4$ and extrapolate the point quadrupole to ${J_{\mathrm{spec}}}(\omega)=\omega^5/\pi$ below that cutoff. Set the positive Euclidean frequency and Gaussian width to one. For abrupt switching take the long-duration limit at fixed cutoff first.

Each [results table](results/) has 33 rows without a header. The first two fields are 22 and the zero-based index $k$. The next five fields in order are cutoff, raw response divided by twice the spectral coefficient, that response after three polynomial subtractions, abrupt loss exponent and smooth loss exponent.

At row 32 the second response is $-\arctan 8$. It approaches $-\pi/2$ as the cutoff rises. The sudden exponent exceeds 325 and the smooth exponent approaches one. The figure uses different vertical scales. The subtractions leave undetermined finite local terms.

## Run this example alone

Choose one language. Open its steps for commands, expected rows and an explanation of the columns. The first command starts at the repository root. Each program computes the table independently.

| Language | Entry point | Build and run | Recorded run |
|---|---|---|---|
| Python | [main.py](code/python/main.py) | [Steps](code/python/instructions.md) / [PDF](code/python/instructions.pdf) | [CSV](results/python.csv) |
| C17 | [main.c](code/c/main.c) · [CMake project](code/c/CMakeLists.txt) | [Steps](code/c/instructions.md) / [PDF](code/c/instructions.pdf) | [CSV](results/c.csv) |
| Rust | [main.rs](code/rust/src/main.rs) · [Cargo package](code/rust/Cargo.toml) | [Steps](code/rust/instructions.md) / [PDF](code/rust/instructions.pdf) | [CSV](results/rust.csv) |
| Wolfram Language | [main.wls](code/wolfram/main.wls) | [Steps](code/wolfram/instructions.md) / [PDF](code/wolfram/instructions.pdf) | [CSV](results/wolfram.csv) |
| Maple | [main.mpl](code/maple/main.mpl) | [Steps](code/maple/instructions.md) / [PDF](code/maple/instructions.pdf) | [CSV](results/maple.csv) |
| MATLAB | [tidal_cutoff.m](code/matlab/tidal_cutoff.m) | [Steps](code/matlab/instructions.md) / [PDF](code/matlab/instructions.pdf) | [CSV](results/matlab.csv) |

The practice run writes under the project build directory. The [comparison tool](../../tools/compare.py) checks the new table against the selected reference without changing it.

## Recreate the figure

All drawing instructions are in [code/python/plot.py](code/python/plot.py). It reads the [verified Python table](results/python.csv) and regenerates [the vector drawing](figures/cutoff.tikz). The existing [LaTeX file](figures/draw.tex) supplies the definitions and reads that drawing when you run the final command.

```sh
python code/python/plot.py
mkdir -p ../../build/tidal-cutoff
cd figures
pdflatex -no-shell-escape -output-directory=../../../build/tidal-cutoff draw.tex
```

See [graduate sections 12–13](../../docs/tidal/tidal-technical.md), [student section 8](../../docs/tidal/tidal-guide.md) and the [comparison record](../tidal-comparison.txt).
