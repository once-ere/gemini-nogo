# 14 / Rust / Which part of the distribution sources expansion?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/14-radiation/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/14/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/14/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/clock-radiation.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized clock-radiation.exe writes 49 lines to the redirected file.

A successful comparison starts with

```text
PASS E14 | 49 rows | 245 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Sample dimensionless momentum x=k/4. Compare two fermion populations whose temperatures differ by a factor of two.

The energy density uses the sum of occupations weighted by momentum cubed. Coherence uses their difference, so the two observables need separate columns.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 0,4
```

The table has 49 rows without a header. Column 1 is 14, the example ID. Column 2 is k, the zero-based sample number from 0 to 48. These two complete lines come from the recorded run.

```csv
14,0,0.0000000000000000e0,5.0000000000000000e-1,5.0000000000000000e-1,0.0000000000000000e0,0.0000000000000000e0
14,4,1.0000000000000000e0,2.6894142136999510e-1,1.1920292202211755e-1,4.1146036962514294e-2,3.7434624836969389e-2
```

| Column | Quantity | k = 0 | k = 4 | Meaning |
|---|---|---:|---:|---|
| 3 | Momentum | 0 | 1 | Momentum divided by the warmer temperature scale. |
| 4 | Warmer | 0.5 | 0.268941421 | Occupation of the warmer fermion mode. |
| 5 | Cooler | 0.5 | 0.119202922 | Occupation at half the warmer temperature. |
| 6 | Radiation | 0 | 0.041146037 | Contribution per unit x before integration. |
| 7 | Coherence | 0 | 0.0374346248 | Remaining off-diagonal element, one quarter of the difference. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=0 both occupations equal one half but the radiation weight vanishes. At k=4 the momentum is one and the coherence is 0.037435. The sampled range ends at 12. The full radiation integral also includes its tail.

![Verified figure for example 14](../../../../docs/clock/figures/radiation.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
