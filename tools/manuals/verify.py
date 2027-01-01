"""Audit the guides and optionally compare individual or batch runs with the saved CSVs."""
import argparse
import csv
from hashlib import sha256
import re
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from pypdf import PdfReader
from recipes import ROOT, Guide, LANGUAGES, examples
from definitions import science, computing

sys.path.insert(0, str(ROOT / "tools"))
from compare import compare, compare_tables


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


def check_run(g, practice):
    # Individual commands and study drivers intentionally use separate trees.
    # Never fill a missing practice result with a batch file or a saved CSV.
    if practice:
        folder = (g.path / g.work).resolve()
    else:
        n = int(g.ex.key)
        study = "projective" if n < 6 else "mach" if n < 11 or n >= 24 else "clock" if n < 17 else "tidal"
        folder = ROOT / "build" / study / g.ex.folder.name
    actual = folder / (g.lang + ".csv")
    require(actual.is_file(), f"Missing {actual}. See {g.relative}/instructions.md")
    require(not actual.samefile(g.path/g.ref), f"Result points to its own reference: {actual}")
    require(actual.stat().st_mtime_ns >= (g.path/g.source).stat().st_mtime_ns,
            f"Output older than the source: {actual}")
    if g.lang == "maple" and not practice:
        desktop = folder / "maplew.csv"
        require(desktop.stat().st_mtime_ns >= (g.path/g.source).stat().st_mtime_ns,
                "Desktop results need to be rebuilt")
        require(desktop.read_bytes() == actual.read_bytes(), f"Maple interfaces differ in {folder}")
    number, count, worst = compare_tables(g.path/g.ref, actual)
    require(number == int(g.ex.key) and count == len(g.rows), str(actual))
    # The comparator checks numeric values. A second check records whether the
    # actual decimal strings match too, ignoring only Windows vs Unix line endings.
    data = actual.read_bytes().replace(b"\r\n", b"\n")
    reference = (g.path/g.ref).read_bytes().replace(b"\r\n", b"\n")
    return (g.ex.folder.name, g.lang, count, 5 * count, worst,
            data == reference, sha256(data).hexdigest())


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
    ap.add_argument("--practice", action="store_true", help="Check all 150 individual guide results in build/practice.")
    ap.add_argument("--fresh", action="store_true", help="Check the study drivers and both Maple interfaces.")
    ap.add_argument("--report", action="store_true", help="With --practice, write build/manuals/clean-build.csv.")
    args = ap.parse_args()
    if args.report and not args.practice:
        ap.error("--report requires --practice")
    results = []
    negative_tests()
    links(ROOT / "instructions.md")
    master = PdfReader(ROOT / "instructions.pdf")
    require(len(master.pages) == 332, "Master size")
    entries = master.pages[0]["/Annots"]
    require(len(entries) == 181, "Master index")
    for j in range(6):
        require(destination(entries[j]) == master.pages[26+j].indirect_reference.idnum,
                "Missing command definitions link")
    row_count = 0
    for i, ex in enumerate(examples()):
        links(ex.folder / "instructions.md")
        links(ex.folder / "README.md")
        volume = PdfReader(ex.folder / "instructions.pdf")
        require(len(volume.pages) == 19, "Collection size")
        require(destination(entries[6+i*7]) == master.pages[1+i].indirect_reference.idnum,
                "Missing science definitions link")
        require(sorted(x.name for x in (ex.folder/"code").iterdir()) == sorted(LANGUAGES),
                f"Unexpected language layout in {ex.folder}")
        for j, language in enumerate(LANGUAGES):
            g = Guide(ex, language)
            body = links(g.path / "instructions.md")
            pdf = PdfReader(g.path / "instructions.pdf")
            require(len(pdf.pages) == 4, g.relative)
            for side, rows, combined, full in (
                (0, science(ex.key), 0, 1+i), (1, computing(language), 1+j, 26+j)
            ):
                definitions = content(pdf.pages[side])
                require(definitions == content(volume.pages[combined]) == content(master.pages[full]),
                        g.relative+" definitions differ across editions")
                for term, meaning in rows:
                    require(meaning in body and "".join((term+meaning).split()) in definitions,
                            g.relative+" missing definition for "+term)
            # Read each guide's actual PDF text, including both columns of numerical samples.
            a, b = [content(page) for page in pdf.pages[2:]]
            for _, _, _, commands in g.steps:
                require(commands in body and "".join(commands.split()) in a, g.relative+" commands")
            require("".join(g.passed.split()) in a, g.relative+" expected check")
            for k in ex.indices:
                require(",".join(g.rows[k]) in body, g.relative+" CSV example")
            for _, field, x, y, _ in g.sample_table():
                require("".join(field.split()) in b and x in b and y in b, g.relative+" table")
            idx = i*6+j
            page = 2*idx+32
            require(destination(entries[7+i*7+j]) == master.pages[page].indirect_reference.idnum,
                    g.relative+" index link")
            for side, local in enumerate([a, b]):
                big = master.pages[page+side]
                require(destination(big["/Annots"][0]) == master.pages[0].indirect_reference.idnum,
                        "Broken return link")
                require(local == content(big) == content(volume.pages[7+2*j+side]),
                        g.relative+" inconsistent combined edition")
            if args.practice:
                results.append(check_run(g, practice=True))
            if args.fresh:
                check_run(g, practice=False)
            row_count += len(g.rows)
        print(f"E{ex.key}: six manuals, expected records and destinations verified")
    require(row_count == 4578, "Unexpected row total")
    # Publish a report only after the entire guide collection has passed.
    if args.report:
        report = ROOT / "build/manuals/clean-build.csv"
        report.parent.mkdir(parents=True, exist_ok=True)
        with report.open("w", encoding="ascii", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(("example", "language", "rows", "values", "max_abs_difference",
                             "matches_reference_text", "sha256_lf"))
            writer.writerows(results)
        print(f"Wrote {len(results)} comparisons to {report.relative_to(ROOT)}")
    print(f"PASS: 150 guides, 25 collections and master. {row_count} rows, {5*row_count} numeric fields.")
    if args.practice:
        print("PASS: 150 individual guide outputs in build/practice match their reference tables.")
    if args.fresh:
        print("PASS: all six fresh outputs per example, desktop Maple and command-line Maple.")


if __name__ == "__main__":
    main()
