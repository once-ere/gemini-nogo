# 12 / Which pair of fermions keeps its interference?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Two packets.** A fermion is a particle for which exchanging two identical particles reverses the wave amplitude's sign. Each of two localized packets holds one fermion. Its two possible internal labels A and B carry numerical charges +1/2 and -1/2 that control how phases rotate.

**Paired alternatives.** Write the left label first. Matching compares AA with BB, whose charges sum to +1 and -1. Opposite compares AB with BA, each of total charge zero. The plus sign between alternatives means coherent addition of amplitudes, each weighted by 1/sqrt(2) for a normalized equal pair.

**Contrast.** u_clock is elapsed scalar clock reading. gamma_loss sets the dephasing rate. One shared random phase multiplies interference by exp(-gamma_loss u_clock times the squared total charge difference). Independent phases instead add the two squared local differences. Visibility V is the remaining fraction of initial contrast.

**Negativity.** Each occupied packet acts as a qubit, a two-state system. Transpose the density matrix in just the right label. The sum of absolute values of its negative eigenvalues measures entanglement. For the matching state this equals half its visibility. Sixteen occupations count all empty or filled choices for four single-particle states.

**Reading the program.** The time t or tau is u_clock. An array q lists total charges of AA, AB, BA and BB in that order. The argument of the exponential depends on the square of a difference of entries. Read the last output as half the matching contrast.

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

## Calculation

[All six guides in one PDF](instructions.pdf) · [Scientific notes](README.md)

Set the clock interval to k/32. Give the two flavors charges +1/2 and -1/2, with one fermion in each of two packets.

A shared disturbance responds to the squared difference in total charge. Opposite arrangements have equal totals, while matching alternatives differ by two.

## Choose a program

Each guide starts at the project root. If your terminal is already beside the program, skip the first change of directory. Run only the steps for your chosen language. Each one independently produces the same physical quantities.

**Python** · [Steps](code/python/instructions.md) · [Printable PDF](code/python/instructions.pdf) · [Source](code/python/main.py) · [Expected output](results/python.csv)

**Rust** · [Steps](code/rust/instructions.md) · [Printable PDF](code/rust/instructions.pdf) · [Source](code/rust/src/main.rs) · [Expected output](results/rust.csv)

**C17** · [Steps](code/c/instructions.md) · [Printable PDF](code/c/instructions.pdf) · [Source](code/c/main.c) · [Expected output](results/c.csv)

**WolframScript** · [Steps](code/wolfram/instructions.md) · [Printable PDF](code/wolfram/instructions.pdf) · [Source](code/wolfram/main.wls) · [Expected output](results/wolfram.csv)

**Maple** · [Steps](code/maple/instructions.md) · [Printable PDF](code/maple/instructions.pdf) · [Source](code/maple/main.mpl) · [Expected output](results/maple.csv)

**MATLAB** · [Steps](code/matlab/instructions.md) · [Printable PDF](code/matlab/instructions.pdf) · [Source](code/matlab/clock_pairs.m) · [Expected output](results/matlab.csv)

## Result to check

At k=8 the matching pair retains about 0.13534. Opposite arrangements keep unit visibility. Independent disturbances leave 0.36788. The matching pair's negativity is half its remaining contrast.

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.
