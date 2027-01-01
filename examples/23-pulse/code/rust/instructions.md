# 23 / Rust / Can slower pulses reduce both errors and radiation?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Pulse and spectrum.** T_pulse is the Gaussian width in inverse frequency units. Here t is elapsed time in the same units. The controlled force is A_pulse exp(-t^2/(2 T_pulse^2)). A_pulse is its peak amplitude. J_spec(omega) = omega^5 exp(-omega^2) weights coupling per angular frequency. The exponential models the finite spatial extent of the devices.

**Calibration.** The source and pointer share a response profile. A two-body phase is a wave angle multiplying the product of their two signs. Set it to pi/4 by adjusting the peak, assuming no extra direct interaction. Calibration means choosing that peak separately for each width. The ratio p_width = T_pulse^2/(1 + T_pulse^2) runs from zero toward one.

**Displacement and error.** d_noise = pi A_pulse^2 T_pulse^2/(1 + T_pulse^2)^3 measures how much information remains in the final field. A source eigenstate has a definite input sign. Its error probability is (1 - exp(-4 d_noise))/2, the chance of reading the other sign.

**Energy and scale.** The mean radiated energy is 15 sqrt(pi) d_noise divided by 4 sqrt(1 + T_pulse^2). sqrt is the positive square root. The vertical axis is logarithmic, so equal steps multiply values by the same factor. Infinite Gaussian tails mean the pulse never stops exactly.

**Reading the program.** The variable t is the width T_pulse. The ratio p is p_width. The value d, called chi in C and Wolfram, is d_noise. The amplitude is A_pulse. When phase is computed before the amplitude, it is the phase for unit amplitude.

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
Set-Location -LiteralPath ./examples/23-pulse/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/23/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/23/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/tidal-pulse.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized tidal-pulse.exe writes 31 lines to the redirected file.

A successful comparison starts with

```text
PASS E23 | 31 rows | 155 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Set width T_pulse=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit spectral strength and zero residual direct phase.

Adjust the amplitude at each width to keep the two-body angle at pi/4. The remaining field displacement sets both the readout error and radiated energy.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 6,30
```

The table has 31 rows without a header. Column 1 is 23, the example ID. Column 2 is k, the zero-based sample number from 0 to 30. These two complete lines come from the recorded run.

```csv
23,6,2.0000000000000000e0,3.8948559553109741e-1,1.5250449774707736e-2,2.9589226428229233e-2,4.5331892919651458e-2
23,30,8.0000000000000000e0,2.0357178226430511e-1,3.0340653766416163e-5,6.0677625460705237e-5,2.5013499763120511e-5
```

| Column | Quantity | k = 6 | k = 30 | Meaning |
|---|---|---:|---:|---|
| 3 | Pulse width | 2 | 8 | Pulse width in inverse form-factor frequency units. |
| 4 | Amplitude | 0.389485596 | 0.203571782 | Peak control strength needed for the target angle. |
| 5 | Displacement | 0.0152504498 | 3.03406538e-05 | Displacement parameter controlling coherence loss. |
| 6 | Error chance | 0.0295892264 | 6.06776255e-05 | Probability of the wrong label for a source eigenstate. |
| 7 | Energy | 0.0453318929 | 2.50134998e-05 | Mean radiated energy in form-factor units. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=6 the wrong-label chance is about 2.96 percent. At k=30 it is about 0.00607 percent, or 61 per million. This assumes perfect calibration and an ideal Gaussian with infinite tails.

![Verified figure for example 23](../../../../docs/tidal/figures/pulse.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
