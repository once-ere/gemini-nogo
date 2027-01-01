# 05 / Rust / Why does a lattice give extra zero modes?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Grid and momenta.** A lattice is a regular grid. Here four Euclidean directions have positive squared lengths. Momentum angles u_grid run around a circle in each direction. A binary digit of k selects 0 or pi. The count h_corner is the number of pi choices.

**Kinetic term.** A centered difference estimates a derivative from its two neighbors. On a wave it supplies a factor proportional to sin(u_grid). The table calls the sum of the four squared sines the kinetic norm. It is a squared length. It vanishes at all 16 corners.

**Zeros and doubling.** A zero mode is a nonzero wave on which the massless operator gives zero. Extra low-energy patterns near distinct zeros are called doublers. The orientation (-1)^h_corner is the sign of the product of the four slopes of sine. Its sign tells whether the number of reversed directions is odd or even.

**Wilson term.** W_Wilson is a momentum-dependent mass, the sum of 1 - cos(u_grid). At a corner W_Wilson = 2 h_corner. For Dirac matrix D_grid, D_grid dagger times D_grid equals the kinetic column plus W_Wilson^2, with the sum multiplying the identity matrix. Dagger means transpose and complex conjugation. Only the origin keeps zero mass.

**Reading the program.** Each bit of k selects zero or pi for one u_grid. A local h counts the pi entries and w is W_Wilson. A variable called kin or kinetic is a sum of squared sines. The orientation uses the product of cosines, including their signs.

### Reading the commands

**Files and commands.** A repository is the project and its history. The root is its top folder. A path gives a file's location. A slash separates folders, a dot means here and two dots mean the parent. A source file contains the instructions for a program. A build prepares a runnable program. A runtime executes it.

**Tables and tests.** CSV means comma-separated values. A headerless file starts with data. Column 1 identifies the example. Column 2 is k, its row number starting at zero. Together these keys identify one case. Columns 3 through 7 are numbers. The reference is the saved calculation. A comparison checks a separate new run.

**Precision.** The grid is the list of inputs. Finite numbers exclude infinity and undefined results. The absolute error is the magnitude of the difference. A tolerance is the largest accepted error. In a number, e-10 means multiply by 10^(-10). Rounding can leave a tiny nonzero residual where a formula gives zero.

**PowerShell.** A shell runs typed commands. Set-Location changes the current folder. A name starting with $ holds a value. $out is the practice folder and $PWD is the current location. A pipe sends results to another command. Quotes group text. New-Item creates a directory and Out-Null hides routine output. The ampersand runs a named program.

**Reading results.** Get-Content reads lines. Select-Object -Index picks lines by zero-based number. Python is the language used to compare files. PASS means the specified comparison succeeded. A PDF is a fixed-layout document. The example label E followed by digits is its number.

**Rust and Cargo.** Rust is a compiled programming language. Cargo manages a package of Rust code called a crate. The manifest Cargo.toml names the program and its dependencies. Cargo.lock records exact package versions. rustfmt checks layout with cargo fmt --check.

**Build options.** A test checks a stated property. The --locked option forbids changing the lock file and --offline avoids network access. A release build optimizes the compiled executable. The target directory holds generated files. CARGO_TARGET_DIR can override its location. Set-Content writes text and ASCII is a basic character encoding.

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/05-lattice/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/05/rust/rust.csv`. The reference stays unchanged.

[Cargo manifest](Cargo.toml) · [Locked dependencies](Cargo.lock)

## 1. Check and build

Run in the folder containing Cargo.toml. The crate has no external dependencies.

```powershell
cargo fmt --check
cargo test --locked --offline
cargo build --release --locked --offline
```

## 2. Run the release binary

Capture the CSV without Cargo's build messages.

```powershell
$out = "../../../../build/practice/05/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/echo-corners.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized echo-corners.exe writes 16 lines to the redirected file.

A successful comparison starts with

```text
PASS E05 | 16 rows | 80 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a flat Euclidean momentum direction.

The sine vanishes at both ends of each direction. The Wilson term adds two units of mass for each pi component, lifting every corner except the origin.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,15
```

The table has 16 rows without a header. Column 1 is 5, the example ID. Column 2 is k, the zero-based sample number from 0 to 15. These two complete lines come from the recorded run.

```csv
5,0,0.0000000000000000e0,1.0000000000000000e0,0.0000000000000000e0,0.0000000000000000e0,0.0000000000000000e0
5,15,4.0000000000000000e0,1.0000000000000000e0,0.0000000000000000e0,8.0000000000000000e0,6.4000000000000000e1
```

| Column | Quantity | k = 0 | k = 15 | Meaning |
|---|---|---:|---:|---|
| 3 | Corner count | 0 | 4 | Number of momentum components set to pi. |
| 4 | Orientation | 1 | 1 | Sign from the parity of h_corner, positive when h_corner is even. |
| 5 | Kinetic norm | 0 | 0 | Sum of squared sines before adding the Wilson term. |
| 6 | Wilson mass | 0 | 8 | Sum of one minus the cosine over four directions. |
| 7 | Squared norm | 0 | 64 | Kinetic column plus the square of the Wilson mass. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the last column vanishes. At k=15 the kinetic norm still rounds to zero but the Wilson mass is 8, so the final value is 64. Check all 16 rows to find exactly one surviving zero.

![Verified figure for example 05](../../../../docs/echo/figures/corners.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
