# 23 / Rust / Can slower pulses reduce both errors and radiation?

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

Set width T=0.5+k/4. Use coincident detector profiles, a Gaussian envelope, unit spectral strength and zero residual direct phase.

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
| 3 | Width T | 2 | 8 | Pulse width in inverse form-factor frequency units. |
| 4 | Amplitude | 0.389485596 | 0.203571782 | Peak control strength needed for the target angle. |
| 5 | Noise d | 0.0152504498 | 3.03406538e-05 | Displacement parameter controlling coherence loss. |
| 6 | Error chance | 0.0295892264 | 6.06776255e-05 | Probability of the wrong label for a source eigenstate. |
| 7 | Energy | 0.0453318929 | 2.50134998e-05 | Mean radiated energy in form-factor units. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=6 the wrong-label chance is about 2.96 percent. At k=30 it is about 0.00607 percent, or 61 per million. This assumes perfect calibration and an ideal Gaussian with infinite tails.

![Verified figure for example 23](../../../../docs/tidal/figures/pulse.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
