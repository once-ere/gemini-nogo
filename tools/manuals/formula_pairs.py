"""Compare every written expression in reading order, including figure labels.

Run with --write to publish docs/formula-pairs.csv or --check to verify it.
Lines start at one. A display covering several lines contributes one row per
line of mathematics. An opening line is the first *match* in that book's
introduction. Readers must decide whether the explanation there is adequate.
"""
import argparse
import csv
from io import StringIO
from itertools import zip_longest
from pathlib import Path
import re

from occurrences import END, INLINE, NAMES, ROOT, WORD, inventory, math_names

OUTPUT = ROOT / "docs/formula-pairs.csv"


def expressions(path):
    """Keep the source spelling. Only strip the publisher's math delimiters."""
    tex = path.suffix == ".tex"
    body = not tex
    display = False
    for number, raw in enumerate(path.read_text(encoding="utf8").splitlines(), 1):
        if not body:
            # The definition of a display macro is not a printed equation.
            body = r"\begin{document}" in raw
            continue
        line = raw.strip()
        if (tex and line in (r"\[\fitdisplay{", r"}\]")) or (not tex and line == "$$"):
            display = not display
            continue
        if display:
            if line and line not in (r"\begin{aligned}", r"\end{aligned}"):
                yield number, line, ""
        else:
            if tex:
                raw = raw.replace(r"\(", "$").replace(r"\)", "$")
            # A display bounded by single dollar signs on separate lines
            # used to vanish from BOTH sides of the comparison. Reject an
            # unmatched delimiter even when the same defect occurs twice.
            residue = INLINE.sub("", raw)
            if re.search(r"(?<!\\)\$", residue):
                raise ValueError(f"Unpaired math delimiter at {path}:{number}")
            for match in INLINE.finditer(raw):
                yield number, match[1], raw
    if not body or display:
        raise ValueError(f"Check the document and display delimiters in {path}")


def in_reading_order(book, figures):
    """Insert the labels at the precise point where the reader sees the plot."""
    # Sort by the Markdown line. Python preserves the order within a line.
    items = [(n, book, n, eq, context) for n, eq, context in expressions(book)]
    for line, text in enumerate(book.read_text(encoding="utf8").splitlines(), 1):
        for stem in re.findall(r"figures/([\w-]+)\.png", text):
            drawing = figures[stem]
            items.extend((line, drawing, n, eq, context)
                         for n, eq, context in expressions(drawing))
    return sorted(items, key=lambda item: item[0])


def relative(path):
    return path.relative_to(ROOT).as_posix()


def comparison():
    """Fail on one missing, reordered or changed expression, even with equal counts."""
    drawings = {}
    for name in inventory():
        path = ROOT / name
        if path.suffix == ".tikz":
            if path.stem in drawings:
                raise ValueError(f"Ambiguous figure filename {name}")
            drawings[path.stem] = path
    result = StringIO()
    table = csv.writer(result, lineterminator="\n")
    table.writerow(["book", "Markdown line", "part", "source", "source line", "LaTeX line",
                    "expression", "names with repetitions", "first opening lines in same order"])
    recognized = set()
    titles = rows = matches = 0
    for book in sorted((ROOT / "docs").rglob("*.md")):
        if not book.stem.endswith(("technical", "guide")):
            continue
        titles += 1
        intro, marker, _ = book.read_text(encoding="utf8").partition(END)
        if not marker:
            raise ValueError(f"No end of definitions in {book}")
        opening = {}
        source = in_reading_order(book, drawings)
        printed = expressions(book.with_suffix(".tex"))
        for left, right in zip_longest(source, printed):
            if not left or not right or left[3] != right[1]:
                raise ValueError(f"Formula mismatch in {book}\nSource {left}\nLaTeX {right}")
            line, path, original, equation, context = left
            part = "opening" if line <= intro.count("\n") else "body"
            if path != book:
                part = "figure"
            # Sort the names for lookup. The preceding column preserves the
            # written order, including indices, signs and unregistered objects.
            names = sorted(math_names(equation, context))
            if part == "opening":
                for name in names:
                    opening.setdefault(name, line)
            absent = set(names).difference(opening)
            if absent:
                raise ValueError(f"{book}:{line} missing from the opening: {absent}")
            refs = [str(opening[name]) for name in names]
            table.writerow([relative(book), line, part, relative(path), original, right[0],
                            equation, " ".join(names), " ".join(refs)])
            recognized.update(names)
            matches += len(names)
            rows += 1
    if titles != 10:
        raise ValueError(f"Expected ten books, found {titles}")
    # These are table labels for a complex spinor amplitude. Require their
    # explanations in each language guide instead of inserting them into
    # the mathematical index as if they occurred in a book formula.
    remaining = set(NAMES) - recognized
    if remaining != {"U11", "U21", "x_real", "x_imag"}:
        raise ValueError(f"Review names outside the book formulas: {sorted(remaining)}")
    example = ROOT / "examples/04-spinor-return"
    for language in ("c", "maple", "matlab", "python", "rust", "wolfram"):
        manual = example / "code" / language / "instructions.md"
        # The return matrix and its magnitude must be explained before
        # the section translating the formula to program variables.
        start, marker, _ = manual.read_text(encoding="utf8").partition("**Reading the program.**")
        if not marker or not remaining.issubset(WORD.findall(start)):
            raise ValueError(f"Missing introductory amplitude labels in {manual}")
    print(f"{len(recognized)} names in book mathematics and {len(remaining)} additional table labels.")
    print(f"{titles} books, {rows} expressions in exact sequence, {matches} recognized matches.")
    return result.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    task = parser.add_mutually_exclusive_group(required=True)
    task.add_argument("--write", action="store_true")
    task.add_argument("--check", action="store_true")
    args = parser.parse_args()
    current = comparison()
    if args.write:
        OUTPUT.write_text(current, encoding="utf8")
    elif current != OUTPUT.read_text(encoding="utf8"):
        raise SystemExit("Formula pairs changed. Inspect the source and regenerate with --write.")


if __name__ == "__main__":
    main()
