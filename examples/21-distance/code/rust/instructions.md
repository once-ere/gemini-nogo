# 21 / Rust / Does separation reverse which pair is protected?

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

**Rust and Cargo.** Rust is a compiled programming language. Cargo manages a package of Rust code called a crate. The manifest Cargo.toml names the program and its dependencies. Cargo.lock records exact package versions. rustfmt checks layout with cargo fmt --check.

**Build options.** A test checks a stated property. The --locked option forbids changing the lock file and --offline avoids network access. A release build optimizes the compiled executable. The target directory holds generated files. CARGO_TARGET_DIR can override its location. Set-Content writes text and ASCII is a basic character encoding.

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/21-distance/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/21/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/21/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/tidal-distance.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized tidal-distance.exe writes 33 lines to the redirected file.

A successful comparison starts with

```text
PASS E21 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Use parallel quadrupoles separated along the third axis. Sample separation in phase units x_sep=k pi/8 for one narrow band.

Average the direction-dependent cosine with the projected polarization weight. Normalize the result to one at zero distance before computing the two visibilities.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 21, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
21,0,0.0000000000000000e0,1.0000000000000011e0,6.2499999999999924e-2,1.0000000000000016e0,-1.1102230246251565e-15
21,8,3.1415926535897931e0,-4.2961105130155630e-1,4.5351497762956572e-1,1.3781242755570125e-1,5.7038894869844370e-1
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Separation | 0 | 3.14159265 | Angular frequency times distance with light speed one. |
| 4 | Correlation | 1 | -0.429611051 | Normalized spatial correlation of the tides. |
| 5 | Matching | 0.0625 | 0.453514978 | Visibility for aligned changes of shape. |
| 6 | Opposite | 1 | 0.137812428 | Visibility for changes with opposite signs. |
| 7 | Small eigenvalue | -1.11022302e-15 | 0.570388949 | One minus the absolute correlation, nonnegative in exact arithmetic. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the opposite pair keeps all contrast. At k=8 the devices are half a wavelength apart and the correlation is negative. Matching changes now keep more contrast. A tiny negative eigenvalue at zero distance is roundoff.

![Verified figure for example 21](../../../../docs/tidal/figures/distance.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
