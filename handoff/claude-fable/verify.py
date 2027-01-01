"""Verify a clean handoff checkout. Optionally export its committed files.

Run from the repository root with Python 3.10 or later. No external Python
packages, account credentials or model calls are needed. Git supplies the
saved bytes so Windows line endings do not change the exported snapshot.
"""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
BASE = "42a59d53545a1dcd65ba1b189e6e77ea2ddaf1bd"
HERE = "handoff/claude-fable/"
LANGUAGES = ("python", "c", "rust", "wolfram", "maple", "matlab")


def require(condition, explanation):
    """Keep checks active even when Python is invoked with optimization."""
    if not condition:
        raise ValueError(explanation)


def git(*arguments):
    return subprocess.check_output(["git", *arguments], cwd=ROOT)


def project_files(commit):
    """Read exact paths and blob identifiers without splitting on spaces."""
    files = {}
    for item in git("ls-tree", "-rz", commit).split(b"\0"):
        if item:
            metadata, name = item.split(b"\t", 1)
            mode, kind, oid = metadata.split()
            require(kind == b"blob" and mode in (b"100644", b"100755"),
                    f"Unexpected entry in snapshot: {name!r}")
            files[name.decode("utf8")] = oid
    return files


def check_publication(files):
    """Count the release units independently of the generated manuals."""
    for document in ("README.md", "HANDOFF.md", "START.txt", "verify.py"):
        require(HERE + document in files, f"Missing handoff file {document}")
    with (ROOT / "docs/symbols.csv").open(encoding="utf8", newline="") as stream:
        names = list(csv.reader(stream))[1:]
    require(len(names) == len({name for name, _ in names}) == 638, "Unexpected symbol list")
    with (ROOT / "docs/formula-pairs.csv").open(encoding="utf8", newline="") as stream:
        pairs = list(csv.reader(stream))[1:]
    require(len(pairs) == 3916 and sum(len(row[7].split()) for row in pairs) == 7742,
            "Formula counts differ from the reviewed revision")
    for suffix, expected in ((".pdf", 257), (".tex", 37), (".zip", 5)):
        require(sum(name.endswith(suffix) for name in files) == expected,
                f"Unexpected count of {suffix} files")
    for name in files:
        if name.endswith(".tex"):
            require(name[:-4] + ".pdf" in files, "Missing companion PDF for " + name)
    examples = sorted({name.split("/")[1] for name in files
                       if name.startswith("examples/") and "/code/" in name})
    require([case[:2] for case in examples] == [f"{n:02d}" for n in range(1, 26)],
            "Expected examples 01 through 25")
    for case in examples:
        for lang in LANGUAGES:
            directory = f"examples/{case}/code/{lang}/"
            for ext in ("md", "pdf"):
                require(directory + "instructions." + ext in files, directory + " lacks a guide")
            table = f"examples/{case}/results/{lang}.csv"
            require(table in files, "Missing " + table)
    print("PASS 638 names, 3,916 expressions, 257 PDFs, 37 LaTeX sources and 150 guide pairs.")


def compare_archive(archive, files):
    """Compare each decompressed member directly with Git, including binaries."""
    with ZipFile(archive) as saved:
        members = [item for item in saved.infolist() if not item.is_dir()]
        require(sorted(item.filename for item in members) == sorted(files),
                "Archive member list differs from the commit")
        # A single Git process avoids launching a subprocess for each file.
        with subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
            try:
                for item in members:
                    oid = files[item.filename]
                    process.stdin.write(oid + b"\n")
                    process.stdin.flush()
                    found, kind, size = process.stdout.readline().split()
                    require((found, kind) == (oid, b"blob"), "Unexpected Git object")
                    data = process.stdout.read(int(size))
                    require(process.stdout.read(1) == b"\n" and saved.read(item) == data,
                            "Snapshot content differs at " + item.filename)
            finally:
                process.stdin.close()
            require(process.wait() == 0, "Git could not finish reading the saved files")


def export(commit, files):
    """Export only tracked files at the tested revision, never the build folder."""
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    archive = out / ("gemini-nogo-" + commit[:12] + ".zip")
    excluded = subprocess.run(["git", "check-ignore", "-q", archive.relative_to(ROOT).as_posix()],
                              cwd=ROOT)
    require(excluded.returncode == 0, "First exclude /build/ locally as explained in README.md")
    # Rechecking an existing export is safe. Never overwrite a user's file.
    if not archive.exists():
        # Git for Windows can translate text to CRLF during export. Limit
        # the setting to this command. No user's Git preferences are changed.
        git("-c", "core.autocrlf=false", "-c", "core.eol=lf",
            "archive", "--format=zip", "--output=" + str(archive), commit)
    compare_archive(archive, files)
    digest = sha256(archive.read_bytes()).hexdigest()
    checksum = archive.with_suffix(".zip.sha256")
    entry = digest + "  " + archive.name + "\n"
    if checksum.exists():
        require(checksum.read_text(encoding="ascii") == entry, "Checksum file differs")
    else:
        checksum.write_text(entry, encoding="ascii")
    print(f"PASS all {len(files)} archived files equal their committed bytes.")
    print(archive)
    print("SHA-256", digest)


def main():
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("--export", action="store_true", help="Also make and check a local ZIP")
    options = arguments.parse_args()
    require(sys.version_info >= (3, 10), "Use Python 3.10 or later")
    require(not git("status", "--porcelain", "--untracked-files=all"),
            "Use a fresh, clean checkout. Keep existing edits in their current folder.")
    commit = git("rev-parse", "HEAD").decode("ascii").strip()
    # This is a check of the handoff itself. It is deliberately strict so a
    # future scientific revision cannot be mistaken for the tested baseline.
    parent = git("rev-parse", "HEAD^").decode("ascii").strip()
    require(parent == BASE, "Use the handoff commit immediately after " + BASE)
    files = project_files(commit)
    earlier = project_files(parent)
    differences = {name for name in files.keys() | earlier.keys()
                   if files.get(name) != earlier.get(name)}
    # The locator includes this new folder, so its tables change as well.
    require(all(name.startswith(HERE) or name == "docs/symbol-locations.csv"
                for name in differences), "Scientific files have changed since the baseline")
    check_publication(files)
    for task in (["symbol_audit.py"], ["test_occurrences.py"], ["formula_pairs.py", "--check"],
                 ["occurrences.py", "--check"], ["identities.py"]):
        subprocess.run([sys.executable, "-B", "tools/manuals/" + task[0], *task[1:]],
                       cwd=ROOT, check=True)
    if options.export:
        export(commit, files)
    require(not git("status", "--porcelain", "--untracked-files=all"), "Checkout changed")
    print("PASS handoff", commit)


if __name__ == "__main__":
    main()
