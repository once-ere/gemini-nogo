"""One source for the command blocks, examples and expected tables in both formats."""
from dataclasses import dataclass
from pathlib import Path
import csv
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LANGUAGES = {"python": "Python", "rust": "Rust", "c": "C17", "wolfram": "WolframScript",
             "maple": "Maple", "matlab": "MATLAB"}


@dataclass
class Example:
    folder: Path
    key: str
    indices: tuple
    question: str
    grid: str
    method: str
    insight: str
    columns: list

    @property
    def caption(self):
        return self.folder.name.split("-", 1)[1].replace("-", " ").title()

    @property
    def figure(self):
        # Reuse the reviewed scientific figure. E02 has a second topology diagram.
        readme = (self.folder / "README.md").read_text(encoding="utf-8")
        relative = re.search(r"!\[.*?\]\(([^)]+\.png)\)", readme)[1]
        return (self.folder / relative).resolve()


def examples():
    """Bind a hand-written five-line case description to each numbered example."""
    definitions = (HERE / "cases.txt").read_text(encoding="utf-8").strip().split("\n\n")
    for block in definitions:
        heading, grid, method, insight, fields = block.splitlines()
        key, samples, question = heading.split("|")
        folder, = (ROOT / "examples").glob(key + "-*")
        cols = [item.split(":", 1) for item in fields.split("|")]
        if len(cols) != 5:
            raise ValueError("Expected five non-key fields for example " + key)
        yield Example(folder, key, tuple(map(int, samples.split())), question,
                      grid, method, insight, cols)


class Guide:
    """A language-specific recipe paired with that language's own verified output."""
    def __init__(self, ex, lang):
        self.ex = ex
        self.lang = lang
        self.title = LANGUAGES[lang]
        self.path = ex.folder / "code" / lang
        self.relative = self.path.relative_to(ROOT).as_posix()
        self.source = {"python":"main.py", "rust":"src/main.rs", "c":"main.c",
                       "wolfram":"main.wls", "maple":"main.mpl",
                       "matlab":next((ex.folder / "code/matlab").glob("*.m")).name}[lang]
        self.ref = f"../../results/{lang}.csv"
        self.work = f"../../../../build/practice/{ex.key}/{lang}"
        with (self.path / self.ref).open(encoding="ascii", newline="") as fp:
            self.rows = list(csv.reader(fp))
        if not self.rows or any(len(r) != 7 or r[:2] != [str(int(ex.key)), str(k)]
                                for k, r in enumerate(self.rows)):
            raise ValueError("Unexpected CSV keys or shape in " + self.relative)
        self.setup, self.steps, self.expect, self.help = self.recipe()
        self.passed = f"PASS E{ex.key} | {len(self.rows)} rows | {len(self.rows)*5} values"

    def inspect_rows(self):
        """PowerShell indexes from zero, whereas sed numbers lines from one."""
        i, j = self.ex.indices
        if self.lang == "c":
            return "bash", f"sed -n '{i+1}p;{j+1}p' \"$out/c.csv\""
        return "powershell", f'Get-Content "$out/{self.lang}.csv" | Select-Object -Index {i},{j}'

    def sample_table(self):
        """Round only for display. Preserve e notation and use exact text in Markdown."""
        i, j = self.ex.indices
        for col, (name, meaning) in enumerate(self.ex.columns, 2):
            a, b = [format(float(self.rows[k][col]), ".9g") for k in (i, j)]
            yield str(col+1), name, a, b, meaning

    def recipe(self):
        # Commands start in the language folder. Keep generated data away from
        # the supplied CSVs, even when a runtime hardcodes its output filename.
        lang = self.lang
        count = len(self.rows)
        steps = []
        make = f'$out = "{self.work}"\nNew-Item -ItemType Directory -Force $out | Out-Null'
        project = self.ex.folder / "code"
        if lang == "python":
            setup = "Windows PowerShell and Python 3.10 or newer. Tested with CPython 3.14.5. The main calculation uses only the standard library."
            steps.append(("Compile and run", "Compilation checks syntax. Save the script's printed rows as plain text.", "powershell",
                          make+'\npython -m py_compile main.py\npython main.py | Set-Content -Encoding ascii "$out/python.csv"'))
            expect = f"The script prints {count} rows. Redirection sends them to python.csv, so a quiet console is normal."
            helptext = "If python is missing, try py -3 in its place. Run without -O so that numerical assertions remain active."
        elif lang == "rust":
            crate = re.search(r'^name = "([^"]+)"', (self.path / "Cargo.toml").read_text(), re.M)[1]
            setup = "Windows PowerShell and Rust with Cargo and rustfmt. Tested with Cargo 1.100.1. The local Cargo.toml and Cargo.lock allow a locked offline build."
            steps.append(("Check and build", "Run in the folder containing Cargo.toml. The crate has no external dependencies.", "powershell",
                          "cargo fmt --check\ncargo test --locked --offline\ncargo build --release --locked --offline"))
            steps.append(("Run the release binary", "Capture the CSV without Cargo's build messages.", "powershell",
                          make+f'\n& "./target/release/{crate}.exe" | Set-Content -Encoding ascii "$out/rust.csv"'))
            expect = f"Cargo reports one passing test. The optimized {crate}.exe writes {count} lines to the redirected file."
            helptext = "If the binary is missing, check the build exit code and CARGO_TARGET_DIR. The path above assumes Cargo's default target directory."
        elif lang == "c":
            target = re.search(r'add_executable\((\S+)', (self.path / "CMakeLists.txt").read_text())[1]
            setup = "Ubuntu 24.04 on WSL2 with Python 3, CMake 3.20+, a build tool and Clang. Tested with CMake 3.28.3 and Ubuntu Clang 20.1.2."
            steps.append(("Enter Ubuntu", "From PowerShell in this folder, open WSL. Run every subsequent command in this Ubuntu shell.", "powershell",
                          'wsl.exe -d Ubuntu-24.04 --cd "$PWD"'))
            steps.append(("Choose Clang", "Prefer this checkout's local LLVM if present. Otherwise use clang on PATH.", "bash",
                          f'out="{self.work}"\n'+'''llvm="$PWD/../../../../build/llvm/runtime/usr"
cc=clang
if [ -x "$llvm/lib/llvm-20/bin/clang" ]; then
  cc="$llvm/lib/llvm-20/bin/clang"
  export LD_LIBRARY_PATH="$llvm/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}"
fi'''))
            steps.append(("Build, test and run", "Use a separate build tree so CMake leaves the sources untouched.", "bash",
                          'cmake -S . -B "$out" -DCMAKE_C_COMPILER="$cc" -DCMAKE_BUILD_TYPE=Release\n'
                          'cmake --build "$out"\nctest --test-dir "$out" --output-on-failure\n'
                          f'"$out/{target}" > "$out/c.csv"'))
            expect = f"CTest reports 1/1 passed. The Linux executable {target} then produces {count} data rows."
            helptext = "If Clang is missing, install clang, cmake and build-essential in Ubuntu. If the build fails, check pwd and CMakeLists.txt. Type exit to leave Ubuntu after verification."
        elif lang == "wolfram":
            setup = "Windows PowerShell and a licensed Wolfram installation. Tested with kernel 15.0.1. Use a separate WolframScript process because the script clears Global symbols."
            steps.append(("Evaluate the script", "WolframScript evaluates the source directly. Run in the output folder because the script writes a fixed filename.", "powershell",
                          make+'\n'+r'''$ws = "C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe"
$src = (Resolve-Path ./main.wls).Path
Push-Location $out
try {
  & $ws -file $src
  if ($LASTEXITCODE -ne 0) { throw "WolframScript failed" }
} finally { Pop-Location }'''))
            expect = f"The console ends with {count} cases. The file wolfram.csv uses decimal numbers and e notation for powers of ten."
            helptext = "If the kernel does not start, check the executable path and license. Keep the absolute source path when changing into the output folder."
        elif lang == "maple":
            setup = "Windows PowerShell and an activated Maple 2025 desktop application. Tested in Maple 2025.1, build 1932578. Maple evaluates the source directly."
            # Print the actual checkout path in Maple syntax. Forward slashes work
            # in Windows Maple and prevent backslashes from becoming escape sequences.
            directory = r"""'currentdir("{0}"):' -f $PWD.Path.Replace('\','/')"""
            launch = r'& "C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\maplew.exe"'
            steps.append(("Prepare a folder and launch Maple", "Keep PowerShell open. It prints a currentdir line for your copy of the example.", "powershell",
                          "\n".join([make, directory, launch])))
            steps.append(("Run in a new worksheet", "In Maple Input, paste the currentdir line printed by PowerShell first. Add both lines below to the same group and execute it.", "maple",
                          f'destination := "{self.work}/maple.csv":\nread "main.mpl":'))
            expect = f"The worksheet reports the Maple version and {count} cases. The last command closes maple.csv before printing the count."
            helptext = "If Maple cannot open a file, check currentdir() and the output directory. Start a fresh worksheet to avoid assigned symbols affecting differentiation."
        else:
            func = Path(self.source).stem
            setup = "Windows PowerShell and licensed MATLAB R2025b. Tested with version 25.2.0.2998904. The function is evaluated in batch mode."
            steps.append(("Run the MATLAB function", "Invoke the function by its filename stem. Its argument selects the output file. No separate compiler is needed.", "powershell",
                          make+'\n'+r'''$matlab = "D:\Program Files\MATLAB\R2025b\bin\matlab.exe"
'''+f'''& $matlab -batch "{func}('$out/matlab.csv')"'''))
            expect = f"MATLAB reports {count} cases passed after checking the table shape and finite values. The function saves matlab.csv."
            helptext = f"If MATLAB cannot find {func}, check that PowerShell is in the folder holding {self.source}. Omit the .m extension in the call."

        # The exact row and key checks are independent of the displayed rounding.
        python = "python3" if lang == "c" else "python"
        shell = "bash" if lang == "c" else "powershell"
        prefix = "Back in PowerShell, " if lang == "maple" else "In the same shell, "
        steps.append(("Compare every row", prefix+"use Python 3 to check the new file against the recorded CSV. Stop if the previous command failed.", shell,
                      f'{python} ../../../../tools/compare.py {self.ref} "$out/{lang}.csv"'))
        return setup, steps, expect, helptext
