# 09 / Rust / Which points lie on the physical trapping boundary?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/09-trapping-tube/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/09/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/09/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/mach-tube.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized mach-tube.exe writes 33 lines to the redirected file.

A successful comparison starts with

```text
PASS E09 | 33 rows | 165 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Set L=1 and s=2. Sample material angles x=k pi/64. Apply the open time window 0 < time < pi before interpreting the metric.

Differentiate the crossing time with respect to shell angle. Compare its squared slope with the squared radial scale to determine the causal character.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 26,28
```

The table has 33 rows without a header. Column 1 is 9, the example ID. Column 2 is k, the zero-based sample number from 0 to 32. These two complete lines come from the recorded run.

```csv
9,26,1.2762720155208536e0,3.2409535072084257e0,-9.0996687775676222e0,1.3166144763278197e1,9.0543396066158877e1
9,28,1.3744467859455345e0,2.2671250627383306e0,-1.0656931892498642e1,1.3621268983114454e1,7.1968771349001187e1
```

| Column | Quantity | k = 26 | k = 28 | Meaning |
|---|---|---:|---:|---|
| 3 | Angle x | 1.27627202 | 1.37444679 | Material angle from center toward equator, in radians. |
| 4 | Time | 3.24095351 | 2.26712506 | Formal time when the outgoing expansion vanishes. |
| 5 | Slope | -9.09966878 | -10.6569319 | Derivative of crossing time with respect to angle. |
| 6 | Radial scale | 13.1661448 | 13.621269 | Proper radial length per angular step at the crossing. |
| 7 | Difference | 90.5433961 | 71.9687713 | Radial scale squared minus slope squared. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=26 the time exceeds pi, excluding the point. At k=28 the time is about 2.267 and the last column is positive. The physical boundary is spacelike there. Only k=27 through 31 are inside the window.

![Verified figure for example 09](../../../../docs/mach/figures/tube.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
