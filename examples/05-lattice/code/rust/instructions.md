# 05 / Rust / Why does a lattice give extra zero modes?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/05-lattice/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/05/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/05/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/echo-corners.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized echo-corners.exe writes 16 lines to the redirected file.

A successful comparison starts with

```text
PASS E05 | 16 rows | 80 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Read k as four binary digits. Each zero selects angle 0 and each one selects pi in a flat Euclidean momentum direction.

The sine vanishes at both ends of each direction. The Wilson term adds two units of mass for each pi component, lifting every corner except the origin.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,15
```

The table has 16 rows without a header. Column 1 is 5, the example ID. Column 2 is k, the zero-based sample number from 0 to 15. These two complete lines come from the recorded run.

```csv
5,0,0.0000000000000000e0,1.0000000000000000e0,0.0000000000000000e0,0.0000000000000000e0,0.0000000000000000e0
5,15,4.0000000000000000e0,1.0000000000000000e0,0.0000000000000000e0,8.0000000000000000e0,6.4000000000000000e1
```

| Column | Quantity | k = 0 | k = 15 | Meaning |
|---|---|---:|---:|---|
| 3 | Count h | 0 | 4 | Number of momentum components set to pi. |
| 4 | Orientation | 1 | 1 | Sign from the parity of h, positive when h is even. |
| 5 | Kinetic norm | 0 | 0 | Sum of squared sines before adding the Wilson term. |
| 6 | Wilson mass | 0 | 8 | Sum of one minus the cosine over four directions. |
| 7 | Squared norm | 0 | 64 | Kinetic column plus the square of the Wilson mass. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the last column vanishes. At k=15 the kinetic norm still rounds to zero but the Wilson mass is 8, so the final value is 64. Check all 16 rows to find exactly one surviving zero.

![Verified figure for example 05](../../../../docs/echo/figures/corners.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
