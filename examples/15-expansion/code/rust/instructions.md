# 15 / Rust / How large is the trace anomaly correction?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/15-expansion/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/15/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/15/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/clock-expansion.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized clock-expansion.exe writes 33 lines to the redirected file.

A successful comparison starts with

```text
PASS E15 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Take scale a=1+k/8. The clock contributes 0.36/a^6 and radiation contributes 0.64/a^4. Set alpha=11/(48000 pi^2).

Choose the solution that approaches the classical rate when alpha tends to zero. The small relative correction is easier to read in parts per million.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,8
```

The table has 33 rows without a header. Column 1 is 15, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
15,0,1.0000000000000000e0,1.0000116101907344e0,-2.3601096033818192e0,1.0000000000000000e0,1.1610190734349143e1
15,8,2.0000000000000000e0,2.1360020677571373e-1,-9.6875205256855501e-2,2.1360009363293828e-1,5.2969440952058755e-1
```

| Column | Quantity | k = 0 | k = 8 | Meaning |
|---|---|---:|---:|---|
| 3 | Scale a | 1 | 2 | Size relative to the initial scale. |
| 4 | Rate H | 1.00001161 | 0.213600207 | Corrected dimensionless expansion rate. |
| 5 | Derivative | -2.3601096 | -0.0968752053 | Change of H per unit dimensionless proper time. |
| 6 | Classical rate | 1 | 0.213600094 | Expansion rate with the trace anomaly omitted. |
| 7 | Increase | 11.6101907 | 0.52969441 | Relative rate increase in parts per million. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 the upward correction is about 11.6102 ppm. At k=8 the size doubles and the correction falls to 0.5297 ppm. The negative time derivative indicates that the expansion rate is falling.

![Verified figure for example 15](../../../../docs/clock/figures/expansion.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
