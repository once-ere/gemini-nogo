# 14 / Rust / Which part of the distribution sources expansion?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Fermions.** A fermion mode is a single available wave state, occupied zero or one times. Its mean occupation is the probability of finding it filled. Flavor labels A and B distinguish two internal states of equal mass.

**Momentum scale.** x_mom is momentum divided by the warmer temperature expressed in energy units. k is the row number. n_plus = 1/(exp(x_mom) + 1) and n_minus = 1/(exp(2 x_mom) + 1) are thermal occupations of the sum and difference of the flavors at temperatures in the ratio two to one.

**Radiation source.** The radiation column is 0.64 times 120 x_mom^3 (n_plus + n_minus) divided by [7 pi^4 (1 + 1/16)]. Its integral over all nonnegative momenta is the dimensionless radiation coefficient r_rad = 0.64. The cooler contribution has weight (1/2)^4 = 1/16. The integral includes the tail beyond the last row.

**Coherence.** An off-diagonal entry of a density matrix gives an interference amplitude between different states. Visibility V measures the remaining contrast. Here V = 1/2 and coherence is V (n_plus - n_minus)/2. The energy depends on the sum, so it cannot determine this difference.

**Reading the program.** A local x is x_mom. The variables p and m, also called plus and minus, are n_plus and n_minus. The constant norm or normFD is the integral of their sum weighted by the cube of x. It includes both temperatures.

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
Set-Location -LiteralPath ./examples/14-radiation/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/14/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/14/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/clock-radiation.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized clock-radiation.exe writes 49 lines to the redirected file.

A successful comparison starts with

```text
PASS E14 | 49 rows | 245 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Sample dimensionless momentum x_mom=k/4. Compare two fermion populations whose temperatures differ by a factor of two.

The energy density uses the sum of occupations weighted by momentum cubed. Coherence uses their difference, so the two observables need separate columns.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,4
```

The table has 49 rows without a header. Column 1 is 14, the example ID. Column 2 is k, the zero-based sample number from 0 to 48. These two complete lines come from the recorded run.

```csv
14,0,0.0000000000000000e0,5.0000000000000000e-1,5.0000000000000000e-1,0.0000000000000000e0,0.0000000000000000e0
14,4,1.0000000000000000e0,2.6894142136999510e-1,1.1920292202211755e-1,4.1146036962514294e-2,3.7434624836969389e-2
```

| Column | Quantity | k = 0 | k = 4 | Meaning |
|---|---|---:|---:|---|
| 3 | Momentum | 0 | 1 | Momentum divided by the warmer temperature scale. |
| 4 | Warmer | 0.5 | 0.268941421 | Occupation of the warmer fermion mode. |
| 5 | Cooler | 0.5 | 0.119202922 | Occupation at half the warmer temperature. |
| 6 | Radiation | 0 | 0.041146037 | Contribution per unit x_mom before integration. |
| 7 | Coherence | 0 | 0.0374346248 | Remaining off-diagonal element, one quarter of the difference. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 both occupations equal one half but the radiation weight vanishes. At k=4 the momentum is one and the coherence is 0.037435. The sampled range ends at 12. The full radiation integral also includes its tail.

![Verified figure for example 14](../../../../docs/clock/figures/radiation.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
