# 03 / Rust / Which wave patterns survive the spatial identification?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Spinor and identification.** A spinor is a wave with components that transform together under rotations. A full rotation reverses its sign. Represent each place by two opposite points of a unit three-sphere. The gluing sign epsilon_spin tells how to identify the spinor values there in the chosen frame.

**Frame and sign convention.** Transport a basis by left multiplication on the sphere viewed as the group of unit quaternions. In this frame the spatial Dirac operator, the first derivative operator for spinors, acts on constant spinors as +3/2. Its derivative matrices are i times the three Pauli spin matrices, with i^2 = -1.

**Modes and spectrum.** n = floor(k/2) labels a wave pattern. floor rounds down. Even k uses epsilon_spin = +1, odd k uses -1. An eigenvalue is the factor multiplying a pattern under the operator. Here lambda_n = epsilon_spin (-1)^n (n + 3/2). Its multiplicity (n + 1)(n + 2) counts independent patterns with this value.

**Energy.** mu_mass is mass times the scale factor. Energy in conformal units is the positive square root of lambda_n^2 + mu_mass^2. Dividing by the scale factor gives the corresponding local energy. Squaring discards the sign.

**Reading the program.** A local l, ell, lam or lambda stores lambda_n. A sign s, eps or sgn denotes epsilon_spin. An odd row chooses its negative value. The constant 4 under the square root is mu_mass squared, with mu_mass equal to 2.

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
Set-Location -LiteralPath ./examples/03-spin-spectrum/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/03/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/03/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/echo-spectrum.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized echo-spectrum.exe writes 16 lines to the redirected file.

A successful comparison starts with

```text
PASS E03 | 16 rows | 80 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Pair consecutive rows at mode n=floor(k/2), from 0 to 7. The first member uses positive gluing and the next uses negative gluing.

The gluing choice and the parity of n fix the sign of the spatial eigenvalue. Squaring that value removes the sign in the energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,1
```

The table has 16 rows without a header. Column 1 is 3, the example ID. Column 2 is k, the zero-based sample number from 0 to 15. These two complete lines come from the recorded run.

```csv
3,0,0.0000000000000000e0,1.0000000000000000e0,1.5000000000000000e0,2.0000000000000000e0,2.5000000000000000e0
3,1,0.0000000000000000e0,-1.0000000000000000e0,-1.5000000000000000e0,2.0000000000000000e0,2.5000000000000000e0
```

| Column | Quantity | k = 0 | k = 1 | Meaning |
|---|---|---:|---:|---|
| 3 | Mode n | 0 | 0 | Nonnegative level number on the covering sphere. |
| 4 | Gluing sign | 1 | -1 | Choice of how to identify spinors at antipodal points. |
| 5 | Eigenvalue | 1.5 | -1.5 | Signed spatial Dirac eigenvalue in conformal units. |
| 6 | Multiplicity | 2 | 2 | Number of independent states at this level. |
| 7 | Energy | 2.5 | 2.5 | Positive square root of eigenvalue squared plus mass squared, with mass 2. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 and k=1 the spatial eigenvalue changes from +1.5 to -1.5. Each has two states and positive energy 2.5. Measuring the energy alone cannot distinguish these two gluing choices.

![Verified figure for example 03](../../../../docs/echo/figures/levels.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
