# 08 / Rust / When are both future light fronts shrinking?

[Printable instructions](instructions.pdf) · [Source](src/main.rs) · [Full expected CSV](../../results/rust.csv) · [Example notes](../../README.md)

## Start here

Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build.

Open PowerShell at the repository root or at the root of an extracted study. If you are already beside this file, skip the first command.

```powershell
Set-Location -LiteralPath ./examples/08-trapped-spheres/code/rust
```

The entry point is `src/main.rs`. The grid is built in. Run the following steps in order. New runs replace the practice file `../../../../build/practice/08/rust/rust.csv`. The reference stays unchanged.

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
$out = "../../../../build/practice/08/rust"
New-Item -ItemType Directory -Force $out | Out-Null
& "./target/release/mach-trapped.exe" | Set-Content -Encoding ascii "$out/rust.csv"
```

## 3. Compare every row

In the same shell, use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.

```powershell
python ../../../../tools/compare.py ../../results/rust.csv "$out/rust.csv"
```

Cargo reports one passing test. The optimized mach-trapped.exe writes 27 lines to the redirected file.

A successful comparison starts with

```text
PASS E08 | 27 rows | 135 values
```

Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field.

**If the run fails**

If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory.

## Expected output

On the shell u=0.96, use L=1 and s=2. The phase is (k-13) asin(0.2)/5, centered on the moment of rest.

The null expansions compare the shell speed with opposite light directions. Classify a future trapped sphere only when both rates are negative.

Display the two cases explained below in Powershell.

```powershell
Get-Content "$out/rust.csv" | Select-Object -Index 23,24
```

The table has 27 rows without a header. Column 1 is 8, the example ID. Column 2 is k, the zero-based sample number from 0 to 26. These two complete lines come from the recorded run.

```csv
8,23,4.0271584158066159e-1,2.3203318652438325e0,5.4931277175758435e0,1.0105563548730904e-17,-1.4563651914378678e-1
8,24,4.4298742573872774e-1,2.5451533643340349e0,5.4458500989915875e0,-7.5795788165770239e-3,-1.5448042725310243e-1
```

| Column | Quantity | k = 23 | k = 24 | Meaning |
|---|---|---:|---:|---|
| 3 | Phase | 0.402715842 | 0.442987426 | Shell phase in radians, zero at maximum size. |
| 4 | Time | 2.32033187 | 2.54515336 | Proper dust time measured from that maximum. |
| 5 | Radius | 5.49312772 | 5.4458501 | Areal radius of the chosen sphere. |
| 6 | Outward rate | 1.01055635e-17 | -0.00757957882 | Fractional area change along the outgoing future light front. |
| 7 | Inward rate | -0.145636519 | -0.154480427 | Fractional area change along the ingoing future light front. |

Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. Compare the full CSVs for pass or fail.

### How to read these rows

At k=23 the outward expansion is analytically zero and the inward one is negative. This is a marginal sphere. At k=24 both are negative. A sign on a rounding error at k=23 cannot establish trapping.

![Verified figure for example 08](../../../../docs/mach/figures/trapped.png)

The diagram uses the verified Python data for the same model. The sample rows above come from this language's own output.
