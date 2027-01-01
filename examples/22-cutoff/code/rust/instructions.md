# 22 / Rust / What changes when we include faster waves?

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

**Rust and Cargo.** Rust is a compiled programming language. Cargo manages a package of Rust code called a crate. The manifest Cargo.toml names the program and its dependencies. Cargo.lock records exact package versions. rustfmt checks layout with cargo fmt --check.

**Build options.** A test checks a stated property. The --locked option forbids changing the lock file and --offline avoids network access. A release build optimizes the compiled executable. The target directory holds generated files. CARGO_TARGET_DIR can override its location. Set-Content writes text and ASCII is a basic character encoding.

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/22-cutoff/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/22/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/22/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/tidal-cutoff.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized tidal-cutoff.exe writes 33 lines to the redirected file.

A successful comparison starts with

```text
PASS E22 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Set cutoff Lambda_cut=k/4, spectral strength 1/pi, Gaussian width one and response frequency one. Take the long-duration limit for sudden switching.

The raw response includes powers five, three and one of the cutoff. Removing those terms isolates a finite remainder. Loss of visibility is a separate calculation.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 22, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
22,16,4.0000000000000000e0,1.8614084900299864e2,-1.3258176636680326e0,2.0371832715762604e1,9.9998368239966573e-1
22,32,8.0000000000000000e0,6.3894868920010849e3,-1.4464413322481351e0,3.2594932345220167e2,1.0000000000000000e0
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
