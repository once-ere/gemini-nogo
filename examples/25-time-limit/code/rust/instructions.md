# 25 / Rust / Does the light front turn before the spacetime ends?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Dust and gravity.** Dust means freely falling particles with negligible pressure. A shell is a spherical layer. Set light speed and central length to one. The fraction u_dust labels the shell and is fixed at 24/25. The nonnegative number s_dust changes the length profile S = 1 + s_dust u_dust.

**Attraction.** The areal radius R gives surface area 4 pi R^2. K_r is radial separation acceleration per unit separation. The positive scale b_tide is the magnitude of the angular acceleration per unit separation. A positive ratio K_r / b_tide means radial stretching at simultaneous rest.

**Trapping.** A future trapped sphere has both future light fronts losing area. At the trial time t_A the outward front first stops growing during collapse. R then equals twice the enclosed gravitational mass in length units. Time t is proper time measured from simultaneous rest.

**I1 and the time limit.** I1 asks for trapping inside the recovered spacetime. Its central worldline ends at t = pi, excluded. Delta_window is pi minus t_A. Only a positive value admits this crossing and a later trapped interval for the chosen layer.

**Reading the program.** The variable profile or riseIndex is s_dust. Multiplying by 24/25 gives rise, the change of S from one. The value trial is t_A and remaining is Delta_window. The radius is evaluated at the formal crossing. The tide ratio is evaluated at rest.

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
Set-Location -LiteralPath ./examples/25-time-limit/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/25/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/25/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/mach-window.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized mach-window.exe writes 17 lines to the redirected file.

A successful comparison starts with

```text
PASS E25 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Use k = 0 through 16 and s_dust = k/4. The chosen layer has u_dust = 24/25.

Multiply S by twice asin(1/5) plus 2 sqrt(24)/25 for the trial time. Subtract that time from pi. Evaluate the radial tide separately at rest.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 12,13
```

The table has 17 rows without a header. Column 1 is 25, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
25,12,3.0000000000000000e0,3.0831806976527640e0,5.8411955937029081e-2,7.2990875151350245e0,1.9502074688796678e-1
25,13,3.2500000000000000e0,3.2738929057549968e0,-1.3230025216520369e-1,7.7505774645248202e0,2.0463320463320467e-1
```

| Column | Quantity | k = 12 | k = 13 | Meaning |
|---|---|---:|---:|---|
| 3 | Profile | 3 | 3.25 | s_dust measures the outward rise of the length profile. |
| 4 | Trial time | 3.0831807 | 3.27389291 | t_A from the shell equation. |
| 5 | Time left | 0.0584119559 | -0.132300252 | Delta_window until the central singularity, signed. |
| 6 | Trial radius | 7.29908752 | 7.75057746 | Formal radius 2 S u_dust^(3/2) at the root. |
| 7 | Tide ratio | 0.195020747 | 0.204633205 | K_r divided by b_tide at simultaneous rest. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k = 12 the crossing still fits. At k = 13 the formula has a root beyond the common lifetime. The radial tide is stretching in both cases.

![Verified figure for example 25](../../../../docs/mach/figures/window.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
