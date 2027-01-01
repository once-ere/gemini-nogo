# 17 / Rust / What information remains after the wave returns?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Mode and vacuum.** A mode is one independent wave pattern, modeled as an oscillator. Its vacuum is the lowest energy state with zero excitations. Occupation is the mean excitation count. One energy unit equals the energy of one excitation. t_mode is physical time times the mode's angular frequency.

**Source and pointer.** The source is the system being measured. The pointer stores the response. Each has two states. Pauli matrices X, Y and Z measure signs along three axes. X swaps the states, Z changes the second sign, and Y swaps the two amplitudes and multiplies the new first by -i and second by i, where i^2 = -1. A positive X pointer has equal amplitudes in the Z basis.

**Displacement.** A branch means one source and pointer sign combination. One branch drives the field while the other stays in vacuum. The complex displacement is a coordinate of the driven wave in the plane of two oscillator components. Its squared magnitude gives that branch's occupation.

**Reading.** The overlap is the magnitude of the inner product of the two possible field states. It equals one when they coincide. The signal is the mean negative Y reading of the pointer. A relative phase, or difference of wave angles, can survive a return to vacuum. Interaction energy is stored in the coupling between systems.

**Reading the program.** The local t is t_mode. A complex a or displacement is the oscillator shift in the positive pointer branch. The local n or number is the mean occupation over both branches, half the squared magnitude of this shift. The interaction energy is its negative in these units.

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
Set-Location -LiteralPath ./examples/17-mode/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/17/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/17/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/tidal-mode.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized tidal-mode.exe writes 33 lines to the redirected file.

A successful comparison starts with

```text
PASS E17 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Use a positive source, an X-polarized pointer and vacuum. Both couplings are 1/4. Sample oscillator time t_mode=k pi/16.

Only one of the two equal pointer branches drives the mode. Its occupation contributes with weight one half. A phase difference survives the closed orbit.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 16,32
```

The table has 33 rows without a header. Column 1 is 17, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
17,16,3.1415926535897931e0,5.0000000000000000e-1,-5.0000000000000000e-1,6.0653065971263342e-1,4.2888194248035344e-1
17,32,6.2831853071795862e0,0.0000000000000000e0,-0.0000000000000000e0,1.0000000000000000e0,1.0000000000000000e0
```

| Column | Quantity | k = 16 | k = 32 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 3.14159265 | 6.28318531 | Oscillator phase in radians. |
| 4 | Occupation | 0.5 | 0 | Mean number of field excitations across the two branches. |
| 5 | Interaction | -0.5 | -0 | Mean coupling energy in oscillator units. |
| 6 | Overlap | 0.60653066 | 1 | Magnitude of the overlap of the two possible field states. |
| 7 | Signal | 0.428881942 | 1 | Mean pointer reading along the negative Y direction. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=16 the mode carries 0.5 energy units and the interaction carries -0.5. At k=32 the field returns to vacuum while the pointer signal reaches one. A near-zero occupation at that row is expected.

![Verified figure for example 17](../../../../docs/tidal/figures/mode.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
