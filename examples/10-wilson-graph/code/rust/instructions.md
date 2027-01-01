# 10 / Rust / Does a Wilson link preserve ordinary chirality?

## Definitions and notation

### Reading the calculation

**Notation and units.** k counts rows from zero. An underscore attaches a subscript. The entire name identifies the quantity. Neighboring factors multiply, / divides, ^ raises to a power and sqrt takes the nonnegative square root. An equal sign states equality. A minus sign reverses a sign or subtracts. A unit is the reference used to measure a quantity.

**Angles and rates.** pi is the ratio of circumference to diameter. A radian is an angle subtending one radius of arc. cos and sin give horizontal and vertical coordinates on a unit circle. tan = sin/cos. A derivative is a local rate of change and an integral adds contributions over an interval. exp uses base e, about 2.71828. ln reverses exp. Angles use radians. The inverse tangent atan and inverse sine asin give the principal angles. A subscript plus or minus selects the named alternative.

**Geodesic edge.** An edge joins two points along a locally straight spatial path. chi is its endpoint angle. With central length L_dust = 1 and density parameter s_dust = 2, integrating radial distance per angle gives d_edge = 8 chi - 3 sin(2 chi). j_edge = floor(k/2) + 1 counts distances. floor rounds down.

**Dirac matrix.** A spinor is a column of amplitudes transformed by rotations. In axes carried parallel along the edge, gamma_n is the four-component derivative matrix in its direction. I is the identity. The link between distinct sites D_edge = (gamma_n - r_W I)/(2 d_edge) couples the two endpoints. The Wilson coefficient r_W adds a scalar term.

**Chirality.** gamma_5 distinguishes the two handed parts of a spinor. Ordinary chiral symmetry requires gamma_5 D_edge + D_edge gamma_5 = 0. The left side is the anticommutator. It measures failure of this condition when nonzero.

**Matrix sizes.** The Frobenius norm is the square root of the sum of squared absolute entries. It gives sqrt(1 + r_W^2)/d_edge for the link and 2 abs(r_W)/d_edge for the anticommutator. sqrt means positive square root and abs means absolute value.

**Reading the program.** In this calculation the link is one off-diagonal block of the graph operator. A local x is chi, r is r_W and d is d_edge. The two choices of matrix ordering exchange which pair of components is adjacent. This leaves both sums of squared entries unchanged.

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
Set-Location -LiteralPath ./examples/10-wilson-graph/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/10/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/10/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/mach-wilson.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized mach-wilson.exe writes 32 lines to the redirected file.

A successful comparison starts with

```text
PASS E10 | 32 rows | 160 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Pair rows at the same angle chi=(floor(k/2)+1) pi/64. Even k turns the Wilson term off and odd k turns it on.

Integrate the radial scale along the edge. The kinetic part anticommutes with the chirality matrix while the Wilson part contributes a defect of 2 r_W/d_edge.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,1
```

The table has 32 rows without a header. Column 1 is 10, the example ID. Column 2 is k, the zero-based sample number from 0 to 31. These two complete lines come from the recorded run.

```csv
10,0,4.9087385212340517e-2,0.0000000000000000e0,9.8647660710042329e-2,1.0137087821467215e1,0.0000000000000000e0
10,1,4.9087385212340517e-2,1.0000000000000000e0,9.8647660710042329e-2,1.4336007080086070e1,2.0274175642934431e1
```

| Column | Quantity | k = 0 | k = 1 | Meaning |
|---|---|---:|---:|---|
| 3 | Angle | 0.0490873852 | 0.0490873852 | Endpoint of the radial edge, in radians. |
| 4 | Wilson factor | 0 | 1 | Switch for the scalar Wilson contribution. |
| 5 | Edge length | 0.0986476607 | 0.0986476607 | Proper length along the edge in units of L_dust. |
| 6 | Link norm | 10.1370878 | 14.3360071 | Frobenius norm of the matrix joining the endpoints. |
| 7 | Chiral defect | 0 | 20.2741756 | Frobenius norm of the anticommutator with gamma five. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 and k=1 the length is unchanged. The last column goes from zero to about 20.2742 when the Wilson coefficient becomes one. This tests one edge at a time and makes no claim about the entire spectrum.

![Verified figure for example 10](../../../../docs/mach/figures/wilson.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
