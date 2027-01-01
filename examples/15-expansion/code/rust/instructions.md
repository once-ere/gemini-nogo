# 15 / Rust / How large is the trace anomaly correction?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Scale and rate.** a is the ratio of present to initial size. H is its fractional change per unit proper time t. L_clock is the reference length, also a time when light speed is one. h_rate = L_clock H is dimensionless. The derivative column uses time t/L_clock.

**Classical sources.** The scalar clock is a field whose changing value measures time. Its strength s_clock and the radiation weight r_rad give D_source = s_clock^2/a^6 + r_rad/a^4. The classical expanding solution is h_classical = sqrt(D_source), the positive square root.

**Trace anomaly.** The classical massless Dirac field used here has zero stress tensor trace, a signed sum of energy density and pressures. The quantum average can have a curvature contribution. In this model its coefficient alpha_trace gives h_rate^2 = D_source + alpha_trace h_rate^4.

**Physical solution.** Choose the root continuous at zero correction. Fixed-point iteration repeatedly substitutes the previous estimate. The spatial Einstein equation relates acceleration to pressure. The last column is 10^6 (h_rate/h_classical - 1) in parts per million, abbreviated ppm.

**Reading the program.** The coefficient alpha is alpha_trace. A local d is D_source. The variable x in the C, Rust and MATLAB calculations is h_rate squared. Python h and Maple speed are h_rate itself. The slope is the derivative of h_rate with respect to t/L_clock.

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
Set-Location -LiteralPath ./examples/15-expansion/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/15/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/15/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/clock-expansion.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized clock-expansion.exe writes 33 lines to the redirected file.

A successful comparison starts with

```text
PASS E15 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4. Set alpha_trace=11/(48000 pi^2).

Choose the solution that approaches the classical rate when alpha_trace tends to zero. The small relative correction is easier to read in parts per million.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 15, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
15,0,1.0000000000000000e0,1.0000116101907344e0,-2.3601096033818192e0,1.0000000000000000e0,1.1610190734349143e1
15,8,2.0000000000000000e0,2.1360020677571373e-1,-9.6875205256855501e-2,2.1360009363293828e-1,5.2969440952058755e-1
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Scale factor | 1 | 2 | Size relative to the initial scale. |
| 4 | Rate | 1.00001161 | 0.213600207 | Corrected dimensionless expansion rate. |
| 5 | Derivative | -2.3601096 | -0.0968752053 | Change of h_rate per unit dimensionless proper time. |
| 6 | Classical rate | 1 | 0.213600094 | Expansion rate with the trace anomaly omitted. |
| 7 | Increase | 11.6101907 | 0.52969441 | Relative rate increase in parts per million. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the upward correction is about 11.6102 ppm. At k=8 the size doubles and the correction falls to 0.5297 ppm. The negative time derivative indicates that the expansion rate is falling.

![Verified figure for example 15](../../../../docs/clock/figures/expansion.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
