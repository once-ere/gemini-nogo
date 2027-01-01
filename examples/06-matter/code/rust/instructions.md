# 06 / Rust / Can matter labels determine distances in this model?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/06-matter/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/06/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/06/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/mach-matter.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized mach-matter.exe writes 17 lines to the redirected file.

A successful comparison starts with

```text
PASS E06 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Sample the blue fraction u=k/16. Use central length L=1 and profile parameter s=2 on the slice of maximum size.

The tag count fixes the mass profile. The radial scale measures distance per angular step and stays finite even where the areal radius stops increasing.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 8,16
```

The table has 17 rows without a header. Column 1 is 6, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
6,8,5.0000000000000000e-1,4.0000000000000000e0,7.0710678118654757e-1,2.8284271247461903e0,8.0000000000000000e0
6,16,1.0000000000000000e0,1.3000000000000000e1,3.0000000000000000e0,6.0000000000000000e0,1.4000000000000000e1
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Fraction u | 0.5 | 1 | Share of the first dust tag, from center to equator. |
| 4 | Count w | 4 | 13 | Dimensionless tag profile u times (3+10u). |
| 5 | Mass m | 0.707106781 | 3 | Enclosed mass in the model's geometric units. |
| 6 | Radius | 2.82842712 | 6 | Radius inferred from sphere area at maximum size. |
| 7 | Radial scale | 8 | 14 | Proper length per unit material angle at maximum size. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the count is 4, the radius is about 2.828 and the radial scale is 8. At k=16 the scale reaches 14. Its finite limit avoids dividing two vanishing geometric factors at the equator.

![Verified figure for example 06](../../../../docs/mach/figures/matter.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
