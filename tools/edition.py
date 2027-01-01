"""Render the two Markdown manuscripts to self-contained pdfLaTeX sources.
Only the block/inline syntax used by these manuscripts is supported. Python 3.10+.
"""
import argparse
import sys
import re
import subprocess
from pathlib import Path
import shutil
import tempfile


def publish_pdf(compiled, destination):
    """Replace a complete PDF in one operation, leaving a reader's old view intact."""
    # Windows can refuse to truncate a PDF mapped by a viewer. Copy to the
    # study build directory first so a failed copy never damages a release.
    with tempfile.NamedTemporaryFile(dir=TMP, suffix=".pdf", delete=False) as staging:
        temporary = Path(staging.name)
    try:
        shutil.copyfile(compiled, temporary)
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)

ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / "build" / "pdfs"
OUT = ROOT / "output" / "pdf"
DOC = ROOT / "docs"
# Resolve each plot to its actual source so the vector PDF can be saved alongside it.
FIGURE_SOURCES = {p.stem: p for p in (ROOT / "tools").glob("*.tikz")}
ED = {"technical": ("GRADUATE EDITION", "Physics and applied mathematics", 11, 14.15),
      "guide": ("STUDENT EDITION", "High school physics", 12, 16.1)}

PRE = r"""
\documentclass[11pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,array,tikz,graphicx}
\IfFileExists{microtype.sty}{\usepackage[protrusion=true,expansion=false]{microtype}}{}
\usepackage[colorlinks=true,unicode,bookmarksopen=true]{hyperref}
\definecolor{Ink}{HTML}{162F43}
\definecolor{Sea}{HTML}{006860}
\definecolor{Rust}{HTML}{A03D22}
\definecolor{Pale}{HTML}{E7F4F1}
\definecolor{Mist}{HTML}{EBF1F6}
\definecolor{Rule}{HTML}{B5C9D0}
\definecolor{Slate}{HTML}{435F72}
\hypersetup{urlcolor=Sea,linkcolor=Sea,pdftitle={@@TITLE@@},pdfauthor={Prepared with OpenAI Codex},pdfsubject={@@LEVEL@@}}
\setlength{\textwidth}{476pt}
\setlength{\textheight}{650pt}
\setlength{\oddsidemargin}{-3pt}
\setlength{\evensidemargin}{-3pt}
\setlength{\topmargin}{-37pt}
\setlength{\headheight}{18pt}
\setlength{\headsep}{18pt}
\setlength{\footskip}{32pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\setlength{\abovedisplayskip}{5pt}
\setlength{\belowdisplayskip}{5pt}
\setlength{\abovedisplayshortskip}{3pt}
\setlength{\belowdisplayshortskip}{4pt}
\emergencystretch=2em
\raggedbottom
\makeatletter
\def\@oddhead{\vbox{\hbox to\textwidth{\sffamily\bfseries\fontsize{9}{11}\selectfont
\color{Sea}SPACETIME\quad /\quad FIVE NO-GO THEOREMS\hfil\color{Slate}@@ED@@}
\vskip6pt\color{Rule}\hrule height .5pt}}
\def\@oddfoot{\vbox{\color{Rule}\hrule height .5pt\vskip7pt\hbox to\textwidth{
\sffamily\fontsize{9.5}{11}\selectfont\color{Slate}@@LEVEL@@\hfill
\color{Sea}\bfseries\ifnum\thepage<10 0\fi\thepage\quad{\color{Rule}/}\quad @@COUNT@@}}}
\let\@evenhead\@oddhead\let\@evenfoot\@oddfoot
\makeatother
\newcommand{\maintext}{\fontsize{@@SIZE@@}{@@LEAD@@}\selectfont}
% Measure long displays after adding descriptive subscripts. Preserve the
% original font size whenever the equation fits the available line.
\newsavebox{\equationbox}
\newcommand{\fitdisplay}[1]{\sbox{\equationbox}{$\displaystyle #1$}%
\ifdim\wd\equationbox>\linewidth
\resizebox{\linewidth}{!}{\usebox{\equationbox}}%
\else\usebox{\equationbox}\fi}
\newcommand{\sectionhead}[2]{\pdfbookmark[0]{#2}{ch#1}%
{\sffamily\bfseries\fontsize{22}{25}\selectfont\color{Ink}#2\par}\vspace{2pt}}
\newcommand{\opening}[1]{{\sffamily\bfseries\fontsize{30}{33}\selectfont\color{Ink}#1\par}\vspace{2pt}}
\newcommand{\subhead}[1]{\par\addvspace{10pt}{\sffamily\bfseries\color{Sea}\fontsize{13.2}{15.3}\selectfont #1\par}\nobreak\vspace{-2pt}}
\newcommand{\note}[1]{\par\addvspace{9pt}\begingroup\setlength{\fboxsep}{10pt}%
\noindent\colorbox{Pale}{\parbox{\dimexpr\linewidth-20pt\relax}{\color{Ink}\raggedright #1}}\endgroup\par}
\newcommand{\captionline}[1]{\par\vspace{-4pt}{\sffamily\color{Slate}\fontsize{10}{12}\selectfont\raggedright #1\par}}
\newcommand{\citecode}[2]{\href{#2}{\textsf{\textbf{[#1]}}}}
\newcommand{\source}[3]{\par\noindent\hangindent=32pt\hangafter=1%
\makebox[32pt][l]{\color{Rust}\sffamily\bfseries #1}\href{#2}{\textsf{\bfseries #3}}}
\begin{document}
\color{Ink}\maintext
"""

# Escape ordinary prose once. Mathematical fragments are already LaTeX and bypass this step.
def plain(s):
    chars = {"&":r"\&", "%":r"\%", "#":r"\#", "_":r"\_", "’":"'", "“":"\x60\x60", "”":"''",
             "→":r"\(\to\)", "×":r"\(\times\)", "–":"--", "—":"---", "−":r"\(-\)"}
    return "".join(chars.get(c,c) for c in s)

# Split out links, emphasis and math before escaping the surrounding words.
def inline(s, refs):
    out = []
    for part in re.split(r"(\$[^$]+\$|\*\*[^*]+\*\*|\*[^*]+\*|\[[A-Z]\d+\])",s):
        if not part:
            continue
        if part.startswith("$"):
            out.append(r"\("+part[1:-1]+r"\)")
        elif part.startswith("**"):
            out.append(r"{\bfseries\color{Ink}"+inline(part[2:-2],refs)+"}")
        elif part.startswith("*"):
            out.append(r"\emph{"+inline(part[1:-1],refs)+"}")
        elif re.fullmatch(r"\[[A-Z]\d+\]",part):
            tag=part[1:-1]
            out.append(r"\citecode{"+tag+"}{"+refs[tag]+"}")
        else:
            out.append(plain(part))
    return "".join(out)

# Use the same column widths in both editions. The first row is a heading and the second is the Markdown separator.
def table(block,refs):
    rows=[line.strip("|").split("|") for line in block.splitlines()]
    n=len(rows[0])
    # Leave room for column padding when showing the four measured fields side by side.
    widths={2:[139,324],3:[110,161,179],4:[86,95,95,161]}[n]
    spec="@{}"+("@{\\hspace{11pt}}".join(r">{\raggedright\arraybackslash}p{"+str(w)+"pt}" for w in widths))+"@{}"
    tex=[r"\par\begingroup\sffamily\fontsize{10.5}{12.8}\selectfont\renewcommand{\arraystretch}{1.16}\begin{tabular}{"+spec+"}"]
    for i,row in enumerate(rows):
        if i==1: continue
        assert len(row)==n
        tex.append(" & ".join((r"\leavevmode\bfseries\color{Sea} " if not i or not j else "")+inline(cell.strip(),refs) for j,cell in enumerate(row))+r"\\[3pt]")
        if not i:tex.append(r"\hline\noalign{\vskip4pt}")
    return "\n".join(tex+[r"\end{tabular}\par\endgroup\vspace{3pt}"])

# Run twice to resolve page references. Fail on missing characters or overflow instead of shipping a damaged page.
def compile_tex(path,passes=2,cwd=None):
    for _ in range(passes):
        r=subprocess.run(["pdflatex","-no-shell-escape","-interaction=nonstopmode","-halt-on-error",
                          "-output-directory="+str(TMP),str(path)],cwd=cwd or ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        log=r.stdout.decode("utf-8","replace")
        if r.returncode:
            raise RuntimeError(log[-2200:])
    for line in log.splitlines():
        if any(s in line for s in ("Overfull","Warning","Output written","Missing character")):
            print(line)
    if "Overfull" in log or "Missing character" in log:
        raise RuntimeError("Inspect the TeX log for text or glyph overflow.")
    return TMP/(path.stem+".pdf")

def refresh_drawing_key(sheet, number):
    """Keep the printed definitions beside a graph in step with its example."""
    from manuals.definitions import science

    # Only the definitions belong to the common template. Keep each figure's
    # own colors, drawing inputs and layout. Some sheets have multiple plots.
    source = sheet.read_text(encoding="utf8")
    opening, marker, rest = source.partition(r"\textbf{Notation and units.}")
    _, closing, tail = rest.partition(r"\endgroup\clearpage")
    if not marker or not closing:
        raise ValueError(f"Cannot identify definition section in {sheet}")
    escapes = str.maketrans({"_": r"\_", "^": r"\textasciicircum{}",
                             "<": r"\textless{}", ">": r"\textgreater{}",
                             "%": r"\%", "&": r"\&", "#": r"\#"})
    rows = []
    for label, meaning in science(number):
        if label == "Reading the program":
            continue  # Implementation names do not appear on the axes.
        text = meaning.translate(escapes).replace(" - ", r" \ensuremath{-} ")
        rows.append(r"\textbf{" + label.translate(escapes) + ".} " + text + r"\par")
    updated = opening + "\n".join(rows) + "\n" + closing + tail
    if updated != source:
        sheet.write_text(updated, encoding="utf8")


def example_art(first, last, render):
    """Locate this study's drawings and optionally rebuild each example sheet once."""
    sources = {}
    for case in sorted((ROOT / "examples").glob("[0-9][0-9]-*")):
        if not first <= int(case.name[:2]) <= last:
            continue
        folder = case / "figures"
        if render:
            subprocess.run([sys.executable, case / "code/python/plot.py"], check=True)
            # Relative inputs in draw.tex require the example's own figures directory.
            sheet = folder / "draw.tex"
            refresh_drawing_key(sheet, int(case.name[:2]))
            publish_pdf(compile_tex(sheet, 1, cwd=folder), sheet.with_suffix(".pdf"))
        for drawing in folder.glob("*.tikz"):
            sources[drawing.stem] = drawing
    return sources


# The original six plots have no numbered example folder. Their standalone
# editions still need enough information to read the axes independently.
PLOT_KEYS = {
    "bounce": r"$x_{\rm rate}$ is the expansion rate squared divided by its upper scale. "
              r"$y_{\rm density}$ is the positive matter term divided by the same scale. "
              r"The curve gives their product rule. A horizontal line at 0.16 meets it twice. "
              r"At the peak 0.25 the two roots coincide. A zero rate requires zero source in this equation.",
    "clocks": r"$T_{\rm lap}$ is the elapsed time for one circuit. On a time circle an event "
              r"can repeat. On a line, times zero, one period and two periods are distinct.",
    "doubling": r"$u_{\rm grid}$ is the wave momentum times the grid spacing. Sine is the vertical "
                r"coordinate on a unit circle. Its zeros at the origin and at the joined ends "
                r"have opposite slopes. The ends at plus and minus $\pi$ represent one point.",
    "modes": "The endpoints represent the same point of a loop. One wavelength is the distance "
             "between consecutive peaks. A mode with a whole number of waves fits smoothly. "
             "The loop length fixes a longest nonconstant wavelength but permits arbitrarily short ones.",
    "signs": "The horizontal coordinate covers one trip around the loop. A periodic amplitude "
             "returns to its starting value. An antiperiodic amplitude returns with opposite sign. "
             "A full cosine cycle gives the former and a half cycle gives the latter.",
    "turn": r"$u_{\rm bounce}$ measures time from the minimum in units fixed by the density there. "
            r"Relative size is size divided by minimum size. The scaled expansion rate is "
            r"$u_{\rm bounce}/(1+u_{\rm bounce}^2)$. Its sign switches from contraction to growth.",
}


def publish_plot(stem, pre, art):
    """Save the annotated PDF separately from the tightly cropped Markdown image."""
    source = FIGURE_SOURCES[stem]
    wrapper = source.with_name("draw.tex")
    if wrapper.is_file():
        opening = wrapper.read_text(encoding="utf8").split(r"\centering", 1)[0]
    else:
        opening = (pre + r"\pagestyle{empty}\raggedright\subhead{Definitions and notation}" +
                   inline(PLOT_KEYS[stem], {}) + r"\par\vspace{15pt}")
    sheet = TMP / (stem+"-explained.tex")
    sheet.write_text(opening+"\n"+r"\centering"+"\n"+art+"\n"+r"\end{document}", encoding="utf8")
    publish_pdf(compile_tex(sheet, 1), source.with_suffix(".pdf"))


def definition_pages(text, refs):
    """Typeset the local definitions before page 01, preserving existing page references."""
    pages = []
    for chapter in text.split("\n### ")[1:]:
        heading, prose = chapter.strip().split("\n", 1)
        top = (r"\thispagestyle{empty}\pdfbookmark[1]{" + plain(heading) + "}{terms" +
               str(len(pages)+1) + r"}{\sffamily\bfseries\color{Sea}DEFINITIONS AND NOTATION"
               r"\hfill " + f"{len(pages)+1:02}" + r"\par}\vspace{5pt}\hrule\vspace{10pt}" +
               r"{\sffamily\bfseries\fontsize{20}{23}\selectfont " + plain(heading) + r"\par}")
        entries = [inline(block, refs) for block in prose.strip().split("\n\n")]
        pages.append("\n\n".join([top, *entries, r"\clearpage"]))
    if not pages:
        raise ValueError("Missing definitions")
    return [r"\pdfbookmark[0]{Definitions and notation}{terms}\pagenumbering{roman}"
            r"\begingroup\raggedright\setlength{\parskip}{10pt}", *pages,
            r"\endgroup\pagenumbering{arabic}"], len(pages)


# Count the unnumbered front matter separately from the established section numbers.
def build(name,args):
    ed,level,size,lead=ED[name]
    data=(DOC/(name+".md")).read_text(encoding="utf-8").strip()
    refs={k:v.replace("%",r"\%") for k,v in re.findall(r"^\[([A-Z]\d+)\]: (\S+)$",data,re.M)}
    data=re.sub(r"^\[[A-Z]\d+\]: \S+$","",data,flags=re.M).strip()
    before,rest=data.split("## Definitions and notation",1)
    definitions,body=rest.split("<!-- End definitions -->",1)
    intro,extra=definition_pages(definitions,refs)
    data=before.rstrip()+"\n\n"+body.lstrip()
    blocks=re.split(r"\n\s*\n",data)
    title=blocks[0][2:]
    total=1+len(re.findall("^## ",data,re.M))
    pre=PRE
    for key,val in dict(ED=ed,LEVEL=level,SIZE=size,LEAD=lead,TITLE=plain(title),COUNT=f"{total:02}").items():
        pre=pre.replace("@@"+key+"@@",str(val))
    out=[pre,*intro]
    page=1
    for b in blocks:
        if b.startswith("# "):
            out.append(r"\pdfbookmark[0]{"+plain(title)+r"}{start}\opening{"+plain(title)+"}")
        elif b.startswith("## "):
            page+=1
            head=b[3:]
            assert head.startswith(f"{page:02}  ") or head.startswith(f"{page:02} ")
            out.append(r"\clearpage\sectionhead{"+str(page)+"}{"+plain(head[2:].strip())+"}")
        elif b.startswith("### "):
            out.append(r"\subhead{"+inline(b[4:],refs)+"}")
        elif b.startswith("$$"):
            assert b.endswith("$$")
            out.append("\\[\\fitdisplay{\n"+b[2:-2].strip()+"\n}\\]")
        elif b.startswith("> "):
            out.append(r"\note{"+inline(b[2:],refs)+"}")
        elif b.startswith("|"):
            out.append(table(b,refs))
        elif b.startswith("!["):
            stem=re.search(r"figures/([\w-]+)\.png",b)[1]
            art=FIGURE_SOURCES[stem].read_text(encoding="utf-8")
            out.append(r"\par\noindent\makebox[\linewidth][c]{%"+"\n"+art+"%"+"\n}")
            if args.figures:
                (DOC/"figures").mkdir(exist_ok=True)
                fig=TMP/(stem+".tex")
                fig.write_text(pre+r"""
\pagestyle{empty}\newbox\artwork\setbox\artwork=\hbox{%
"""+art+r"""%
}\pdfpagewidth=\wd\artwork\pdfpageheight=\dimexpr\ht\artwork+\dp\artwork\relax
\hoffset=-1in\voffset=-1in\shipout\box\artwork
\end{document}""",encoding="utf-8")
                pdf=compile_tex(fig,1)
                publish_plot(stem, pre, art)
                subprocess.run(["pdftoppm","-singlefile","-png","-r","195",str(pdf),str(DOC/"figures"/stem)],check=True)
        elif b.startswith("*Figure"):
            out.append(r"\captionline{"+inline(b[1:-1],refs)+"}")
        elif b.startswith("**["):
            m=re.fullmatch(r"\*\*\[([A-Z]\d+)\] (.+?)\*\*(.*)",b)
            code,label,desc=m.groups()
            out.append(r"\source{"+code+"}{"+refs[code]+"}{"+plain(label)+"}"+inline(desc,refs))
        else:
            out.append(inline(b,refs))
    out.append(r"\end{document}")
    tex=DOC/(name+".tex")
    rendered="\n\n".join(out)+"\n"
    if args.check:
        if tex.read_text(encoding="utf-8") != rendered:
            raise RuntimeError(f"{tex.name} is stale. Regenerate both guides.")
    else:
        tex.write_text(rendered,encoding="utf-8")
    print(tex.name,total+extra,"planned pages including",extra,"definition pages")
    if args.pdf:
        pdf=compile_tex(tex)
        summary=subprocess.check_output(["pdfinfo",str(pdf)]).decode("utf-8","replace")
        if int(re.search(r"^Pages:\s+(\d+)",summary,re.M)[1]) != total+extra:
            raise RuntimeError("Unexpected page count. Check the chapter breaks.")
        publish_pdf(pdf, OUT/pdf.name)
        publish_pdf(pdf, tex.with_suffix(".pdf"))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--check",action="store_true",help="Compare generated and saved TeX without writing files.")
    ap.add_argument("--pdf",action="store_true")
    ap.add_argument("--figures",action="store_true")
    ap.add_argument("--book",choices=ED)
    args=ap.parse_args()
    if args.check and (args.pdf or args.figures):
        ap.error("--check cannot be combined with --pdf or --figures")
    if not args.check:
        TMP.mkdir(parents=True,exist_ok=True)
        OUT.mkdir(parents=True,exist_ok=True)
    for name in ([args.book] if args.book else ED):build(name,args)
