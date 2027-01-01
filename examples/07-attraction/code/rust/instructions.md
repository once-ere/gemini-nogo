# 07 / Rust / Can matter stretch radially while its volume shrinks?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/07-attraction/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/07/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/07/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/mach-tides.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized mach-tides.exe writes 17 lines to the redirected file.

A successful comparison starts with

```text
PASS E07 | 17 rows | 85 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Use the maximum-size slice with L=1, s=2 and blue fraction u=k/16. Measure the response per unit separation.

The two angular directions have equal negative tides. Their sum with the radial tide must equal minus the scaled density.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 8,16
```

The table has 17 rows without a header. Column 1 is 7, the example ID. Column 2 is k, the zero-based sample number from 0 to 16. These two complete lines come from the recorded run.

```csv
7,8,5.0000000000000000e-1,-3.1250000000000000e-2,0.0000000000000000e0,6.2500000000000000e-2,5.2083333333333339e-3
7,16,1.0000000000000000e0,-1.3888888888888888e-2,1.9841269841269840e-3,2.5793650793650792e-2,1.3437473754934072e-3
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Fraction u | 0.5 | 1 | Dust tag fraction used to locate the shell. |
| 4 | Angular tide | -0.03125 | -0.0138888889 | Relative acceleration along either tangent direction. |
| 5 | Radial tide | 0 | 0.00198412698 | Relative acceleration along a radius. Positive means stretching. |
| 6 | Scaled density | 0.0625 | 0.0257936508 | Local density multiplied by 4 pi G. |
| 7 | Weyl square | 0.00520833333 | 0.00134374738 | Squared Weyl curvature in inverse fourth powers of L. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the radial tide crosses zero. At k=16 it is positive, about 0.001984. Adding twice the angular tide gives about -0.025794, so radial stretching coexists with net focusing.

![Verified figure for example 07](../../../../docs/mach/figures/tides.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
