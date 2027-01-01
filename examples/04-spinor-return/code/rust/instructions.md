# 04 / Rust / How much of the spinor moves into its second component?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Components and modes.** A spinor is a wave with components mixed by spin rotations. The two entries here are amplitudes in a chosen pair of basis states. n labels a wave pattern. epsilon_spin is the gluing sign relating spinors at opposite representatives of one place. The signed spatial frequency is lambda_n = epsilon_spin (-1)^n (n + 3/2).

**Evolution.** mu_mass is mass times the scale factor. The Hamiltonian is the matrix that generates time evolution. Its diagonal is (mu_mass, -mu_mass) and both other entries equal lambda_n. Its positive energy E_n is the square root of lambda_n^2 + mu_mass^2.

**Return.** One circuit lasts pi in conformal time, the time light measures on the unit map. U_n propagates the coefficients of mode n. Its column labels U11 and U21 give the first and second final coefficients for input (1,0). With i^2 = -1 they equal cos(pi E_n) - i mu_mass sin(pi E_n)/E_n and -i lambda_n sin(pi E_n)/E_n.

**Transfer weight.** For real components x_real and x_imag of a complex amplitude x_real + i x_imag, squared magnitude is x_real^2 + x_imag^2. The two weights sum to one. The second weight depends on the choice of basis. It does not count newly created particles.

**Reading the program.** The local mass m or mu is mu_mass. The off-diagonal entry l, ell, lam or lambda is lambda_n. H or h is the two-component Hamiltonian and U or u its evolution over one circuit. In C, c and d are the real and imaginary parts of U11 and b is the imaginary part of U21.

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
Set-Location -LiteralPath ./examples/04-spinor-return/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/04/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/04/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/echo-transfer.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized echo-transfer.exe writes 32 lines to the redirected file.

A successful comparison starts with

```text
PASS E04 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Each group of eight rows scans n=0 through 7. The groups use (mass, sign) equal to (0,+1), (0,-1), (2,+1) and (2,-1).

Evolve the first basis vector for pi conformal units. Squaring the magnitude of the lower amplitude gives the transfer weight.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,16
```

The table has 32 rows without a header. Column 1 is 4, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
4,0,1.5000000000000000e0,-1.8369701987210297e-16,0.0000000000000000e0,1.0000000000000000e0,1.0000000000000000e0
4,16,2.5000000000000000e0,3.0616169978683831e-16,-8.0000000000000004e-1,-5.9999999999999998e-1,3.5999999999999999e-1
```

| Column | Quantity | k = 0 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Energy | 1.5 | 2.5 | Positive eigenvalue of the two by two Hamiltonian. |
| 4 | Real U11 | -1.8369702e-16 | 3.061617e-16 | Real part of the amplitude remaining in component one. |
| 5 | Imaginary U11 | 0 | -0.8 | Imaginary part of that same amplitude. |
| 6 | Imaginary U21 | 1 | -0.6 | Imaginary part of the lower amplitude. Its real part is zero. |
| 7 | Transfer | 1 | 0.36 | Squared magnitude of U21 after a single circuit. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the massless spinor transfers completely. At k=16 the amplitudes have magnitudes 0.8 and 0.6. Squaring and adding gives one. The second component carries 0.36 of the weight in this basis.

![Verified figure for example 04](../../../../docs/echo/figures/transfer.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
