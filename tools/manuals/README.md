# Maintain the build guides

[Browse all 138 guides](../../instructions.md) · [Complete PDF](../../instructions.pdf) · [Recorded builds](../../docs/build-verification.md)

## Try one program

Pick a language under any numbered example. Open its instructions.md or instructions.pdf. The commands require the selected runtime and use Python 3 for a final comparison. The comparison script uses only the standard library. A calculator, compiler or commercial math application is unnecessary to read the guides.

## Start from a clean Windows checkout

One archived source PDF has a long filename. To allow Git for Windows to check it out, open PowerShell in a short parent directory and enable long paths for this clone.

```powershell
git clone --config core.longpaths=true --branch main https://github.com/once-ere/gemini-nogo.git gemini-check
Set-Location -LiteralPath ./gemini-check
git status --short --branch
```

This project's original ignore file is local to the development computer. In a new Git clone, you can keep compiler outputs out of Git status with the following local exclusions. Run once in the clone root. The published PDFs and reference tables stay visible.

```powershell
Add-Content -LiteralPath .git/info/exclude -Encoding ascii -Value @('', '/build/', 'target/', '__pycache__/')
```

## Verify or edit the guides

Use the full checkout. The four study ZIPs include their respective manuals and the one-table comparison tool. To generate the complete cross-study collection, run the following from the repository root with Python 3.10 or newer.

```powershell
python -m pip install -r tools/manuals/requirements.txt
python tools/manuals/publish.py --check
python tools/manuals/verify.py
```

The first check regenerates the manuals in memory and compares them with the distribution. The second reads every local PDF, checks the two samples against the corresponding language's table, checks that commands appear in the Markdown and PDF, follows the master PDF destinations and checks the combined editions. It tests the comparator with a wrong value, a nonfinite value, a wrong key, an incomplete row, a wrong example number, an empty file and an exact tolerance boundary. Neither step requires external runtimes.

To change the content, edit [cases.txt](cases.txt) or [recipes.py](recipes.py). Each five-line block gives an ID with two zero-based sample indices and a question, then the grid, calculation, interpretation and five field descriptions. The [publisher](publish.py) reads each language's own CSV, writes both formats and embeds the established plot. Avoid editing generated files by hand.

```powershell
python tools/manuals/publish.py
python tools/manuals/verify.py
```

## Check the individual runs

Open the [language guides](../../instructions.md) and start each from the repository root. A successful comparison for example 01 begins with `PASS E01 | 65 rows | 325 values`. Check the two displayed records against the guide. For C, run the commands after the WSL launch in Ubuntu. For Maple, paste the printed `currentdir` line before the other two inputs. It selects the folder in the current checkout.

To run the 23 Maple inputs together, use `python tools/manuals/worksheet.py --practice`. In the new **PracticeExamples.mw** window choose **Execute Worksheet**. Each group starts with a fresh Maple session and writes to its example's practice directory. Wait for the final 31 cases.

Once all 138 programs have written their tables, run the following with the Python packages installed above.

```powershell
python tools/manuals/verify.py --practice --report
```

The command checks all the individual results in `build/practice`. It rejects missing files, references used as outputs, stale files, wrong keys, incomplete tables, nonfinite numbers and absolute errors above `1e-10`. It also checks the manuals. On success it writes `build/manuals/clean-build.csv`. Compare the columns with the [recorded run](../../docs/clean-build.csv). A different last digit can change the file hash while satisfying the numerical tolerance.

## Repeat the development computer runs

The study drivers write to separate folders under `build`. They use the licensed Windows tools from the individual guides. C requires Ubuntu-24.04 on WSL2. A new clone does not include the development computer's local compiler. In Ubuntu, check `clang --version`, `cmake --version`, `make --version` and `python3 --version`. Install any missing prerequisites with `sudo apt install clang cmake build-essential python3`. The C instructions also recognize a Clang 20 installation under `build/llvm/runtime/usr`.

```powershell
foreach ($study in 'projective','mach','clock','tidal') {
    python "tools/$study/run.py" python rust c wolfram maple matlab
    if ($LASTEXITCODE -ne 0) { throw "$study failed" }
}
python tools/manuals/worksheet.py
```

In the newly opened **CommentedExamples.mw** worksheet, choose **Execute Worksheet**. Wait for the last message, E23 with 31 cases. The [worksheet builder](worksheet.py) generates a local Maple input file and the worksheet inside build/manuals. It loads the 23 distinct sources, using fresh dummy integration variables for each study. Other open worksheets are unnecessary.

```powershell
python tools/manuals/verify.py --fresh
```

Fresh mode checks the study outputs against their source timestamps and archived tables, and requires byte-identical desktop and command-line Maple files. Combine `--practice --fresh --report` to check both sets of results in one pass. The per-study checkers independently evaluate the model formulas with 60 decimal digits of working precision. To validate and then replace the published tables with the current runs, execute the following only when preparing a release.

```powershell
foreach ($study in 'projective','mach','clock','tidal') {
    python "tools/$study/check.py" --collect
    if ($LASTEXITCODE -ne 0) { throw "$study comparison failed" }
}
```

If any table changes, rebuild the corresponding figures and scientific books with that study's publish.py --pdf --figures, then rerun the manual publisher. Finally refresh each study archive with its package.py. The separate original research archive uses tools/release.py --build and requires its original local input documents. The comparison files and individual study provenance records explain the tests.
