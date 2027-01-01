"""Inspect prose, mathematics, program notes and the text of every published PDF.

Run from the repository with Python 3 and pdftotext on PATH. This is a check
on placement and spelling. Only a reader can decide if a definition is sound.
"""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from pathlib import Path
import re
import subprocess
import unicodedata
from zipfile import ZipFile

import symbol_audit

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "build" / "terminology"
# Multi-letter upright subscripts identify physical quantities. Capture the
# full TeX command when the base is Greek. Do not reinterpret tensor indices.
SYMBOL = re.compile(r"(\\[a-zA-Z]+|[a-zA-Z])_\{\\(?:mathrm\{|rm )([A-Za-z]{2,})\}")
SOURCE = {".c", ".rs", ".m", ".py", ".mpl", ".wls"}
LABEL = "definitions and notation"


def normalize(text):
    """Handle ligatures in extracted text and line endings on both platforms."""
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def inventory():
    """Include work awaiting its first commit and respect the Git exclusion rules."""
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT
    )
    return sorted(set(names.decode("utf-8").split("\0")) - {""})


def scan(name):
    path = ROOT / name
    extension = path.suffix
    problems, symbols = [], []
    pages = 0
    kind = extension.lstrip(".") or path.name.lstrip(".").lower()
    if extension == ".zip":
        # Read each member to verify its checksum, then compare with its source.
        with ZipFile(path) as archive:
            for member in archive.namelist():
                target = ROOT / member
                if not target.resolve().is_relative_to(ROOT) or not target.is_file():
                    problems.append("Missing archive source " + member)
                    continue
                data = target.read_bytes()
                if target.suffix not in {".pdf", ".png"}:
                    data = data.replace(b"\r\n", b"\n")
                if archive.read(member) != data:
                    problems.append("Different archive copy " + member)
            return (name, kind, 0, 0, len(archive.namelist())), symbols, problems
    if extension == ".png":
        if not path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
            problems.append("Invalid PNG signature")
        return (name, kind, 0, 0, 0), symbols, problems
    if extension == ".pdf":
        # The two deposited source records are evidence. They are read here
        # but their original bytes and page order must remain untouched.
        original = path.parent == ROOT and (
            path.name == "Gmail - gng.pdf" or path.name.startswith("create a new spacetime manifold ")
        )
        # Pass file bytes so the very long name of the search printout is
        # independent of the Windows path limit of the installed PDF reader.
        process = subprocess.run(
            ["pdftotext", "-enc", "UTF-8", "-layout", "-", "-"],
            cwd=ROOT, input=path.read_bytes(), capture_output=True, check=True
        )
        text = process.stdout.decode("utf-8")
        pages = text.count("\f")
        first = normalize(text.partition("\f")[0])
        if original:
            kind = "archival PDF"
        elif LABEL not in first and not (name == "instructions.pdf" and "definitions come first" in first):
            problems.append("No opening definition section")
    else:
        text = path.read_text(encoding="utf-8-sig")
    if extension == ".md":
        if not re.match(r"\A# [^\n]+\n\s*## Definitions and notation\s*\n", text):
            problems.append("Definitions must immediately follow the title")
    if extension == ".tex":
        opening = text.partition(r"\begin{document}")[2].split(r"\clearpage", 1)[0]
        if LABEL not in normalize(opening):
            problems.append("No TeX definition section before the first break")
        if not path.with_suffix(".pdf").is_file():
            problems.append("No compiled copy alongside TeX")
    if name.endswith("comparison.txt") or name == "provenance/checks.txt":
        if not text.startswith("Definitions and notation\n"):
            problems.append("Report lacks a key")
    if extension in SOURCE and name.startswith("examples/"):
        if LABEL not in normalize(text[:180]):
            problems.append("Source lacks introductory comments")
    # Emit a concordance with exact line numbers, including empty files. A
    # separate list of missing names makes new symbol introductions reviewable.
    manuscript = extension == ".md" and "<!-- End definitions -->" in text
    definitions = set()
    in_front = True
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        if "\0" in line or (extension != ".pdf" and "\ufffd" in line):
            problems.append(f"Invalid text on line {number}")
        if not manuscript:
            continue
        if "<!-- End definitions -->" in line:
            in_front = False
        for base, qualifier in SYMBOL.findall(line):
            if base == r"\rangle":  # This is a closing bracket with a prescription.
                continue
            symbol = base + "_" + qualifier
            # The calligraphic D is part of the memory channel's full name.
            if symbol == "D_record" and r"\mathcal D_" in line:
                symbol = "mathcal_D_record"
            symbols.append((name, number, symbol, "definition" if in_front else "body"))
            if in_front:
                definitions.add(symbol)
            elif symbol not in definitions:
                problems.append(f"{number} missing introductory definition of {symbol}")
    return (name, kind, len(lines), pages, 0), symbols, problems


def main():
    REPORT.mkdir(parents=True, exist_ok=True)
    counts = Counter()
    # Test the register and the meaning-sensitive examples first. The
    # subsequent inventory also checks copies outside the five study trees.
    errors = symbol_audit.check()
    definitions = symbol_audit.register()
    seen = set()
    with (REPORT / "files.csv").open("w", encoding="utf8", newline="") as files, \
            (REPORT / "symbols.csv").open("w", encoding="utf8", newline="") as entries:
        rows, names = csv.writer(files), csv.writer(entries)
        rows.writerow(["file", "kind", "lines", "pages", "archive members"])
        names.writerow(["file", "line", "symbol", "location"])
        with ThreadPoolExecutor(max_workers=4) as workers:
            for row, symbols, problems in workers.map(scan, inventory()):
                rows.writerow(row)
                names.writerows(symbols)
                for name, number, word, _ in symbols:
                    key = word.lstrip("\\")
                    seen.add(key)
                    if key not in definitions:
                        errors.append(f"{name}:{number} unregistered symbol {key}")
                counts[row[1]] += 1
                counts["lines"] += row[2]
                counts["pages"] += row[3]
                counts["members"] += row[4]
                errors.extend(row[0] + " " + issue for issue in problems)
    print(dict(counts))
    print(f"{len(definitions)} registered names. {len(seen)} descriptive subscripts.")
    print("Detailed inventories saved in", REPORT)
    if errors:
        raise SystemExit("\n".join(errors))
    print("PASS. Opening sections, symbol checks, example definitions and archive copies.")


if __name__ == "__main__":
    main()
