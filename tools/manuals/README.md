# Maintain the build guides

[Browse all 138 guides](../../instructions.md) · [Complete PDF](../../instructions.pdf) · [Recorded builds](../../docs/build-verification.md)

## Try one program

Pick a language under any numbered example. Open its instructions.md or instructions.pdf. The commands require the selected runtime and use Python 3 for a final comparison. The comparison script uses only the standard library. A calculator, compiler or commercial math application is unnecessary to read the guides.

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

## Repeat the development computer runs

The Windows drivers use the licensed tools and paths specified in the six-language instructions. C requires the Ubuntu-24.04 WSL2 distribution. This machine has staged LLVM under build/llvm. A standard Ubuntu installation with clang, cmake and build-essential on the path also works. The desktop and command-line Maple runs deliberately have separate output filenames.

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

Fresh mode checks that every local output was written after its source, compares it against the archived table, and requires byte-identical desktop and command-line Maple files. The per-study checkers independently evaluate the physics at 60 digits. To validate and then replace the published tables with the current runs, execute the following only when preparing a release.

```powershell
foreach ($study in 'projective','mach','clock','tidal') {
    python "tools/$study/check.py" --collect
    if ($LASTEXITCODE -ne 0) { throw "$study comparison failed" }
}
```

If any table changes, rebuild the corresponding figures and scientific books with that study's publish.py --pdf --figures, then rerun the manual publisher. Finally refresh each study archive with its package.py. The separate original research archive uses tools/release.py --build and requires its original local input documents. The comparison files and individual study provenance records explain the tests.
