"""Build the local instruction pairs, per-example books and searchable master.

Run from the repository root with python tools/manuals/publish.py.
Use --check to compare all rendered output without changing the published files.
"""
import argparse
import io
from pathlib import Path
import re

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader

from recipes import ROOT, LANGUAGES, Guide, examples
from definitions import local, science, computing, section, entries, COMMON, LANGUAGE

# One palette for six languages. Page headings distinguish scientific examples
# while the horizontal tab and footer keep the runtime visible on both pages.
NAVY, TEAL, INK = "#122C41", "#00685F", "#182F42"
SLATE, PALE, RULE = "#415D71", "#EDF4F7", "#D2DFE6"
WHITE, MINT = "#FFFFFF", "#E1F5EE"
W, H = A4
LEFT, RIGHT = 39, W-39
SPAN = RIGHT-LEFT
BODY, BOLD, MONO = "Helvetica", "Helvetica-Bold", "Courier-Bold"
LIMIT = "Keys and row count must match. The absolute tolerance is 1e-10 for each numerical field."
FIGURE = """python plot.py
$dest = (Resolve-Path $out).Path
Push-Location ../../figures
try { pdflatex -no-shell-escape "-output-directory=$dest" draw.tex }
finally { Pop-Location }"""
FIG_NOTE = ("Optional with pdfLaTeX and TikZ. The plot reads the recorded Python table, "
            "recreates vector art in figures and writes draw.pdf in your practice directory.")
EXTRA = "Example 18 also has reversal.py. With mpmath 1.3.0, run python reversal.py for the three return probabilities 0.68, 0.84 and 1."


def markdown(g):
    """Keep shell code copyable. Include both raw records and a rounded reading key."""
    e = g.ex
    i, j = e.indices
    shell, inspect = g.inspect_rows()
    out = [f"# {e.key} / {g.title} / {e.question}",
           local(e.key, g.lang),
           f"[Printable instructions](instructions.pdf) · [Source]({g.source}) · [Full expected CSV]({g.ref}) · [Example notes](../../README.md)",
           "## Start here", g.setup,
           "Open PowerShell at the repository root or at the root of an extracted study. "
           "If you are already beside this file, skip the first command.",
           f"```powershell\nSet-Location -LiteralPath ./{g.relative}\n```",
           f"The entry point is `{g.source}`. The grid is built in. Run the following steps in order. "
           f"New runs replace the practice file `{g.work}/{g.lang}.csv`. The reference stays unchanged."]
    if g.lang == "c":
        out.append("[CMake build definition](CMakeLists.txt)")
    if g.lang == "rust":
        out.append("[Cargo manifest](Cargo.toml) · [Locked dependencies](Cargo.lock)")
    for n, (heading, text, syntax, code) in enumerate(g.steps, 1):
        out += [f"## {n}. {heading}", text, f"```{syntax}\n{code}\n```"]
    out += [g.expect, "A successful comparison starts with", f"```text\n{g.passed}\n```",
            LIMIT, "**If the run fails**", g.help, "## Expected output", e.grid, e.method,
            f"Display the two cases explained below in {shell.title()}.",
            f"```{shell}\n{inspect}\n```",
            f"The table has {len(g.rows)} rows without a header. Column 1 is {int(e.key)}, the example ID. "
            f"Column 2 is k, the zero-based sample number from 0 to {len(g.rows)-1}. "
            "These two complete lines come from the recorded run.",
            "```csv\n"+",".join(g.rows[i])+"\n"+",".join(g.rows[j])+"\n```",
            f"| Column | Quantity | k = {i} | k = {j} | Meaning |\n|---|---|---:|---:|---|\n"+
            "\n".join("| "+" | ".join(row)+" |" for row in g.sample_table()),
            "Values in the reading key are rounded to nine significant digits. The letter e denotes a power of ten. "
            "Compare the full CSVs for pass or fail.", "### How to read these rows", e.insight,
            f"![Verified figure for example {e.key}](../../../../{e.figure.relative_to(ROOT).as_posix()})",
            "The diagram uses the verified Python data for the same model. "
            "The sample rows above come from this language's own output."]
    if g.lang == "python":
        out += ["## Rebuild the figure", FIG_NOTE, "[Drawing program](plot.py)",
                f"```powershell\n{FIGURE}\n```"]
        if e.key == "18":
            out += [EXTRA, "[Matrix verification](reversal.py)"]
    return "\n\n".join(out)+"\n"


def put(path, payload, check):
    """PDF and text are deterministic. Verification mode never replaces user edits."""
    if isinstance(payload, str):
        payload = payload.encode("utf-8")
    if check:
        saved = path.read_bytes()
        if path.suffix == ".md":
            saved = saved.replace(b"\r\n", b"\n")
        if payload != saved:
            raise ValueError(f"Stale file: {path}")
    else:
        path.write_bytes(payload)


class Book:
    """Draw the same pair of pages into standalone, example and master books."""
    def __init__(self, title, master=False):
        self.buf = io.BytesIO()
        # Invariant mode fixes metadata dates and IDs. The actual run record is separate.
        self.pdf = Canvas(self.buf, pagesize=A4, pageCompression=1, invariant=1)
        self.pdf.setTitle(title)
        self.pdf.setAuthor("OpenAI Codex / gemini-nogo")
        self.master = master
        self.page = 0

    def box(self, x, top, width, height, fill):
        self.pdf.setFillColor(HexColor(fill))
        self.pdf.rect(x, H-top-height, width, height, fill=1, stroke=0)

    def text(self, x, y, label, font=BODY, size=11, color=INK, align="left", width=None):
        # Fail loudly on overflow. Do not clip a command or silently wrap shell input.
        extent = stringWidth(label, font, size)
        if width is not None and extent > width + .2:
            raise ValueError(f"Too wide by {extent-width:.1f} points: {label}")
        start = x - (extent if align == "right" else extent/2 if align == "center" else 0)
        if start < 17 or start+extent > W-17 or not 15 < y < H-13:
            raise ValueError(f"Out of bounds: {label}")
        self.pdf.setFillColor(HexColor(color))
        self.pdf.setFont(font, size)
        self.pdf.drawString(start, H-y, label)

    def lines(self, msg, width, size=11, font=BODY):
        line = ""
        for word in msg.split():
            longer = (line+" "+word).strip()
            if line and stringWidth(longer, font, size) > width:
                yield line
                line = word
            else:
                line = longer
        if line:
            yield line

    def paragraph(self, msg, size=11, color=INK, x=LEFT, width=SPAN, font=BODY, lead=None):
        for line in self.lines(msg, width, size, font):
            self.text(x, self.y, line, font, size, color, width=width)
            self.y += lead or size*1.32

    def code(self, code):
        # The longest PowerShell path fits on one line at 9.3 pt.
        lines = code.splitlines()
        self.box(LEFT, self.y-10, SPAN, 12.2*len(lines)+11, PALE)
        self.box(LEFT, self.y-10, 2.4, 12.2*len(lines)+11, TEAL)
        for line in lines:
            self.text(LEFT+10, self.y+4, line, MONO, 9.3, NAVY, width=SPAN-18)
            self.y += 12.2
        self.y += 21

    def heading(self, label):
        self.text(LEFT, self.y, label, BOLD, 13, TEAL, width=SPAN)
        self.y += 16

    def start(self, g, part):
        e = g.ex
        self.page += 1
        self.box(0, 0, W, 48, NAVY)
        self.text(LEFT, 31, f"EXAMPLE {e.key}    /    {e.caption.upper()}", BOLD, 10, WHITE)
        self.text(RIGHT, 31, g.title, BOLD, 13, WHITE, "right")
        self.text(LEFT, 73, ("01    BUILD AND RUN" if part == 1 else "02    READ THE OUTPUT"), BOLD, 10, TEAL)
        self.text(RIGHT, 73, g.source, MONO, 10, SLATE, "right")
        self.y = 102
        title = e.question if part == 1 else f"Expected results for {g.title}"
        size = min(21, SPAN/stringWidth(title, BOLD, 1))
        self.text(LEFT, self.y, title, BOLD, size, NAVY, width=SPAN)
        self.y += 22

    def end(self, g, part):
        if self.y > H-45:
            raise ValueError(f"Page overflow E{g.ex.key} {g.lang} {part}: {self.y}")
        self.box(LEFT, H-40, SPAN, .7, RULE)
        label = "Return to index" if self.master else "GEMINI-NOGO   /   BUILD GUIDES"
        self.text(LEFT, H-23, label, BOLD, 9, TEAL)
        if self.master:
            self.pdf.linkRect("", "index", (LEFT, 15, LEFT+95, 37), relative=0, thickness=0)
        self.text(RIGHT, H-23, f"{g.relative}    /    {self.page}", BODY, 9, SLATE, "right")
        self.pdf.showPage()

    def front(self, g):
        self.start(g, 1)
        self.paragraph(g.setup)
        self.y += 5
        self.paragraph("Start at the project root in PowerShell. Skip this command if you are already beside the source file.", 10.5, SLATE)
        self.y += 3
        self.code("Set-Location -LiteralPath ./"+g.relative)
        for n, (title, text, shell, code) in enumerate(g.steps, 1):
            self.text(RIGHT, self.y, shell.upper(), BOLD, 8.5, SLATE, "right")
            self.heading(f"{n}.  {title}")
            self.paragraph(text, 10.5)
            self.y += 3
            self.code(code)
        self.paragraph(g.expect, 10.5)
        self.y += 4
        self.box(LEFT, self.y-10, SPAN, 25, MINT)
        self.text(LEFT+10, self.y+6, g.passed, "Courier-Bold", 11, TEAL)
        self.y += 31
        self.paragraph(LIMIT, 10.3, SLATE)
        self.y += 3
        self.paragraph(g.help, 10.3, SLATE)
        self.y += 10
        self.heading("Read two cases from your own run")
        self.code(g.inspect_rows()[1])
        self.paragraph("The next page explains these samples. The complete output stays in the practice folder.", 10.3, SLATE)
        if g.lang == "python":
            self.y += 8
            self.heading("Optional   /   Rebuild the figure")
            self.paragraph(FIG_NOTE, 10.5)
            self.y += 3
            self.code(FIGURE)
            if g.ex.key == "18":
                self.paragraph(EXTRA, 10.5)
        self.end(g, 1)

    def back(self, g):
        self.start(g, 2)
        e = g.ex
        i, j = e.indices
        self.paragraph(e.grid)
        self.paragraph(e.method)
        self.y += 10
        self.heading(f"Two samples from {g.ref}")
        self.paragraph(f"There are {len(g.rows)} rows without a header. Column 1 holds the example number {int(e.key)}. "
                       f"Column 2 holds the sample index k from 0 to {len(g.rows)-1}. Look up k = {i} and k = {j} in the full file.", 10.7)
        self.y += 3
        top = self.y-8
        self.box(LEFT, top, SPAN, 24, NAVY)
        for x, label in [(LEFT+6, "Column"), (LEFT+47, "Quantity"), (LEFT+152, f"k = {i}"),
                         (LEFT+241, f"k = {j}"), (LEFT+330, "Meaning")]:
            self.text(x, top+16, label, BOLD, 9, WHITE)
        top += 24
        for n, (col, name, a, b, meaning) in enumerate(g.sample_table()):
            details = list(self.lines(meaning, SPAN-337, 10))
            height = max(34, len(details)*11.7+11)
            self.box(LEFT, top, SPAN, height, PALE if n%2 == 0 else "#F9FBFC")
            self.text(LEFT+12, top+16, col, BOLD, 10, TEAL)
            self.text(LEFT+47, top+16, name, BOLD, 9.8, INK, width=101)
            for x, v in [(LEFT+152, a),(LEFT+241, b)]:
                self.text(x, top+16, v, MONO, 9, INK, width=87)
            for k, detail in enumerate(details):
                self.text(LEFT+330, top+14+k*11.7, detail, BODY, 10, INK)
            top += height
        self.y = top+15
        self.paragraph("Values are rounded to nine significant digits. The letter e means a power of ten. Use the full files when checking tolerance.", 9.8, SLATE)
        self.y += 9
        self.heading("What the numbers tell you")
        self.paragraph(e.insight)
        self.y += 3
        # ReportLab hashes a filename when given a path. Supplying image data
        # instead keeps PDF object names identical in different checkouts.
        figure = ImageReader(io.BytesIO(e.figure.read_bytes()))
        self.pdf.drawImage(figure, LEFT, H-self.y-182, SPAN, 182, preserveAspectRatio=True)
        self.y += 196
        self.paragraph("The figure uses verified Python data for the same calculation. The two samples above use the selected language.", 9.5, SLATE)
        self.end(g, 2)

    def definitions(self, title, rows):
        """Put all definitions before the exercises, with an outline entry for each topic."""
        self.page += 1
        anchor = "definitions-" + str(self.page)
        self.pdf.bookmarkPage(anchor)
        self.pdf.addOutlineEntry(title, anchor, level=0)
        self.box(0, 0, W, 48, NAVY)
        self.text(LEFT, 31, "DEFINITIONS AND NOTATION", BOLD, 11, MINT)
        self.text(LEFT, 87, title, BOLD, 21, NAVY, width=SPAN)
        self.y = 116
        for term, meaning in rows:
            self.heading(term)
            self.paragraph(meaning, 11.2)
            self.y += 13
        if self.y > H-40:
            raise ValueError(f"Definitions exceed one page for {title} at {self.y}")
        self.box(LEFT, H-40, SPAN, .7, RULE)
        self.text(LEFT, H-23, "Return to index" if self.master else "GEMINI-NOGO   /   BUILD GUIDES", BOLD, 9, TEAL)
        if self.master:
            self.pdf.linkRect("", "index", (LEFT, 15, LEFT+95, 37), relative=0, thickness=0)
        self.text(RIGHT, H-23, str(self.page), BODY, 9, SLATE, "right")
        self.pdf.showPage()

    def pair(self, g):
        # Two PDF destinations make the master searchable by example and language.
        anchor = g.ex.key+"-"+g.lang
        self.pdf.bookmarkPage(anchor)
        if self.page <= 2 or g.lang == "python":
            self.pdf.bookmarkPage("example-"+g.ex.key)
            self.pdf.addOutlineEntry(g.ex.key+"   "+g.ex.caption, "example-"+g.ex.key, level=0)
        self.pdf.addOutlineEntry(g.title, anchor, level=1)
        self.front(g)
        self.back(g)

    def index(self, cases):
        self.page += 1
        self.pdf.bookmarkPage("index")
        self.pdf.addOutlineEntry("Build guides", "index", level=0)
        self.box(0, 0, W, 100, NAVY)
        self.text(LEFT, 32, "GEMINI-NOGO     /     COMPUTATIONAL PHYSICS", BOLD, 10, MINT)
        self.text(LEFT, 72, "Build and check the examples", BOLD, 26, WHITE)
        self.y = 125
        self.paragraph("Definitions come first. Select an example name for its physical quantities and symbols on pages 2 to 24. The six column headings name programming languages or applications. Select a heading for its commands on pages 25 to 30.", 11)
        self.paragraph("Select a page number to open the build instructions and expected results.", 11)
        top = 199
        self.box(LEFT, top, SPAN, 23, NAVY)
        self.text(LEFT+8, top+15, "Example", BOLD, 10, WHITE)
        centers = [LEFT+183+58*i for i in range(6)]
        for x, label in zip(centers, ["Python","Rust","C17","Wolfram","Maple","MATLAB"]):
            self.text(x, top+15, label, BOLD, 9.5, WHITE, "center")
            self.pdf.linkRect("", "definitions-"+str(25+centers.index(x)), (x-25,H-top-23,x+25,H-top), relative=0, thickness=0)
        for i, e in enumerate(cases):
            top += 23
            self.box(LEFT, top, SPAN, 23, PALE if i%2 == 0 else "#F8FBFC")
            self.text(LEFT+8, top+15, e.key+"   "+e.caption, BOLD, 9.8, INK, width=146)
            self.pdf.linkRect("", "definitions-"+str(i+2), (LEFT,H-top-23,LEFT+151,H-top), relative=0, thickness=0)
            for j, (lang, x) in enumerate(zip(LANGUAGES, centers)):
                self.text(x, top+15, str(31+i*12+j*2), BOLD, 10.2, TEAL, "center")
                self.pdf.linkRect("", e.key+"-"+lang, (x-25, H-top-23, x+25, H-top), relative=0, thickness=0)
        self.text(LEFT, H-53, "01-05   Projective space      06-10   Tagged dust      11-16   Quantum clock      17-23   Quantum tides", BOLD, 10, TEAL)
        self.text(LEFT, H-26, "23 EXAMPLES     /     6 LANGUAGES     /     138 PROGRAMS", BOLD, 9, SLATE)
        self.pdf.showPage()

    def finish(self, path, check):
        self.pdf.save()
        payload = self.buf.getvalue()
        # Read the PDF structure as a second check on the drawing loop.
        if len(PdfReader(io.BytesIO(payload)).pages) != self.page:
            raise ValueError("Incorrect page count for "+str(path))
        put(path, payload, check)


def index_md(groups):
    """Link each program's instructions directly without a separate navigation app."""
    lines = ["# Build and check the examples", "",
             "[Complete searchable PDF](instructions.pdf) · [Local verification record](docs/build-verification.md) · [Rebuild these guides](tools/manuals/README.md)", "",
             "Choose a row and language. Each link opens the instructions beside that program. "
             "The first command assumes PowerShell at the project root. Skip it if your terminal is already in the language folder.", "",
             "The C guides switch to Ubuntu in WSL2. Maple uses a new desktop worksheet. "
             "Each guide writes a fresh table under build/practice and compares it with the saved output. "
             "After running the guides, [audit these files together](tools/manuals/README.md#check-the-individual-runs).", "",
             "| Example | "+" | ".join(LANGUAGES.values())+" | All six |",
             "|---|"+"---|"*7]
    terms = [section("Using the index", entries(COMMON))]
    terms.extend(section(LANGUAGES[lang], entries(text)) for lang, text in LANGUAGE.items())
    terms.extend(section(g[0].ex.key+" / "+g[0].ex.caption, science(g[0].ex.key)) for g in groups)
    lines[2:2] = ["## Definitions and notation", "", "\n\n".join(terms), "", "## Choose an example", ""]
    for group in groups:
        e = group[0].ex
        cells = [f"[{e.key} {e.caption}](examples/{e.folder.name}/README.md)"]
        cells += [f"[{g.title}]({g.relative}/instructions.md)" for g in group]
        cells += [f"[PDF](examples/{e.folder.name}/instructions.pdf)"]
        lines.append("| "+" | ".join(cells)+" |")
    return "\n".join(lines)+"\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="Validate existing files without publishing.")
    check = ap.parse_args().check
    cases = list(examples())
    if len(cases) != 23:
        raise ValueError("Expected 23 examples")
    groups = [[Guide(e, lang) for lang in LANGUAGES] for e in cases]
    master = Book("Build and check the examples", True)
    master.index(cases)
    for e in cases:
        master.definitions(e.key+" / "+e.caption, science(e.key))
    for lang in LANGUAGES:
        master.definitions("Commands / "+LANGUAGES[lang], computing(lang))
    for group in groups:
        e = group[0].ex
        volume = Book(e.key+" / "+e.question)
        volume.definitions(e.key+" / "+e.caption, science(e.key))
        for lang in LANGUAGES:
            volume.definitions("Commands / "+LANGUAGES[lang], computing(lang))
        listing = [f"# {e.key} / {e.question}", local(e.key), "## Calculation", "[All six guides in one PDF](instructions.pdf) · [Scientific notes](README.md)",
                   e.grid, e.method, "## Choose a program",
                   "Each guide starts at the project root. If your terminal is already beside the program, skip the first change of directory. "
                   "Run only the steps for your chosen language. Each one independently produces the same physical quantities."]
        for g in group:
            leaf = Book(e.key+" / "+g.title+" / "+e.question)
            leaf.definitions(e.key+" / "+e.caption, science(e.key))
            leaf.definitions("Commands / "+g.title, computing(g.lang))
            for book in (leaf, volume, master):
                book.pair(g)
            leaf.finish(g.path / "instructions.pdf", check)
            put(g.path / "instructions.md", markdown(g), check)
            base = f"code/{g.lang}"
            listing.append(f"**{g.title}** · [Steps]({base}/instructions.md) · [Printable PDF]({base}/instructions.pdf) · [Source]({base}/{g.source}) · [Expected output](results/{g.lang}.csv)")
        listing += ["## Result to check", e.insight, LIMIT]
        put(e.folder / "instructions.md", "\n\n".join(listing)+"\n", check)
        volume.finish(e.folder / "instructions.pdf", check)
        print(e.folder.name, "6 language pairs and combined book", flush=True)
    put(ROOT / "instructions.md", index_md(groups), check)
    master.finish(ROOT / "instructions.pdf", check)
    print("138 local guides, 23 collections, one master. Both formats checked.")


if __name__ == "__main__":
    main()
