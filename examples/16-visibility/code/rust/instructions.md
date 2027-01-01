# 16 / Rust / How much interference survives unlimited expansion?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Scale and time.** a is size relative to the start. z_inv = 1/a is the inverse scale. The plotted horizontal coordinate is 1 - z_inv. A scalar clock is a physical field whose value labels time. Its reading changes more slowly per unit proper time as the universe expands.

**Expansion law.** s_clock controls the clock energy, r_rad gives radiation strength and alpha_trace weights the quantum correction to the stress tensor trace. The dimensionless expansion rate h_rate is the smaller positive solution of h_rate^2 = s_clock^2/a^6 + r_rad/a^4 + alpha_trace h_rate^4.

**Elapsed clock reading.** u_clock is the integral of s_clock/(a^4 h_rate) from size one to the final size. Equivalently integrate s_clock z_inv^2/h_rate from the final inverse scale to one. For positive radiation the latter integrand tends to s_clock/sqrt(r_rad) at zero. This limit explains why the reading can stay finite.

**Visibility.** V = exp(-gamma_loss u_clock) is the remaining fraction of interference contrast. gamma_loss is the rate of phase loss. The three columns use different radiation strengths. Infinite proper time is represented only by a limiting row.

**Reading the program.** The input z is z_inv and r is r_rad. The integration variable is inverse scale. In C, x and w store the numerical integration nodes and weights. A result called t or time is u_clock for r_rad = 0.64. It is a scalar reading, distinct from proper time.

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
Set-Location -LiteralPath ./examples/16-visibility/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/16/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/16/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/clock-visibility.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized clock-visibility.exe writes 33 lines to the redirected file.

A successful comparison starts with

```text
PASS E16 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Step through inverse scale z_inv=1-k/32 with clock parameter 0.6. Repeat the integral for radiation strengths 0.16, 0.64 and 2.56.

Integrate from z_inv to one so the infinite future becomes a regular endpoint at zero. Exponentiating minus twice the clock interval gives the remaining contrast.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,32
```

The table has 33 rows without a header. Column 1 is 16, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
16,0,1.0000000000000000e0,0.0000000000000000e0,1.0000000000000000e0,1.0000000000000000e0,1.0000000000000000e0
16,32,0.0000000000000000e0,6.9314586221631591e-1,9.1673251009343357e-2,2.5000065917268371e-1,4.8025189474822133e-1
```

| Column | Quantity | k = 0 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Inverse scale | 1 | 0 | Reciprocal of the scale factor, decreasing from one to zero. |
| 4 | Clock interval | 0 | 0.693145862 | Integrated scalar time for radiation strength 0.64. |
| 5 | Low radiation | 1 | 0.091673251 | Visibility with strength 0.16. |
| 6 | Central case | 1 | 0.250000659 | Visibility with strength 0.64. |
| 7 | High radiation | 1 | 0.480251895 | Visibility with strength 2.56. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 each visibility is one. At k=32 the central clock interval tends to 0.693146 and its contrast tends to 0.250001. This row represents the limit at infinite proper time.

![Verified figure for example 16](../../../../docs/clock/figures/visibility.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
