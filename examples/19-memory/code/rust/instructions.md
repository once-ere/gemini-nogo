# 19 / Rust / Can an interference pattern partly return?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/19-memory/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/19/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/19/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/tidal-memory.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized tidal-memory.exe writes 41 lines to the redirected file.

A successful comparison starts with

```text
PASS E19 | 41 rows | 205 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

Use elapsed time x=k/10 in inverse cutoff units. Set the force difference to one and normalize the late contrast to one half.

The field spectrum fixes a time-dependent loss exponent. A negative slope of this exponent lets the contrast rise even when the spectrum is positive.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 8,16
```

The table has 41 rows without a header. Column 1 is 19, the example ID. Column 2 is k, the zero-based sample number from 0 to 40. These two complete lines come from the recorded run.

```csv
19,8,8.0000000000000004e-1,9.2602483884176667e-1,3.9612524644103991e-1,-1.8516838160721619e-1,5.7434917749851755e-1
19,16,1.6000000000000001e0,7.2683526134940868e-1,4.8343652194182868e-1,-1.0897339388507926e-1,3.2987697769322361e-1
```

| Column | Quantity | k = 8 | k = 16 | Meaning |
|---|---|---:|---:|---|
| 3 | Time | 0.8 | 1.6 | Elapsed time in inverse frequency units. |
| 4 | Exponent | 0.926024839 | 0.726835261 | Loss exponent chi for the continuum of modes. |
| 5 | Visibility | 0.396125246 | 0.483436522 | Contrast remaining, equal to exp(-chi). |
| 6 | Slope | -0.185168382 | -0.108973394 | Derivative of chi with respect to elapsed time. |
| 7 | Constant rate | 0.574349177 | 0.329876978 | Comparison contrast that halves in each time unit. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=8 the field model retains 0.39613. At k=16 it retains 0.48344. The constant-rate comparison keeps falling. The sign in the slope column explains the recovery without requiring negative probabilities.

![Verified figure for example 19](../../../../docs/tidal/figures/memory.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
