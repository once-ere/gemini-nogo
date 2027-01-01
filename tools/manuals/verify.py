"""Audit local manuals and their navigation. --fresh also needs the build outputs."""
import argparse
import re
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from pypdf import PdfReader
from recipes import ROOT, Guide, LANGUAGES, examples

sys.path.insert(0, str(ROOT / "tools"))
from compare import compare


def require(ok, detail):
    # Keep this audit enabled even if the interpreter is run with -O.
    if not ok:
        raise ValueError(detail)


def links(doc):
    """Resolve relative Markdown links from the document rather than the shell."""
    text = doc.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", text):
        if not target.startswith(("https:", "#")):
            destination = (doc.parent / target.split("#")[0]).resolve()
            require(destination.is_relative_to(ROOT) and destination.exists(),
                    f"Missing target {target} in {doc}")
    return text


def destination(annotation):
    return annotation.get_object()["/Dest"][0].idnum


def content(page):
    """Ignore page numbers and word wrapping when comparing the three editions."""
    text = page.extract_text().split("Return to index")[0].split("GEMINI-NOGO   /")[0]
    return "".join(text.split())


def check_run(g):
    # Only compare files from the documented output tree. The sample rows in the
    # instructions are deliberately rounded, and must never serve as references.
    n = int(g.ex.key)
    study = "projective" if n < 6 else "mach" if n < 11 else "clock" if n < 17 else "tidal"
    folder = ROOT / "build" / study / g.ex.folder.name
    actual = folder / (g.lang + ".csv")
    require(actual.stat().st_mtime_ns >= (g.path/g.source).stat().st_mtime_ns,
            f"Output older than the source: {actual}")
    if g.lang == "maple":
        desktop = folder / "maplew.csv"
        require(desktop.stat().st_mtime_ns >= (g.path/g.source).stat().st_mtime_ns,
                "Desktop results need to be rebuilt")
        require(desktop.read_bytes() == actual.read_bytes(), f"Maple interfaces differ in {folder}")
    require(compare(g.path/g.ref, actual).startswith(g.passed), str(actual))


def negative_tests():
    """The quick comparator must reject a wrong value, malformed row or swapped key."""
    with TemporaryDirectory() as temporary:
        ref, result = (Path(temporary)/s for s in ("ref.csv", "run.csv"))
        ref.write_text("1,0,0,1,2,3,4\n", encoding="ascii")
        for bad in ["1,0,1e-8,1,2,3,4", "1,0,NaN,1,2,3,4", "1,1,0,1,2,3,4",
                    "1,0,0,1,2,3", "2,0,0,1,2,3,4", ""]:
            result.write_text(bad, encoding="ascii")
            try:
                compare(ref, result)
            except ValueError:
                continue
            raise ValueError("Did not reject " + bad)
        result.write_text("1,0,1e-10,1,2,3,4", encoding="ascii")
        require(compare(ref, result).startswith("PASS"), "Tolerance boundary rejected")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fresh", action="store_true")
    args = ap.parse_args()
    negative_tests()
    links(ROOT / "instructions.md")
    master = PdfReader(ROOT / "instructions.pdf")
    require(len(master.pages) == 277, "Master size")
    entries = master.pages[0]["/Annots"]
    require(len(entries) == 138, "Master index")
    row_count = 0
    for i, ex in enumerate(examples()):
        links(ex.folder / "instructions.md")
        links(ex.folder / "README.md")
        volume = PdfReader(ex.folder / "instructions.pdf")
        require(len(volume.pages) == 12, "Collection size")
        require(sorted(x.name for x in (ex.folder/"code").iterdir()) == sorted(LANGUAGES),
                f"Unexpected language layout in {ex.folder}")
        for j, language in enumerate(LANGUAGES):
            g = Guide(ex, language)
            body = links(g.path / "instructions.md")
            pdf = PdfReader(g.path / "instructions.pdf")
            require(len(pdf.pages) == 2, g.relative)
            # Read each guide's actual PDF text, including both columns of numerical samples.
            a, b = [content(page) for page in pdf.pages]
            for _, _, _, commands in g.steps:
                require(commands in body and "".join(commands.split()) in a, g.relative+" commands")
            require("".join(g.passed.split()) in a, g.relative+" expected check")
            for k in ex.indices:
                require(",".join(g.rows[k]) in body, g.relative+" CSV example")
            for _, field, x, y, _ in g.sample_table():
                require("".join(field.split()) in b and x in b and y in b, g.relative+" table")
            idx = i*6+j
            page = 2*idx+1
            require(destination(entries[idx]) == master.pages[page].indirect_reference.idnum,
                    g.relative+" index link")
            for side, local in enumerate([a, b]):
                big = master.pages[page+side]
                require(destination(big["/Annots"][0]) == master.pages[0].indirect_reference.idnum,
                        "Broken return link")
                require(local == content(big) == content(volume.pages[2*j+side]),
                        g.relative+" inconsistent combined edition")
            if args.fresh:
                check_run(g)
            row_count += len(g.rows)
        print(f"E{ex.key}: six manuals, expected records and destinations verified")
    require(row_count == 4374, "Unexpected row total")
    print(f"PASS: 138 guides, 23 collections and master. {row_count} rows, {5*row_count} numeric fields.")
    if args.fresh:
        print("PASS: all six fresh outputs per example, desktop Maple and command-line Maple.")


if __name__ == "__main__":
    main()
